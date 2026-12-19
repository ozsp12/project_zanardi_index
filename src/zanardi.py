"""Zanardi (1964), equations (76)–(96). All calculations use exact fractions."""

from fractions import Fraction


def number(value):
    """Read a decimal as written, including float inputs via their string form."""
    return value if isinstance(value, Fraction) else Fraction(str(value))


def grouped_curve(classes):
    """Return mean and cumulative rows for ascending (frequency, income sum) pairs."""
    counts = []
    total_f = total_s = 0
    last = None
    for f, s in classes:
        f, s = number(f), number(s)
        if f <= 0 or f.denominator != 1 or s < 0:
            raise ValueError("Require positive integer frequencies and nonnegative sums")
        if last is not None and s / f < last:
            raise ValueError("Classes must be ordered by increasing mean income")
        last = s / f
        total_f += f
        total_s += s
        counts.append((total_f, total_s))
    if total_s <= 0:
        raise ValueError("Total income must be positive")
    rows = []
    for f, s in counts:
        p, q = f / total_f, s / total_s
        rows.append(dict(cum_f=f, cum_S=s, p=p, q=q, p_squared=p*p))
    return total_s / total_f, rows


def tangent(c0, c1, c2):
    """Point of unit slope on the convex quadratic in (89)–(91)."""
    c0, c1, c2 = map(number, (c0, c1, c2))
    if c2 <= 0:
        raise ValueError("The local quadratic must be strictly convex")
    p = (1 - c1) / (2*c2)
    q = c0 + p*(c1 + c2*p)
    if not (0 < p < 1 and 0 <= q < p):
        raise ValueError("No admissible interior tangent on this quadratic")
    return p, q


def fit(points):
    """Fit three consecutive Lorenz points by divided differences, Eq. (92)."""
    (u, x), (v, y), (w, z) = [tuple(map(number, pair)) for pair in points]
    if not (0 <= u < v < w <= 1 and 0 <= x <= y <= z <= 1
            and x <= u and y <= v and z <= w):
        raise ValueError("Invalid Lorenz points")
    left, right = (y-x)/(v-u), (z-y)/(w-v)
    c2 = (right-left)/(w-u)
    c1 = left - c2*(u+v)
    c0 = x - u*(c1+c2*u)
    p, q = tangent(c0, c1, c2)
    if not (u <= p <= w and x <= q <= z):
        raise ValueError("The tangent must be on the selected arc")
    return c0, c1, c2


def indices(A, p_a, q_a):
    """Compute both signed families and their normalizations from the tangent.

    A is the mean in the original income unit. Inputs must describe a unique
    interior tangent of a nondegenerate Lorenz curve. The caller supplies the
    tangent when working from microdata or a different interpolation method.
    """
    m, p, q = map(number, (A, p_a, q_a))
    if not (m > 0 and 0 < p < 1 and 0 <= q < p):
        raise ValueError("Require A > 0, 0 < p_a < 1 and 0 <= q_a < p_a")
    gap = p - q
    d, s = q/p, (1-p)/(1-q)
    r1, r2 = p+q-1, d-s
    return dict(
        p_a=p, q_a=q, A=m, A_s=m*d, A_d=m/s, S_A=2*m*gap,
        S1=2*m*r1, S2=m*r2, A_ref=m, A_s_ref=m, A_d_ref=m,
        S_A_max=2*m, S1_max=2*m, S1_cond_max=2*m*(1-gap),
        S2_max=m, S2_cond_max=m*(1-gap), A_rel=number(1),
        A_s_rel=d, A_d_rel=1/s, S_A_rel=gap, S1_rel=r1,
        S1_cond_rel=r1/(1-gap), S2_rel=r2, S2_cond_rel=r2/(1-gap),
    )


def from_coefficients(A, c0, c1, c2):
    """Reconstruct all 27 rows of Table 2 from a mean and three coefficients."""
    c = tuple(map(number, (c0, c1, c2)))
    return dict(c0=c[0], c1=c[1], c2=c[2], **indices(A, *tangent(*c)))


def from_groups(classes, *, start):
    """Use three cumulative points starting at zero-based index start.

    Zanardi chooses the first three points for the national series (start=0).
    Other series require a choice of local window as in section II.11.
    """
    mean, rows = grouped_curve(classes)
    if not 0 <= start <= len(rows)-3:
        raise ValueError("Select three consecutive class endpoints")
    points = [(r["p"], r["q"]) for r in rows[start:start+3]]
    return from_coefficients(mean, *fit(points))

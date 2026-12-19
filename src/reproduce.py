"""Reproduce and audit Zanardi's Tables 1 and 2. Python standard library only."""

import csv
from fractions import Fraction
from pathlib import Path

from zanardi import from_groups, from_coefficients, grouped_curve, indices, number

ASSETS = Path(__file__).resolve().parents[1] / "assets"
REGIONS = ("National", "Piedmont", "Lucania")
COEFFICIENTS = ("c0", "c1", "c2")
FUNDAMENTALS = ("S1_rel", "S1_cond_rel", "S2_rel", "S2_cond_rel")


def read(stem):
    with (ASSETS / (stem + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(stem, rows):
    with (ASSETS / (stem + ".csv")).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def quantize(x, places=4, *, truncate=False):
    """Exact decimal rounding, ties away from zero, or truncation toward zero."""
    scale = 10**places
    z = abs(number(x))*scale
    k = int(z if truncate else z + Fraction(1, 2))
    return Fraction(-k if x < 0 else k, scale)


def decimal(x, n=12):
    z = quantize(x, n)
    whole, part = divmod(abs(z.numerator)*10**n // z.denominator, 10**n)
    return ("-" if z < 0 else "") + str(whole) + (f".{part:0{n}d}" if n else "")


def compare(printed, value, is_input=False):
    if is_input:
        return dict(printed=printed, computed="", at_precision="", delta="", status="input")
    digits = len(printed.partition(".")[2])
    rounded = decimal(value, digits)
    return dict(printed=printed, computed=decimal(value), at_precision=rounded,
                delta=decimal(value-number(printed)),
                status="match" if number(rounded) == number(printed) else "different")


def interpolation(points, mean, staged=False):
    """Cramer's rule on p. 461, followed by the tangent on p. 460.

    The staged branch is a rounding hypothesis. It never substitutes the
    printed determinants or coefficients into the calculation.
    """
    (u, x), (v, y), (w, z) = points
    nearest = quantize if staged else lambda a: a
    def cut(a):
        return quantize(a, truncate=True) if staged else a

    dv, dw, ds = v-u, w-u, w-v
    dy, dz, dt = y-x, z-x, z-y
    dv2 = nearest(v*v) - nearest(u*u)
    dw2 = nearest(w*w) - nearest(u*u)
    uv, uw, vw = cut(u*v), cut(u*w), cut(v*w)
    tx, ty, tz = nearest(x*vw*ds), nearest(y*uw*dw), nearest(z*uv*dv)
    D = nearest(dv*ds*dw)
    D0 = tx-ty+tz
    D1 = nearest(dy*dw2-dz*dv2)
    D2 = nearest(dt*dv-dy*ds)
    c0, c1, c2 = (nearest(k/D) for k in (D0, D1, D2))
    p = nearest((1-c1)/(2*c2))
    square = nearest(p*p)
    q = c0 + cut(c1*p) + cut(c2*square)
    return {
        "p2-p1": dv, "p3-p1": dw, "p3-p2": ds, "q2-q1": dy, "q3-q1": dz,
        "q3-q2": dt, "p2^2-p1^2": dv2, "p3^2-p1^2": dw2,
        "p2*p1": uv, "p3*p1": uw, "p3*p2": vw,
        "q3": z, "q2": y, "q1": x, "term_q3": tz, "term_q2": ty, "term_q1": tx,
        "A": quantize(mean, 3) if staged else mean, "D": D, "D0": D0, "D1": D1,
        "D2": D2, "c0": c0, "c1": c1, "c2": c2,
        "p_a": p, "p_a_squared": square, "q_a": q,
    }


def staged_indices(m, p, q):
    """Use printed precision at intermediate steps, with no fitted corrections."""
    def money(x):
        return quantize(x, 3)
    m = money(m)
    gap = p-q
    lower = money(m*quantize(q/p))
    upper = money(m*quantize((1-q)/(1-p)))
    mad = money(2*m*gap)
    first = money(2*m*(2*p-1) - mad)
    second = money(lower-m*quantize(m/upper))
    cap1, cap2 = 2*m-mad, money(m-mad/2)
    return dict(p_a=p, q_a=q, A=m, A_s=lower, A_d=upper, S_A=mad, S1=first, S2=second,
                A_ref=m, A_s_ref=m, A_d_ref=m, S_A_max=2*m, S1_max=2*m,
                S1_cond_max=cap1, S2_max=m, S2_cond_max=cap2, A_rel=m/m,
                A_s_rel=lower/m, A_d_rel=upper/m, S_A_rel=mad/(2*m),
                S1_rel=first/(2*m), S1_cond_rel=first/cap1, S2_rel=second/m,
                S2_cond_rel=second/cap2)


def local_checks(r):
    """Check each row using printed operands, independently of upstream errors."""
    m, p, q = r["A"], r["p_a"], r["q_a"]
    lo, hi, mad = r["A_s"], r["A_d"], r["S_A"]
    out = dict(p_a=(1-r["c1"])/(2*r["c2"]), q_a=r["c0"]+r["c1"]*p+r["c2"]*p*p,
               A_s=m*q/p, A_d=m*(1-q)/(1-p), S_A=2*m*(p-q),
               S1=2*m*(2*p-1)-mad, S2=lo-m*m/hi, A_ref=m, A_s_ref=m, A_d_ref=m,
               S_A_max=2*m, S1_max=2*m, S1_cond_max=2*m-mad, S2_max=m, S2_cond_max=m-mad/2)
    for name in ("A", "A_s", "A_d", "S_A", "S1", "S2"):
        den = name + ("_ref" if name.startswith("A") else "_max")
        out[name+"_rel"] = r[name]/r[den]
    for name in ("S1", "S2"):
        out[name+"_cond_rel"] = r[name]/r[name+"_cond_max"]
    return out


def table_one():
    *data, total = read("table1_printed")
    groups = [(int(r["f"]), int(r["S"])) for r in data]
    mean, curve = grouped_curve(groups)
    computed, audit = [], []
    for r, row in zip(data, curve):
        label = r["class_thousand_lire"]
        computed.append(dict(class_thousand_lire=label, f=r["f"], S=r["S"],
                             **{k: decimal(v, 0 if k.startswith("cum_") else 12)
                                for k, v in row.items()}))
        for key, val in row.items():
            if r[key]:
                audit.append(dict(group=label, quantity=key, **compare(r[key], val)))
    for k in ("f", "S"):
        audit.append(dict(group="Total", quantity=k, **compare(total[k], curve[-1]["cum_"+k])))
    computed.append(dict(class_thousand_lire="Total", f=int(curve[-1]["cum_f"]),
                         S=int(curve[-1]["cum_S"])))
    save("table1", computed)
    save("table1_comparison", audit)
    raw = [(r["p"], r["q"]) for r in curve[:3]]
    shares = [(number(r["p"]), number(r["q"])) for r in data[:3]]
    paths = {"groups": interpolation(raw, mean), "printed_shares": interpolation(shares, mean),
             "staged": interpolation(shares, mean, staged=True)}
    national = from_groups(groups, start=0)
    for k in (*COEFFICIENTS, "p_a", "q_a"):
        if national[k] != paths["groups"][k]:
            raise ArithmeticError("Cramer and divided differences disagree on " + k)
    steps = []
    for row in read("interpolation_printed"):
        k = row["quantity"]
        for mode, vals in paths.items():
            supplied = mode != "groups" and k in ("q1", "q2", "q3")
            steps.append(dict(quantity=k, method=mode, **compare(row["printed"], vals[k], supplied)))
    save("interpolation_comparison", steps)
    return national, paths["staged"], audit, steps


def table_two(national, staged):
    printed = read("table2_printed")
    results, audit = [], []
    for region in REGIONS:
        source = {r["quantity"]: r[region] for r in printed}
        ref = {k: number(v) for k, v in source.items()}
        m, p, q = ref["A"], ref["p_a"], ref["q_a"]
        coeffs = {k: ref[k] for k in COEFFICIENTS}
        paths = {}
        if region == "National":
            paths["groups"] = national
            paths["staged"] = {**{k: staged[k] for k in COEFFICIENTS},
                               **staged_indices(staged["A"], staged["p_a"], staged["q_a"])}
        paths["coefficients"] = from_coefficients(m, **coeffs)
        paths["coordinates"] = indices(m, p, q)
        paths["local"] = local_checks(ref)
        for method, vals in paths.items():
            for k, target in source.items():
                if method == "coordinates" and k in COEFFICIENTS:
                    continue  # Coordinates bypass the quadratic.
                is_input = (method in ("coefficients", "local") and k in (*COEFFICIENTS, "A"))
                is_input |= method == "coordinates" and k in ("A", "p_a", "q_a")
                audit.append(dict(region=region, quantity=k, method=method,
                                  **compare(target, None if is_input else vals[k], is_input)))
        results.append(paths["groups"] if region == "National" else paths["coefficients"])
    save("table2", [dict(quantity=k, **{name: decimal(v[k]) for name, v in zip(REGIONS, results)})
                    for k in source])
    save("table2_comparison", audit)
    save("indices", [r for r in audit if r["quantity"] in FUNDAMENTALS])
    return audit


def main():
    national, staged, first, steps = table_one()
    second = table_two(national, staged)
    for name, rows in [("Table 1", first), ("Interpolation", steps), ("Table 2", second)]:
        for method in dict.fromkeys(r.get("method", "groups") for r in rows):
            status = [r["status"] for r in rows if r.get("method", "groups") == method]
            print(f"{name:14} {method:16} {status.count('match'):2} match, "
                  f"{status.count('different'):2} different, {status.count('input'):2} input")


if __name__ == "__main__":
    main()

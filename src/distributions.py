"""Population measures for five continuous families. Python 3.10+, mpmath."""
from mpmath import mp


def positive(x):
    x = mp.mpf(x)
    if not mp.isfinite(x) or x <= 0:
        raise ValueError("Expected a positive finite parameter")
    return x


def measures(mu, p, q, gini):
    """Zanardi (76)-(87), with H denoting Pietra. Work at caller precision."""
    h = p-q
    if not 0 < q < p < 1 or not h < 1:
        raise ArithmeticError("Unresolved tangent. Increase mp.dps or check parameters")
    z = p+q-1
    w = h*z/(p*(1-q))
    return dict(mean=mu, p=p, q=q, G=gini, H=h, Z1=z, Z2=w,
                Z1_cond=z/(1-h), Z2_cond=w/(1-h), S1=2*mu*z, S2=mu*w)


def uniform(a=0, b=2):
    a, b = map(mp.mpf, (a, b))
    if not mp.isfinite(b) or not 0 <= a < b:
        raise ValueError("Require finite 0 <= a < b")
    d = (b-a)/(a+b)
    return measures((a+b)/2, mp.mpf('0.5'), (2-d)/4, d/3)


def exponential(rate=1):
    t = mp.exp(-1)
    return measures(1/positive(rate), 1-t, 1-2*t, mp.mpf('0.5'))


def lognormal(sigma, location=0):
    s, m = positive(sigma), mp.mpf(location)
    if not mp.isfinite(m):
        raise ValueError("Expected a finite log location")
    q = mp.ncdf(-s/2)
    return measures(mp.exp(m+s*s/2), 1-q, q, mp.erf(s/2))


def pareto(alpha, minimum=1):
    a, x = positive(alpha), positive(minimum)
    if a <= 1:
        raise ValueError("Pareto I requires alpha > 1 for finite mean")
    log_r = mp.log1p(-1/a)
    return measures(x*a/(a-1), -mp.expm1(a*log_r),
                    -mp.expm1((a-1)*log_r), 1/(2*a-1))


def gamma(k, scale=1):
    k, theta = positive(k), positive(scale)
    p = mp.gammainc(k, 0, k, regularized=True)
    q = mp.gammainc(k+1, 0, k, regularized=True)
    g = mp.exp(mp.loggamma(k+mp.mpf('0.5'))-mp.loggamma(k+1))/mp.sqrt(mp.pi)
    return measures(k*theta, p, q, g)


def matched(metric):
    """Mean-one examples at common Gini 1/3 or Pietra 1/4."""
    if metric not in ('G', 'H'):
        raise ValueError("Choose G or H")
    target = uniform()[metric]
    sigma = mp.findroot(lambda s: lognormal(s)[metric]-target, (0.5, 1))
    k = mp.findroot(lambda a: gamma(a)[metric]-target, (2, 3))
    return [('Uniform', mp.mpf(2), uniform()),
            ('Lognormal', sigma, lognormal(sigma, -sigma*sigma/2)),
            ('Pareto', mp.mpf(2), pareto(2, '0.5')),
            ('Gamma', k, gamma(k, 1/k))]


def examples():
    for metric in ('G', 'H'):
        for name, shape, result in matched(metric):
            yield metric, name, shape, result
    yield 'reference', 'Exponential', mp.mpf(1), exponential()
    yield 'reference', 'Gamma', mp.mpf(1), gamma(1)
    yield 'reference', 'Pareto', mp.mpf('1.5'), pareto('1.5', 1/mp.mpf(3))
    yield 'reference', 'Gamma', mp.mpf('0.5'), gamma('0.5', 2)

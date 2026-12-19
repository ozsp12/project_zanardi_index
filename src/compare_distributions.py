"""Numerical cross-check via independent SciPy probability and survival integrals."""
import csv
from pathlib import Path
from mpmath import mp
from scipy import stats
from scipy.integrate import quad
from distributions import examples
from zanardi import indices

OUT = Path(__file__).resolve().parents[1]/'assets'/'distributions'


def check(name, shape, row):
    x = float(shape)
    rv = {'Uniform': lambda: stats.uniform(scale=x),
          'Exponential': lambda: stats.expon(scale=1/x),
          'Pareto': lambda: stats.pareto(x, scale=(x-1)/x),
          'Gamma': lambda: stats.gamma(x, scale=1/x),
          'Lognormal': lambda: stats.lognorm(x, scale=float(mp.exp(-shape**2/2)))
          }[name]()
    low, high = rv.support()
    def integral(f, a, b):
        return quad(f, a, b, epsabs=2e-12, epsrel=2e-12, limit=300)[0]
    mu = rv.mean()
    p = integral(rv.pdf, low, mu)
    q = integral(lambda t: t*rv.pdf(t), low, mu)/mu
    h = integral(rv.cdf, 0, mu)/mu
    g = 1-(low+integral(lambda t: rv.sf(t)**2, low, high))/mu
    old = indices(mu, p, q)
    ref = dict(mean=mu, p=p, q=q, H=h, G=g, Z1=old['S1_rel'], Z2=old['S2_rel'],
               Z1_cond=old['S1_cond_rel'], Z2_cond=old['S2_cond_rel'],
               S1=old['S1'], S2=old['S2'])
    assert ref.keys() == row.keys()
    return {key:abs(float(row[key])-float(ref[key])) for key in row}


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    data, errors = [], []
    with mp.workdps(50):
        for group, name, shape, row in examples():
            label = dict(match=group, family=name, parameter=mp.nstr(shape, 17))
            data.append(dict(label, **{k:mp.nstr(v, 17) for k,v in row.items()}))
            errors.append(dict(label, **check(name, shape, row)))
    worst = max(v for row in errors for k,v in row.items() if k not in label)
    if not worst < 1e-10:
        raise ArithmeticError(worst)
    for file, records in [('comparison',data), ('absolute_errors',errors)]:
        with (OUT/(file+'.csv')).open('w', newline='', encoding='utf8') as f:
            writer = csv.DictWriter(f, fieldnames=records[0], lineterminator='\n')
            writer.writeheader()
            writer.writerows(records)
    print(f'{len(data)} cases, {len(row)} quantities each, max error {worst:.3g}')


if __name__ == '__main__':
    main()

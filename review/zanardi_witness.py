"""Two hypothetical completions of Table 1 with the same Gini and Pietra.

Run with Python 3.10+ and no dependencies. Units are thousands of lire.
Allow real-valued incomes and treat printed amounts as exact constraints.
Source: https://github.com/ozsp12/zanardi_index/blob/v1.1.0/assets/table1_printed.csv
"""
from fractions import Fraction as F

edges = [240, 500, 750, 1000, 2000, 5000, 10000, 50000, 100000, 200000, 500000, None]
freq = [376252, 317931, 206653, 188513, 40510, 5661, 1918, 76, 11, 7, 1]
sums = [142559296, 196799477, 176265502, 249361488, 114573199,
        37918778, 32729423, 5227894, 1538091, 1866929, 576100]
N, T = sum(freq), sum(sums)
assert (N, T) == (1137533, 959416177)
mu = F(T, N)
f, total = freq[2], sums[2]
D, E = 400000, total-f*mu


def construct(n):
    """Store (multiplicity, income) pairs within each reported interval."""
    groups = [[(a, F(b, a))] for a,b in zip(freq, sums)]
    m = f-n
    x, y = mu-F(D,n), mu+(D+E)/m
    if n == 10000:
        r = 98000
        delta = (100000-n)*E/(r*(m-r))
        upper = [(r, y-(m-r)*delta/m), (m-r, y+r*delta/m)]
    elif n == 100000:
        upper = [(m,y)]
    else:
        raise ValueError(n)
    groups[2] = [(n,x)] + upper
    for j, group in enumerate(groups):
        assert sum(a for a,b in group) == freq[j]
        assert sum(a*b for a,b in group) == sums[j]
        assert all(a > 0 and edges[j] < b and b != mu and
                   (edges[j+1] is None or b < edges[j+1]) for a,b in group)
    return groups


def measure(groups):
    pairs = sorted([z for group in groups for z in group], key=lambda z:z[1])
    p = F(sum(a for a,b in pairs if b < mu), N)
    q = sum(a*b for a,b in pairs if b < mu)/T
    H = sum(a*abs(b-mu) for a,b in pairs)/(2*T)
    G = sum(a*c*abs(b-d) for a,b in pairs for c,d in pairs)/(2*N*T)
    # Independent area calculation by integrating the empirical polygon.
    cum, area = 0, F(0)
    for a,b in pairs:
        area += F(a,N)*(2*cum+a*b)/T
        cum += a*b
    assert G == 1-area and H == p-q
    z1, z2 = p+q-1, q/p-(1-p)/(1-q)
    assert z2 == H*z1/(p*(1-q))
    return dict(G=G,H=H,p=p,q=q,Z1=z1,Z2=z2)


if __name__ == '__main__':
    A,B = [measure(construct(n)) for n in (10000,100000)]
    for k in ('G','H'):
        assert A[k] == B[k]
        print(k, A[k])
    for k in ('Z1','Z2'):
        assert A[k] < 0 < B[k]
    for n,r in zip((10000,100000),(A,B)):
        print(n, ' '.join(f'{k}={float(v):.10f}' for k,v in r.items()))
        print([(a,float(b)) for a,b in construct(n)[2]])

"""Exact finite-sample checks for Zanardi Table 1. Run python zanardi_bounds.py.
Open class ends, no ties at the overall mean. Units: thousands of lire.
https://github.com/ozsp12/project_zanardi_index/blob/v1.1.0/assets/table1_printed.csv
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


from itertools import combinations_with_replacement
from math import ceil, floor

C,A = sum(freq[:2]),sum(sums[:2])
a,b = mu-750,1000-mu
L = C*mu-A
B = sum(freq[i]*sums[j]-freq[j]*sums[i] for j in range(len(freq)) for i in range(j))

def penalty(s,w):
    k = s//w
    return k*k*w + (2*k+1)*(s-k*w)

def cap(r,s,w):
    return r*s-penalty(s,w)

def gmax(d):
    other = sum(cap(r,v-r*l,(u-l if u else v-r*l))
                for j,(l,u,r,v) in enumerate(zip(edges,edges[1:],freq,sums)) if j!=2)
    return (B+other+f*(2*d+E)-penalty(d,a)-penalty(d+E,b))/(N*T)

def z(n,d):
    p,h = F(C+n,N),(L+d)/T
    return 2*p-1-h, h*(2*p-1-h)/(p*(1-p+h))

def check_small():
    for r in range(1,7):
        for w in range(1,7):
            best={}
            for xs in combinations_with_replacement(range(w+1),r):
                s=sum(xs)
                val=sum((2*i-r+1)*x for i,x in enumerate(xs))
                best[s]=max(best.get(s,-1),val)
            for s,v in best.items():
                assert cap(r,s,w)==v
    for f0 in range(2,11):
        for n in range(1,f0):
            m=f0-n
            for d in range(1,3*n+1):
                for u in range(1,4*m+1):
                    assert f0*d+n*(u-d)+cap(n,d,3)+cap(m,u,4)==f0*(u+d)-penalty(d,3)-penalty(u,4)

def table_only():
    # sqrt(p*(1-p))+p-1 <= (sqrt(2)-1)/2 < 1/4 < H.
    # Scale H by NT. Compare endpoint values by exact cross-products.
    last=ceil(f-E/b)-1
    den=N*T
    lower=int(L*N)
    assert 4*lower > den
    lows=[None,None]
    highs=[None,None]
    for n in range(last+1):
        x=(C+n)*T
        d=min(n*(T-750*N),(f-n)*(1000*N-T)-int_E)
        assert d>0 or n==0
        for h,vec,sign in [(lower+d,lows,-1),(lower,highs,1)]:
            v=2*x-den-h
            for j,(num,div) in enumerate(((v,den),(h*v,x*(den-x+h)))):
                old=vec[j]
                if old is None or sign*(num*old[1]-old[0]*div)>0:
                    vec[j]=(num,div,n)
    for vec in (lows,highs):
        print([(float(F(num,div)),n) for num,div,n in vec])
    assert all(n==0 for _,_,n in lows) and all(n==last for _,_,n in highs)
    print('last',last,'D ceiling',float((f-last)*b-E))

int_E=int(E*N)
if __name__=='__main__':
    check_small()
    table_only()
    lo=floor(D/a)+1
    hi=ceil(f-(D+E)/b)-1
    g=(B+f*D+100000*E)/(N*T)
    H=(L+D)/T
    assert g<gmax(D)
    end=min(hi,floor((N*T*g-B-f*D)/E))
    assert lo<end<hi and end==100000
    print('H, G, G ceiling',float(H),float(g),float(gmax(D)))
    print('zero threshold',float(N*(1+H)/2-C))
    for n in (lo,hi,end):
        print(n,*(float(y) for y in z(n,D)))
        # A constructive completion at each attainable G endpoint:
        # split the first class about its mean to absorb residual dispersion.
        if n<=end:
            r=freq[0]//2
            s=freq[0]-r
            delta=(N*T*g-B-f*D-n*E)/(r*s)
            x=(sums[0]-s*delta)/(r+s)
            assert 240<x<=x+delta<500
            groups=[[(i,F(j,i))] for i,j in zip(freq,sums)]
            groups[0]=[(r,x),(s,x+delta)]
            groups[2]=[(n,mu-F(D,n)),(f-n,mu+(D+E)/(f-n))]
            for i,group in enumerate(groups):
                assert sum(t for t,y in group)==freq[i] and sum(t*y for t,y in group)==sums[i]
                assert all(edges[i]<y!=mu and (edges[i+1] is None or y<edges[i+1]) for t,y in group)
            pop=sum(groups,[])
            assert sum(t*u*abs(y-v) for t,y in pop for u,v in pop)/(2*N*T)==g
            assert sum(t*abs(y-mu) for t,y in pop)/(2*T)==H
            assert sum(t for t,y in pop if y<mu)==C+n
            print('first class gap',float(delta))

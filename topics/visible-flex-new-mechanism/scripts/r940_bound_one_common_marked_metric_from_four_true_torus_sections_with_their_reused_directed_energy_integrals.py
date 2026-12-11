"""Use several independently certified torus period matrices against one common marked metric."""
from fractions import Fraction

import numpy as np
from flint import arb
from scipy.linalg import eigh
from scipy.optimize import minimize

from directed_energy_pairs import distance,ratio,measure,fr


def from_hex(path):
    rows=path.read_text().splitlines()
    if len(rows)!=1:raise ArithmeticError('one previously integrated terminal section expected')
    values=rows[0].split()
    if int(values[0])!=0:raise ArithmeticError('different terminal section')
    a=[fr(Fraction(float.fromhex(q))) for q in values[1:7]]
    return [arb((a[i]+a[i+1])/2,(a[i+1]-a[i])/2) for i in (0,2,4)]


def simultaneous(ms):
    n=len(ms);D=2**24
    def mat(z):
        a,b,c=[float(y.mid()) for y in z];return np.array([[a,b],[b,c]])
    lower=[[e/measure(m).upper() for e in m] for m in ms]
    low=np.stack([mat(z) for z in lower]);mid=np.stack([mat(z) for z in ms])
    objective=lambda x:-float(np.linalg.slogdet(np.tensordot(x,low,axes=1))[1])
    opt=minimize(objective,np.ones(n)/n,method='SLSQP',bounds=[(0,1)]*n,
        constraints=[dict(type='eq',fun=lambda x:x.sum()-1)],options=dict(ftol=1.e-15,maxiter=200))
    weights=[np.ones(n)/n]+[(np.eye(n)[i]+np.eye(n)[j])/2 for i in range(n) for j in range(i)]
    if np.all(np.isfinite(opt.x)):weights.append(np.maximum(0.,opt.x))
    best=arb(0);bt=None;best_upper=arb(1)
    for w in weights:
        ticks=np.rint(D*w/w.sum()).astype(int);ticks[int(np.argmax(ticks))]+=D-int(ticks.sum())
        if min(ticks)<0:continue
        p=[arb(int(t))/D for t in ticks]
        combined=[sum(p[j]*lower[j][i] for j in range(n)) for i in range(3)]
        determinant=measure(combined).lower()
        if determinant>1:
            e=(1-1/determinant).sqrt().lower()
            if e>best:best=e;bt=ticks.tolist()
        center=[sum(p[j]*ms[j][i].mid() for j in range(n)) for i in range(3)]
        cc=measure(center).sqrt();y=[v/cc for v in center]
        if not y[0]>0:raise ArithmeticError('candidate determinant-one center')
        trace=max(((y[0]*m[2]+y[2]*m[0]-2*y[1]*m[1])/2).upper() for m in ms)
        if trace>=1:
            upper=(1-1/trace**2).sqrt().upper()
            if upper<best_upper:best_upper=upper
    pairbest=arb(0);pairs=[]
    for i in range(n):
        for j in range(i):
            l,u=distance(ms[i],ms[j])
            for a,b in ((i,j),(j,i)):
                _,Y=eigh(mid[a],mid[b]);v=np.rint(2**19*Y[:,-1]/np.linalg.norm(Y[:,-1])).astype(int)
                y,_=ratio(ms[a],ms[b],[int(x) for x in v])
                if y>l:l=y
            e=((l-1)/(l+1)).lower()
            if e>pairbest:pairbest=e
            pairs.append([i,j,str(l),str(u)])
    return dict(rational_weights=bt,denominator=D,weighted_common_lower=str(best),pair_common_lower=str(pairbest),
        arbitrary_registered_common_metric_lower=str(max(best,pairbest)),period_center_only_upper=str(best_upper),
        pair_eigenvalue_ratios=pairs)

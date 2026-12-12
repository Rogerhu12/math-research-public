"""Directed terminal and initial prices for a compact cubic before exact equiareal rescaling."""
from fractions import Fraction
from flint import arb
import numpy as np
from signed_directed_quaternion_support import quadratic
from area_normalized_centered_physical_world_fields import rational

DEN=2**27
N=9

def slope(C):
    a=np.pad(np.asarray(C,dtype=np.int64).reshape(N,N,N,3),((1,1),(1,1),(1,1),(0,0)))
    return sum(int(abs(np.diff(a,axis=k)).sum(axis=-1).max())*2 for k in range(3))

def kernel(x):
    # The centered cardinal cubic decreases with |x|. Evaluate its two
    # endpoint polynomials on nonnegative exact point balls, including knots.
    if not x.is_finite():raise ArithmeticError('nonfinite input to the cubic kernel')
    def at(t):
        if t>=2:return arb(0)
        if t>=1:
            s=2-t
            return s*s*s/6
        return (4-t*t*(6-3*t))/6
    t=abs(x);a=max(arb(0),t.lower());b=t.upper()
    lo=at(b).lower();hi=at(a).upper()
    return lo+(hi-lo)*arb(.5,.5)


def boxed_points(X,c):
    # Nonnegative weights sum to at most one after exterior zero padding.
    a=c.reshape(-1,3)
    lower=np.minimum(a.min(axis=0),0);upper=np.maximum(a.max(axis=0),0)
    v=np.array([(arb(int(l))+(int(h)-int(l))*arb(.5,.5))/DEN for l,h in zip(lower,upper)],object)
    return np.asarray(X,object)+v


def points(X,c):
    X=np.asarray(X,object)
    if not all(v.is_finite() for v in X.ravel()):raise ArithmeticError('nonfinite original endpoint enclosure')
    if not np.any(c):return X.copy()
    out=[]
    box=boxed_points(X,c)
    for row,p in enumerate(X):
        basis=[[kernel(2*p[k]+4-j) for j in range(N)] for k in range(3)]
        z=p.copy()
        for i,j,k in np.argwhere(np.any(c!=0,axis=-1)):
            if basis[0][i]==0 or basis[1][j]==0 or basis[2][k]==0:continue
            v=basis[0][i]*basis[1][j]*basis[2][k]/DEN
            for l in range(3):z[l]+=v*int(c[i,j,k,l])
        out.append(z if all(v.is_finite() for v in z) else box[row])
    return np.asarray(out,object)


def enclose(d,bank,C,controls):
    max_slope=max(slope(v) for v in controls)
    if max_slope>=DEN:return {'valid':False}
    base=d.endpoint;ep=d.W.ep
    # The physical rational basis and its newly selected centered field use one verified DEN.
    from recenter_and_normalize_the_complete_actual_bounded_quarter_world import DEN as BDEN
    loss=bank.lipschitz_numerator(C)
    dy=lambda z:np.array([arb(int(a))/BDEN for a in z.ravel()],object).reshape(z.shape)
    old,cur=([dy(f[j]) for j in (0,-1)] for f in (d.coeff,C))
    l0,l1=[arb(int(loss[j]))/BDEN for j in (0,-1)]
    v0,v=[arb(slope(controls[i]))/DEN for i in (0,-1)]
    if max(loss)>=BDEN or not v<1 or not v0<1:return {'valid':False}
    cap=base['raw_cap']+sum(((z@z).sqrt() for z in old[0]),arb(0))+sum(((z@z).sqrt() for z in cur[0]),arb(0))
    displacement0=arb(int(abs(controls[0]).reshape(-1,3).sum(axis=-1).max()))/DEN
    cap+=2*displacement0
    ratio=(d.areas[0]/d.areas[1]).sqrt()
    lo=(ratio*(1-l0)*(1-v0)/((1+l1)*(1+v))).lower()
    hi=(ratio*(1+l0)*(1+v0)/((1-l1)*(1-v))).upper()
    raw=lambda z,j:bank.points(d.old.points(z,old[j]),cur[j])
    base_points=[raw(base['marks'][i],i) for i in (0,1)]
    X=[points(v,c) for v,c in zip(base_points,(controls[0],controls[-1]))]
    errors=[arb(int(abs(c).reshape(-1,3).sum(axis=-1).max()))/DEN for c in (controls[0],controls[-1])]
    signs=[]
    for sign,rec in zip((1,-1),ep['signed']):
        ix=[base['labels'].index(int(i)) for i in rec['labels']]
        record=dict(labels=list(range(len(ix))),weights=rec['weights'],sign=sign)
        def lower(Y):
            a,b,c=quadratic(Y[0][ix].tolist(),Y[1][ix].tolist(),record)
            if not b>0:return arb(0)
            if c/b<lo:value=a+b*lo*lo-2*c*lo
            elif c/b>hi:value=a+b*hi*hi-2*c*hi
            else:value=a-c*c/b
            return value.sqrt().lower() if value>0 else arb(0)
        rough=(lower(base_points)-errors[0]-hi*errors[1]).lower()
        try:tight=lower(X)
        except ArithmeticError:tight=arb(0)
        signs.append((max(rough,tight)/cap).lower())
    old_chord=raw(base['chord'],1)
    T=points(old_chord,controls[-1])
    z=T[0]-T[1];u=old_chord[0]-old_chord[1]
    # max-component bounds also give a lower Euclidean length if a broad
    # directed interval component straddles zero.
    def length(x):
        squares=[max(arb(0),abs(v).lower()) for v in x]
        return sum((a*a for a in squares),arb(0)).sqrt().lower()
    terminal_length=max(length(z),length(u)-2*errors[1])
    im=(rational(d.sref)/((1+l0)*(1+v0))*(lo*terminal_length-cap)/2).lower()
    D=(rational(d.sref)*cap/((1-l0)*(1-v0))).upper()
    return dict(valid=bool(min(signs)>arb(3)/10 and im>0),D=str(D),signed=list(map(str,signs)),image=str(im),
                area_scale_ratio=[str(lo),str(hi)],world_Lipschitz_numerator=max_slope,denominator=DEN)

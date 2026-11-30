"""Construct genuine outer and interior displacement columns from distinct marked Rayleigh maxima."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve


def radial_factor(n):
    padded=np.pad(np.eye(n),((2,2),(0,0)))
    first=np.diff(padded,axis=0);second=np.diff(padded,n=2,axis=0)
    return cho_factor(np.eye(n)+3*first.T@first+16*second.T@second,lower=True,check_finite=True)


def ray_column(model,jets,i,k,phase,sign,factor):
    """Return -H^-1 applied to the physical derivative at one actual material site."""
    R,A=model["ops"];c=np.cos(phase);s=np.sin(phase);E,G=model["g"][i]
    p,q=c/np.sqrt(E),s/np.sqrt(G)
    V,U=jets[1][i,k],jets[2][i,k]
    v=p*V+q*U
    gradient=2*sign*(np.outer(R[1][i],p*(A[0][k].T@v))+
                     np.outer(R[0][i],q*(A[1][k].T@v)))
    columns=gradient.shape[1]
    if columns<5 or (columns-2)%3:raise ValueError("Physical angular channel ordering changed")
    mode=np.r_[0,0,np.repeat(np.arange(1,(columns-2)//3+1),3)]
    d=-cho_solve(factor,gradient,check_finite=False)/(1+(mode/5.)**2)**2
    magnitude=np.linalg.norm(d)
    if magnitude==0:return None,None
    d/=magnitude
    dot=float(np.vdot(gradient,d))
    dv=A[0][k]@(R[1][i]@d);du=A[1][k]@(R[0][i]@d)
    exact=float(2*sign*(v@(p*dv+q*du)))
    epsilon=1e-5/max(1.,np.linalg.norm(p*dv+q*du))
    def frozen(a):
        w=p*(V+a*dv)+q*(U+a*du)
        return sign*(w@w-1.)
    observed=float((frozen(epsilon)-frozen(-epsilon))/(2*epsilon))
    if (dot>=0 or abs(dot-exact)>2e-11*(1+abs(dot)) or
        abs(dot-observed)>8e-8*(1+abs(dot))):
        raise ArithmeticError(("Actual fixed marked Rayleigh derivative differs",dot,exact,observed))
    return d.ravel(),dict(slope=dot,direct=exact,finite=observed)


def candidates(fixed,models,jets,old,common_peak=None):
    sites=[]
    for h,(m,j,o) in enumerate(zip(models,jets,old,strict=True)):
        a,b,c=np.moveaxis(fixed.forms(m,j),-1,0)
        mid=(a+c)/2;r=np.hypot((a-c)/2,b)
        norm=np.abs(mid)+r
        if abs(float(norm.max())-o["gram"])>5e-14:raise ArithmeticError("Marked-grid parent peak changed")
        band=np.minimum((8*m["t"]).astype(int),7)
        for block in np.unique(band):
            rows=np.flatnonzero(band==block)
            ii,k=np.unravel_index(np.argmax(norm[rows]),(len(rows),len(m["u"])))
            i=int(rows[ii]);k=int(k);scale=float(norm[i,k]/(common_peak if common_peak is not None else o["gram"]))
            if scale<.96:continue
            sign=-1 if mid[i,k]<0 else 1
            phase=float(.5*np.arctan2(b[i,k],(a[i,k]-c[i,k])/2))+(np.pi/2 if sign<0 else 0.)
            actual_t=float(m["t"][i]);actual_u=float(m["u"][k])
            fold=float(np.arccos(np.clip(np.cos(3*actual_u),-1.,1.))/3)
            sites.append((scale,h,i,k,sign,phase,actual_t,actual_u,fold))
    return sorted(sites,key=lambda item:-item[0])


def directions(fixed,models,jets,old,limit=12,common_peak=None):
    chosen=[];cols=[];audit=[]
    factor=radial_factor(models[0]["ops"][0][0].shape[1])
    for score,h,i,k,sign,phase,t,u,fold in candidates(fixed,models,jets,old,common_peak):
        if any(abs(t-a)<1/48 and abs(fold-b)<.042 and sign==s for a,b,s in chosen):continue
        d,check=ray_column(models[h],jets[h],i,k,phase,sign,factor)
        if d is None:continue
        chosen.append((t,fold,sign))
        label=f"site-{h}-{i}-{k}-{sign}"
        cols.append((label,d))
        audit.append(dict(column=label,t=t,u=u,sign=sign,phase=phase,relative_peak=score,**check))
        if len(cols)>=limit:break
    return cols,audit


def fixture():
    rng=np.random.default_rng(262378)
    nt,nu,n,m=5,7,9,8
    R=[rng.normal(size=(nt,n)) for _ in range(2)]
    A=[rng.normal(size=(nu,3,m)) for _ in range(2)]
    j=[rng.normal(size=(nt,nu,3)) for _ in range(6)]
    model=dict(ops=(R,A),g=.5+rng.uniform(size=(nt,2)))
    report=[]
    for sign in (-1,1):
        d,c=ray_column(model,j,2,3,.37,sign,radial_factor(n))
        if d.shape!=(n*m,):raise ArithmeticError("Wrong full coefficient space")
        report.append(c)
    return dict(actual_signed_derivative_fixture=report)

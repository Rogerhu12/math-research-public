"""A milder terminal return on the same complete material annulus and exactly the same initial sphere."""
from functools import lru_cache
from pathlib import Path
import json
import numpy as np
import ring

GAMMA=1.25
BIRTH=.002


def positive(t,theta,gamma):
    t=np.asarray(t,dtype=float)
    delta=gamma-theta
    if delta<=0.:
        zeros=np.zeros_like(t)
        return np.stack((zeros,zeros),axis=-1),np.stack((zeros+np.cos(theta),zeros+np.sin(theta)),axis=-1),zeros
    d=BIRTH*np.sqrt(delta)
    rad=ring.R1+d/delta
    length=ring.R1*delta+2*d
    left=np.clip(t,0.,d)
    x=left[...,None]*(1+ring.Z)/2
    ph=theta+d*ring.primitive(x/d)/rad
    dx=left*np.sum(np.cos(ph)*ring.W,axis=-1)/2
    dz=left*np.sum(np.sin(ph)*ring.W,axis=-1)/2
    cm=np.clip(t-d,0.,length-2*d)
    p0=theta+d/(2*rad)
    diff=cm/rad
    midangle=p0+diff/2
    dx+=cm*np.cos(midangle)*np.sinc(diff/(2*np.pi))
    dz+=cm*np.sin(midangle)*np.sinc(diff/(2*np.pi))
    right=np.clip(t-length+d,0.,d)
    x=right[...,None]*(1+ring.Z)/2
    ph=gamma-d*ring.primitive(1-x/d)/rad
    dx+=right*np.sum(np.cos(ph)*ring.W,axis=-1)/2
    dz+=right*np.sum(np.sin(ph)*ring.W,axis=-1)/2
    v=np.clip(t/d,0.,1.)
    e=np.clip((length-t)/d,0.,1.)
    angle=np.where(t<d,theta+d*ring.primitive(v)/rad,
                   np.where(t>length-d,gamma-d*ring.primitive(e)/rad,p0+diff))
    return np.stack((dx,dz),axis=-1),np.stack((np.cos(angle),np.sin(angle)),axis=-1),ring.step(v)*ring.step(e)/rad


@lru_cache(maxsize=128)
def clocks(lam):
    start,_,theta,_,_,_=ring.lengths(lam)
    gamma=max(theta,GAMMA)
    delta=gamma-theta
    lp=ring.R1*delta+2*BIRTH*np.sqrt(delta)
    lm=ring.R1*(gamma+np.pi/2)+ring.RAMP1
    add,_,_=positive(lp,theta,gamma)
    sub,_,_=ring.circle_piece(lm,gamma)
    height=add[1]+sub[1]
    straight=(ring.SOFT_LENGTH-lp-lm-start[1]-height)/(1+np.sin(gamma))
    down=ring.SOFT_LENGTH-lp-lm-straight
    if min(straight,down)<0.:
        raise ArithmeticError((lam,straight,down))
    return start,theta,gamma,lp,lm,straight,down


def quadrant(s,lam):
    s=np.asarray(s,dtype=float)
    start,theta,gamma,lp,lm,straight,down=clocks(float(lam))
    if gamma==theta:
        return ring.quadrant(s,lam)
    l=np.clip(s-ring.S,0.,ring.SOFT_LENGTH)
    p,Tp,kp=positive(np.clip(l,0.,lp),theta,gamma)
    stop=np.clip(l-lp,0.,straight)
    after=np.clip(l-lp-straight,0.,lm)
    q,Tm,km=ring.circle_piece(after,gamma)
    g=np.array([np.cos(gamma),np.sin(gamma)])
    X=start+p+stop[...,None]*g+q
    X[...,1]-=np.maximum(l-lp-straight-lm,0.)
    T=np.where((l<lp)[...,None],Tp,np.where((l<lp+straight)[...,None],g,
               np.where((l<lp+straight+lm)[...,None],Tm,np.array([0.,-1.]))))
    k=np.where(l<lp,kp,np.where((l>=lp+straight)&(l<=lp+straight+lm),km,0.))
    x,z,tx,tz,basek=ring.base(np.minimum(s,ring.S),lam)
    active=s<=ring.S
    return (np.where(active[...,None],np.stack((x,ring.H+z),axis=-1),X),
            np.where(active[...,None],np.stack((tx,tz),axis=-1),T),
            np.where(active,basek,k))


def curve(u,lam):
    arc=np.remainder(np.asarray(u,dtype=float)/(2*np.pi),1.)*ring.PERIMETER
    i=np.clip(np.floor(arc/ring.QUARTER).astype(int),0,3)
    local=arc-i*ring.QUARTER
    s=np.where(i%2==0,local,ring.QUARTER-local)
    X,T,k=quadrant(s,lam)
    signs=np.stack((np.where(i<2,1.,-1.),np.where((i==0)|(i==3),1.,-1.)),axis=-1)
    return X*signs,T*signs*np.where(i%2==0,1.,-1.)[...,None],k


def cylinder(y,u,lam):
    y,u=np.broadcast_arrays(np.asarray(y,dtype=float),np.asarray(u,dtype=float))
    X,T,k=curve(u,lam)
    zero=np.zeros_like(y)
    P=np.stack((X[...,0],y,X[...,1]),axis=-1)
    N=np.stack((-T[...,1],zero,T[...,0]),axis=-1)
    unit=np.stack((zero,1.+zero,zero),axis=-1)
    du=(ring.PERIMETER/(2*np.pi))*np.stack((T[...,0],zero,T[...,1]),axis=-1)
    duu=((ring.PERIMETER/(2*np.pi))**2*k)[...,None]*N
    return np.stack((P,unit,du,np.zeros_like(P),np.zeros_like(P),duu),axis=-2),N


def bounds():
    from flint import arb,ctx
    ctx.prec=140
    a=arb
    R,R0,S,H=a("1.004"),a("1.003"),a("2.94"),a("1.016")
    g=a("1.25");d=a(".0023");d1=a(".003");e=a(".010")
    pi=a.pi()
    z=R0+S-R0*pi/2+a(0,a(".008"))
    ws=[];us=[];vs=[]
    for j in range(128):
        th=g*a(2*j+1,1)/256
        ar=a(0,d)
        # The radius adjustment of the new circular middle costs at most ar,
        # and its two ramps cost at most another 3ar in displacement.
        err=a(0,4*d+3*d1)
        u0=(z*(1-th.sin())+R*(pi/2-2*g+th-th.cos()+2*g.cos())+e-a(d,d)-err)/(1+g.sin())
        v0=H+z*th.sin()+u0*g.sin()+R*(th.cos()-2*g.cos())+err
        xmax=S+u0*g.cos()+R*(1-th.sin()+2*g.sin())+err
        if not all(v.is_finite() for v in (u0,v0,xmax)) or not (u0>0 and v0>0 and 2*xmax<a("12.3")):
            raise ArithmeticError((j,u0,v0,xmax))
        ws.append(float((2*xmax).upper()));us.append(float(u0.lower()));vs.append(float(v0.lower()))
    th=a(".02").asin()
    err=a(0,4*d+3*d1)
    u=(z*(1-th.sin())+R*(pi/2-2*g+th-th.cos()+2*g.cos())+e-a(d,d)-err)/(1+g.sin())
    x=S*(1-a(".02")**2).sqrt()+u*g.cos()+R*(1-th.sin()+2*g.sin())+err
    if not 2*x>a("11.9"):
        raise ArithmeticError(x)
    # For theta >= g the original clock applies. Bound each of its positive terms separately.
    uhi=(z*(1-g.sin())+R*(pi/2-g+g.cos())+e+3*d1)/(1+g.sin())
    xmax=S+uhi*g.cos()+2*R+3*d1
    if not 2*xmax<a("12.3"):
        raise ArithmeticError(xmax)
    return {"first_regime_diameter_upper":max(ws),"first_regime_u_lower":min(us),
            "first_regime_v_lower":min(vs),"second_regime_diameter_bound":str(2*xmax),
            "terminal_horizontal_span_lower_enclosure":str(2*x),
            "scope":"bounds are for the two labeled opposite midline stations, not all cap paths"}


def main():
    out=Path("result")
    out.mkdir(exist_ok=True)
    directed=bounds()
    rows=[]
    for i,lam in enumerate([1.,.99,.95,np.sin(GAMMA),.925,.85,.7,.5,.3,.15,.06,.02]):
        p,theta,gamma,lp,lm,a,b=clocks(lam)
        d=BIRTH*np.sqrt(gamma-theta)
        j=np.array([0,ring.BASE_START,ring.BASE_END,ring.S,ring.S+d,ring.S+lp-d,ring.S+lp,
                    ring.S+lp+a,ring.S+lp+a+ring.RAMP1,ring.S+lp+a+lm-ring.RAMP1,ring.S+lp+a+lm,ring.QUARTER])
        phases=np.concatenate((j,2*ring.QUARTER-j,2*ring.QUARTER+j,4*ring.QUARTER-j))
        u=np.unique(np.r_[np.arange(6144)*2*np.pi/6144,np.remainder(phases/ring.PERIMETER,1.)*2*np.pi])
        J,N=cylinder(0.,u,lam)
        X,T,k=curve(u,lam)
        zero=0.
        if lam==1.:
            old,on=ring.cylinder(0.,u,lam)
            zero=max(np.max(np.abs(J-old)),np.max(np.abs(N-on)))
            if zero>1e-12:
                raise ArithmeticError(zero)
        q=quadrant(np.asarray(ring.QUARTER),lam)[0]
        rows.append({"lambda":lam,"station_span":float(2*q[0]),"xzero_z_error":float(abs(q[1])),
                     "reference_error":float(zero),"kappa":float(np.max(abs(k)))})
        np.savez_compressed(out/f"entire-mild-closed-return-{i}.npz",u=u,lam=lam,jets=J,N=N,k=k,
                            clocks=np.array([theta,gamma,lp,lm,a,b]))
    report={"directed":directed,"fields":rows}
    (out/"summary.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()

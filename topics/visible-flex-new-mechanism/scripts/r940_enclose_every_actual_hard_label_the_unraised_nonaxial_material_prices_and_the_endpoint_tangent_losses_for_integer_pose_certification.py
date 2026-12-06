"""Produce signed integer enclosures for every physical input of the smaller middle-phase test."""
import json,sys
from pathlib import Path
from fractions import Fraction
from math import ceil
import numpy as np
from flint import arb,ctx

ctx.prec=110;U=1000000
def rat(x):
    x=Fraction(str(x));return arb(x.numerator)/x.denominator
q,R,a,H,rs,tau,side,ell,cc=map(rat,['.8352','.47','.9416','2.0048','.47005','.0001','.0004','.9426','.05'])
pi=arb.pi();L=pi*rs/2+tau;n=2*q/(1+q*q);m=(1-q*q)/(1+q*q)
def root(x):
    lo=x.lower();hi=x.upper()
    assert x.is_finite()
    if hi<=0:return arb(0)
    return (lo.sqrt() if lo>0 else arb(0)).union(hi.sqrt())
def acos_upper(x):
    t=x.lower()
    if t<=-1:return pi
    if t>=1:return arb(0)
    return t.acos()
def ceil_scale(x):
    k=ceil(float((x*U).upper()))+2
    assert arb(k)>=x*U
    return k
def lower_scale(x):
    k=int(np.floor(float((x*U).lower())))-2
    assert arb(k)<=x*U
    return k
def coord(x):
    k=round(float(x.mid())*U)
    assert x*U>k-2 and x*U<k+2,(x,k)
    return k
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return root(dot(x,x))
def cap(p,u,t):
    # Material x,y after dephasing the true Enneper associate.
    xx=p*u.cos()-p**3/3*(4*t+3*u).cos()
    yy=p*u.sin()+p**3/3*(4*t+3*u).sin()
    zz=p*p*(2*t+2*u).cos()
    nn=2*p/(1+p*p)
    return [xx,yy,zz],[-nn*(2*t+u).cos(),nn*(2*t+u).sin(),(1-p*p)/(1+p*p)]
def first_integrals():
    co=arb(0);si=arb(0)
    for i in range(128):
        lo=arb(i)/128;hi=arb(i+1)/128
        def turn(v):return tau/rs*(v**3-v**4/2)
        cut=turn(lo).union(turn(hi))
        co+=tau*cut.cos()/128;si+=tau*cut.sin()/128
    return co,si
wo,do=first_integrals();t0=tau/(2*rs);g=wo+do+rs*(t0.cos()-t0.sin())
def quarter(frac):
    if frac==0:return arb(0),arb(0),arb(0)
    if frac==1:return g,g,pi/2
    s=rat(frac)*L;t=(s-tau/2)/rs
    return wo+rs*(t.sin()-t0.sin()),do+rs*(t0.cos()-t.cos()),t
def upper_legs():
    data=[];B=q**3/3;A=q+R*n;D=q-R*n;h=rat('.26')
    # Positive x outside this near-axis sector; x increases then decreases with |cos u|.
    X=lambda v:v*(A+3*B-4*B*v*v)
    assert X(h)>rat('.45') and X(arb(1))>rat('.45')
    assert (A+3*B-12*B*h*h)*(1-h*h)*(D-B)>X(h)*8*B*h
    for sign in (1,3):
        for j in range(-21,22):
            u=sign*pi/2+arb(j)/100
            P,N=cap(q,u,0);C=[P[0]-R*N[0],P[1]-R*N[1]]
            rho=norm(C)
            assert rho<rat('.45') and rho>rat('.0016') and abs(u.cos())<h
            v=[-A*u.sin()+3*B*(3*u).sin(),D*u.cos()+3*B*(3*u).cos()]
            wall=[v[1]/norm(v),-v[0]/norm(v)]
            er=[z/rho for z in C];k=dot(wall,er)
            low=(a-rho-tau)/(rs+R);high=(a-rho)/(rs+R)
            assert 0<low and high<1 and k>0
            price=R*acos_upper(dot(N[:2],wall))+H+P[2]-R*N[2]-2*rs+2*L
            price-=rs*(low.asin()+root(1-low**2)-1)+R*root(1-high**2)
            price+=R*acos_upper(low*k)
            data.append((u,er,price))
    return data
def fixture(out):
    anchors=upper_legs();upper=[];un=[];lower=[];ln=[];access=[];phi=[];capsteps=[]
    for pfrac in ('0','.35','.67','1'):
        p=q*rat(pfrac)
        for i in range(1 if pfrac=='0' else 24):
            u=i*pi/12
            x,n0=cap(p,u,pi/4)
            upper.append([coord(z) for z in x]);un.append([coord(z) for z in n0])
            paths=[]
            for v,_,_ in anchors:
                cross=p*q*(u-v).cos()
                length=root(p*p+q*q-2*cross)*(1+(p*p+q*q+cross)/3)
                paths.append(ceil_scale(length))
            capsteps.append(paths)
    def add(P,N,travel,angle):
        lower.append([coord(z) for z in P]);ln.append([coord(z) for z in N])
        access.append(travel);phi.append(angle)
    for i in range(48):
        u=i*pi/24;co,si=u.cos(),u.sin()
        add([a*co,a*si,arb(0)],[arb(0),arb(0),arb(1)],arb(0),u)
        if i in (0,24):continue
        assert abs(cc*si)>rat('.0001')
        shift=cc if si>0 else arb(0)
        ox,oy=ell*co,ell*si+shift;flat=norm([ox-a*co,oy-a*si])
        for frac in (0,.25,.50,.75,1):
            w,d,theta=quarter(frac);s=rat(frac)*L
            for back in (False,True):
                height=-2*g-side+d if back else -d
                P=[ox+w*co,oy+w*si,height]
                N=[theta.sin()*co,theta.sin()*si,(-1 if back else 1)*theta.cos()]
                travel=flat+(2*L+side-s if back else s)
                add(P,N,travel,u)
        for frac in (0,.6,1):
            x,y=rat(frac)*ell*co,rat(frac)*ell*si
            add([x,y,-2*g-side],[arb(0),arb(0),arb(-1)],flat+2*L+side+norm([x-ox,y-oy]),u)
    static=np.array([[ceil_scale(leg+a*acos_upper(er[0]*v.cos()+er[1]*v.sin())+p)
                      for v,p in zip(phi,access)] for _,er,leg in anchors],dtype=np.int64)
    distances=np.min(np.array(capsteps)[:,:,None]+static[None,:,:],axis=1)
    # This table bounds r*(asin(x)-x) for any lower bound x on the magnitude of a normal dot the vertical.
    r=rat('.397');bins=8192
    losses=np.array([max(0,lower_scale(r*((pi/2 if j==bins else (arb(j)/bins).asin())-arb(j)/bins)))
                     for j in range(bins+1)],dtype=np.int64)
    assert H-q*q>pi*r*rat('1.000002')
    assert (ell+q-q**3/3)**2+(H+q*q+2*rs+side)**2>100*r*r
    # Every initial source-to-lid distance is above pi*r*k; every upper distance price exceeds pi*r.
    assert distances.min()>ceil_scale(pi*r)
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'certified-input.npz',upper=np.array(upper),normal=np.array(un),lower=np.array(lower),
                        lower_normal=np.array(ln),distance=distances,loss=losses)
    rec=dict(upper=len(upper),lower=len(lower),meridians=len(anchors),paths=int(distances.size),
             coordinate_error_units=2,length_unit='1/1000000',error_per_coordinate=2e-6,
             loss_bins=bins,largest_unraised_radius=.45)
    print('DIRECTED_COMPLETE_SMALLER_POSE_INPUT',json.dumps(rec),flush=True)
    (out/'inputs.json').write_text(json.dumps(rec))
if __name__=='__main__':fixture(Path(sys.argv[1]))

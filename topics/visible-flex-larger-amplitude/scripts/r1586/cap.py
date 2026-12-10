"""Full global second field and resonant cubic integral on the short matched caps.
No frozen scalar-fit or previous optimization is repeated. Both mesh levels
apply to each fixed physical input, with its central cylinder included.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

BE=0.105
QANG=np.arange(24)*2*np.pi/24
COS2=np.cos(2*QANG)
SIN2=np.sin(2*QANG)
COS4=np.cos(4*QANG)
SIN4=np.sin(4*QANG)

def ivp(fun,interval,y):
    result=solve_ivp(fun,interval,y,method="DOP853",rtol=2e-11,
                     atol=4e-13,dense_output=True)
    if not result.success:
        raise ValueError(result.message)
    return result.sol

def ease(t):
    return t*t*(3-2*t)

def mother(u,eta,J,n):
    intervals=[0.,BE,BE+eta,BE+u,BE+u+eta]
    state=np.array([1.,0.,1.,0.,1.,0.])
    samples=[]
    for region,(lo,hi) in enumerate(zip(intervals,intervals[1:])):
        def pot(x):
            if region==0:return 0.
            if region==1:return ease((x-lo)/(hi-lo))
            if region==2:return 1.
            return 1.-(1.+J)*ease((x-lo)/(hi-lo))
        def derivatives(x,Y):
            r,rp,a,ap,h,hp=Y
            p=pot(x)
            return [rp,p*r,ap,-3*p*a,hp,-15*p*h]
        solution=ivp(derivatives,(lo,hi),state)
        state=solution(hi)
        if n:
            points=np.linspace(lo,hi,n+1)
            q=np.array([pot(x) for x in points])
            samples.append((points,*solution(points),q))
    return state,samples

def design(u,eta,n):
    nominal=((np.tanh(u)+np.sqrt(3)*np.tan(np.sqrt(3)*u))/2)**2
    def aim(J):
        (r,rp,a,ap,_,_),_=mother(u,eta,J,0)
        return ap/a-rp/r+2*np.sqrt(J)
    J=brentq(aim,.25*nominal,3.5*nominal,xtol=2e-13)
    (r,rp,a,ap,_,_),pieces=mother(u,eta,J,n)
    x=-rp/(r*np.sqrt(J))
    if not -1<x<0:raise ValueError("ellipsoidal return")
    H=1/(np.sqrt(J)*(1-x*x));R=r/np.sqrt(1-x*x);c=BE+u+eta-H*x
    return dict(J=J,H=H,R=R,c=c,x=x,exitA=a,match=aim(J)),pieces

def modes(source,k,angle):
    return 2*np.mean(source*angle,axis=1) if k else np.mean(source,axis=1)

def products(X,Y):
    return sum(a*b for a,b in zip(X,Y))

def fields(r,rp,a,ap):
    f=(-r*ap-3*rp*a)/4
    fp=-rp*ap
    ar=a[:,None];pr=ap[:,None];fr=f[:,None];gr=fp[:,None]
    zero=np.zeros_like(ar)
    Vz=(pr*COS2,-.5*pr*SIN2,gr*COS2)
    Vq=(-1.5*ar*SIN2,zero,-2*fr*SIN2)
    Vzq=(-1.5*pr*SIN2,zero,-2*gr*SIN2)
    P=-.5*products(Vz,Vz);Q=-.5*products(Vq,Vq)
    Qp=-products(Vzq,Vq); B=-products(Vz,Vq)
    values=[]
    for j,ang in ((0,1.),(4,COS4)):
        p=modes(P,j,ang);q=modes(Q,j,ang);qp=modes(Qp,j,ang)
        b=modes(B,j,SIN4) if j else 0.
        e=qp-2*rp*q/r-j*b
        values.append((p,q,qp,e))
    return values,(Vz,Vq,Vzq)

def integrate_scalar(x,y):
    return float(simpson(y,x=x))

def audit(k,design,pieces,n,xi_max):
    d=design;H=d["H"]/k;R=d["R"];c=d["c"]/k
    xi0=np.arctanh(d["x"])
    xi=np.linspace(xi0,xi_max,6*n+1);xo=np.tanh(xi);sn=1/np.cosh(xi)
    r=R*sn;z=c+H*xo;dz=H*sn**2
    rp=-R*xo/(H*sn);a=(r/r[0])*d["exitA"]*np.exp(-2*(xi-xi0))
    ap=a*(-xo-2)/dz
    outer,OV=fields(r,rp,a,ap)
    P,Q,Qp,E=outer[1]
    e=H*E/R**2
    forcing=4*e-16*H*dz*P/R**2
    smooth=CubicSpline(xi,forcing)
    T=ivp(lambda x,y:4*y+smooth(x),(xi[-1],xi[0]),[0.])(xi)[0]
    internals=[];pa=np.zeros(2)
    curv=[];dist=[]
    for xp,ri,rz,ai,az,h,hz,pot in pieces:
        zi=xp/k;rpi=k*rz;api=k*az
        S,V=fields(ri,rpi,ai,api);Pr,_,_,Er=S[1]
        ea=Er/ri
        f=-16*Pr/ri+Er*rpi/ri**2
        af=CubicSpline(zi,ea);bf=CubicSpline(zi,f);qf=CubicSpline(zi,k*k*pot)
        def differential(x,Y):return [Y[1]+af(x),-15*qf(x)*Y[0]+bf(x)]
        particular=ivp(differential,(zi[0],zi[-1]),pa)(zi)
        pa=particular[:,-1]
        internals.append((zi,ri,rpi,ai,api,h,k*hz,S,V,particular))
        curv.append(float(np.max(np.maximum(np.abs(k*k*pot*ri)/(1+rpi*rpi)**1.5,
                                             1/(ri*np.sqrt(1+rpi*rpi))))))
        dist.append(float(np.max(np.hypot(zi,ri))))
    zi,ri,rpi,ai,api,h,hp,S,V,part=internals[-1]
    exitcoef=4/dz[0]-rp[0]/r[0]
    denom=hp[-1]+exitcoef*h[-1]
    constant=(r[0]*T[0]/dz[0]-pa[1]-exitcoef*pa[0])/denom
    def cubic(rr,pr,aa,apr,S,V,Bend,flow):
        (p0,q0,qp0,_),(p4,q4,qp4,e4)=S
        a0=q0/rr;a0p=(qp0-pr*a0)/rr
        a4,w4=Bend,flow
        a4p=w4+e4/rr
        f4=(-rr*w4-15*pr*a4)/16
        f4p=p4-pr*a4p
        b4=(q4/rr-a4)/4;b4p=((qp4-pr*q4/rr)/rr-a4p)/4
        f0p=p0-pr*a0p
        C0=a0[:,None];C0p=a0p[:,None]
        Wz=(C0p+a4p[:,None]*COS4,b4p[:,None]*SIN4,f0p[:,None]+f4p[:,None]*COS4)
        Wq=(-(4*a4+b4)[:,None]*SIN4,C0+(a4+4*b4)[:,None]*COS4,-4*f4[:,None]*SIN4)
        Wzq=(-(4*a4p+b4p)[:,None]*SIN4,C0p+(a4p+4*b4p)[:,None]*COS4,-4*f4p[:,None]*SIN4)
        Vz,Vq,Vzq=V
        p=modes(-products(Vz,Wz),2,COS2)
        q=modes(-products(Vq,Wq),2,COS2)
        qp=modes(-products(Vzq,Wq)-products(Vq,Wzq),2,COS2)
        bb=modes(-products(Vz,Wq)-products(Vq,Wz),2,SIN2)
        e3=qp-2*pr*q/rr-2*bb
        return (apr/rr-aa*pr/rr**2)*e3+4*aa*p/rr
    integral=0.
    for zi,ri,rpi,ai,api,h,hp,S,V,part in internals:
        bend=part[0]+constant*h;flow=part[1]+constant*hp
        integral+=integrate_scalar(zi,cubic(ri,rpi,ai,api,S,V,bend,flow))
    init=bend[-1]/r[0];source=CubicSpline(xi,e+T)
    y=ivp(lambda x,v:-4*v+source(x),(xi[0],xi[-1]),[init])(xi)[0]
    bend=r*y
    flow=rp*y+r*(T-4*y)/dz
    outer_integrand=cubic(r,rp,a,ap,outer,OV,bend,flow)*dz
    integral+=integrate_scalar(xi,outer_integrand)
    t=np.clip(c*H/(R**2-H**2),d["x"],1.) if R>H else 1.
    shell=max(np.hypot(R*np.sqrt(1-t*t),c+H*t),np.hypot(r[0],z[0]),c+H)
    diam=2*max(max(dist),shell);C=max(max(curv),R/H**2,H/R**2,1/R)
    return dict(k=k,D=diam,C=C,CD=diam*C,compatibility=integral,
                tailAbsolute=float(abs(outer_integrand[-1])),secondWaist=[float(constant),float(internals[0][7][0][1][0])],
                complementaryLine=float(denom))

def main():
    eta=float(os.environ["SCIENCE_INPUT"])
    records=[]
    for u in (.42,.46,.50,.54,.58):
        entry=dict(u=u,eta=eta,levels=[]);records.append(entry)
        for n,xi_max in ((160,7.5),(520,9.5)):
            try:
                physical,parts=design(u,eta,n)
                ks=np.array([.85,1.35,1.85])
                trials=[audit(k,physical,parts,n,xi_max) for k in ks]
                # Under changing axial scale the integral is k(c0+c2*k^2+c4*k^4).
                # Use a fourth independent k to audit this physical prediction.
                coeff=np.linalg.solve(np.stack([ks**0,ks**2,ks**4],axis=1),
                                      np.array([v["compatibility"]/v["k"] for v in trials]))
                held=audit(1.52,physical,parts,n,xi_max)
                poly=float(np.polyval(coeff[::-1],held["k"]**2)*held["k"])
                roots=np.roots(coeff[::-1])
                feasible=[audit(np.sqrt(v.real),physical,parts,n,xi_max) for v in roots
                          if abs(v.imag)<1e-7 and .4**2<v.real<3.**2]
                row=dict(n=n,xiMax=xi_max,physical=physical,trials=trials,
                         polynomial=coeff.tolist(),held=held,predictionError=abs(poly-held["compatibility"]),
                         positiveRoots=[float(v.real) for v in roots if abs(v.imag)<1e-7 and v.real>0],
                         feasible=feasible)
                print("POLAR_CUBIC",u,n,"poly",coeff,"check",row["predictionError"],
                      "roots",[(x["k"],x["compatibility"],x["D"],x["CD"]) for x in feasible],
                      "nominal",trials[1]["compatibility"],flush=True)
            except (ValueError,FloatingPointError,ZeroDivisionError,np.linalg.LinAlgError) as err:
                row=dict(n=n,guard=str(err))
                print("POLAR_GUARD",u,n,str(err),flush=True)
            entry["levels"].append(row)
            Path("cubic.json").write_text(json.dumps(records,allow_nan=False)+"\n")
if __name__=="__main__":main()

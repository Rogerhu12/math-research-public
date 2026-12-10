"""Two genuine planar sectors on the actual R1594 cone with independent outer folds.

The base has exact prescribed cone circumference by a scalar spherical-length
condition. Its first form and that of each bent state follow analytically from
the arclength clock and cylindrical planar fold. Curvature, orientation,
positions, and angular centroids are evaluated on the finite physical input.
"""
import numpy as np
import json
from pathlib import Path
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from scipy.special import erf

OUT=Path("glancing_cone_native");OUT.mkdir(exist_ok=True)
ri=1.25;re=2.9561;p=1/np.hypot(1.,.6/2.0134);R=re/p
C=10/11.386


def geometry(alf,eta,N):
    edge=np.pi/2
    def g(x):
        t=np.clip((x-alf)/(eta*(edge-alf)),0.,1.)
        return t*t*t*(10-15*t+6*t*t)
    A=quad(lambda x:g(x)*np.sin(x),alf,edge,points=[alf+eta*(edge-alf)],epsabs=1e-13)[0]
    res=solve_ivp(lambda x,y:[y[1],g(x)-y[0]],[0.,edge],[A,0.],
                  method="DOP853",rtol=3e-13,atol=3e-14,max_step=edge/N,dense_output=True)
    if not res.success:raise RuntimeError(res.message)
    mesh,weights=np.polynomial.legendre.leggauss(N)
    nodes=[];qw=[]
    for l,r in zip([0.,alf,alf+eta*(edge-alf)],[alf,alf+eta*(edge-alf),edge]):
        nodes.extend((l+r)/2+(r-l)*mesh/2);qw.extend((r-l)*weights/2)
    nodes=np.array(nodes);qw=np.array(qw);w,dw=res.sol(nodes)
    def speed(c):
        return np.sqrt(1+c*c*(w*w+dw*dw))/(1+(c*w)**2)
    def length(c):
        return 4*np.sum(qw*speed(c))
    hard=C*ri/p
    result=dict(halfwidth=alf,edgeFraction=eta,N=N,hardG=hard,requiredLength=2*np.pi*p,
                conservativeLengthAtCap=length(hard),endpointEvenResidual=res.y[1,-1])
    if length(4.)>=2*np.pi*p:
        result["status"]="length bracket fails";return result
    c=brentq(lambda x:length(x)-2*np.pi*p,0.,4.,xtol=5e-15)
    A*=c;w*=c;dw*=c
    gs=np.array([g(x) for x in nodes])*c
    k=gs*((1+w*w)/(1+w*w+dw*dw))**1.5
    sa=np.arctan2(np.sin(alf),np.sqrt(1+A*A)*np.cos(alf))
    b=R*np.cos(sa);peak=R-b;sp=np.sqrt(1+w*w+dw*dw)/(1+w*w)
    centerZ=R*4*np.sum(qw*sp*w/np.sqrt(1+w*w))/(2*np.pi*p)
    result.update(status="physical root",amplitude=c,rootArcError=float(4*sum(qw*sp)-2*np.pi*p),
                  A=A,sector=sa,threshold=b,entryClearance=b-ri/p,
                  fullConeCupper=c*p/ri,fullConeSampleC=float(np.max(k))*p/ri,
                  zeroFoldZ=centerZ,folds=[])
    if b<=ri/p:return result
    foldRate=.85;smooth=.11
    def angle(dt):
        return foldRate*(dt-.5*np.sqrt(np.pi)*smooth*erf(dt/smooth))
    for h in (-1.,-.5,0.,.5,1.):
        def effects(theta):
            dt=max(0.,R*np.cos(theta)-b)
            dx=quad(lambda t:np.cos(h*angle(t))-1,0.,dt,epsabs=1e-12)[0]
            dz=quad(lambda t:np.sin(h*angle(t)),0.,dt,epsabs=1e-12)[0]
            return np.array([(dx+A*dz)/np.sqrt(1+A*A),(A*dx-dz)/np.sqrt(1+A*A)])
        net=quad(lambda t:effects(t)[1],0.,sa,epsabs=1e-12)[0]*4/(2*np.pi*p)
        at=effects(0)
        result["folds"].append(dict(h=h,normalAngle=h*angle(peak),centerZchange=net,
            finalZ=centerZ+net,outerTipShift=float(np.linalg.norm(at)),xTip=at[0],zTip=at[1],
            foldCupper=abs(h)*foldRate,embeddedBySeparation=bool(abs(h)*angle(peak)<np.pi/2 and (h>=0 or np.cos(abs(h)*angle(peak))>A*np.sin(abs(h)*angle(peak))))))
    return result


def main():
    allrows=[]
    for a in (.55,.68,.81,.94,1.07,1.20):
        for eta in (.07,.19,.34):
            for N in (24,64):
                r=geometry(a,eta,N);allrows.append(r)
                print("OUTER-RULING-CONE",json.dumps(r),flush=True)
    (OUT/"cones.json").write_text(json.dumps(allrows,indent=2))
if __name__=="__main__":main()

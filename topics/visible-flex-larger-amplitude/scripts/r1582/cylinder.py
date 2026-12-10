"""Co-design the actual short mirror caps of a finite flexible cylinder.
The polynomial gate retains a regular global first m=2 field. A correct
cylinder shoulder is propagated using its actual material normal curvature.
"""
import json,os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.optimize import differential_evolution,minimize
from changed import quotient
PI=np.pi
HALF=.075
y=P([0,1]);one=P([1]);om=one-y
def profile(v,n):
    a,b,c,d,H=v
    if not .43<H<1.58:raise ValueError("axial budget")
    p=2*y-1
    T=4+y**3*(-6+om*(a+b*p+c*(2*p*p-1)+d*(4*p**3-3*p)))
    B2=quotient(4-om*(T+2*y*T.deriv())-y*T**2/4,y**3)
    Tb=quotient(T+2,om);Db=quotient(y*y*B2-3,om)
    u=np.linspace(0.,PI/2,n);x=np.sin(u);sn=np.cos(u);Y=x*x
    bv=B2(Y)
    if min(bv)<.1:raise ValueError("positive regular control")
    root=np.sqrt(bv/12);dr=Y*root
    dprime=root+Y*B2.deriv()(Y)/(24*root)
    E=Tb(Y)/4+Db(Y)/(12*(dr+.5))
    Ep=Tb.deriv()(Y)/4+Db.deriv()(Y)/(12*(dr+.5))-Db(Y)*dprime/(12*(dr+.5)**2)
    R=np.exp(cumulative_simpson(x*E*sn,x=u,initial=0.))
    if not np.all(np.isfinite(R)) or max(R)>20 or min(R)<.03:raise ValueError("radius")
    rh=R*sn;z=HALF+H*x;h=x*(-1+(1-Y)*E);hp=-1+(1-3*Y)*E+2*Y*(1-Y)*Ep
    vel=np.hypot(R*h,H*sn)
    km=-H*R*(x*h+(1-Y)*(x*E*h+hp))/vel**3
    kl=H/(R*vel)
    D=2*float(max(np.hypot(rh,z)));C=float(max(1,max(abs(km)),max(abs(kl))))
    sup=R*(H*(1-Y*(1-Y)*E)-HALF*h)/vel
    if min(sup)<.05:raise ValueError("positive radial support")
    s=cumulative_simpson(vel,x=u,initial=0.)
    ds=R*h/vel;d2=-H*sn/vel*km
    meta=dict(v=list(v),D=D,C=C,CD=C*D,B=float(min(bv)),support=float(min(sup)),L=float(s[-1]))
    return meta,(s,rh,ds,d2)
def score(v):
    try:m,_=profile(v,401)
    except (FloatingPointError,ValueError):return 1000.
    return 7*max(0.,m["D"]-3.06)+2*max(0.,m["CD"]-9.52)+.11*m["D"]+.02*m["CD"]+.01/m["B"]
def initial(q,t):
    # Preserve the unit perimeter divided by 2pi and the exact m=2 first velocity.
    # theta is normal angle; physical q is arclength in every time slice.
    theta=np.linspace(0.,2*PI,8193)
    delta=1/40;be=1/3;raw=np.sqrt(delta**2+np.cos(theta)**2)
    lam=(1-be)/np.trapezoid(raw,theta)*2*PI
    finalRadius=be+lam*delta**2*(1+delta**2)/raw**3
    blend=t*t
    osc=t*(1-t)**3*.30
    rad=(1-blend)+blend*finalRadius-3*osc*np.cos(2*theta)
    material=cumulative_simpson(rad,x=theta,initial=0.)
    if min(rad)<=0:raise ValueError("cylinder focal")
    inv=PchipInterpolator(material/material[-1]*2*PI,theta)
    ang=inv(q)
    rr=np.sqrt(delta**2+np.cos(ang)**2)
    cur=1/((1-blend)+blend*(be+lam*delta**2*(1+delta**2)/rr**3)-3*osc*np.cos(2*ang))
    return cur, float(min(rad)),float(material[-1]-2*PI)
def propagate(g,arr,t,n):
    s,r,rs,rss=arr
    rr=CubicSpline(s,r);rp=CubicSpline(s,rs);rpp=CubicSpline(s,rss)
    q=2*PI*np.arange(n)/n
    N,mn,per=initial(q,t);M=np.zeros(n)
    state=np.stack([M,N]);k=np.arange(n//2+1);k[-1]=0
    def dq(y):return np.fft.irfft(1j*k*np.fft.rfft(y),n=n)
    def rhs(u,a):
        x,y=a
        if min(y)<.025 or abs(a).max()>1000:raise ValueError("normal Cauchy guard")
        radius=rr(u);rate=rp(u)
        l=(-radius*rpp(u)+x*x)/y
        return np.stack([dq(l)-rate*x/radius,dq(x)+rate*y/radius+radius*rate*l])
    total=g["L"];u=0.;out=[];stop=None
    for boundary in np.array([.001,.004,.012,.035,.09,.20,.40,.65,.85,.96,.99])*total:
        m=max(3,int(np.ceil((boundary-u)*n*3)));step=(boundary-u)/m
        try:
            for _ in range(m):
                b1=rhs(u,state);b2=rhs(u+step/2,state+step*b1/2)
                b3=rhs(u+step/2,state+step*b2/2);b4=rhs(u+step,state+step*b3)
                state+=step*(b1+2*b2+2*b3+b4)/6;u+=step
        except (FloatingPointError,ValueError) as err:stop=str(err);break
        out.append(dict(fraction=float(u/total),minN=float(min(state[1])),maxM=float(max(abs(state[0]))),
                        high=float(max(np.abs(np.fft.rfft(state,axis=1)[:,n//3:]).ravel())/n)))
    return dict(t=t,n=n,initialMinRolling=mn,perimeterError=per,reached=float(u/total),stages=out,guard=stop)
def main():
    seed=int(os.environ["SCIENCE_INPUT"])
    bounds=[(-190,100),(-100,100),(-75,75),(-45,45),(.5,1.5)]
    de=differential_evolution(score,bounds,seed=seed,popsize=10,maxiter=28,tol=.0002,polish=False)
    local=minimize(score,de.x,method="Nelder-Mead",options=dict(maxfev=450,xatol=.0004,fatol=.0002))
    v=local.x if local.fun<de.fun else de.x
    ans=dict(seed=seed,originalEvaluations=[int(de.nfev),int(local.nfev)],trials=[])
    try:g,arr=profile(v,16385)
    except ValueError as err:g=None;ans["inputGuard"]=str(err)
    ans["chosen"]=g
    if g:
        print("CYLINDER_MOTHER",json.dumps(g),flush=True)
        for n in (96,192):
            for t in (0.,.15,.45,.75,1.):
                ans["trials"].append(propagate(g,arr,t,n))
                print("CYLINDER_ADVANCE",n,t,ans["trials"][-1]["reached"],ans["trials"][-1]["guard"],flush=True)
    Path("cylinder.json").write_text(json.dumps(ans,allow_nan=False)+"\n")
if __name__=="__main__":main()

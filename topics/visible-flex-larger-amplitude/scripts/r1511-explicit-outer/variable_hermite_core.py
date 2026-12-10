"""Vary the actual physical scope and speed of the two Hermite fields."""
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import CubicSpline
import regular_left_core as R
import pressure_left_core as I
import guarded_pressure_core as G
import left_physical_state as P
import full_turn_disk as F
def install(T,qr,wL,rb=.6):
    aa=np.sqrt(18/5);a=7/5
    def rhs(x,y):return [y[1],2*aa*y[1]+(x*x-a)*y[0]]
    go=solve_ivp(rhs,(T,-T-.35),[1,qr],rtol=3e-13,atol=2e-15,method="DOP853",dense_output=True,max_step=.009)
    if not go.success:return None
    grid=np.linspace(-T,T,9001);r0,v=go.sol(grid);rl=rb*r0[0];vl=v[0]
    if r0.min()<=0 or v.min()<=0 or rl>.57:return None
    inv=CubicSpline(rb*r0,grid);gamma=wL*np.exp(-2*aa*T)/vl
    def core(r):
        x=inv(r);ru,rv=go.sol(x);w=gamma*np.exp(-2*aa*x)*rv
        k=(x*x-a)*ru/(rb*rv**2)
        return x,w,k,w/np.hypot(1,w),k*w/(1+w*w)**1.5
    def modes(x):
        ru,rv=go.sol(x);rr=rb*rv;rpp=rb*(2*aa*rv+(x*x-a)*ru)
        f=np.exp(aa*x-x*x);h=np.exp(aa*x-1.5*x*x);u=aa-2*x;v=aa-3*x
        val=np.stack([f,x*h]);dx=np.stack([f*u,h*(1+x*v)])
        dd=np.stack([(u*u-2)*f,(2*v+x*(v*v-3))*h])
        return val,dx/rr,(dd-dx*rpp/rr)/rr**2
    f,fr,_=modes(-T);target=np.stack([f,rl*fr],axis=1)
    tr=target/np.linalg.norm(target,axis=1)[:,None];PR=target[0,1]-4*target[0,0]
    if PR<1e-4:return None
    def exrhs(s,y):
        x,v=y;r=rl*np.exp(s)/rb
        return [r/v,(2*aa*v+(x*x-a)*r)*r/v]
    ex=solve_ivp(exrhs,(0,-.0101),[-T,vl],method="DOP853",rtol=4e-13,atol=2e-15,max_step=.0003,dense_output=True)
    if not ex.success or ex.y[1].min()<=0:return None
    cat=dict(core=core,core_modes=modes)
    for m in [R,I,G,P,F]:
        for name,value in [('aa',aa),('A',a),('T',T),('rl',rl),('wleft',wL),('target',target),('tr',tr),('ex',ex),('PR',PR),('G2',f[0]),('C',cat)]:
            if hasattr(m,name):setattr(m,name,value)
    return rl,core,modes
def checkcore(T,qr,wL,g):
    rl,core,modes=g;r=np.linspace(rl,.6,197);x,w,k,*_=core(r);f,fr,dd=modes(x)
    f=f.T;fr=fr.T;dd=dd.T;J=np.array([2.,3.]);a=w[:,None]*(r[:,None]*fr-f*J**2)/(J**2-1)
    ar=-w[:,None]*fr;arr=-k[:,None]*w[:,None]*fr-w[:,None]*dd
    z=cumulative_simpson(w,x=r,initial=0.)
    ret=[]
    for eps in [.003,.01,.03,.08,.18]:
        Cmax=0;Gmax=0;position=0.;qhot=None
        for q in np.arange(64)*2*np.pi/64:
            co=np.cos(J*q);si=np.sin(J*q)
            u=np.c_[1+eps*(ar@co),-eps*(ar@(si/J)),w+eps*(fr@co)]
            v=np.c_[-eps*(a@((J-1/J)*si)),r,-eps*(f@(J*si))]/r[:,None]
            uu=np.c_[eps*(arr@co),-eps*(arr@(si/J)),k*w+eps*(dd@co)]
            uv=np.c_[-eps*(ar@((J-1/J)*si)),np.ones_like(r),-eps*(fr@(J*si))]/r[:,None]
            vv=np.c_[-r-eps*(a@((J*J-1)*co)),-eps*(a@((J-1/J)*si)),-eps*(f@(J*J*co))]/r[:,None]**2
            E=(u*u).sum(1);mix=(u*v).sum(1);GG=(v*v).sum(1)
            cr=np.cross(u,v);area=np.linalg.norm(cr,axis=1);N=cr/area[:,None]
            ll=(uu*N).sum(1);mm=(uv*N).sum(1);nn=(vv*N).sum(1)
            H=(GG*ll-2*mix*mm+E*nn)/(2*area**2);ga=(ll*nn-mm*mm)/area**2
            CC=abs(H)+np.sqrt(np.maximum(0,H*H-ga))
            j=int(np.argmax(CC))
            if CC[j]>Cmax:Cmax=float(CC[j]);qhot=[float(r[j]),float(q)]
            er=E/(1+w*w)-1;gr=GG-1;ff=mix/np.hypot(1,w)
            Gmax=max(Gmax,float((.5*(abs(er+gr)+np.hypot(er-gr,2*ff))).max()))
            position=max(position,float(np.sqrt((a@co)**2+(a@(si/J))**2+(f@co)**2).max())*eps)
        ret.append([eps,Cmax,Gmax,position,qhot])
    return dict(T=T,qr=qr,wL=wL,rl=rl,rightLogDerivative=float(qr),maxFrr=np.max(abs(dd),axis=0).tolist(),prices=ret)

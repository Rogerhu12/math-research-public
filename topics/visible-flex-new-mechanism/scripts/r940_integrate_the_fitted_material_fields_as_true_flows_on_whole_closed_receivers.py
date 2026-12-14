"""Price time-one flows of the fitted material fields on the actual closed rolling body."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import Receiver,dot,geometry


def step(x):
    t=np.clip(x,0.,1.)
    return t**3*(10+t*(-15+6*t)),30*t**2*(1-t)**2


def gate(s,v):
    t=v/.185
    e=np.exp(-t**4)
    c=1.383+.323*e
    cp=-4*.323*t**3*e/.185
    x=s/c
    y=v/1.009
    val=np.maximum((x**256+y**256)**(1/256),.5)
    ax=(x/val)**255
    ay=(y/val)**255
    w,dw=step((val-1.003)/.16)
    cv=np.cos(v);sv=np.sin(v)
    polar,dp=step((1.565-np.abs(v))/.025)
    p=polar*cv**2
    return (w*p, dw*p*ax/c/.16,
            dw*p*(-ax*x*cp/c+ay/1.009)/.16+w*(-2*sv*cv*polar-np.sign(v)*dp*cv**2/.025))


class MaterialFlow:
    def __init__(self,path):
        with np.load(path) as z:
            self.s=z['s'].reshape(8,5)
            self.v=z['v'].reshape(9,4)

    def derivative(self,t,y):
        s,v,A,B,C,D,logjac=y.reshape(7,-1)
        s=(s+np.pi)%(2*np.pi)-np.pi
        g,gs,gv=gate(s,v)
        ma=np.arange(9)
        na=2*np.arange(5)
        si=np.sin(s[:,None]*ma);co=np.cos(s[:,None]*ma)
        sv=np.sin(v[:,None]*na);cv=np.cos(v[:,None]*na)
        def tt(x,c,y):
            return np.sum((x@c)*y,axis=1)
        h=tt(si[:,1:],self.s,cv);k=tt(co,self.v,sv[:,1:])
        hs=gs*h+g*tt(co[:,1:]*ma[1:],self.s,cv)
        hv=gv*h-g*tt(si[:,1:],self.s,sv*na)
        ks=gs*k-g*tt(si*ma,self.v,sv[:,1:])
        kv=gv*k+g*tt(co,self.v,cv[:,1:]*na[1:])
        return np.concatenate((g*h,g*k,hs*A+hv*C,hs*B+hv*D,ks*A+kv*C,ks*B+kv*D,hs+kv))


def measure(receiver,base_v,solution):
    s,v,A,B,C,D,ljac=solution
    _,_,xs,xv,_,_=geometry(receiver,s,v)
    cv=np.cos(v)
    A=A*cv/np.cos(base_v);B=B*cv;C=C/np.cos(base_v)
    U=A[:,None]*xs+C[:,None]*xv
    V=B[:,None]*xs+D[:,None]*xv
    E=dot(U,U)-1;F=dot(U,V);G=dot(V,V)-1
    price=(np.abs(E+G)+np.hypot(E-G,2*F))/2
    det=A*D-B*C
    return dict(peak=price.max(),sum_square=np.sum(E*E+2*F*F+G*G),
                min_jac=det.min(),max_logjac_error=np.max(np.abs(np.log(det*np.cos(base_v)/cv)-ljac)),
                count=len(E))


def main():
    pose=int(os.environ['POSE']);a=1-.085*pose
    flow=MaterialFlow('frozen/spindle-registration.npz')
    sigmas=(1.,{2:.9294921875,4:.9091796875}[pose])
    receivers=[Receiver(a,sigma) for sigma in sigmas]
    times=np.array([0.,.25,.5,.75,1.,1.25])
    rows=[[[] for _ in times] for _ in receivers]
    ns=223;nv=101
    s,v=np.meshgrid(-np.pi+2*np.pi*(np.arange(ns)+.213)/ns,
                    -np.pi/2+np.pi*(np.arange(nv)+.617)/nv)
    for chunk in np.array_split(np.arange(s.size),25):
        si=s.ravel()[chunk];vi=v.ravel()[chunk]
        one=np.ones_like(si);zero=np.zeros_like(si)
        initial=np.concatenate([si,vi,one,zero,zero,one,zero])
        sol=solve_ivp(flow.derivative,(0.,times[-1]),initial,t_eval=times,method='DOP853',
                      rtol=8.e-9,atol=2.e-10,max_step=.12)
        if not sol.success:
            raise RuntimeError(sol.message)
        for j in range(len(times)):
            y=sol.y[:,j].reshape(7,-1)
            for i,obj in enumerate(receivers):
                rows[i][j].append(measure(obj,vi,y))
    summary=[]
    for i,sigma in enumerate(sigmas):
        for j,time in enumerate(times):
            q=rows[i][j]
            d=dict(a=a,sigma=sigma,flow_time=time,count=sum(x['count'] for x in q),
                   peak=max(x['peak'] for x in q),min_jac=min(x['min_jac'] for x in q),
                   logjac_error=max(x['max_logjac_error'] for x in q))
            d['rms']=np.sqrt(sum(x['sum_square'] for x in q)/d['count'])
            print('TRUE_SPINDLE_CHART_FLOW',json.dumps(d),flush=True)
            summary.append(d)
    Path('spindle-flow.json').write_text(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()

"""Sensitivity of both nonlinear P traces and the upper Q mean to an entire positive metric.
All computations are floating. Runs from actual input port files using the staggered
two-cap boundary calculation. Smooth log-k perturbations leave endpoint values fixed.
"""
import argparse
from pathlib import Path
import importlib.util
import json

import numpy as np
from scipy.sparse.linalg import splu
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

p=Path(__file__).with_name(Path(__file__).name.replace("metric-response","positive-dirichlet"))
sp=importlib.util.spec_from_file_location("full_positive_mid",p)
mid=importlib.util.module_from_spec(sp);sp.loader.exec_module(mid)


def metric_from_cells(obj,k):
    m=obj.m
    T=(obj.lower["u"]+obj.upper["u"])/np.mean(k)
    dt=T/m
    un=np.r_[obj.lower["u"],obj.lower["u"]-dt*np.cumsum(k)]
    u=(un[1:]+un[:-1])/2
    logw=np.r_[0,dt*np.cumsum(u)]
    w=obj.lower["w"]*np.exp((logw[1:]+logw[:-1])/2)
    obj.rad=dict(k=k,u=u,w=w,dt=dt,T=T,wEnd=obj.lower["w"]*np.exp(logw[-1]),
                wMax=obj.lower["w"]*np.exp(np.max(logw)),uNodes=un,logw=logw)
    obj.dt=dt


def trace_vec(obj,x,include_mean=True):
    n=obj.n;v=x[:-1].reshape(obj.m+1,obj.width)
    dif=np.r_[v[0,n:]-obj.pl,v[-1,n:]-obj.pr]/np.sqrt(n)
    return np.r_[dif,x[-1]] if include_mean else dif


def current(obj,x,sw,shape_max,dmax):
    n=obj.n;v=x[:-1].reshape(obj.m+1,obj.width);mean=(v[:-1]+v[1:])/2
    q=mean[:,:n];p=(obj.center@mean[:,n:].T).T;k=obj.rad['k']
    s=(p*p+k[:,None])/q
    sh=(abs(q+s)/2+np.hypot((q-s)/2,p))/obj.rad['w'][:,None]
    err=trace_vec(obj,x)
    win=mid.helper.positive_axis_intervals(obj.lower,obj.upper,obj.rad,sw,shape_max,.59662) if not obj.full else None
    energy=np.dot(err,err)/2
    return dict(energy=float(energy),rms=[float(np.sqrt(np.dot(a,a)/n)) for a in [v[0,n:]-obj.pl,v[-1,n:]-obj.pr]],
                constant=x[-1],peak=np.max(sh),qmin=float(v[:,:n].min()),wMax=obj.rad['wMax'],time=obj.rad['T'],
                scale=obj.rad['wEnd']/obj.upper['w'],window=win,
                signedPhaseBudget=-obj.lower['w']*obj.lower['J']-obj.rad['wEnd']*obj.upper['J'])


def trace_jac(obj,x,basis,with_shape=False):
    n,m,w=obj.n,obj.m,obj.width
    rad=obj.rad;k=rad['k'];dt=obj.dt
    dK=k[:,None]*basis
    ddt=-dt*np.sum(dK,axis=0)/np.sum(k)
    un=obj.lower['u']-np.r_[0.,np.cumsum(k)]*dt
    du=-np.vstack((np.zeros(basis.shape[1]),np.cumsum(dK,axis=0)))*dt-np.r_[0.,np.cumsum(k)][:,None]*ddt
    du=(du[1:]+du[:-1])/2
    v=x[:-1].reshape(m+1,w);a=(v[:-1]+v[1:])/2;q=a[:,:n];p=a[:,n:];pc=(obj.center@p.T).T
    s=(pc*pc+k[:,None])/q;u=rad['u'][:,None];qv=(obj.D@p.T).T+u*s;pv=(obj.G@s.T).T-u*p
    rhs=np.zeros((len(x),basis.shape[1]))
    for j in range(basis.shape[1]):
        ds=dK[:,j,None]/q
        qj=ddt[j]*qv+dt*(du[:,j,None]*s+u*ds)
        pj=ddt[j]*pv+dt*((obj.G@ds.T).T-du[:,j,None]*p)
        rhs[:m*w,j]=np.column_stack((qj,pj)).ravel()
    _,J=obj.residual(x,1.,True)
    dx=splu(J).solve(rhs)
    qr=dx[:-1].reshape(m+1,w,basis.shape[1])
    trace=np.vstack((qr[0,n:]/np.sqrt(n),qr[-1,n:]/np.sqrt(n),dx[-1:]))
    if not with_shape:return trace
    dm=(qr[:-1]+qr[1:])/2
    dq=dm[:,:n]
    dp=np.stack([(obj.center@dm[:,n:,j].T).T for j in range(basis.shape[1])],axis=2)
    ds=(2*pc[:,:,None]*dp+dK[:,None,:]-s[:,:,None]*dq)/q[:,:,None]
    r=np.maximum(np.hypot(q-s,2*pc),1e-14)
    qfrac=.5*(1+(q-s)/r)
    large=(q+s+r)/2
    dlarge=qfrac[:,:,None]*dq+(1-qfrac[:,:,None])*ds+(2*pc/r)[:,:,None]*dp
    dlogw=np.vstack((np.zeros(basis.shape[1]),np.cumsum(u*ddt[None,:]+dt*du,axis=0)))
    dlogw=(dlogw[1:]+dlogw[:-1])/2
    sh=large/rad['w'][:,None]
    dhe=(dlarge-large[:,:,None]*dlogw[:,None,:])/rad['w'][:,None,None]
    return trace,sh,dhe


def run(obj,ctl,steps,sw,shape_max,dmax,constrained=False):
    result=obj.solve()
    if result['achieved']<1:return dict(partial=True,base=result)
    x=obj.x.copy();k0=obj.rad['k'].copy();pars=np.zeros(ctl)
    xn=(1-np.cos(np.linspace(0,np.pi,ctl+2)))/2
    nodes=(np.arange(obj.m)+.5)/obj.m
    basis=CubicSpline(xn,np.eye(ctl+2),axis=0,bc_type="natural")(nodes)[:,1:-1]
    rows=[];rho=.015
    def get(z,old,current_k):
        k=k0*np.exp(np.clip(basis@z,-7.,7.))
        metric_from_cells(obj,k)
        y,_,rr=obj.newton(old,1.)
        if y is None:
            metric_from_cells(obj,current_k)
            return None,None
        return y,current(obj,y,sw,shape_max,dmax)
    def score(a):
        if a is None:return float('inf')
        win=a['window'];ge=0.
        if win is not None:
            if 'lo' not in win:ge=2.
            else:ge=max(win['lo']-win['hi'],win['lo']-dmax,0.)
        return a['energy']+1.75*max(a['peak']-shape_max,0)**2+1.75*ge**2+max(-a['signedPhaseBudget'],0)**2
    for it in range(steps+1):
        st=current(obj,x,sw,shape_max,dmax)
        J,sh,dshape=trace_jac(obj,x,basis,True);r=trace_vec(obj,x)
        sv=np.linalg.svd(J,compute_uv=False)
        rows.append(dict(step=it,metric=pars.tolist(),singularValues=sv.tolist(),**st))
        if it==steps:break
        U,S,Vt=np.linalg.svd(J,full_matrices=False)
        curk=obj.rad['k'].copy();best=score(st);accepted=False
        for reg in [rho,.06,.16]:
            direc=-(Vt.T*(S/(S*S+reg**2)))@(U.T@r)
            if constrained:
                stable=sh>max(.55*shape_max,sh.max()-.8)
                mat=dshape[stable];slack=shape_max-sh[stable]
                if not obj.full and st['window'] and 'lo' in st['window']:
                    basewin=st['window']
                    al=np.zeros(ctl);ag=np.zeros(ctl)
                    for j in range(ctl):
                        h=1.e-5
                        metric_from_cells(obj,curk*np.exp(h*basis[:,j]))
                        ww=mid.helper.positive_axis_intervals(obj.lower,obj.upper,obj.rad,sw,shape_max,.59662)
                        if 'lo' in ww:
                            al[j]=(ww['lo']-basewin['lo'])/h
                            ag[j]=((ww['lo']-ww['hi'])-(basewin['lo']-basewin['hi']))/h
                    metric_from_cells(obj,curk)
                    mat=np.vstack((mat,al,ag))
                    slack=np.r_[slack,dmax-basewin['lo'],basewin['hi']-basewin['lo']]
                mat=np.vstack((mat,basis,-basis))
                slack=np.r_[slack,np.full(obj.m,1.4),np.full(obj.m,1.4)]
                grad=J.T@r;H=J.T@J+reg**2*np.eye(ctl)
                fit=minimize(lambda y:(grad@y+.5*y@H@y,grad+H@y),np.zeros(ctl),jac=True,
                             method='SLSQP',bounds=[(-2.,2.)]*ctl,
                             constraints=[dict(type='ineq',fun=lambda y:slack-mat@y,jac=lambda y:-mat)],
                             options=dict(ftol=1e-9,maxiter=80))
                if fit.success:direc=fit.x
            dmaxi=np.max(abs(basis@direc))
            if dmaxi>1.4:direc*=1.4/dmaxi
            for step in [1.,.5,.25,.125,.0625]:
                y,test=get(pars+step*direc,x,curk)
                if y is not None and score(test)<best-2e-7:
                    pars+=step*direc;x=y;accepted=True;break
                metric_from_cells(obj,curk)
            if accepted:break
        if not accepted:break
    return dict(partial=False,states=rows)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower");ap.add_argument("upper")
    for key,val in (("peak",5.),("power",20.),("left",.025),("right",.04),("skew",0.),("shape",5.24),("diameter",6.30)):
        ap.add_argument("--"+key,type=float,default=val)
    for key,val in [("n",36),("m",36),("controls",10),("steps",5)]:
        ap.add_argument("--"+key,type=int,default=val)
    ap.add_argument("--swap",action="store_true");ap.add_argument("--phase",type=float,default=None)
    ap.add_argument("--constrained",action="store_true",help="Include linearized principal curvature and two-axis pole-height constraints in each full-trace step")
    a=ap.parse_args()
    b=mid.Band(mid.helper.read_port(a.lower),mid.helper.read_port(a.upper),a.peak,a.power,a.left,a.right,
               a.n,a.m,a.swap,a.skew,a.phase)
    print(json.dumps(run(b,a.controls,a.steps,a.swap,a.shape,a.diameter,a.constrained),indent=2))


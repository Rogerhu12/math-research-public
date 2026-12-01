"""Physical inner-wall Cauchy development of the actual R446 marked collar for the original fixed target."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


F=load('3f95_strong_waist_frenet_marked_cauchy_positions')
S=F.C.H.S
R=F.C.F


class Native:
    def __init__(self,B):
        self.c=F.actual_collar(B);self.ref=S.Basic().original
        self.metric=F.C.H.Whole(S.Basic(),'fixed-normal-marks').original.metric_id
        self.B=B
    def values(self,x):
        r,z,_,_,rv,zv,_,_,rvv,zvv,*_=self.ref.old._data(2,np.atleast_1d(x)) if hasattr(self.ref,'old') else self.ref._data(2,np.atleast_1d(x))
        speed=np.hypot(rv,zv);dv=(rv*rvv+zv*zvv)/speed
        rs=rv/speed;rss=(rvv-rs*dv)/speed**2
        return r,speed,dv,rs,-rss/r
    def base(self,v,u):
        v=np.atleast_1d(v)
        g=self.ref.old if hasattr(self.ref,'old') else self.ref
        r,z,_,_,dr,dz,_,_,dd,ddz,*_=g._data(2,v)
        base=np.moveaxis(g.jets(2,v,u,0.),-2,0)
        return base+S.apply_radial(S.extend(r,u,self.c,True,False,(.0018,.12,.033,.012,.28)),dr,dd)


def derivative(data,modes):
    freq=np.arange(data.shape[0]//2+1)
    k=freq.copy();k[k>modes]=0
    return np.fft.irfft((1j*k)*np.fft.rfft(data),n=len(data))


def go(args):
    field=Native(args.B)
    u=2*np.pi*np.arange(args.angles)/args.angles
    bar=field.c.six([1.],u,0.,True,False)
    p,Er,Eu,Arr,Aru,Auu=[v[0] for v in bar]
    V=-Er;W=Eu;normal=np.cross(V,W)
    normal/=np.linalg.norm(normal,axis=-1)[:,None]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    bb=-dot(normal,Aru);cc=dot(normal,Auu)
    y0=np.column_stack((p,V,W,normal,bb,cc)).ravel()
    # True analytic surface-of-revolution parameters are evaluated on their defining formulas for every RHS call.
    def unpack(y):return y.reshape(args.angles,14)
    def measures(t,y):
        f,speed,dv,rs,K=[float(v[0]) for v in field.values(t)]
        z=unpack(y);b,c=z[:,-2:].T
        if np.min(abs(c))<1e-8:raise ArithmeticError('Cauchy normal coefficient too small')
        a=(K+b*b)/c
        return z,b,c,a,f,speed,dv,rs,K
    def rhs(t,y):
        z,b,c,a,f,sp,_,rs,K=measures(t,y)
        V,W,n=z[:,3:6],z[:,6:9],z[:,9:12]
        return sp*np.column_stack((V,a[:,None]*n,b[:,None]*n,-a[:,None]*V-b[:,None]*W,
                                   derivative(a,args.modes)/f-2*rs*b/f,
                                   derivative(b,args.modes)/f+rs*(a-c)/f)).ravel()
    def den_event(t,y):
        return np.min(abs(unpack(y)[:,-1]))-.001
    def curv_event(t,y):
        _,b,c,a,*_=measures(t,y)
        return 4.-np.max(.5*(abs(a+c)+np.hypot(a-c,2*b)))
    den_event.terminal=True;den_event.direction=-1
    curv_event.terminal=True;curv_event.direction=-1
    sol=solve_ivp(rhs,(0,args.end),y0,method='DOP853',rtol=1e-11,atol=2e-13,max_step=args.step,
                  events=[den_event,curv_event],dense_output=True)
    if not sol.success:raise ArithmeticError(sol.message)
    stop=float(sol.t[-1])
    if stop<=0:raise ArithmeticError('no positive continuation')
    cuts=np.unique(np.r_[np.linspace(0,stop,args.cells+1),np.clip([.045],0,stop)])
    vals=[];geostats=[]
    for t in cuts:
        z,b,c,a,f,sp,dv,rs,K=measures(t,sol.sol(t))
        n=z[:,9:12];V=z[:,3:6]
        real=np.stack((z[:,:3],sp*V,sp**2*a[:,None]*n+dv*V))
        zero=field.base([t],u)[[0,1,3],0]
        vals.append(np.fft.rfft(real-zero,axis=1)[:,:args.modes+1,:]/args.angles)
        eigen=.5*(abs(a+c)+np.hypot(a-c,2*b))
        geostats.append([float(eigen.max()),float(abs(c).min()),float(K)])
    coeff=np.stack(vals);edge=np.max(abs(coeff[0]))
    if edge>3e-10:raise ArithmeticError(('inner incoming PVA differ',edge))
    coeff[0]=0.
    args.out.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(args.out,coeff=coeff,knots=cuts,source=F.C.sha(__file__),B=args.B,metric=field.metric)
    k=np.arange(args.modes+1);jrad=[0,1,0,2,1,0];jang=[0,0,1,0,1,2]
    u=2*np.pi*(np.arange(args.observe)+.287)/args.observe
    E=np.exp(1j*u[:,None]*k);E[:,1:]*=2
    rows=[E*(1j*k)**j for j in range(3)]
    n=len(cuts)-1;pts=np.sort(np.unique(np.r_[cuts,cuts[:-1]+.2113248654*np.diff(cuts),cuts[:-1]+.7886751346*np.diff(cuts)]))
    peak=0.;kk=0.;at=None;local=[]
    for t in pts:
        i=min(n-1,max(0,np.searchsorted(cuts,t,side='right')-1))
        d=cuts[i+1]-cuts[i];s=(t-cuts[i])/d
        p=field.base([t],u)[:,0]
        tab=np.concatenate((coeff[i],coeff[i+1]))
        for j,(rad,az) in enumerate(zip(jrad,jang)):
            weights=np.polynomial.polynomial.polyval(s,np.polynomial.polynomial.polyder(R.HERMITE.T,m=rad,axis=0))*d**(np.tile(np.arange(3),2)-rad)
            p[j]+=(rows[az]@np.einsum('n,nkc->kc',weights,tab)).real
        _,V,W,A,M,D=p
        gt=field.ref.geometry(2,np.array([t]),u)[0][0];G=np.linalg.inv(np.linalg.cholesky(gt))
        jac=np.stack((V,W),axis=-2);I=jac@jac.swapaxes(-1,-2);nrm=np.cross(V,W);nrm/=np.linalg.norm(nrm,axis=-1)[:,None]
        err=np.max(abs(np.linalg.eigvalsh(G@I@G.swapaxes(-1,-2)-np.eye(2))),axis=1)
        if err.max()>peak:peak=float(err.max());at=[float(t),float(u[err.argmax()])]
        lhs=np.linalg.inv(np.linalg.cholesky(I));ii=np.stack((dot(A,nrm),dot(M,nrm),dot(M,nrm),dot(D,nrm)),axis=1).reshape(-1,2,2)
        K=float(np.max(abs(np.linalg.eigvalsh(lhs@ii@lhs.swapaxes(-1,-2)))));kk=max(kk,K)
        local.append([float(t),float(err.max()),K])
    whole=np.array(local)
    partial=[]
    for target in [.002,.005,.01,.02,.04,.08,.12,.18,.25,.40,.65,1]:
        inc=whole[whole[:,0]<=min(target,stop)]
        if len(inc) and (target<=stop or not partial):partial.append([float(inc[-1,0]),float(inc[:,1].max()),float(inc[:,2].max())])
    print(json.dumps(dict(stage='actual-R446-inward-wall',B=args.B,compensator=field.c.A,metric=field.metric,archive=F.C.sha(args.out),
                          requested=args.end,stopped=stop,den_events=sol.t_events[0].tolist(),curvature_events=sol.t_events[1].tolist(),
                          nfev=sol.nfev,native_seam_difference=float(edge),physical_error=float(peak),absolute_curvature=float(kk),where=at,
                          all_native_nodes_max_K=float(np.max(np.asarray(geostats)[:,0])),min_abs_II_lat=float(np.min(np.asarray(geostats)[:,1])),
                          grids=[len(pts),len(u)],physical_prefixes=partial)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--B',type=float,required=True)
    p.add_argument('--modes',type=int,default=72);p.add_argument('--angles',type=int,default=304)
    p.add_argument('--cells',type=int,default=128);p.add_argument('--observe',type=int,default=439)
    p.add_argument('--end',type=float,default=.30);p.add_argument('--step',type=float,default=.0006);go(p.parse_args())

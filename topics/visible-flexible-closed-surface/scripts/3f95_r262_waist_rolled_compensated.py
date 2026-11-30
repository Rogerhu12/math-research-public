"""Advance the rolled R395 shoulder using the physical position correction as an ODE variable."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result

def run(mode,n,step,end,count,output):
    if n<4*mode+1:raise ValueError('Insufficient de-aliasing grid')
    original=module('3f95_r262_waist_rolled_continuation')
    rolled=module('3f95_r262_waist_rolled_seam_jets').Rolled()
    metric=original.WaistMetric()
    r0=metric.r0
    u=2*np.pi*np.arange(n)/n
    _,e0,T0,n0,shape=(np.asarray(v) for v in zip(*(rolled.seam(z) for z in u)))
    a0=shape[:,:1];A0=a0*n0
    modes=np.fft.fftfreq(n)*n;mask=abs(modes)<=mode
    def filter_modes(values,derivative=False):
        weight=1j*modes*mask if derivative else mask
        return np.fft.ifft(weight[:,None]*np.fft.fft(values,axis=0),axis=0).real
    # Residual state: physical (b,c), C, e-e0-l*A0, T-T0, n-n0.
    initial=np.column_stack((shape[:,1:3],np.zeros((n,12))))
    def data(r,y):
        b,c=y[:,:1],y[:,1:2]
        ell=r-r0
        h,f,fs,K=metric.parts(r);a=(K+b*b)/c
        t=ell/metric.length
        h2m1=np.polynomial.polynomial.polyval(t,np.r_[0.,metric.E.coef[1:]])
        hm1=h2m1/(h+1)
        ed,Td,nd=y[:,5:8],y[:,8:11],y[:,11:14]
        e=e0+ell*A0+ed;T=T0+Td;normal=n0+nd
        Vr=hm1*(e0+ell*A0)+h*ed
        er=(hm1*a+(a-a0))*n0+h*a*nd
        ep=metric.E.deriv()(t)/metric.length
        Vrr=(ep/(2*h))*e+(h2m1*a+(a-a0))*n0+h*h*a*nd
        return b,c,h,f,fs,a,e,T,normal,Vr,er,Vrr
    def ode(r,vec):
        y=vec.reshape(n,14)
        b,c,h,f,fs,a,e,T,normal,Vr,er,_=data(r,y)
        result=np.column_stack((h*(filter_modes(a,True)-2*fs*b)/f,
                                h*(filter_modes(b,True)+fs*(a-c))/f,
                                Vr,er,h*b*normal,-h*(a*e+b*T)))
        return filter_modes(result).ravel()
    def boundary(r,vec):return float(np.min(vec.reshape(n,14)[:,1])-.008)
    boundary.direction=-1;boundary.terminal=True
    targets=np.linspace(r0,end,count+1)
    sol=solve_ivp(ode,(r0,end),initial.ravel(),t_eval=targets,method='DOP853',max_step=step,
                  rtol=5e-12,atol=2e-15,events=boundary)
    if not sol.success or len(sol.t)!=len(targets):raise RuntimeError(sol.message)
    coeff=[]
    for r,vec in zip(sol.t,sol.y.T,strict=True):
        y=vec.reshape(n,14)
        *_,Vr,er,Vrr=data(r,y)
        modes=np.fft.rfft(np.array([y[:,2:5],Vr,Vrr]),axis=1)[:,:mode+1]/n
        if r==r0:
            if np.max(abs(modes))>2e-14:raise ValueError('Inconsistent cuff jet')
            modes[...]=0
        coeff.append(modes)
    output.mkdir(exist_ok=True,parents=True)
    path=output/f'compensated-m{mode}.npz'
    np.savez_compressed(path,radii=targets,coeff=np.asarray(coeff),source=[rolled.k,rolled.lam,r0,n,mode])
    return dict(mode=mode,angles=n,radial_cells=count,step=step,field=hashlib.sha256(path.read_bytes()).hexdigest(),
                evaluations=sol.nfev,position_variable='true-clamped-C',frame_variable='e-e0-ell*A0')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--modes',type=int,nargs='+',required=True)
    p.add_argument('--angles',type=int,required=True);p.add_argument('--step',type=float,default=.00022)
    p.add_argument('--end',type=float,default=1.068);p.add_argument('--radial-cells',type=int,default=96)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    for m in a.modes:print(json.dumps(run(m,a.angles,a.step,a.end,a.radial_cells,a.out)),flush=True)

"""Continue actual saved two-sided shoulder data over the full periodic circumference.
A spectral continuation and a stopped numerical one are reported as such.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline

from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse,Developed
from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import fixed_target

def continuation(sd,td,n):
    E=Ellipse(sd['shape']);g=Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet'])
    t,c=fixed_target(td,E);C=BSpline(t.kt,c,5);L=t.L
    th=2*np.pi*np.arange(n)/n;X0,T0,N0,rho=E.waist(th)
    jet=g.get(np.full(n,.08),th)
    jet[:,0]+=X0;jet[:,0,1]+=.48;jet[:,1,1]+=1.
    jet[:,2]+=E.R*T0;jet[:,5]+=E.R**2*N0/rho[:,None]
    T=jet[:,2]/C(0.);V=jet[:,1];N=np.cross(T,V);N/=np.linalg.norm(N,axis=1)[:,None]
    k=(N*jet[:,5]).sum(1)/C(0.)**2
    m=(N*jet[:,4]).sum(1)/C(0.)
    n0=(N*jet[:,3]).sum(1)
    K0=-C(0.,nu=2)/(L*L*C(0.))
    discrepancy=max(abs(k*n0-m*m-K0))
    states=np.c_[k,m,T,V,N,jet[:,0]].ravel()
    freq=np.arange(n//2+1);wave=1j*freq
    wave[freq>n//3]=0
    def derivative(y):
        return np.fft.irfft(np.fft.rfft(y,axis=0)*wave[:,None],n=n,axis=0)
    def at(x,y):
        a=y.reshape(n,14);k=a[:,0];m=a[:,1];radius=C(x/L)
        h=C(x/L,nu=1)/(L*radius);K=-C(x/L,nu=2)/(L*L*radius)
        nn=(K+m*m)/np.maximum(k,2e-5)
        return a,k,m,nn,radius,h,K
    def rhs(x,y):
        a,k,m,nn,rad,h,K=at(x,y);der=derivative(np.c_[m,nn])/rad
        T,V,N=a[:,2:5],a[:,5:8],a[:,8:11]
        return np.c_[der[:,0]+h*(nn-k),der[:,1]-2*h*m,
                     m[:,None]*N,nn[:,None]*N,-m[:,None]*T-nn[:,None]*V,V].ravel()
    def curv(x,y):
        a,k,m,nn,rad,h,K=at(x,y)
        trace=k+nn;disc=np.hypot(k-nn,2*m)
        return (trace+disc)/2,(trace-disc)/2
    def excess(x,y):
        kp,km=curv(x,y)
        return 1.025-.938*max(abs(kp).max(),abs(km).max())
    def nonchar(x,y):
        return y.reshape(n,14)[:,0].min()-.0001
    excess.terminal=True;nonchar.terminal=True
    knots=np.unique(t.kt);x=0.;hist=[];saved=[];last_positive=None
    for j,b in enumerate(knots[1:]):
        stop=L*b
        if b> .9500001:break
        sol=solve_ivp(rhs,(x,stop),states,rtol=3e-9,atol=1e-11,max_step=L/1400,
                      events=(excess,nonchar),dense_output=True)
        if not sol.success:raise ArithmeticError(sol.message)
        for xx in np.linspace(x,sol.t[-1],7)[1:]:
            yy=sol.sol(xx);a,k,m,nn,rad,h,K=at(xx,yy);kp,km=curv(xx,yy)
            normal_error=np.max(abs(np.linalg.norm(a[:,8:11],axis=1)-1))
            dx=derivative(a[:,11:14])-rad*a[:,2:5]
            err=np.abs(dx).max()
            hist.append([float(xx/L),float(rad),float(K),float(k.min()),float(k.max()),float(.938*max(abs(kp).max(),abs(km).max())),float(err),float(normal_error)])
            saved.append(a.copy())
            if .95*max(abs(kp).max(),abs(km).max())<1:last_positive=xx/L
        x=float(sol.t[-1]);states=sol.y[:,-1]
        if sol.status:break
    a,k,m,nn,rad,h,K=at(x,states);kp,km=curv(x,states)
    peak=np.maximum(abs(kp),abs(km));ii=int(peak.argmax())
    result=dict(angular_resolution=n,common_shoulder_input_det_error=discrepancy,
                reached_free_coordinate=x/L,last_saved_focal_below_one_at_095=last_positive,
                residual_angular_world_max=hist[-1][-2],required_radius_peak=.938*peak[ii],
                actual_worst_theta=th[ii],actual_kmn=[k[ii],m[ii],nn[ii]],
                true_profile_K=float(K),noncharacteristic_min=float(k.min()))
    return result,np.array(hist),np.array(saved),th
def main():
    sd=np.load(sys.argv[1]);td=np.load(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    result=[]
    for n in (128,256,512):
        r,h,y,th=continuation(sd,td,n);result.append(r)
        print('ACTUAL_PERIODIC_NONROUND_DEVELOPMENT',json.dumps(r),flush=True)
        np.savez_compressed(out/('periodic-shoulder-forward-%s.npz'%n),checkpoints=h,periodic_states=y,material_angle=th)
    (out/'actual-continued-traces.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()

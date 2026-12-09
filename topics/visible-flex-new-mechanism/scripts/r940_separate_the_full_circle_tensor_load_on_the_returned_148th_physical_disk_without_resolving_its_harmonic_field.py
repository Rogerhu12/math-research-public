"""Separate the physical and nodal orbit loads on the saved field, with no new elliptic solve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import r940_load_the_entire_pairwise_rolling_metric_with_the_physical_and_harmonic_foot_derivatives as orbit
import r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric as single
from r940_enforce_the_entire_true_flat_polar_component_in_the_normalized_harmonic_clock import polar_trace


def refined_inverse(inv,z,*args):
    x,err=original_inverse(inv,z)
    for _ in range(9):
        y,a,b=inv.at(x);e=y-z
        if abs(e).max()<2.e-13:break
        det=(a.conj()*b).imag
        if min(det)<=0:raise ArithmeticError('degree of the stored local inverse')
        x-=((e.conj()*b).imag+1j*(a.conj()*e).imag)/det
    err=float(abs(inv.at(x)[0]-z).max())
    if err>3e-11:raise ArithmeticError('refined inverse residual')
    return x,err


def main():
    req,rp,fp,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(req.read_text());raw=np.load(fp)
    if str(raw['predecessor'])!=cfg['input_world_previous_sha256'] or not bool(raw['independent']):
        raise ValueError('wrong returned complete double-cap field')
    p,co,base=(raw[s].copy() for s in ('pose','coefficients','base_coefficients'))
    v=raw['harmonic_correction'];n,m=int(raw['grid_n']),int(raw['grid_m'])
    ref=single.disk.FastProfile(rp,cfg['reference_parameters']);mesh,N=single.disk.polar_mesh(ref,n,m)
    if len(v)!=N or hashlib.sha256(p.tobytes()+co.tobytes()+base.tobytes()).hexdigest()!=str(raw['physical_coefficients_sha256']):
        raise ValueError('stale field or coefficients')
    orbit.inverse_marks=refined_inverse
    def ev(w,pp,cc,need=False):
        return orbit.pressure(mesh,N,m,w,ref,pp,cc,base,cfg,need)
    E,ring,d,rhs=ev(v,p,co,True)
    direct=d/max(abs(d).max(),1.)
    mrad=v.reshape(-1,m);az=np.arange(m)*2*np.pi/m
    smooth=np.sin(np.linspace(0,np.pi,len(mrad)))[:,None]*(np.cos(3*az)+1j*np.sin(2*az))[None,:]
    rng=np.random.default_rng(294051)
    random=(rng.normal(size=N)+1j*rng.normal(size=N));random[-m:]=0
    steep=rhs.copy();steep[-m:]=0
    amps=[];fac=[2e-6,4e-7,8e-8,1.6e-8]
    for label,dp,dc,dv in [('physical_at_fixed_harmonic_field',direct[:5],direct[5:],np.zeros(N,complex)),
                           ('smooth_harmonic_field_at_fixed_world',np.zeros(5),np.zeros(len(co)),smooth.ravel()),
                           ('nodal_harmonic_field_at_fixed_world',np.zeros(5),np.zeros(len(co)),random/max(abs(random))),
                           ('nodal_steepest_at_fixed_world',np.zeros(5),np.zeros(len(co)),steep/max(abs(steep)))]:
        pred=float(d@np.r_[dp,dc]+np.vdot(rhs,dv).real)
        dif=[]
        for h in fac:
            z1=ev(v+h*dv,p+h*dp,co+h*dc)[0];z0=ev(v-h*dv,p-h*dp,co-h*dc)[0]
            dif.append((z1-z0)/(2*h))
        amps.append(dict(channel=label,predicted=pred,centered=dif))
        print('SEPARATE_FULL_ORBIT_RESPONSE',label,pred,dif,flush=True)
    fixed=single.HighExcessDensity(ref.true)
    _,port,_=polar_trace(v,m,fixed.center,cfg,False)
    combined=dict(source_sha256=hashlib.sha256(fp.read_bytes()).hexdigest(),grid=[n,m],functional=E,ring=ring,
                  channels=amps,step_sizes=fac,flat_polar_trace=port,pose=p.tolist())
    (out/'receipt.json').write_text(json.dumps(combined)+'\n')
    print('TRUE_148TH_SAVED_HARMONIC_FIELD_AND_FLAT_PORT',json.dumps(combined),flush=True)
original_inverse=orbit.inverse_marks
if __name__=='__main__':main()

"""Freeze the fine native-shoulder reconstruction and the actual support and polar maps for arbitrary material points."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, CubicSpline

from broad_profile import H, R, RoundedReleasedDisk
from convex_distributions import POLYS
from cubic_projected_rolling import physical_row
from free_axial_functions import physical
from joined_material import member, periodic, strip
from strong_polar_source import flatten_material, patch_six, world


def negative_shoulder_spline(waist,raw,refine):
    period=waist.period
    s=np.arange(16384)*period/16384
    _, normal=waist.waist_complex(s)
    curvature=(normal[:,1]*np.conj(1j*normal[:,0])).real
    base=periodic(s,.12**2/curvature,period)
    n=2048 if refine else 1024
    angles=np.arange(n)*period/n
    traces=[];heights=[]
    for u,y,q in zip(raw['registered_s'],raw['true_core_level'],raw['raw_q']):
        ids=np.argsort(u);v=u[ids];x=np.mod(angles-v[0],period)+v[0]
        traces.append(periodic(v,q[ids]-base(v),period,3)(x))
        heights.append(periodic(v,y[ids],period,3)(x))
    traces=np.asarray(traces);heights=np.asarray(heights);heights[0]=0
    y=np.linspace(0,.03,11 if refine else 7)
    x,w=np.polynomial.legendre.leggauss(16)
    x=(x+1)/2;w=w/2
    samples=np.empty((len(angles),len(y)))
    for j,angle in enumerate(angles):
        depth=CubicSpline(heights[:,j],traces[:,j])
        samples[j]=base(angle)/12+np.sum(w*(1-x)*x**2*depth(y[:,None]*x),axis=1)
    degree=5 if refine else 3
    coefficients=np.linalg.lstsq(np.vander(y/.03,degree+1,increasing=True),samples.T,rcond=None)[0].T
    return periodic(angles,coefficients,period)


class FrozenCarrier:
    def __init__(self,params):
        self.p=params
        self.waist=RoundedReleasedDisk(None,float(params['period']),{'waist_parameters':[0.,0.]})
        self.shoulder=BSpline(params['shoulder_t'],params['shoulder_c'],int(params['shoulder_k']),extrapolate='periodic')
        POLYS[:]=list(params['polynomial_supports'])
        self.L=float(params['L'])

    def waist_patch(self,s,y):
        Z,_=self.waist.waist_complex(np.asarray(s))
        result=np.zeros((len(s),6,3))
        result[:,:,0],result[:,:,2]=Z.real,Z.imag
        result[:,0,1]=y;result[:,2,1]=1.
        return result

    def strip_patch(self,s,y):
        return strip(self.waist,self.shoulder,np.asarray(s),np.asarray(y))

    def side_patch(self,s,t):
        s,t=np.broadcast_arrays(np.asarray(s),np.asarray(t))
        output=np.empty((len(s),6,3))
        for level in np.unique(t):
            ids=np.flatnonzero(t==level)
            labels=s[ids];n=len(labels)
            base=physical_row(self.waist,labels,level,self.L,self.p['mixture'])
            _, W=physical(base[:,0],base[None],np.empty((0,n,6,3)),labels[None],np.array([level]),
                           self.waist,self.L,self.p['mixture'],self.p['previous_C'],self.p['axis_change'],0.)
            output[ids]=W[0]
        return output

    def polar_patch(self,x,z):
        return patch_six(world(np.asarray(x),np.asarray(z),H+self.L+.030),
                         self.p['patch_params'],float(self.p['patch_amplitude']))


def errors(y,x):
    error=np.max(abs(y-x),axis=2);size=np.maximum(1.,np.max(abs(x),axis=2))
    return [float(np.max(error[:,i:j]/size[:,i:j])) for i,j in ((0,1),(1,3),(3,6))]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,'original-nominal-Cauchy-positions-and-complete-physical-second-jets.npz')) as archive:
        raw={k:archive[k] for k in ('registered_s','true_core_level','raw_q')}
    with np.load(member(root,'actual-compensated-axial-bracket-inside-the-rolling-cone-1.npz')) as a:
        params={k:a[k] for k in ('L','previous_C','mixture','polynomial_supports')}
        params['axis_change']=((1-float(a['xi']))*a['a']+float(a['xi'])*a['b'])/1e8
        s=a['s'];ts=a['t'];regs=a['registered_s']
        refSide,refStrip,refPole=a['side_six'],a['strip_six'],a['polar_six']
    with np.load(member(root,'physical-rolling-cubic-complete-surface-and-regular-polar-jets-1.npz')) as f:
        params.update({k:f[k] for k in ('patch_params','patch_amplitude')})
    with np.load(member(root,'whole-free-transition-ambient-physical-trial-finite_screen-1.npz')) as f:
        params['first_ambient_coefficients']=float(f['t'])*f['coeff']
    params['period']=float(len(s)*(s[1]-s[0]))
    waist=RoundedReleasedDisk(None,params['period'],{'waist_parameters':[0.,0.]})
    spl=negative_shoulder_spline(waist,raw,True)
    params.update(shoulder_t=spl.t,shoulder_c=spl.c,shoulder_k=spl.k)
    np.savez_compressed(out/'fixed-fine-2048-shoulder-and-complete-analytic-base-physical-parameters.npz',**params)
    carrier=FrozenCarrier(params)
    with np.load(member(root,'whole-joined-true-shoulder-physical-hemisphere-1.npz')) as a:
        depth=a['inner_parallel_levels']
    xx=np.arange(0,len(s),3)
    got=np.stack([carrier.strip_patch(s[xx],y) for y in depth])
    striperr=errors(got.reshape(-1,6,3),refStrip[:,xx].reshape(-1,6,3))
    rt=np.unique(np.linspace(0,len(ts)-1,min(len(ts),73),dtype=int))
    got=np.stack([carrier.side_patch(regs[i,xx],np.full(len(xx),ts[i])) for i in rt])
    sideerr=errors(got.reshape(-1,6,3),refSide[rt][:,xx].reshape(-1,6,3))
    rp=np.unique(np.linspace(0,len(refPole)-1,min(len(refPole),3001),dtype=int))
    x,z=flatten_material(refPole[rp,0][:,[0,2]])
    poleerr=errors(carrier.polar_patch(x,z),refPole[rp])
    with np.load(member(root,'whole-joined-true-shoulder-physical-hemisphere-0.npz')) as a:
        cdepth=a['inner_parallel_levels'];cs=a['strip_s'];cw=a['strip_six']
    coarse=np.stack([carrier.strip_patch(cs,y) for y in cdepth])
    coarserr=errors(coarse.reshape(-1,6,3),cw.reshape(-1,6,3))
    # These extrema are audits at actual new material labels, including near
    # existing seam radii and old angular transitions. No nominal point interpolation.
    depths=np.r_[.000041,.007024,.014991,.015037,.023333,.029939,.029999]
    ss=(np.arange(1531)+.327)/1531*params['period']
    new=carrier.strip_patch(np.tile(ss,len(depths)),np.repeat(depths,len(ss)))
    areas=np.linalg.norm(np.cross(new[:,1],new[:,2]),axis=1)
    report=dict(frozen_angular_knots=2048,depth_degree=5,spline_degree=int(spl.k),period=params['period'],
                fine_strip_scaled012=striperr,fine_side_scaled012=sideerr,fine_polar_scaled012=poleerr,
                coarse_original_compared_to_frozen_fine_scaled012=coarserr,new_strip_station_count=len(new),
                minimum_new_strip_area=float(np.min(areas)),replayed_pdes=0)
    (out/'fixed-fine-baseline-and-new-material-points.json').write_text(json.dumps(report,indent=2))
    print('FROZEN_FINE_COMPLETE_PHYSICAL_BASELINE',json.dumps(report),flush=True)
    if max(striperr+sideerr+poleerr)>1e-8 or not np.isfinite(areas).all() or min(areas)<=0:
        raise ArithmeticError('actual frozen fine chart did not register with its source two-jets')


if __name__=='__main__':
    main()

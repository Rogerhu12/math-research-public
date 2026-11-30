"""Evaluate the smooth-pole cap at a supplied physical cosine rim height and return its actual nonlinear DN."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from regular_cap_darboux import Discretization, METRIC, R, W, digest, gauss, write

class RegularCapDN:
    """The physical outward radial derivatives of the nonlinear disk with a fixed regular pole and cut."""
    def __init__(self,modes=24,radial=12,input_modes=24,*,radius=R,slope=W,metric_sha=METRIC):
        self.radius,self.slope,self.metric_sha=radius,slope,metric_sha
        if not (modes>=input_modes>=1 and radial>=4):raise ValueError('Invalid radial or angular resolution')
        self.modes=modes;self.radial=radial;self.inputs=input_modes
        self.dis=gauss(modes,radial,max(2*radial+2*modes+16,80),8*modes+8,radius=radius,slope=slope)
        self.edge=Discretization(np.array([1.]),np.ones(1),modes,radial,8*modes+8,radius=radius,slope=slope)
        self.b=np.zeros((modes+1,radial));self.H=np.zeros(modes+1)
    def initialize(self,field):
        with np.load(field) as z:
            if z['metric'].item()!=self.metric_sha:raise ValueError('Incompatible smooth-pole metric')
            old=z['b'];H=z['H'];m,n=old.shape
            if m>self.modes+1 or n>self.radial:raise ValueError('Parent resolution higher than target')
            self.b[:m,:n]=old;self.H[:m]=H
    def __call__(self,height,jacobian=True):
        h=np.asarray(height,dtype=float)
        if h.ndim!=1 or not 1<=len(h)<=self.inputs or not np.isfinite(h).all():raise ValueError('Invalid physical height')
        H=np.zeros(self.modes+1);H[1:1+len(h)]=h
        d=self.dis;history=[];b=self.b.copy()
        for it in range(14):
            res,full,fields,_=d.residual(b,H);norm=float(abs(res).max());history.append(norm)
            if norm<3e-13:break
            step=solve(d.jacobian(fields),-res.ravel()).reshape(b.shape)
            for j in range(18):
                trial=b+2.**(-j)*step;trial_res,_,f,_=d.residual(trial,H)
                if f[-1].min()>0 and f[2].min()>0 and abs(trial_res).max()<norm:
                    b=trial;break
            else:raise RuntimeError('No admissible Newton step at requested H: '+str(history))
        else:raise RuntimeError('Cap Newton limit: '+str(history))
        e=self.edge;V,Vr,Vrr=[np.einsum('mj,mj->m',v[:,0,:],b)+e.lift[:,j,0]*H for j,v in enumerate([e.val,e.dr,e.drr])]
        out=dict(metric_sha256=self.metric_sha,radius=self.radius,background_slope=self.slope,orders=self.dis.orders.tolist(),
            slope=Vr[1:].tolist(),second=Vrr[1:].tolist(),mean_slope_perturbation=float(Vr[0]),
            mean_total_outward_slope=float(self.slope+Vr[0]),mean_second=float(Vrr[0]),height=H[1:].tolist(),
            projected_residual=norm,full_darboux_grid_max=float(abs(full).max()),history=history,
            min_horizontal_discriminant=float(fields[-1].min()),
            minimum_A=float((fields[2]*d.r*d.E/d.w).min()))
        if jacobian:
            k=self.inputs;A=d.jacobian(fields);B=d.jacobian(fields,boundary=True)[:,1:k+1]
            X=solve(A,-B);out['DN_linear_residual']=float(abs(A@X+B).max()/max(1e-200,abs(B).max()))
            X=X.reshape(self.modes+1,self.radial,k);direct=np.eye(self.modes+1)[:,1:k+1]
            ds=np.einsum('mj,mjh->mh',e.dr[:,0,:],X)+e.lift[:,1,0,None]*direct
            d2=np.einsum('mj,mjh->mh',e.drr[:,0,:],X)+e.lift[:,2,0,None]*direct
            out.update(slope_jacobian=ds[1:].tolist(),second_jacobian=d2[1:].tolist(),
                       mean_slope_jacobian=ds[0].tolist(),mean_second_jacobian=d2[0].tolist())
        self.b=b;self.H=H
        return out

def actual_port(port):
    meta=json.loads((port/'port.json').read_text())
    f=port/'cut-cartesian.npz'
    if not f.exists():f=port/'cartesian.npz'
    assert f.exists() and meta['cut_r']==R and meta['cut_w']==W and meta['signed_height_sign']==-1
    with np.load(f) as z:
        th=z['theta'];n=len(th);assert n>=2048 and np.allclose(th,2*np.pi*np.arange(n)/n,atol=1e-14,rtol=0)
        for key in ['X','Xr','Xt','Xrr','Xrt','Xtt']:assert z[key].shape==(n,3) and np.isfinite(z[key]).all()
        H,Hr,Hrr=[2*np.fft.rfft(-z[k][:,2])/n for k in ['X','Xr','Xrr']]
    vals=[v.real[2:49:2] for v in [H,Hr,Hrr]]
    for v,k in zip(vals,['H','Hr','Hrr']):assert np.max(abs(v-np.asarray(meta[k][:24])))<2e-14
    if 'cartesian_sha256' in meta:assert digest(f)==meta['cartesian_sha256']
    return vals,digest(f),meta

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['source','out']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--parent',type=Path);p.add_argument('--modes',type=int,default=48);p.add_argument('--radial',type=int,default=24)
    p.add_argument('--continuation',action='store_true');p.add_argument('--summary-input',action='store_true');o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    if o.summary_input:
        f=o.source/'summary.json';meta=json.loads(f.read_text())
        field=o.source/'state.npz';assert field.exists() and (o.source/'physical.npz').exists()
        h=np.asarray(meta['H']);assert h.shape==(10,) and np.isfinite(h).all()
        H=np.zeros(24);H[:10]=h;rhs=[];sha=digest(field)
        details=dict(source='actual finite M10 prefix native coordinates',summary_sha256=digest(f),physical_high_mode_readback=False)
    else:
        (H,*rhs),sha,meta=actual_port(o.source)
        details=dict(source='separately sampled physical Cartesian cut ring',physical_high_mode_readback=True)
    cap=RegularCapDN(modes=o.modes,radial=o.radial)
    if o.parent:cap.initialize(o.parent)
    start=cap.H[1:25].copy()
    for fraction in ([.25,.5,.75,1.] if o.continuation else [1.]):
        actual=start+fraction*(H-start) if fraction!=1 else H
        result=cap(actual,jacobian=(fraction==1));result.update(cut_source_sha256=sha,**details)
        checkpoint=o.out/('at-'+str(fraction)+'.npz');np.savez_compressed(checkpoint,b=cap.b,H=cap.H,metric=METRIC,cut=sha,scale=fraction)
        print(json.dumps(dict(fraction=fraction,projected_residual=result['projected_residual'],full_darboux=result['full_darboux_grid_max'],minimum_A=result['minimum_A'],field=digest(checkpoint))),flush=True)
    if rhs:
        result.update(max_slope_gap=float(np.max(abs(np.asarray(result['slope'][:24])-rhs[0]))),
            max_second_gap=float(np.max(abs(np.asarray(result['second'][:24])-rhs[1]))))
    field=o.out/'field.npz';np.savez_compressed(field,b=cap.b,H=cap.H,metric=METRIC,cut=sha,scale=1.)
    result['field_sha256']=digest(field);write(o.out/'port-response.json',result)
    print(json.dumps({k:result[k] for k in ['metric_sha256','cut_source_sha256','field_sha256','history','projected_residual','full_darboux_grid_max','DN_linear_residual','minimum_A','mean_total_outward_slope','physical_high_mode_readback']}
          |dict(first_four_slope=result['slope'][:4],first_four_second=result['second'][:4],DN_first4x4=np.asarray(result['slope_jacobian'])[:4,:4].tolist(),
                max_slope_gap=result.get('max_slope_gap'),max_second_gap=result.get('max_second_gap'))))
if __name__=='__main__':main()

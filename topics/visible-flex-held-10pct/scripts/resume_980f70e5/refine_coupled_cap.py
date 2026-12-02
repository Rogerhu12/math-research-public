"""Construct a finite polar cap, including an exact flat disk and a common two-jet at the shoulder."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,CubicHermiteSpline
from cartesian_band_domain import read,sha
from affine_macro_cartan import field_data
from readback_closed_step import cap_base,coeff_field
from refine_coupled_shoulder import coefficients


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('trial','original','shoulder','field','geometry','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=128);a=p.parse_args()
    prior=read(a.trial.with_suffix('.json'));sh=read(a.shoulder.with_suffix('.json'))
    assert sha(a.trial)==prior['arrays'] and sha(a.field)==prior['base_field']==sh['field'] and sha(a.original)==prior['original_shoulder'] and sha(a.shoulder)==sh['arrays']
    f,_,_,allr,jets,means,_=field_data(a.field,a.geometry)
    with np.load(a.trial) as z:
        r=z['cap_r'];cj=z['cap_jets'];co=z['cap_odd'];ce=z['cap_even'];pole=z['pole_vertical'].item();rs=z['shoulder_atlas_rs'].item()
    with np.load(a.original) as z:rz=z['jets'][0,2*len(z['odd']),-1]
    with np.load(a.shoulder) as z:
        odd=z['odd'];even=np.r_[0,z['even']];end=z['jets'][:,:,-1]
        assert rs==z['radius_jets'][1,0,-1] and z['radius_jets'][2,0,-1]==0
    sel=allr>=r[0];assert np.array_equal(allr[sel],r)
    H=BPoly.from_derivatives(r,np.stack([np.asarray(v[sel]) for v in jets],axis=1))
    M=CubicHermiteSpline(r,means[0][sel],means[1][sel])
    t=np.linspace(0,np.pi/2,a.quarter+1);parts=[]
    for az in np.array_split(t,(len(t)+7)//8):
        out,_=cap_base(H,M,r,f['coefficients'],r,az,8,rz,rs)
        samples=[out[0],out[1],out[3]]
        for b in range(3):samples[b]+=coeff_field(cj[b],az,co,ce,True,0)
        samples[0][...,2]+=pole
        parts.append(np.stack(samples))
    base=np.concatenate(parts,axis=1)
    pole_height=float(np.trapezoid(base[0,:,0,2],t)/(t[-1]-t[0]))
    idx=np.searchsorted(r,4*r[0]);cut=r[idx];L=cut-r[0];n=idx+1;v=(r[:n]-r[0])/L
    B=v**3*(10-15*v+6*v*v);D=30*v*v*(1-v)**2/L;DD=60*v*(1-v)*(1-2*v)/L**2
    plane=np.zeros_like(base[:,:,:n]);plane[0,:,:,0]=np.cos(t[:,None])*r[:n];plane[0,:,:,1]=np.sin(t[:,None])*r[:n]
    plane[0,:,:,2]=pole_height;plane[1,:,:,0]=np.cos(t[:,None]);plane[1,:,:,1]=np.sin(t[:,None])
    diff=base[:,:,:n]-plane
    base[0,:,:n]=plane[0]+B[None,:,None]*diff[0]
    base[1,:,:n]=plane[1]+B[None,:,None]*diff[1]+D[None,:,None]*diff[0]
    base[2,:,:n]=plane[2]+B[None,:,None]*diff[2]+2*D[None,:,None]*diff[1]+DD[None,:,None]*diff[0]
    # Remove the large planar background before projecting the small nonaxisymmetric terms.
    base[0,:,:,0]-=r[None,:]*np.cos(t[:,None]);base[0,:,:,1]-=r[None,:]*np.sin(t[:,None]);base[0,:,:,2]-=pole_height
    base[1,:,:,0]-=np.cos(t[:,None]);base[1,:,:,1]-=np.sin(t[:,None])
    A=np.stack([coefficients(block,t,odd,even) for block in base])
    m=len(odd);iz=2*m
    A[0,0]+=r;A[0,m]+=r;A[0,iz]+=pole_height;A[1,0]+=1;A[1,m]+=1
    A[:,:,0]=0;A[0,0,0]=A[0,m,0]=r[0];A[0,iz,0]=pole_height;A[1,0,0]=A[1,m,0]=1
    before=A[:,:,-1].copy()
    for b in range(3):A[b,:,-1]=end[b]/rs**b
    raw=a.out.with_suffix('.npz');a.out.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(raw,knots=r,jets=A,odd=odd,even=even[1:],pole=pole_height,terminal_shoulder=end,rs=rs)
    result=dict(source=sha(Path(__file__)),arrays=sha(raw),field=sha(a.field),geometry=sha(a.geometry),base_trial=sha(a.trial),
                shoulder=sha(a.shoulder),fixed_metric=prior['same_global_metric'],fixed_profile=prior['same_fixed_profile'],
                disk_radius=r[0],blend_end=cut,material_rim=r[-1],pole_height=pole_height,quarter=a.quarter,
                endpoint_adjustment_l1=np.sum(abs(before-A[:,:,-1]),axis=1).tolist(),
                cap_endpoint='The terminal radial Hermite data are exactly the shoulder jets divided by the exact integer powers of rs. The stored binary terminal values are the working approximation.',
                scope='New finite polar cap with Euclidean disk below the first knot. The fixed physical metric is verified independently.')
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(result['arrays'],result['endpoint_adjustment_l1'])


if __name__=='__main__':main()

"""Compare every physical material-angle Cartesian jet of the actual coupled shoulder and polar disk."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from regular_cap_darboux import Discretization, METRIC, R, W, digest, write
from regular_cap_develop import stack, theta_derivative

def boundary(b,H,nr,na):
    m,n=b.shape;m-=1;x=np.linspace(0,1,nr);r=R*x;th=2*np.pi*np.arange(na)/na
    d=Discretization(x[1:]**2,np.ones(nr-1),m,n,8);ms=d.orders
    V,Vr,Vrr=[np.einsum('mij,mj->im',base,b)+d.lift[:,j,:].T*H for j,base in enumerate([d.val,d.dr,d.drr])]
    xy=np.empty(na,complex);xyr=xy.copy();xyrr=xy.copy();z=np.empty(na);zr=z.copy();zrr=z.copy()
    for j in range(0,na,64):
        idx=slice(j,min(j+64,na));co=np.cos(ms[:,None]*th[idx]);si=np.sin(ms[:,None]*th[idx])
        fr=d.w+Vr@co;frr=d.wp+Vrr@co;P=(-V*ms)@si/d.r;D=1-fr**2/d.E-P**2
        a=frr-d.w*d.wp*fr/d.E;speed=np.sqrt(d.E-fr**2)
        ar=-P*np.sqrt(d.E)*a/((d.E-fr**2)*np.sqrt(D))
        angle=th[idx]+cumulative_simpson(np.vstack([np.zeros_like(th[idx]),ar]),x=r,axis=0,initial=0.)
        e=np.exp(1j*angle);vr=np.vstack([np.ones_like(th[idx]),speed])*e
        xy[idx]=simpson(vr.real,x=r,axis=0)+1j*simpson(vr.imag,x=r,axis=0)
        xyr[idx]=vr[-1]
        xyrr[idx]=((d.w*d.wp-fr*frr)[-1]/speed[-1]+1j*speed[-1]*ar[-1])*e[-1]
        z[idx]=V[-1]@co;zr[idx]=fr[-1];zrr[idx]=frr[-1]
    der=lambda v,k:theta_derivative(v[None,:],k)[0]
    return dict(theta=th,X=stack(xy,z),Xr=stack(xyr,zr),Xt=stack(der(xy,1),der(z,1).real),
        Xrr=stack(xyrr,zrr),Xrt=stack(der(xyr,1),der(zr,1).real),Xtt=stack(der(xy,2),der(z,2).real))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['joint','port','out']:p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    p=args.port;j=args.joint;meta=json.loads((j/'summary.json').read_text());port=json.loads((p/'port.json').read_text())
    cap=j/'cap-field.npz'
    assert digest(j/'physical.npz')==port['source_quintic_sha256']==meta['quintic_sha256']
    assert digest(j/'state.npz')==port['source_state_sha256']==meta['raw_sha256']
    assert digest(j/'response.json')==meta['cap_response_sha256'] and meta['cap_metric_sha256']==METRIC
    assert digest(p/'cut-cartesian.npz')==port['cartesian_sha256']
    response=json.loads((j/'response.json').read_text())
    assert digest(cap)==response['cap_field_sha256']
    with np.load(cap) as z:
        b=z['b'];H=z['H'];assert z['cut'].item()==meta['quintic_sha256'] and z['metric'].item()==METRIC and z['scale'].item()==1.
    Hmeas=np.array(port['H']);count=min(len(Hmeas),len(H)-1);heightgap=float(abs(H[1:count+1]-Hmeas[:count]).max())
    assert heightgap<5e-13
    ring=boundary(b,H,1025,4096);prev=boundary(b,H,513,4096)
    jetkeys=['X','Xr','Xt','Xrr','Xrt','Xtt'];delta={k:float(np.max(np.linalg.norm(ring[k]-prev[k],axis=1))) for k in jetkeys}
    np.savez_compressed(args.out/'cap-rim4096.npz',**ring)
    with np.load(p/'cut-cartesian.npz') as z:
        actual={k:z[k].copy() for k in jetkeys}
        assert np.allclose(z['theta'],ring['theta'],rtol=0,atol=1e-14)
    xc=actual['X']-actual['X'].mean(axis=0);zc=ring['X']-ring['X'].mean(axis=0)
    U,S,V=np.linalg.svd(zc[:,:2].T@xc[:,:2]);Q=U@V
    rows={};diffs={}
    for k in jetkeys:
        Z=ring[k].copy();Z[:,:2]=Z[:,:2]@Q;Z[:,2]*=-1
        if k=='X':Z+=actual[k].mean(axis=0)-Z.mean(axis=0)
        diff=Z-actual[k];diffs[k]=diff;nv=np.linalg.norm(diff,axis=1);i=int(nv.argmax())
        f=2*np.fft.rfft(diff,axis=0)/4096
        rows[k]=dict(sup=float(nv[i]),theta=float(ring['theta'][i]),mean=diff.mean(axis=0).tolist(),
            component_sup=np.max(abs(diff),axis=0).tolist(),rms=float(np.mean(nv**2)**.5),
            height_even_spectrum=f[2:49:2,2].real.tolist(),height_remaining_l1=float(abs(f[49:,2]).sum()))
    np.savez_compressed(args.out/'physical-jet-differences.npz',**diffs)
    result=dict(metric_sha256=METRIC,prefix_sha256=meta['raw_sha256'],prefix_quintic_sha256=meta['quintic_sha256'],
        cut_sha256=port['cartesian_sha256'],cap_field_sha256=digest(cap),full_height_difference=heightgap,
        cap_ring_sha256=digest(args.out/'cap-rim4096.npz'),all_jet_difference_sha256=digest(args.out/'physical-jet-differences.npz'),
        radial_refinement_difference=delta,alignment_determinant=float(np.linalg.det(Q)),physical_rim_jet_differences=rows)
    write(args.out/'verified-join.json',result)
    print(json.dumps({k:v for k,v in result.items() if k!='physical_rim_jet_differences'}|dict(six_suprema={k:v['sup'] for k,v in rows.items()},six_means={k:v['mean'] for k,v in rows.items()})))
if __name__=='__main__':main()

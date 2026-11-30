"""Join the accepted microscopic annular cap to the frozen 73-state outer surface in physical material angles."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly

import reach10_m3_native_dn as dn
from reach10_m3_disk_fixed import SCRIPTS,make_model,restore_chart,metric
from reach10_m3_disk_seam import physical_prefix,compare
from reach10_m3_closed_one import prefix_arrays
from reach10_m3_join_disk import values

SOURCE={'annulus':'8e8ffab9998796f174248ac39d3e7fc293152f7f70b103aba6469d8d46f65e7d',
        'native':'69c0eec5206cd7b6dd3e74f3cd0ea30ada4c97f5c0d429cd675e746a6e08982a',
        'outer_DN':'ef358e1572aa870650ce7fca4eb7b80bf0ec2dbd8f365e30449abda93c50c0e2',
        'connector':'efd1eb8c266fbd4756d1a0a64df97e1d93623c831adccd8c7b305c682d0eb88f'}


def inputs(a):
    joint=dn.unique(a.joint,'run.json').parent;jr=dn.read(joint/'return.json');rec=dn.read(joint/'run.json')
    ini=dn.read(dn.unique(a.initial,'return.json'))
    bind=dn.read(dn.unique(a.cap,'bound-joint.json'))
    if (jr['finite_fixed_prefix_with_annulus_and_full_microtail'] is not True or jr['source']!=SOURCE
            or any(dn.hashfile(joint/k)!=v for k,v in jr['sha256'].items())
            or jr['final_H']!=bind['physical_H'] or SOURCE['annulus']!=bind['annular_field']
            or bind['physical_joint']!=dn.hashfile(joint/'return.json')
            or rec['frozen_profile']!=ini['frozen_profile'] or not rec['fixed_metric_refinement']
            or ini['reference_mean_nodes']!=1168 or jr['true_G']!=.0023908762500000004):
        raise ValueError('The two physical surfaces must share the accepted final true height and the frozen metric')
    f=dn.unique(a.cap,'outer-collar-jets-768.npz');root=f.parent
    report=dn.read(root/'response.json');row=next(v for v in report['rows'] if v['angles']==768)
    if (report['annulus']!=SOURCE['annulus'] or report['connector']!=SOURCE['connector']
            or row['outer_collar_sha256']!=dn.hashfile(f) or row['rim_sha']!=dn.hashfile(root/'actual-rim-768.npz')
            or row['field_sha']!=dn.hashfile(root/'complete-disk-768.npz') or row['physical_flat_cuff_radius']!=5e-8):
        raise ValueError('The complete cap and its positive width collar must have the same physical trajectory')
    with np.load(f,allow_pickle=False) as z:
        r,theta,original,coeff=[z[k].copy() for k in ('r','theta','cartesian_jets','coefficients')]
        if (str(z['rim_sha256'])!=row['rim_sha'] or str(z['annulus_field_sha256'])!=SOURCE['annulus']
                or str(z['connector_sha256'])!=SOURCE['connector'] or coeff.shape!=(3,33,385,3)
                or not np.array_equal(np.fft.rfft(original,axis=2)/768,coeff)
                or r[0]!=.28125 or r[-1]!=.3):
            raise ValueError('Unexpected Cartesian radial two-jet or Fourier convention')
    with np.load(root/'actual-rim-768.npz',allow_pickle=False) as z:
        cap={k:z[k].copy() for k in ('X','Xr','Xt','Xrr','Xrt','Xtt')}
    if any(not np.array_equal(original[j,-1],cap[k]) for j,k in enumerate(('X','Xr','Xrr'))):
        raise ValueError('Outer collar came from another development')
    return joint,jr,rec,ini,root,row,r,theta,coeff,cap


def frozen_model(a,joint,rec,ini):
    old=dn.unique(a.design,'regular-port.json').parent
    source=a.physics
    files={'source-topic':source/'multistage-source',
        'short-bridge':source/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile':old/'reach10-m3-profile.json','port':old/'regular-port.json','chart':joint/'resonant-reference-chart.json',
        'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    cmd=rec['command'];args=[v for k,p in files.items() for v in ('--'+k,str(p))]
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        args+=['--'+k,cmd[cmd.index('--'+k)+1]]
    base=make_model(args);frozen=rec['frozen_profile'];port=dn.read(joint/'micro-port.json')
    port['cut']=dict(port['cut'],_prefix_bridge=frozen['prefix_bridge']);port['_sha256']=dn.hashfile(joint/'micro-port.json')
    obj=type(base)(frozen,port,rec['gauge_q'],24,rec['angular'],True,rec['warp_reference'])
    restore_chart(obj,ini['frozen_chart'])
    sol=metric.load_physical(joint/'physical.npz');obj.initial(sol.p)
    return obj,sol


def run(a):
    a.out.mkdir()
    joint,jr,rec,ini,root,row,r,theta,c,raw=inputs(a);mod,sol=frozen_model(a,joint,rec,ini)
    pre,geo=physical_prefix(mod,sol,theta)
    flow,knots,C,z0=prefix_arrays(mod,sol,a.radial)
    pre['X'][:,2]+=z0
    _,comparison=compare(pre,raw,-1)
    R=np.array(comparison['rotation']);T=np.array(comparison['translation'])
    original_xy=T[:2].copy();T[:2]=0.
    raw_gaps={k:float(np.linalg.norm(pre[k]-(v@R.T+(T if k=='X' else 0)),axis=1).max()) for k,v in raw.items()}
    c=c@R.T;c[0,:,0]+=T
    # The real Nyquist cosine occurs once in the rFFT. Store one half in our
    # continuous two-sided convention c0 + 2 Re sum_{k=1}^384 c_k exp(i k theta).
    c[:,:,384]*=.5
    X,Xs,Xss=C;parity=[np.max(abs(X[0,:,2])),np.max(abs(Xs[0,:,:2])),np.max(abs(Xss[0,:,2]))]
    X[0,:,2]=0.;Xs[0,:,:2]=0.;Xss[0,:,2]=0.
    R0,W=.3,.04;E=1+W*W;rs=-1/np.sqrt(E);rss=7*W*W/(R0*E*E)
    if (abs(rs-geo['r_s'])>2e-10 or abs(rss-geo['r_ss'])>2e-9 or mod.bridge.sigma!=-1):
        raise ValueError('Mismatched common metric radial coordinate')
    target=np.zeros((3,385,3),complex)
    target[0,:161]=X[-1];target[1,:161]=Xs[-1]/rs
    target[2,:161]=(Xss[-1]-target[1,:161]*rss)/rs**2
    gap=target-c[:,-1]
    # One compact quintic joins the final boundary while preserving the entire
    # genuine radial 2-jet at the left. Adjacent cells share stored Hermite jets.
    zero=np.zeros_like(gap)
    adjust=BPoly.from_derivatives(r[[0,-1]],[zero,gap])
    for j in range(3):c[j,1:]+=adjust(r[1:],j)
    c[:,-1]=target
    X[-1]=target[0,:161];Xs[-1]=target[1,:161]*rs
    Xss[-1]=target[2,:161]*rs**2+target[1,:161]*rss
    prefile=a.out/'micro-shoulder.npz';collar=a.out/'joined-micro-collar.npz'
    np.savez_compressed(prefile,s=knots,position=X,first=Xs,second=Xss)
    np.savez_compressed(collar,r=r,position=c[0],first=c[1],second=c[2])
    from reach10_m3_micro_frames import frames
    mesh=frames(a.out,root,(knots,*C),(r,*c),R,T,row)
    out=dict(source=SOURCE,joint=dn.hashfile(joint/'return.json'),true_G=jr['true_G'],frozen_metric=rec['frozen_profile'],
       physical_raw=dn.hashfile(joint/'physical.npz'),prefix_sha=dn.hashfile(prefile),collar_sha=dn.hashfile(collar),
       true_cap_rim=row['rim_sha'],true_unmodified_collar=row['outer_collar_sha256'],unchanged_cap_inner_radius=float(r[0]),
       planar_center_fixed=[0.,0.],unused_fitted_horizontal_translation=original_xy.tolist(),
       rotation=R.tolist(),translation=T.tolist(),original_physical_six_jet_gaps=raw_gaps,
       raw_ring_to_polynomial_correction_fourier_l1=[float(2*abs(v).sum()) for v in gap],
       end_radial_jets=[rs,rss],equator_parity_adjustment=[float(v) for v in parity],
       prefix_mean_vertical_integral=z0,reference_mean_samples=1168,frames=mesh)
    dn.dump(a.out/'return.json',out)
    print(json.dumps({k:v for k,v in out.items() if k not in ('frozen_metric','frames')},default=float),flush=True)
    print(json.dumps(dict(frames=mesh)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','initial','design','physics','cap','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--radial',type=int,default=4096)
    run(p.parse_args())

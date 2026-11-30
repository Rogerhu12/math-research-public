"""Compare the six Cartesian jets of the actual threefold prefix and pole disk in their common polar coordinates."""
import argparse
import json
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_joint import HERE,SCRIPTS,METRIC_SHA
from resume_f9f458c8_newton import make_model
from audit_full_relative_metric import load_physical


def physical_prefix(model,sol,theta):
    flow=model.flow(sol.p[0]);s=sol.x[-1:]
    if abs(s[0]-flow.end)>2e-14:raise ValueError('The saved physical spline ends at another cut')
    Y,Yp,Ypp=(sol.sol(s,d) for d in range(3))
    B,B1,B2=flow.basis(len(theta))
    fr,sp,dW=flow.velocity_s(s,Y,Yp,B1,B2);g=fr['geo']
    # The reconstructed surface uses the same finite mean quadrature in both jets.
    _,M1,M2=flow.basis(1168)
    fm,_,dM=flow.velocity_s(s,Y,Yp,M1,M2)
    mu=np.mean(fm['V'][0,:,2]);mup=np.mean(dM[0,:,2])
    if (np.max(abs(g['theta'][0]-theta))>2e-15 or
            any(abs(g[k]).max()>1e-12 for k in ('v','vs','vp','rhop')) or abs(g['rho']-1).max()>1e-12):
        raise ValueError('Angular chart not the physical polar angle through order two')
    X=(g['pos']+model.q*flow.values(Y,B))[0].copy()
    Xs=(g['s1']+model.q*flow.values(Yp,B))[0].copy();Xs[:,2]+=mu
    Xss=(g['s2']+model.q*flow.values(Ypp,B))[0].copy();Xss[:,2]+=mup
    radius,r_s,r_ss=[float(a[0]) for a in flow.profile(s)]
    Xr=Xs/r_s
    if abs(radius-.3)>5e-14 or r_s>=0:raise ValueError('Different radial cut or orientation')
    return dict(X=X,Xr=Xr,Xt=fr['d'][0],Xrr=(Xss-Xr*r_ss)/r_s**2,
                Xrt=sp[0]/r_s,Xtt=fr['dd'][0]),dict(radius=radius,r_s=r_s,r_ss=r_ss,mean=mu,mean_s=mup)


def compare(prefix,cap,sig):
    # The disk is developed with an arbitrary planar rigid frame and height origin.
    # Determine its single horizontal rotation and 3-D translation from positions.
    # Increasing material theta has the same positive horizontal orientation in both caps.
    z=lambda P:P[:,0]+1j*P[:,1]
    A=z(cap['X']);B=z(prefix['X'])
    ac=A-A.mean();bc=B-B.mean()
    winding=lambda v:float(np.sum(np.imag(v.conj()*np.roll(v,-1))))
    if min(winding(ac),winding(bc))<=0:raise ValueError('Changed polar winding')
    rot=np.vdot(ac,bc);rot/=abs(rot)
    rotate=np.array([[rot.real,-rot.imag,0.],[rot.imag,rot.real,0.],[0.,0.,sig]])
    T=np.mean(prefix['X']-cap['X']@rotate.T,axis=0)
    fields={};report={}
    for k,p in prefix.items():
        c=cap[k]@rotate.T+(T if k=='X' else 0.)
        d=p-c;S=np.fft.fft(d,axis=0)/len(p)
        if not np.isfinite(d).all():raise ValueError('Non-finite seam')
        fields['prefix_'+k]=p;fields['disk_'+k]=c;fields['gap_'+k]=d
        report[k]=dict(vector_max=float(np.linalg.norm(d,axis=1).max()),
            component_max=np.max(abs(d),axis=0).tolist(),
            component_fft_l1=np.sum(abs(S),axis=0).tolist(),
            rms=float(np.sqrt(np.mean(np.sum(d*d,axis=1)))))
    return fields,dict(rotation=rotate.tolist(),translation=T.tolist(),gaps=report)


def main(a):
    joint=dn.unique(a.joint,'run.json').parent
    cut=dn.unique(a.disk,'cut-six-jets.npz');dr=dn.read(cut.parent/'return.json')
    jr=dn.read(joint/'return.json');rec=dn.read(joint/'run.json')
    if (not jr['finite_prefix_and_disk_BC_pass'] or jr['height']!=dr['accepted_H']
            or dr['metric_sha256']!=METRIC_SHA or dn.hashfile(cut)!=dr['ring_sha256']
            or dr['field_sha256']!='dda92f5fe2e040a8b315e19b67edb8f1c06408f13eb6e89a1e15c0b2665df22e'
            or dn.hashfile(joint/rec['tail_seam']['tail_record'])!=dr['packet_sha256']
            or dn.hashfile(joint/'physical.npz')!='799e7ba310da6457f76121a2322c8dbb0e0c994474b9b5ca12219c832a2c13c9'
            or any(dn.hashfile(joint/k)!=v for k,v in jr['sha256'].items())):
        raise ValueError('The two source surfaces have different matched heights or fields')
    src=a.physics
    cfg={'source-topic':src/'multistage-source',
         'short-bridge':src/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
         'profile':joint/'reach10-m3-profile.json','port':joint/'regular-port.json','chart':joint/'resonant-reference-chart.json',
         'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    opt=[v for k,x in cfg.items() for v in ('--'+k,str(x))];cmd=rec['command']
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        opt+=['--'+k,cmd[cmd.index('--'+k)+1]]
    model=make_model(opt);sol=load_physical(joint/'physical.npz');model.initial(sol.p)
    with np.load(cut) as z:
        theta=z['theta'].copy();cap={k:z[k].copy() for k in ('X','Xr','Xt','Xrr','Xrt','Xtt')}
    pre,geometry=physical_prefix(model,sol,theta)
    sigma=model.bridge.sigma;jets=rec['tail_seam']['tail_jets'];E=jets['E']
    if (sigma!=-1 or abs(geometry['r_s']-sigma/np.sqrt(E))>2e-10
            or abs(geometry['r_ss']+jets['Ep']/(2*E*E))>2e-9):
        raise ValueError('Cut radial jets differ between the two metrics')
    fields,comparison=compare(pre,cap,sigma)
    a.out.mkdir()
    dest=a.out/'both-cartesian-two-jets.npz'
    np.savez_compressed(dest,theta=theta,**fields)
    result=dict(G=jr['G'],delta=jr['frozen_profile']['delta'],prefix_sha256=sol.source_sha256,
        cap_sha256=dr['field_sha256'],ring_sha256=dr['ring_sha256'],output_sha256=dn.hashfile(dest),
        angular=len(theta),prefix_mean_nodes=1168,scope='Sampled two-jets after one rigid motion; no exact C2 gluing claim',
        geometry=geometry,**comparison)
    dn.dump(a.out/'return.json',result);print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('joint','disk','physics','out'):p.add_argument('--'+n,type=Path,required=True)
    main(p.parse_args())

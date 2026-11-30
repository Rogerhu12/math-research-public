"""Read actual completed design gates and measure the strongest admitted prefix's curvature and diameter."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist

import reach10_m3_native_dn as dn
from reach10_m3_disk_joint import SCRIPTS
from reach10_m3_closed_one import prefix_arrays, audit, rings, make_model, load_physical


def main(a):
    a.out.mkdir();rows=[];passed=[]
    for folder in a.joints:
        joint=dn.unique(folder,'run.json').parent
        rr=dn.read(joint/'return.json');rec=dn.read(joint/'run.json');raw=rec['raw_return'];seam=rec['tail_seam']
        if (any(dn.hashfile(joint/k)!=v for k,v in rr['sha256'].items())
                or dn.hashfile(joint/'physical.npz')!=rec['physical_sha256']
                or dn.hashfile(joint/raw['file'])!=raw['sha256']):
            raise ValueError('The actual joint return has incomplete source fields')
        row=dict(archive=folder.name,finite_prefix_and_disk=rr['finite_prefix_and_disk_BC_pass'],
            G=rr['G'],calculated_G=raw['core_summary']['gauge_current'],delta=rr['frozen_profile']['delta'],
            actual_RMS=raw['rms'],raw_nodes=raw.get('nodes'),raw_status=raw['status'],original_BC=rec['actual_outer_checks'][-1]['actual_bc'],
            prefix_metric=rec['prefix_audit']['metric_l1'],physical_BC=rec['prefix_audit']['physical_bc_max'],
            cut_nonmean_slope=seam['nonmean_first_mismatch'],disk_full_Darboux=rr['cap_audit']['full_Darboux'],
            disk_high_slope=rr['cap_audit']['high_slope'],physical_cut_H3=rr['height'][0],
            raw_sha256=raw['sha256'],field_sha256=rec['physical_sha256'],
            packet_sha256=dn.hashfile(joint/seam['tail_record']))
        rows.append(row);print(json.dumps(dict(event='returned_full_joint',**row)),flush=True)
        if row['finite_prefix_and_disk']:passed.append((row['G'],joint,rec))
    dn.dump(a.out/'actual-joints.json',rows)
    if not passed:raise ValueError('No genuine design acceptance among the supplied packets')
    G,joint,rec=max(passed,key=lambda x:x[0]);src=a.physics
    cfg={'source-topic':src/'multistage-source',
         'short-bridge':src/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
         'profile':joint/'reach10-m3-profile.json','port':joint/'regular-port.json','chart':joint/'resonant-reference-chart.json',
         'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    opts=[v for k,x in cfg.items() for v in ('--'+k,str(x))];cmd=rec['command']
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        opts+=['--'+k,cmd[cmd.index('--'+k)+1]]
    model=make_model(opts);sol=load_physical(joint/'physical.npz');model.initial(sol.p)
    if model._core.summary()['gauge_current']!=G:raise ValueError('Wrong realized equator')
    co=np.asarray(model._core.coefficients);freq=3*np.arange(1,len(co)+1)
    th=np.arange(16384)*2*np.pi/16384;rho=1+(co*(1-freq**2))@np.cos(np.outer(freq,th))
    d=np.array([1,1,-1]);reports=[]
    for resolution in (768,1536):
        flow,s,C,z=prefix_arrays(model,sol,resolution)
        pre=(s,*C);auditrow=audit(pre,lambda x:(1.,float(flow.profile(np.array([x]))[0][0])),384,[0,0],1)
        pts=rings(pre,np.linspace(s[0],s[-1],101),96).reshape(-1,3)
        pts=np.vstack([pts,pts*d]);hull=pts[ConvexHull(pts).vertices];maxdist=0.
        for start in range(0,len(hull),64):maxdist=max(maxdist,float(cdist(hull[start:start+64],hull).max()))
        report=dict(input_G=G,actual_nodes=len(s),cut_mean_height=z,sampled_prefix_diameter_lower=maxdist,
            actual_prefix=auditrow,sampled_core_rho_min=float(rho.min()),sampled_core_rho_max=float(rho.max()),
            necessary_reach_ratio_sample=1/(maxdist*auditrow['max_principal_curvature']),
            support_core_coefficients=co.tolist(),
            scope='Finite Fourier-quintic shoulder and its mirror. Cap, continuous uncertainty and nonlocal reach are not bounded.')
        reports.append(report);print(json.dumps(dict(event='sampled_large_prefix',**report)),flush=True)
    dn.dump(a.out/'measured-prefix.json',reports)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--joints',nargs='+',type=Path,required=True)
    for k in ('physics','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())

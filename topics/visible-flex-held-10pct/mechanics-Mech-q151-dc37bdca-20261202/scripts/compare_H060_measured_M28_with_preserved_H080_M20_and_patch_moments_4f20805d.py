"""Read preserved h=0.8/M20 and h=0.6/M28 arrays; estimate only comparable blocks.

No reference construction, material integrations, contact trials or new
equilibrium gate. The h=0.6 matrix is the measured reconstruction, not the
lost historical matrix. The patch bound uses only positive angular weights
and known low-harmonic moments; it does not require identical angular weights.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import math
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import eigh
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
IO=["scripts/contact_H080_neighbour_registered_coordinate_inputs_4f20805d.py",
    "275514a65ad04711b3a9e025c6cc21c9124acab07fe74a9571d9b1330c1d4db2"]
INPUT=["parameters/measure_H060_F51_original_paired_material_tiles_151_through_158_4f20805d.json",
       "8bc0028c5922187506d8e5af47fa56bac65b842ab414321423b833d66492ef43"]
OBS=["results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",
     "5162be1947c4e136f9b5fc3b5f352d9431eaa285a8d0e96da162b0e28c52e2cf"]
JETS=["results/source_receipts/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.json",
      "ee3f26878b9de6cbbc383847d74343018c3d5499f6b39d5609e6220f1b0c0379"]
check=io.require


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def archive(transport,row,folder):
    folder.mkdir(parents=True,exist_ok=True)
    path,_,_=transport.backup_file(io.spec(row),folder)
    path=Path(path)
    check(path.stat().st_size==row['archive_bytes'] and io.digest(path)==row['archive_sha256'],
          'Inconsistent original archive')
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())), 'Duplicate member')
    return path


def block(z,record,shape,expected):
    arrays=io.fields(z,record)
    selected=[v for v in arrays.values() if v.shape==tuple(shape) and v.dtype.str=='<f8']
    check(len(selected)==1 and np.all(np.isfinite(selected[0])) and raw(selected[0])==expected,
          'Unexpected matrix block')
    return selected[0]


def low_source(path,readback):
    h=readback['H0']
    a=readback['A']
    check(readback['A_H0_verified'] and a['verified'] and h['verified'] and
          a['shape']==[6,2967] and h['shape']==[2967,2967],'Different low chart')
    with ZipFile(path) as z:
        A=block(z,a['output'],a['shape'],a['actual_raw_sha256'])
        blocks=[block(z,b['output'],b['shape'],b['raw_sha256']) for b in h['copied_donor_blocks']]
        H=np.vstack(blocks)
    check(H.shape==(2967,2967) and raw(A)=='2e60a1c55a77b62acff1e46257c33f89f437964fea3900d8733e10c302195d6d'
          and raw(H)==h['raw_sha256']=='748229e48a9c0e6537552689b7c35c2dfa074fc8beed18bbfa16174db9847123',
          'Different signed M20 arrays')
    return A,H


def current_source(path,comp):
    refs=comp['blocks']
    check(len(refs)==33 and [r['offset'] for r in refs]==list(range(0,4119,128))
          and comp['raw']=='0067751b701ef1ccba58cf73867938b38f00f0f3e51ef7308880384e726cb16a' and
          comp['expected']=='2f45233884373a56529cc5150bdaffd98efe507b2cadf0c52b003c8c00d1a808'
          and not comp['matched'],'Different measured M28 row source')
    expected={r['actual']:r for r in refs}
    check(len(expected)==33,'Ambiguous raw material rows')
    found={}
    H=np.empty((4119,4119))
    with ZipFile(path) as z:
        # Both the pre-symmetrization sum and final matrix may be present.
        # Accept an array only by its full original raw digest. Never add the
        # pre-symmetrization sum or reconstruct any quadrature term.
        for info in z.infolist():
            if not info.filename.endswith('.npz') or not 0<info.file_size<5000000:
                continue
            b=z.read(info)
            with np.load(BytesIO(b),allow_pickle=False) as f:
                for key in f.files:
                    v=f[key]
                    if v.dtype.str!='<f8' or v.shape not in ((128,4119),(23,4119)):
                        continue
                    digest=raw(v)
                    if digest not in expected or digest in found:
                        continue
                    r=expected[digest]
                    check(list(v.shape)==r['shape'] and np.all(np.isfinite(v)),'Changed signed M28 block')
                    o=r['offset']
                    H[o:o+len(v)]=v
                    found[digest]=dict(offset=o,member=[info.filename,len(b),sha256(b).hexdigest()],
                                       key=key,raw=digest)
    check(set(found)==set(expected) and raw(H)==comp['raw'],'Missing signed complete M28 row set')
    return H,sorted(found.values(),key=lambda v:v['offset'])


def patch_bounds(A,data,obs):
    """Envelope high powers by nonnegative powers of 1-cos(theta)."""
    rows=data['upper_patch']['rows']
    a=obs['cap_angle_upper']
    check(len(rows)==16 and abs(data['cap_angle_upper']-a)<1e-14 and
          len(obs['rows'])==6 and all(0<r['theta']<=a for r in rows),
          'Different positive upper-patch support')
    xstar=2*math.sin(a/2)**2
    # For translations, each measured m=0 Cartesian entry is an integral
    # of the normalized zonal harmonic against one and the same probability.
    # Use the least of three independent numerical upper estimates.
    translation=A[:3,:72].reshape(3,24,3)
    m0=np.stack([translation[i,:,i] for i in range(3)])
    y00=1/math.sqrt(4*math.pi)
    check(np.max(np.abs(m0[:,0]-y00))<1e-11,'Unexpected normalization of the zonal projection')
    moments=[]
    for k in range(7):
        c=[(-1)**l*2**k*(2*l+1)*math.factorial(k)**2/
           (math.factorial(k-l)*math.factorial(k+l+1))*
           math.sqrt(4*math.pi/(2*l+1))/xstar**k for l in range(k+1)]
        value=[math.fsum(x*y for x,y in zip(c,z[:k+1])) for z in m0]
        err=[]
        for i,z in enumerate(m0):
            row=obs['rows'][i]
            cancellation=math.fsum(abs(x*y) for x,y in zip(c,z[:k+1]))
            # Numerical sensitivity budget, not an interval bound. Include
            # the signed low-order restriction discrepancy and an additional
            # absolute per-entry uncertainty for the harmonic moments.
            err.append(math.hypot(*c)*row['old_low_absolute_upper']+
                       1e-11*sum(map(abs,c))+16*np.finfo(float).eps*cancellation)
        check(all(-u<=v<=1+u for u,v in zip(err,value)),'Moment inconsistent with its positive support')
        high=min([1.]+[v+u for v,u in zip(value,err)]) if k else 1.
        bounds={}
        for key in ('m21_24','m25_28','m21_28'):
            coefficient=max(r[key]/(2*math.sin(r['theta']/2)**2/xstar)**k for r in rows)
            bounds[key]=dict(coefficient=coefficient,estimate=coefficient*high*(1+1e-10))
        moments.append(dict(k=k,average=value,sensitivity=err,high=high,bounds=bounds))
    best={}
    for key in bounds:
        row=min(moments,key=lambda r:r['bounds'][key]['estimate'])
        best[key]=dict(power=row['k'],norm=row['bounds'][key]['estimate'])
    updated=[]
    for i,r in enumerate(obs['rows']):
        multiplier=1. if i<3 else obs['source_lever']['rotation_lever_upper_mm'][i-3]
        d=r['old_low_absolute_upper']+r['current_high_norm']+best['m21_28']['norm']*multiplier
        updated.append(2*math.sin(.5*math.asin(d/r['current_norm'])))
    return dict(moments=moments,best=best,rows=updated,norm=math.hypot(*updated),
                inputs='old M20 zeroth-order angular coefficients, positive upper-patch support',
                original_weights_recovered=False,stationarity=None)


def extreme(H,lo=True):
    i=0 if lo else H.shape[0]-1
    ev,u=eigh(H,subset_by_index=(i,i),driver='evr',check_finite=True)
    vector=u[:,0]
    v=float(ev[0])
    k=float(np.linalg.norm(H,np.inf))
    r=float(np.linalg.norm(H@vector-v*vector))
    return dict(eigenvalue=v,residual_l2=r,norm_inf=k,
                empirical_sensitivity=r+8*len(H)*np.finfo(float).eps*k)



def free_six_control_observation(A,H6,H8):
    """Only the free six-control tangent, never the smaller synchronous space."""
    from scipy.linalg import qr
    B=A/np.linalg.norm(A,axis=1)[:,None]
    check(B.shape==(6,2967) and np.linalg.matrix_rank(B)==6,'Missing free-patch control')
    Q,_=qr(B.T,mode='full')
    Z=Q[:,6:].copy()
    check(Z.shape==(2967,2961),'Unexpected projected dimension')
    g=Z.T@Z
    g.flat[::2962]-=1
    info=dict(six_row_sha256=raw(A),dimension=2961,sync_yaw_added=False,
              row_residual=float(np.linalg.norm(B@Z)),gram_defect=float(np.linalg.norm(g)))
    check(info['row_residual']<1e-10 and info['gram_defect']<1e-9,'Unstable six-row null space')
    ab=np.abs(Z)
    data=[]
    projected=[]
    for h,H in ((.6,H6),(.8,H8)):
        used=Z.T@(H@Z)
        K=(used+used.T)/2
        result=extreme(K)
        envelope=float(np.max(ab.T@(np.abs(H)@ab.sum(axis=1))))
        u=np.finfo(float).eps/2
        gam=2967*u/(1-2967*u)
        rounding=(2*gam+gam**2+2*u)*envelope
        data.append(dict(h=h,measured_min=result,projection_roundoff=rounding,
                         estimated_low=result['eigenvalue']-rounding-result['empirical_sensitivity']))
        projected.append(K)
    info['records']=data
    # These two eigenvalue comparisons concern the two *supplied* arrays only.
    # They cannot certify the Hermite/geometry inputs of the missing M28 matrix.
    if all(row['estimated_low']>0 for row in data):
        ratios=[]
        for index in (0,2960):
            e,v=eigh(*projected,subset_by_index=(index,index),driver='gvx')
            vector=v[:,0]
            residual=projected[0]@vector-e[0]*(projected[1]@vector)
            ratios.append(dict(index=index,ratio=float(e[0]),residual_l2=float(np.linalg.norm(residual))))
        info['extreme_natural_energy_ratios']=ratios
    return info


def observe(A,H6,H8,jets):
    check(np.array_equal(H6,H6.T) and np.array_equal(H8,H8.T),'Different symmetrization')
    indices=np.r_[np.arange(2952),np.arange(4104,4119)]
    current=H6[np.ix_(indices,indices)]
    low=current[:2952,:2952]
    old=H8[:2952,:2952]
    # Exact rational thickness multipliers of the mathematical model.
    c=27/64
    d=3/4
    checks=[]
    for n in (2952,2967):
        p=current[:n,:n]
        q=H8[:n,:n]
        left=p-c*q
        right=d*q-p
        trace6,trace8=float(np.trace(p)),float(np.trace(q))
        checks.append(dict(dimension=n,raw6=raw(p),raw8=raw(q),
                 trace6=trace6,trace8=trace8,trace_ratio=trace6/trace8,
                 min_H6_minus_27_over_64_H8=extreme(left),
                 min_3_over_4_H8_minus_H6=extreme(right),
                 normalized_frobenius_lower=float(np.linalg.norm(left)/np.linalg.norm(q)),
                 normalized_frobenius_upper=float(np.linalg.norm(right)/np.linalg.norm(q))))
    high=[]
    for lo,hi in ((21,24),(25,28),(21,28)):
        ids=slice(24*3*(2*lo-1),24*3*(2*hi+1))
        block=H6[ids,ids]
        cv=max(max(r['first'],r['repeat']) for r in jets['result'] if r['lo']==lo and r['hi']==hi)
        cv=math.ceil(cv*1000)/1000
        tr=float(np.trace(block))
        high.append(dict(first_m=lo,last_m=hi,column_slice=[ids.start,ids.stop],
             measured_reconstruction_trace=tr,measured_largest=extreme(block,False),
             measured_ratio_to_low=tr/float(np.trace(low)),
             jet_envelope=cv,conditional_trace_from_current=cv*float(np.trace(low)),
             conditional_trace_from_H080=cv*d*float(np.trace(old))))
    return dict(comparisons=checks,high=high,free_six=free_six_control_observation(A,current,H8),
                low_indices_M28=[0,2952],extra_indices_M28=[4104,4119],
                high_blocks_from_measured_reconstruction_only=True,
                note='Common-reference comparison only. Zero modes are allowed. No inference of historical identity.')


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    check(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
          p['inputs']==INPUT and p['observations']==OBS and p['envelopes']==JETS and
          p['reader']==IO and io.module(IO) is io and p['case']==os.environ['CASE'],
          'Different signed request')
    cfg=io.doc(INPUT)
    io.FIXED={row['path']:row for row in cfg['fixed_sources']}
    io.CACHE=a.grid_dir/'historical'
    obs=io.doc(OBS)
    data=io.doc(JETS)
    check(obs['archive_read_complete'] and obs['physical']==cfg['continued']['plan'] and
          obs['original_archive']==cfg['continued']['archive'] and
          data['jets']['rings']==168 and data['jets']['radial_orders']==24 and
          data['jets']['low_m']==[0,20] and data['new_physical_integrations']==0,
          'Different completed 615 sources')
    delivery=io.module(cfg['transport'])
    m20=cfg['M20_archive']
    m28=cfg['completed_natural_stage']['archive']
    low=io.doc(cfg['copied_M20'])
    check([m20['archive_id'],m28['archive_id']]==[16265353627,16307489998],
          'Unexpected original archives')
    common=dict(schema=p['schema'],request=ref,
        execution=dict(case=p['case'],run_id=int(os.environ['GITHUB_RUN_ID']),
                       attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),source_commit=os.environ['GITHUB_SHA']),
        original_M20=m20,observed_M28=m28,original_M20_receipt=cfg['copied_M20'],
        original_M28_H0_recovered=False,original_4113_column_force_upper=None,
        stationarity_decision=None,new_material_integrations=0,new_accepted_steps=0)
    A,H8=low_source(archive(delivery,m20,a.grid_dir/'low'),low)
    pose=patch_bounds(A,data,obs['angular_pose_evidence']['observed'])
    io.save(a.out/'H060_low_moments_on_original_M20.json',dict(common,pose=pose))
    H6,blocks=current_source(archive(delivery,m28,a.grid_dir/'current'),
                             obs['natural_matrix_comparison']['observed'])
    info=observe(A,H6,H8,data['jets'])
    io.save(a.out/'H060_observed_common_M20_and_high_harmonic_budget.json',
            dict(common,comparison=info,blocks=blocks))


if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        arg.add_argument('--'+name,type=Path,required=True)
    arg.add_argument('--plan-sha256',required=True)
    args=arg.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        run(args)
    except Exception as error:
        import traceback
        io.save(args.out/'H060_common_reference_observation_stop.json',
                dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-3600:]))
        raise

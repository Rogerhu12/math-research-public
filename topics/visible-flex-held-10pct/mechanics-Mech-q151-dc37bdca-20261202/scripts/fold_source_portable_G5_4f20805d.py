"""Continue the signed K25 90-degree G3 center on G5 after verifying portable native geometry."""
import argparse
import gc
import hashlib
import json
import os
import platform
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import scipy
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_returned_continuations_4f20805d as returned
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as checkpoint
from q151_ritz import D,DC,L,R

require=fold.require


def signature(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def independent_native_rule(grid):
    """Closed-form four-point Gauss rule on native panels, with original two join locations."""
    e=np.finfo(float).eps
    v=np.sqrt(6./5.)
    outer,inner=np.sqrt((3.+2.*v)/7.),np.sqrt((3.-2.*v)/7.)
    z=np.array([-outer,-inner,inner,outer])
    weights=(18.+np.array([-1.,1.,1.,-1.])*np.sqrt(30.))/36.
    qs,ws,sides=[],[],[]
    for side in (1,-1):
        for radius,n,extra in ((L,64,(L+DC-.1*D,L+DC-.15*D)),(R,11,())):
            ends=np.unique(np.r_[np.linspace(0.,radius,n+1),[x for x in extra if 0.<x<radius]])
            widths=np.diff(ends)[:,None]
            axis=(ends[:-1,None]+.5*widths*(1.+z)).ravel()
            qs.extend(axis)
            ws.extend((.5*widths*weights).ravel())
            sides.extend(np.full(len(axis),side))
    result=dict(q_max_abs=float(np.max(abs(grid.q-np.asarray(qs)))),
                w_max_abs=float(np.max(abs(grid.w-np.asarray(ws)))),
                side_equal=bool(np.array_equal(grid.side,sides)),
                nominal_angular_max_abs=float(np.max(abs(grid.u-np.arange(128)*(2*np.pi/128)))))
    require(result['q_max_abs']<=64*e*max(1.,L) and result['w_max_abs']<=64*e and result['side_equal']
            and result['nominal_angular_max_abs']<=64*e,'Regenerated native grid disagrees with the closed native rule')
    return result


def original(a,tmp):
    name='states/'+returned.PARENT+'.npz'
    folder,proof=spectra.fetch_members(a,returned.FOLD,['progress.json',name],tmp)
    require(proof['receipt_sha256']=='1a396710fde2401afe338cc6f9ec29d5eb8e6b93c7bbb9616ecdadef13eb4ee8'
            and proof['members']['progress.json']=='fbfd1318949968064329a4db26a8e1b9abd3669825e15227e7ab23582dba12a2',
            'Unexpected numerical G3 producer or progress')
    pointer=json.loads((folder/'progress.json').read_bytes())
    x,m,e=checkpoint.load_state(folder/name,returned.PARENT,fold.SCHEMA,a.plan_sha)
    require(pointer['checkpoint_file']==name and pointer['checkpoint_sha256']==returned.PARENT
            and m['x_sha256']==pointer['x_sha256']=='4d6d60b56e05ae36652b84e134d6a087d7579de1b2cd80b9ea2d0e5142334316'
            and m['K']==25 and m['order']==3 and m['M']==5 and m['angle_deg']==90 and m['mode']=='fold',
            'Wrong signed fold or missing fixed-space controls')
    fold.trusted_parent(m)
    return folder/name,x,m,e,proof


def read_fixed_g3(model,solver,plan,x,m):
    fold.wall(model,m['h_mm'])
    rule=radial.RadialRule(model._geom,3,128,16)
    old_axes=m['axes']
    require(rule.meta['original_shoulder_knots_sha256']==old_axes['original_shoulder_knots_sha256']
            and rule.meta['u_sha256']==old_axes['u_sha256'] and rule.meta['order']==old_axes['order']==3
            and rule.meta['nt']==old_axes['nt']==128
            and all(rule.meta['axes'][k]['panels']==old_axes['axes'][k]['panels'] and
                    rule.meta['axes'][k]['edges_sha256']==old_axes['axes'][k]['edges_sha256']
                    for k in ('cap','shoulder')),'Different material source spans or G3 sampling')
    q=radial.SplitQuadrature(model,rule,False)
    observed,g,_=q.evaluate(x)
    off,rows,_,_,_,lift,Dfix,_=solver.control(plan['angle_deg'],True)
    p=Dfix.T@g
    rec=m['latest_observation']
    keys={'total_J':'energy_J','membrane_J':'membrane_J','bending_J':'bending_J',
          'quadrature_mid_abs':'mid_abs','quadrature_exterior_abs':'exterior_abs',
          'quadrature_interior_abs':'interior_abs','min_area_ratio':'min_area_ratio'}
    differences={old:dict(previous=rec[old],current=observed[new],
                         absolute_difference=abs(rec[old]-observed[new]))
                 for new,old in keys.items()}
    require(all(r['absolute_difference']<=1e-7*max(abs(r['previous']),1e-12)
                for r in differences.values()),'Stored G3 energy, strain or area witness disagrees')
    active={'force_N':float(lift[:,0]@g),'projected_inf':float(max(abs(p))),
            'projected_l2':float(np.linalg.norm(p)),
            'registration_min_eigen_mm2':float(model.strains(x)['registration_min_eigen_mm2'])}
    limits={'force_N':1e-9,'projected_inf':1e-9,'projected_l2':1e-9,
            'registration_min_eigen_mm2':1e-9*abs(rec['registration_min_eigen_mm2'])}
    for key,value in active.items():
        differences[key]=dict(previous=rec[key],current=value,absolute_difference=abs(value-rec[key]),limit=limits[key])
        require(np.isfinite(value) and abs(value-rec[key])<=limits[key],key+' differs on the original G3 field')
    require(max(abs(off+rows@x-rec['actual_C_S_mm']))<=1e-9 and active['projected_inf']<=m['solver_tolerances']['inner']
            and abs(active['force_N'])<=m['solver_tolerances']['force'] and active['registration_min_eigen_mm2']>0,
            'The signed field no longer satisfies the original G3 first-order controls')
    return dict(previous_rule=old_axes,current_rule=rule.meta,quantities=differences,
                recomputed_Hessian=False,reoptimized=False,same_coefficient_sha256=radial.digest(x))


def portable(a,plan,origin,x,m,evidence,proof):
    sources=fold.source_id(a,plan)
    require(sources==m['source_sha256'],'Pinned shell or split integration operator differs')
    model=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    raw=checkpoint.grid_identity(model)
    old=m['native_grid']
    require(set(raw)==set(old) and len(raw)==13 and all(raw[k]['shape']==old[k]['shape']
            and raw[k]['dtype']==old[k]['dtype'] for k in old),'Native buffer dimensions or types differ')
    report=dict(schema='q151-portable-fold-G3-native-grid-v1',original_producer=proof,
        previous_state_sha256=returned.PARENT,previous_x_sha256=radial.digest(x),old_native_grid=old,
        current_native_grid=raw,old_grid_manifest_sha256=signature(old),current_grid_manifest_sha256=signature(raw),
        differing_array_hashes=[k for k in sorted(raw) if raw[k]!=old[k]],
        runtime=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,platform=platform.platform(),
                     hosted_image=os.environ.get('ImageVersion'),runner_arch=os.environ.get('RUNNER_ARCH')),
        original_grid_payloads_available=False,original_source_sha256=sources,original_material_sha256=plan['material'],
        fixed_G3_field_reoptimized=False,source_G5_blocks_completed_before_migration=0,status='checking')
    target=a.out/'native_grid_transfer.json'
    checkpoint.atomic_json(target,report)
    if raw==old:
        report.update(status='exact_signed_original_grid',continued_state_sha256=returned.PARENT)
        checkpoint.atomic_json(target,report)
        return origin,returned.PARENT
    require(raw['side']==old['side'] and raw['u']==old['u'],'Native hemisphere or material angle array changed')
    report['closed_form_native_axes']=independent_native_rule(model.grid)
    require(len(model.enrichment)==15 and abs(model.natural_C-m['natural_C_mm'])<=1e-10
            and abs(model.natural_C-plan['C0_mm'])<=1e-10,'Different seed normalization')
    fold.wall(model,plan['seed_h_mm'])
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,rows,_,_,_,_,_,_=solver.control(plan['angle_deg'],True)
    # Only the byte-equality test is staged here. Every remaining original
    # geometric field, control, registration and metric comparison is executed.
    representation=dict(m,native_grid=raw)
    witness=checkpoint.check_parent(model,x,off,rows,evidence,representation,raw)
    witness.pop('native_grid_raw_equal')
    witness['gauge_rows_relative']=checkpoint.max_relative(model.gauge,evidence['gauge'])
    witness['ring_q_max_abs']=float(max(abs(model.grid.q[model.rings]-np.asarray(m['original_ring_q']))))
    witness['natural_C_difference_mm']=float(model.natural_C-m['natural_C_mm'])
    witness['gauge_inf']=float(max(abs(model.gauge@x)))
    witness['control_error_mm']=float(max(abs(off+rows@x-[m['C_mm'],0.])))
    require(witness['gauge_rows_relative']<=1e-9 and witness['ring_q_max_abs']<=1e-13
            and witness['gauge_inf']<=1e-8 and witness['control_error_mm']<=1e-8,
            'Complete gauge rows, physical rings or two prescribed amplitudes differ')
    report['stored_numerical_witnesses']=witness
    checkpoint.atomic_json(target,report)
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    report['fixed_G3_replay']=read_fixed_g3(model,solver,plan,x,m)
    representation.update(portable_transfer=dict(protocol=report['schema'],source_state_sha256=returned.PARENT,
       original_native_grid=old,original_grid_manifest_sha256=signature(old),current_grid_manifest_sha256=signature(raw),
       old_unequal_array_hashes=report['differing_array_hashes'],coefficient_payload_unchanged=True,
       original_second_variation_not_recomputed=True))
    path=checkpoint.save_state(a.out/'portable_G3',x,representation,evidence)
    checksum=radial.sha(path)
    restored,metadata,_=checkpoint.load_state(path,checksum,fold.SCHEMA,a.plan_sha)
    fold.trusted_parent(metadata)
    require(np.array_equal(restored,x) and metadata['native_grid']==raw,'Portable payload changed the original field')
    report.update(status='fingerprints_and_stored_physical_witnesses_accepted',continued_state_sha256=checksum,
                  current_G3_field_sha256=radial.digest(restored))
    checkpoint.atomic_json(target,report)
    return path,checksum


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--minutes',type=float,default=245.)
    a=parser.parse_args()
    if not np.isfinite(a.minutes) or a.minutes<=0:
        parser.error('Positive finite budget required')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    a.angle,a.K,a.order,a.mode=90,25,5,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps=a.inner_steps=8
    name,a.plan_sha=fold.PLANS[a.angle]
    planpath=a.base/'parameters'/name
    require(radial.sha(planpath)==a.plan_sha,'Wrong fold source plan')
    plan=json.loads(planpath.read_bytes())
    fold.verify_one_ulp_replay()
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            tmp=Path(temp)
            a.fresh_native_grid=tmp/'fresh-native'
            a.fresh_native_grid.mkdir()
            origin,x,m,evidence,proof=original(a,tmp)
            a.from_state,a.from_sha=portable(a,plan,origin,x,m,evidence,proof)
            del x,evidence
            gc.collect()
            fold.run(a,plan)
    except TimeoutError as failure:
        checkpoint.atomic_json(a.out/'incomplete.json',dict(status='time_budget',message=str(failure)))
    except Exception as failure:
        checkpoint.atomic_json(a.out/'incomplete.json',dict(status='incomplete',exception=type(failure).__name__,message=str(failure)))
        raise
    finally:
        fold.save_block_manifest(a.out)


if __name__=='__main__':
    main()

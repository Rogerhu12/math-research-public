"""Compare the original held states at start, 360 degrees and final zero for all 16 H150 cycles."""
import argparse
from copy import copy
import gzip
import json
import os
from pathlib import Path
import sys
import tempfile
import subprocess
from zipfile import ZipFile
import traceback

for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.spatial.transform import Rotation
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def actual(spec,store):
    run,pack=archive(spec['r'],store)
    hashes=spec['h']
    check(all(run['outputs'][k]['sha256']==v for k,v in hashes.items()),'Wrong signed native members')
    with pack as z:
        doc=json.loads(member(z,run,'cycle.json'));allx=raw_arrays(z,run,'states.npz')
        audit=json.loads(gzip.decompress(member(z,run,'readback.json.gz')))
    check(doc==json.loads(allx['metadata'].item()) and allx['x'].shape==(145,627) and allx['d'].shape==(145,2) and
          audit['cycle_sha256']==hashes['cycle.json'] and audit['state_archive_sha256']==hashes['states.npz'],
          'Native history, raw payloads and readback do not share a single owner')
    p=doc['parameters']
    check([p['h'],p['gap'],p['end']]==spec['fixture'] and
          (p['nr'],p['nt'],p['K'],p['M'],p['radius'],p['contact_radial'],p['contact_angular'],p['penalty'],
           p['finger_stiffness'],p['gtol'])==(16,128,12,8,10.,48,1536,128.,1.,2.e-5),
          'Different native shell or finger model')
    states={}
    for i,theta in ((0,0.),(72,360.),(144,0.)):
        row=doc['states'][i];x=allx['x'][i].copy();d=allx['d'][i].copy()
        ref,=[q for q in audit['records'] if q['group']=='loaded' and q['index']==i]
        check(row['theta_deg']==theta and allx['theta_deg'][i]==theta and raw(x)==ref['coefficient_raw_sha256']
              and np.array_equal(d,ref['finger_travel_mm']) and np.array_equal(d,[f['center_travel_mm'] for f in row['fingers']])
              and (p['gap']=='compliant' or np.array_equal(d,np.zeros(2))),'Different native endpoint')
        states[i]=dict(row=row,x=x,d=d)
    return doc,states


def proper_fit(a,b,weights):
    weights=weights/weights.sum()
    ca=np.einsum('ru,ruc->c',weights,a);cb=np.einsum('ru,ruc->c',weights,b)
    pa=a-ca;pb=b-cb
    left,sing,right=np.linalg.svd(np.einsum('ru,ruc,rud->cd',weights,pa,pb))
    parity=1. if np.linalg.det(left@right)>0 else -1.
    rotation=(left*np.array([1.,1.,parity]))@right
    if np.array_equal(a,b):rotation=np.eye(3)
    registered=pa@rotation-pb
    return dict(centroid_difference_mm=(cb-ca).tolist(),rotation_vector_deg=Rotation.from_matrix(rotation.T).as_rotvec(degrees=True).tolist(),
                proper_rotation_determinant=float(np.linalg.det(rotation)),cross_moment_singular_values_mm2=sing.tolist(),
                aligned_rms_residual_mm=float(np.sqrt(np.einsum('ru,ruc,ruc->',weights,registered,registered))))


def compare_pair(sh,a,b,indices,geometry):
    x1,x2=a['x'],b['x'];d1,d2=a['d'],b['d'];v=sh.basis.apply(x2-x1)
    norms=np.linalg.norm(v,axis=-1);wt=sh.weights/sh.area;peak=np.unravel_index(np.argmax(norms[0]),norms[0].shape)
    y1=geometry[indices[0]];y2=geometry[indices[1]]
    pose={};g=sh.grid
    from q151_ritz import D
    caps=(g.d<=.1*D)
    for side,n in [(1,'upper_control_patch'),(-1,'lower_patch')]:
        pose[n]=proper_fit(y1,y2,wt*(caps&(g.side==side))[:,None])
    na=sum(a['counts']);nb=sum(b['counts'])
    if not na or not nb:
        active=dict(exact_symmetric_difference=na+nb,intersection=0,basis='An archived empty active set has zero intersection with every set.')
    else:
        aa,bb=a['active'],b['active'];active=dict(exact_symmetric_difference=len(aa^bb),intersection=len(aa&bb),
                   basis='Original contact inequality on both actual endpoint fields and their actual finger travels.')
    return dict(indices=list(indices),same_x_raw=raw(x1)==raw(x2),same_travel_raw=raw(d1)==raw(d2),
                coefficient_l2_difference=float(np.linalg.norm(x2-x1)),finger_travel_difference_mm=(d2-d1).tolist(),
                finger_force_difference_N=(np.array(b['forces'])-np.array(a['forces'])).tolist(),
                six_jet_max_euclidean_norm=norms.max(axis=(1,2)).tolist(),
                six_jet_material_weighted_rms=np.sqrt(np.einsum('ru,kru->k',wt,norms**2)).tolist(),
                max_position_change_material_point=dict(q=float(g.q[peak[0]]),u=float(g.u[peak[1]]),
                    side=int(g.side[peak[0]]),chart='shoulder' if g.dq[peak[0]]<0 else 'cap'),
                same_control_body_shape=proper_fit(y1,y2,wt),patch_poses=pose,contact=active,
                energy_difference_J=float(b['row']['total_potential_J']-a['row']['total_potential_J']),
                amplitude_ratio_difference=float(b['row']['projected_amplitude_ratio']-a['row']['projected_amplitude_ratio']))


def restore(args,specs,overview):
    if not args.resume_artifact_id:return
    cache=args.grid_dir/'endpoint-partials';cache.mkdir(exist_ok=True)
    path=cache/(str(args.resume_artifact_id)+'.zip')
    if not path.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(cache),str(args.resume_artifact_id)],check=True)
    check(digest(path)==args.resume_zip_sha256,'Wrong original partial archive')
    prefix=Path(args.resume_member).parent
    check(not prefix.is_absolute() and '..' not in prefix.parts,'Invalid registered overview member')
    with ZipFile(path) as pack:
        before=json.loads(pack.read(args.resume_member))
        check(all(before[k]==overview[k] for k in ('schema','producer_sha256','plan_sha256','material_source_sha256')),
              'Different endpoint cohort or producer')
        cohort={s['id']:s for s in specs}
        for name,record in before['cases'].items():
            spec=cohort[name];file=name+'.json';check(file==record['file'],'Unexpected endpoint filename')
            out=args.out/file;out.write_bytes(pack.read(str(prefix/file)))
            data=json.loads(out.read_bytes())
            check(digest(out)==record['sha256'] and data['source']==spec['r'] and data['raw_members']==spec['h'] and
                  data['fixture']==spec['fixture'] and set(data['pairs'])=={'0-72','0-144','72-144'},
                  'Different saved endpoint or physical membership')
            overview['cases'][name]=record
    overview['restored_receipt']=dict(artifact=args.resume_artifact_id,zip_sha256=args.resume_zip_sha256,
                                     overview_member=args.resume_member,completed_cases=len(overview['cases']))
    save(args.out/'native_endpoint_closure_summary.json',overview)


def run(args):
    from contact_resume_4f20805d import freeze
    check(digest(args.plan)==args.plan_sha256,'Different cohort registration')
    plan=json.loads(args.plan.read_bytes());specs=plan['cases']
    check(len(specs)==16 and set(tuple(q['fixture']) for q in specs)==
          {(h,g,e) for h in (.2,.4,.6,.8) for g in ('fixed','compliant') for e in ('free','sync')},
          'Incomplete or repeated hand cycles')
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    anchor=json.loads(DEFAULT.read_bytes());mp=BASE/anchor['frozen_model_manifest']
    check(digest(mp)==anchor['frozen_model_manifest_sha256'],'Different original model declaration')
    model=json.loads(mp.read_bytes())
    for k,h in model['source_fields_sha256'].items():check(digest(args.cache/k)==h,'Different shape source '+k)
    overview=dict(schema='q151-16-native-path-endpoint-shapes-v1',producer_sha256=digest(__file__),plan_sha256=args.plan_sha256,
          material_source_sha256=model['source_fields_sha256'],new_equilibria=0,
          scope='Native 16 by 128 F15 material sample, measured held hand controls modulo one turn. A difference in bytes is recorded separately from shape and relative pose. The observation contains no independent high-order endpoint convergence or second-cycle continuation.',
          cases={})
    restore(args,specs,overview)
    shell=None;pad_template=None;registered_model=None
    with tempfile.TemporaryDirectory(prefix='q151-endpoint-shapes-') as td:
        frozen,_=freeze(Path(td),model);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_waist_4f20805d import skin,SIGNS
        from contact_loaded_tangent_4f20805d import visit
        for spec in specs:
            if spec['id'] in overview['cases']:continue
            doc,states=actual(spec,args.grid_dir/'held-native-archives')
            if shell is None:
                registered_model=doc['model_source_sha256']
                seen=loaded_sources(frozen,registered_model,(FreeShell,Contact,Experiment,Q151Geometry),[])
                check(seen['actual_files_match_signed'],'Different live frozen mechanics')
                shell=FreeShell(args.cache,16,128,12,8,spec['fixture'][0],grid_dir=args.grid_dir);shell._geom=Q151Geometry.from_cache(args.cache)
                eq=shell.sample('shoulder',[0.],[np.pi/2,3*np.pi/2],1)
            check(registered_model==doc['model_source_sha256'] and abs(shell.natural_C-doc['natural_projected_C_mm'])<1.e-9,
                  'Different measured basis, geometry or register')
            geometry={};h=spec['fixture'][0]
            centers=skin(eq.grid.y0,-1,h)[0][0].copy();centers[:,1]+=SIGNS*10.
            check(np.allclose(centers,doc['rest_centers_mm'],atol=1.e-9,rtol=1.e-10),'Different physical skin offset or pad centers')
            for i,v in states.items():
                row=v['row'];geometry[i]=shell.jets(v['x'])[0].copy()
                cs=shell.natural_observables+shell.observables@v['x']
                check(np.allclose(cs,[row['projected_C_mm'],row['projected_S_mm']],rtol=2.e-10,atol=2.e-10),
                      'Stored lobe observables or native displacement chart differ')
                v['forces']=[f['outward_center_force_N'] for f in row['fingers']]
                v['counts']=[f['active_nodes'] for f in row['fingers']]
            occupied=[v for v in states.values() if sum(v['counts'])>0]
            if len(occupied)>1:
                # The affine band fields are independent of h. The skin offset, resting centers, rotation and travels are set per actual state.
                if pad_template is None:pad_template=Contact(shell,48,1536,10.)
                cp=copy(pad_template);cp.shell=copy(shell);cp.shell.h=h;cp.rest_centers=centers
                for v in occupied:
                    row=v['row'];active,meta=visit(cp,v['x'],np.deg2rad(row['theta_deg']),v['d'],128.,0.,None)
                    check([sum(k[0]==j for k in active) for j in (0,1)]==v['counts'],
                          'Retained native counts and reconstructed active material nodes differ')
                    v['active']=active;v['active_sha256']=meta['active_set_sha256']
            details={}
            for i,v in states.items():
                r=v['row']
                details[str(i)]=dict(x_sha256=raw(v['x']),travel_sha256=raw(v['d']),theta_deg=r['theta_deg'],
                      travel_mm=v['d'].tolist(),force_N=v['forces'],active_counts=v['counts'],active_sha256=v.get('active_sha256'),
                      projected_C_mm=r['projected_C_mm'],projected_S_mm=r['projected_S_mm'],amplitude_ratio=r['projected_amplitude_ratio'],
                      native_projected_inf=r['grad_inf_scaled'],stationary=r['stationary'],proper_pose=r['proper_pose'],
                      potential_J=r['total_potential_J'],torque_Nm=r['drive_torque_Nm'])
            pairs={f'{i}-{j}':compare_pair(shell,states[i],states[j],(i,j),geometry) for i,j in ((0,72),(0,144),(72,144))}
            releases=[dict(index=i,from_index=r['from_index'],hand=r['release']) for i,r in enumerate(doc['releases'])]
            case=dict(fixture=spec['fixture'],source=spec['r'],raw_members=spec['h'],indices=details,pairs=pairs,release_selection=releases,
                      jets=['position_mm','q','u','qq','qu','uu'],polar_material_parameter_units='The last five entries are material-coordinate derivatives of displacement in millimetres.')
            dest=args.out/(spec['id']+'.json');save(dest,case)
            terminal=pairs['0-144']
            overview['cases'][spec['id']]=dict(file=dest.name,sha256=digest(dest),signed_zip=spec['r']['zip_sha256'],
                   same_terminal_x_bytes=terminal['same_x_raw'],same_terminal_travel_bytes=terminal['same_travel_raw'],
                   raw_to_terminal_max_material_displacement_mm=terminal['six_jet_max_euclidean_norm'][0],
                   terminal_aligned_rms_mm=terminal['same_control_body_shape']['aligned_rms_residual_mm'],
                   terminal_active_difference=terminal['contact']['exact_symmetric_difference'],
                   terminal_travel_difference_mm=terminal['finger_travel_difference_mm'],actual_terminal_release_hands=[a['hand'] for a in releases if a['from_index']==144])
            save(args.out/'native_endpoint_closure_summary.json',overview)
    return 0


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','cache','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--resume-artifact-id',type=int)
    p.add_argument('--resume-zip-sha256');p.add_argument('--resume-member',default='native_endpoints/native_endpoint_closure_summary.json')
    args=p.parse_args()
    if bool(args.resume_artifact_id)!=bool(args.resume_zip_sha256):p.error('Partial archive ID and ZIP SHA must be supplied together')
    try:sys.exit(run(args))
    except Exception as e:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'endpoint_read_failure.json',dict(type=type(e).__name__,message=str(e)[:450],
             frames=[dict(file=Path(k.filename).name,line=k.lineno,function=k.name) for k in traceback.extract_tb(e.__traceback__)[-6:]]))
        raise

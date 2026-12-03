"""Continue each non-closed H020 native held cycle from its own measured i144 and test history joins."""
import argparse
import csv
import gzip
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import traceback
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.linalg import qr, solve_triangular
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def atomic(path,data):
    temp=path.with_suffix('.writing')
    temp.write_bytes(data)
    temp.replace(path)


def original(spec,small,work):
    source=spec['r'];run,pack=archive(source,work)
    hashes=spec['h']
    check(all(run['outputs'][k]['sha256']==v for k,v in hashes.items()),'Different first-cycle arrays')
    with pack as z:
        doc=json.loads(member(z,run,'cycle.json'));a=raw_arrays(z,run,'states.npz')
        rb=json.loads(gzip.decompress(member(z,run,'readback.json.gz')))
    xr,dr=a['x'],a['d'];params=doc['parameters']
    check(doc==json.loads(a['metadata'].item()) and xr.shape==(145,627) and dr.shape==(145,2) and
          (rb['cycle_sha256'],rb['state_archive_sha256'])==(hashes['cycle.json'],hashes['states.npz'])
          and [params['h'],params['gap'],params['end']]==spec['fixture'],'Different original history or controls')
    blind={r['index']:r for r in rb['records'] if r['group']=='loaded'}
    angles=np.r_[np.arange(73)*5.,np.arange(71,-1,-1)*5.]
    for i,(row,x,d) in enumerate(zip(doc['states'],xr,dr,strict=True)):
        check(raw(x)==blind[i]['coefficient_raw_sha256'] and np.array_equal(d,blind[i]['finger_travel_mm'])
              and np.allclose(row['theta_deg'],angles[i],rtol=0,atol=1.e-12)
              and np.array_equal(d,[f['center_travel_mm'] for f in row['fingers']]),'Wrong first-cycle field index '+str(i))
    check(small['source']==source and small['states']['0']['x_sha256']==raw(xr[0])
          and small['states']['144']['x_sha256']==raw(xr[-1]) and small['states']['144']['travel_sha256']==raw(dr[-1])
          and small['active_symmetric_difference']==22 and small['raw_RMS_mm']>1.,'Unregistered non-closed first path')
    return doc,xr,dr


def point(ex,x,d,theta,p,original_row,active=False):
    from contact_loaded_tangent_4f20805d import visit
    e,gs=ex.shell.energy_gradient(x)
    u,gc,gd,m,stat=ex.contact.value(x,theta,d,p.penalty)
    soft=(p.gap=='compliant')
    gp=ex.W.T@(gs+gc)
    if soft:gp=np.r_[gp,gd+p.finger_stiffness*d]
    total=(e+u+.5*p.finger_stiffness*(d@d)*soft)/1000
    forces=-gd
    archived=np.array([f['outward_center_force_N'] for f in original_row['fingers']])
    check(np.allclose(forces,archived,rtol=2.e-7,atol=2.e-8) and
          np.isclose(m/1000,original_row['drive_torque_Nm'],rtol=2.e-7,atol=2.e-9) and
          np.isclose(total,original_row['total_potential_J'],rtol=2.e-7,atol=2.e-10),
          'This field/geometry/control does not reproduce the registered reactions and potential')
    ids,counts=visit(ex.contact,x,theta,d,p.penalty,0.,None) if active else (None,None)
    return gp,forces,ids,counts


def compare(ex,p,old,new,theta,index,factor,scales):
    from contact_actual_native_sixteen_endpoints_4f20805d import compare_pair
    from contact_loaded_tangent_4f20805d import visit
    states=[];gradients=[];radii=[]
    for x,d,row in (old,new):
        grad,forces,ids,info=point(ex,x,d,theta,p,row,active=True)
        gradients.append(grad)
        states.append(dict(x=x,d=d,row=row,forces=forces.tolist(),active=ids,
                           counts=[sum(t[0]==n for t in ids) for n in (0,1)]))
        spec=row['stability_check'] or {}
        ev=spec.get('least_ritz_curvature');tol=spec.get('tolerance')
        radii.append(np.linalg.norm(grad)/(ev-tol) if spec.get('converged') and ev>tol else None)
    xo,do,ro=old;xn,dn,rn=new;sh=ex.shell
    row=compare_pair(sh,*states,(0,1),{0:sh.jets(xo)[0],1:sh.jets(xn)[0]})
    row['comparison_indices']=dict(first_cycle=index,second_cycle=index,source_first_terminal_index=144)
    Q,R=factor
    v=solve_triangular(R,Q.T@(xn-xo),check_finite=False)
    full=np.r_[v,(dn-do)] if p.gap=='compliant' else v
    row['allowed_distance_l2']=float(np.linalg.norm(full))
    residual=sh.basis.apply((xn-xo)-ex.W@v)
    row['admissible_position_reconstruction_max_mm']=float(np.max(np.linalg.norm(residual[0],axis=-1)))
    row['observed_local_coordinate_radii']=[None if z is None else float(z) for z in radii]
    measured=np.r_[row['six_jet_max_euclidean_norm'],abs(dn-do),abs(np.array(row['finger_force_difference_N'])),
                   abs(rn['drive_torque_Nm']-ro['drive_torque_Nm']),np.linalg.norm(xn-xo)]
    row['on_first_cycle_excursion_scale']=dict(observed=measured.tolist(),scale=scales.tolist(),
                      within_two_percent=(measured<=.02*scales+64*np.finfo(float).eps*np.maximum(1.,scales)).tolist())
    raw_equal=row['same_x_raw'] and row['same_travel_raw']
    stationary=all(np.max(abs(g))<=p.gtol for g in gradients)
    positive=all(z is not None for z in radii)
    same_contact=row['contact']['exact_symmetric_difference']==0
    feasible=max(np.max(abs(ex.constraint_rows@q)/np.linalg.norm(ex.constraint_rows,axis=1)) for q in (xo,xn))<1.e-7
    stable=positive and stationary and same_contact and feasible and ro['proper_pose'] and rn['proper_pose']
    exact=bool(raw_equal and stationary and feasible and ro['proper_pose'] and rn['proper_pose'])
    nearby=exact or (stable and np.linalg.norm(full)<=sum(radii)+64*np.finfo(float).eps and
             all(row['on_first_cycle_excursion_scale']['within_two_percent']))
    midpoint=None
    if nearby and not exact:
        mx=(xo+xn)/2;md=(do+dn)/2
        _,gs=sh.energy_gradient(mx);_,gc,gd,_,_=ex.contact.value(mx,theta,md,p.penalty)
        grad=ex.W.T@(gs+gc)
        if p.gap=='compliant':grad=np.r_[grad,gd+p.finger_stiffness*md]
        ids,stats=visit(ex.contact,mx,theta,md,p.penalty,0.,None)
        pose=ex.pose_branch(mx,p.end=='sync')
        midpoint=dict(projected_inf=float(np.max(abs(grad))),same_active_nodes=ids==states[0]['active'],proper_pose=pose['proper_pose'])
        nearby=midpoint['projected_inf']<=p.gtol and midpoint['same_active_nodes'] and midpoint['proper_pose']
    row.update(positive_native_lowest_ritz_at_both=positive,both_stationary=stationary,
               both_measured_projected_inf=[float(np.max(abs(g))) for g in gradients],both_admissible=bool(feasible),
               original_global_pose_sha256=raw(ex.constraint_rows),conditional_same_history=bool(nearby),
               exact_state=raw_equal,exact_replay_eligible=exact,midpoint=midpoint)
    return row


def excursion(sh,doc,xr,dr):
    mag=np.zeros(6)
    for x in xr:
        v=sh.basis.apply(x-xr[0]);mag=np.maximum(mag,np.max(np.linalg.norm(v,axis=-1),axis=(1,2)))
    rows=doc['states'];F=np.array([[f['outward_center_force_N'] for f in r['fingers']] for r in rows])
    T=np.array([r['drive_torque_Nm'] for r in rows])
    return np.r_[mag,np.max(abs(dr-dr[0]),axis=0),np.max(abs(F-F[0]),axis=0),
                 np.max(abs(T-T[0])),np.max(np.linalg.norm(xr-xr[0],axis=1))]


def recover(a,expected):
    if not a.resume_artifact_id:return
    from contact_actual_native_sixteen_endpoints_4f20805d import BASE as project
    folder=a.grid_dir/'native-repeat-partial';folder.mkdir(exist_ok=True)
    file=folder/(str(a.resume_artifact_id)+'.zip')
    if not file.exists():
        subprocess.run([sys.executable,str(project.parent/'scripts/resume_a1252693/recover_artifacts.py'),
                       '--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(file)==a.resume_zip_sha256,'Different second-cycle partial ZIP')
    with ZipFile(file) as z:
        for name in z.namelist():
            bits=Path(name).parts
            if len(bits)!=3 or bits[0]!='transitions' or bits[1] not in expected:continue
            label=bits[2]
            if not label.endswith('.npz') or len(label.split('-'))!=2:continue
            data=z.read(name);target=a.out/name
            check(label.split('-')[1][:-4]==sha256(data).hexdigest(),'Different saved transition hash')
            target.parent.mkdir(parents=True,exist_ok=True);atomic(target,data)


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different actual endpoint and cycle registration')
    p0=json.loads(a.plan.read_bytes())
    endpoint_path=BASE/p0['closure_file']
    check(digest(endpoint_path)==p0['closure_sha256'],'Different measured endpoint table')
    closure=json.loads(endpoint_path.read_bytes())['cases'];cases=p0['cases']
    check(set(cases)=={k for k in closure if k.startswith('h020-')},'Different H020 branches')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    recover(a,cases)
    decl=json.loads(DEFAULT.read_bytes());m=BASE/decl['frozen_model_manifest']
    check(digest(m)==decl['frozen_model_manifest_sha256'],'Different original model manifest')
    manifest=json.loads(m.read_bytes())
    for name,h in manifest['source_fields_sha256'].items():check(digest(a.cache/name)==h,'Different original material field')
    end=time.monotonic()+60*a.minutes
    info=dict(scope='First-cycle native K12/M8/F15 displacement space, 16 by 128 material rule, original 5 degree step. Two successive fields that meet the local native resolution estimate flag a candidate join; distinct coefficient or travel bytes continue along the actual second cycle. An identical state with the same control can reference the original deterministic continuation. The second terminal shape and pose are assessed numerically, independent of byte equality.',
              producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,cases={})
    def flush():
        compact={k:v for k,v in info.items() if k!='cases'}
        compact['cases']={}
        for name,row in info['cases'].items():
            lines=row['rows']
            view={k:v for k,v in row.items() if k!='rows'}
            if lines:
                path=a.out/(name+'_second_cycle.csv')
                with path.with_suffix('.writing').open('w',newline='') as fp:
                    writer=csv.DictWriter(fp,fieldnames=list(lines[0]));writer.writeheader();writer.writerows(lines)
                path.with_suffix('.writing').replace(path)
                view.update(table=path.name,table_sha256=digest(path),computed_or_restored=len(lines),last_two=lines[-2:])
            compact['cases'][name]=view
        save(a.out/'native_second_cycle_summary.json',compact)
    with tempfile.TemporaryDirectory(prefix='q151-native-second-source-') as work:
        frozen,_=freeze(Path(work),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        contexts={};sh=None
        for name,spec in cases.items():
            doc,xr,dr=original(spec,closure[name],a.grid_dir/'native-archives')
            p=argparse.Namespace(**doc['parameters'])
            check((p.h,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness,p.radius,p.gtol)==
                  (.2,16,128,12,8,48,1536,128.,1.,10.,2.e-5),'Different native mechanics')
            if sh is None:
                observed=loaded_sources(frozen,doc['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),[])
                check(observed['actual_files_match_signed'],'Different loaded original model')
                sh=FreeShell(a.cache,16,128,12,8,.2,grid_dir=a.grid_dir);sh._geom=Q151Geometry.from_cache(a.cache)
                cp=Contact(sh,48,1536,10.)
                info['model_sha256']=doc['model_source_sha256']
            check(doc['model_source_sha256']==info['model_sha256'] and
                  np.allclose(cp.rest_centers,doc['rest_centers_mm'],rtol=1.e-10,atol=1.e-9),'Different resting fingers or coefficient source')
            ex=Experiment(sh,cp,p);factor=qr(ex.W,mode='economic',check_finite=False)
            point(ex,xr[-1],dr[-1],0.,p,doc['states'][-1])
            dst=a.out/'transitions'/name;dst.mkdir(exist_ok=True,parents=True)
            row=info['cases'][name]=dict(first_terminal_x_sha256=raw(xr[-1]),first_terminal_travel_sha256=raw(dr[-1]),
                  stationary_clip=p.gtol,first_source=spec['r'],rows=[],stage='continuing original terminal field')
            contexts[name]=dict(doc=doc,p=p,ex=ex,factor=factor,scales=excursion(sh,doc,xr,dr),xr=xr,dr=dr,
                                x=xr[-1].copy(),d=dr[-1].copy(),prev=None,done=False,out=dst)
        flush()
        for index in range(1,145):
            for name,state in contexts.items():
                if state['done']:continue
                row=info['cases'][name];doc=state['doc'];ex=state['ex'];p=state['p'];dst=state['out']
                reference=doc['states'][index];theta=np.deg2rad(reference['theta_deg'])
                owner=dict(producer_sha256=info['producer_sha256'],physical_first_zip=cases[name]['r']['zip_sha256'],
                           fixture=name,plan_sha256=a.plan_sha256,index=index,theta_deg=reference['theta_deg'],direction=reference['direction'],
                           previous_state=state['prev'],initial_x_sha256=raw(state['x']),initial_d_sha256=raw(state['d']))
                files=sorted(dst.glob(f'{index:03d}-*.npz'))
                if files:
                    check(len(files)==1 and digest(files[0])==files[0].stem.split('-')[1],'Conflicting transition records')
                    with np.load(files[0],allow_pickle=False) as z:
                        record=json.loads(z['record'].item());x=z['x'].copy();d=z['d'].copy()
                    check(record['owner']==owner and raw(x)==record['x_sha256'] and raw(d)==record['d_sha256'],
                          'Different predecessor or resumed physical field')
                else:
                    if time.monotonic()>=end:
                        info['stage']='partial time budget';flush();return 2
                    res,x,d=ex.solve(state['x'],state['d'],theta)
                    res.update(index=index,direction=reference['direction'])
                    comp=compare(ex,p,(state['xr'][index],state['dr'][index],reference),(x,d,res),theta,index,state['factor'],state['scales'])
                    record=dict(owner=owner,x_sha256=raw(x),d_sha256=raw(d),current=res,comparison=comp)
                    b=BytesIO();np.savez_compressed(b,x=x,d=d,record=json.dumps(record,sort_keys=True,allow_nan=False))
                    data=b.getvalue();files=[dst/f'{index:03d}-{sha256(data).hexdigest()}.npz'];atomic(files[0],data)
                comp=record['comparison'];res=record['current']
                leaf=dict(index=index,theta_deg=reference['theta_deg'],field=files[0].name,
                          exact_state=comp['exact_state'],same_at_native_local_resolution=comp['conditional_same_history'],
                          stationary=res['stationary'],native_spectrum=res['stability_status'],amplitude_ratio=res['projected_amplitude_ratio'],
                          plus_force_N=res['fingers'][0]['outward_center_force_N'],minus_force_N=res['fingers'][1]['outward_center_force_N'],
                          torque_Nm=res['drive_torque_Nm'],potential_J=res['total_potential_J'],
                          full_native_material_position_RMS_mm=comp['six_jet_material_weighted_rms'][0],
                          exact_active_symmetric_difference=comp['contact']['exact_symmetric_difference'])
                state['x'],state['d'],state['prev']=x,d,files[0].name
                row['rows'].append(leaf)
                if not res['stationary'] or res['stability_status']=='resolved_negative':
                    state['done']=True;row['stage']='unresolved computed second-cycle transition'
                elif comp['exact_replay_eligible']:
                    state['done']=True;row.update(stage='identical measured first-cycle state and control, remaining path referenced',
                           remaining_same_control_reference_indices=list(range(index+1,145)))
                elif index==144:
                    state['done']=True;row['stage']='completed actual second cycle'
                if len(row['rows'])>=2 and all(z['same_at_native_local_resolution'] for z in row['rows'][-2:]):
                    row.setdefault('first_two_consecutive_nearby_indices',[index-1,index])
                if index==144:
                    row['second_terminal_comparison_to_actual_initial_i144']=comp
                flush()
            if all(s['done'] for s in contexts.values()):break
    info['stage']='completed native continuation observations';flush()
    return 2 if any(r['stage'].startswith('unresolved') for r in info['cases'].values()) else 0


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--resume-artifact-id',type=int);ap.add_argument('--resume-zip-sha256')
    args=ap.parse_args()
    if bool(args.resume_artifact_id)!=bool(args.resume_zip_sha256):ap.error('Incomplete partial ZIP registration')
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/'second_cycle_failure.json',dict(type=type(exc).__name__,message=str(exc)[:540],
                 trace=traceback.format_exc()[-4000:]))
        raise

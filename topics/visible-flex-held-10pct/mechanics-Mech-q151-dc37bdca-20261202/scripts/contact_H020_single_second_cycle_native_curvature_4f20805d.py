"""Continue one unfinished native H.2 second-cycle fixture from its own signed four-fixture prefix."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.linalg import qr
import contact_H020_actual_second_cycle_4f20805d as original_source
from contact_H020_actual_second_cycle_4f20805d import BASE,DEFAULT,atomic,check,compare,digest,excursion,original,point,raw,save
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def extract(z,run,out,name,max_index):
    prefix='transitions/'+name+'/'
    matches={}
    for entry in z.namelist():
        if not entry.startswith(prefix):continue
        leaf=entry[len(prefix):]
        if not leaf or '/' in leaf:continue
        index,sep,tail=leaf.partition('-')
        check(sep=='-' and len(index)==3 and index.isdigit() and tail.endswith('.npz') and len(tail)==68,
              'Unexpected physical transition filename')
        n=int(index);check(0<n<=max_index and n not in matches,'Conflicting or extra second-cycle transition')
        data=member(z,run,entry);check(sha256(data).hexdigest()==tail[:-4],'Different transition bytes')
        target=out/entry;target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():check(digest(target)==tail[:-4],'Conflicting restored state')
        else:atomic(target,data)
        matches[n]=leaf
    check(set(matches)==set(range(1,max_index+1)),'Incomplete second-cycle predecessor chain')
    return matches


def load_prefix(a,rec,name,plan):
    run,pack=branch_archive(rec,a.grid_dir/'four-fixture-prefix')
    with pack as z:
        summ=json.loads(member(z,run,'native_second_cycle_summary.json'))
        row=summ['cases'][name]
        check(run['script_sha256']==summ['producer_sha256']==plan['original_driver_sha256'] and
              summ['plan_sha256']==plan['original_plan_sha256'] and
              run['outputs']['native_second_cycle_summary.json']['sha256']==rec['summary_sha256'] and
              row['stage']=='continuing original terminal field','The registered fixture has ended or changed')
        n=row.get('computed_or_restored',0)
        check(n==plan['actual_prefix_count'] and 0<=n<144,'A different native second turn prefix was returned')
        # A saved point precedes the CSV update in the four-fixture producer. A one-ahead point can be
        # included only when explicitly inventoried and later validated against its full predecessor owner.
        hi=plan.get('last_saved_index',n)
        check(hi in (n,n+1) and hi<145,'Unexpected prefix / inventory lag')
        members=extract(z,run,a.out,name,hi)
        if n:check(row['last_two'][-1]['field']==members[n],'Different reported prefix index')
        if hi:check(members[hi]==plan['signed_last_member'],'Different registered prefix terminal')
        return hi,members.get(hi)


def import_later(a,rec,name,plan):
    run,pack=branch_archive(rec,a.grid_dir/'subsequent-prefix')
    with pack as z:
        s=json.loads(member(z,run,'native_second_cycle_summary.json'))
        check(s['producer_sha256']==run['script_sha256']==digest(__file__) and s['plan_sha256']==a.plan_sha256 and
              s['original_source_prefix']==plan['four_case_checkpoint'] and s['continuing_fixture']==name and
              s['cases'][name]['stage']=='continuing original terminal field','Different later fixture or ended continuation')
        n=rec['last_saved_index'];previous=s['cases'][name].get('computed_or_restored',0)
        check(n in (previous,previous+1) and 0<n<=144,'Unexpected later transition count')
        members=extract(z,run,a.out,name,n)
        check(members[n]==rec['signed_last_member'],'Different latest physical transition')


def run(a):
    from contact_native_continuation_spectrum_4f20805d import next_loaded_state
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different actual endpoint and cycle registration')
    regplan=json.loads(a.plan.read_bytes())
    check(digest(next_loaded_state.__code__.co_filename)==regplan['native_spectrum_worker_sha256'],
          'Different native continuation spectrum implementation')
    original_plan=BASE/regplan['original_plan']
    check(digest(original_plan)==regplan['original_plan_sha256'] and
          digest(original_source.__file__)==regplan['original_driver_sha256'],
          'Different original four-fixture integration or first-cycle registration')
    p0=json.loads(original_plan.read_bytes())
    endpoint_path=BASE/p0['closure_file']
    check(digest(endpoint_path)==p0['closure_sha256'],'Different measured endpoint table')
    closure=json.loads(endpoint_path.read_bytes())['cases'];cases=p0['cases']
    check(set(cases)=={k for k in closure if k.startswith('h020-')},'Different H020 branches')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    name=regplan['fixture']
    check(name in cases and len(cases)==4,'Unregistered continuation fixture')
    current_case=cases[name]
    prefix,terminal=load_prefix(a,regplan['four_case_checkpoint'],name,regplan)
    cases={name:current_case}
    later=None
    if a.continuation:
        check(digest(a.continuation)==a.continuation_sha256,'Different later continuation registration')
        later=json.loads(a.continuation.read_bytes())
        import_later(a,later,name,regplan)

    decl=json.loads(DEFAULT.read_bytes());m=BASE/decl['frozen_model_manifest']
    check(digest(m)==decl['frozen_model_manifest_sha256'],'Different original model manifest')
    manifest=json.loads(m.read_bytes())
    for field_name,h in manifest['source_fields_sha256'].items():check(digest(a.cache/field_name)==h,'Different original material field')
    end=time.monotonic()+60*a.minutes
    info=dict(scope='First-cycle native K12/M8/F15 displacement space, 16 by 128 material rule, original 5 degree step. Two successive fields that meet the local native resolution estimate flag a candidate join; distinct coefficient or travel bytes continue along the actual second cycle. An identical state with the same control can reference the original deterministic continuation. The second terminal shape and pose are assessed numerically, independent of byte equality.',
              producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,original_physical_plan_sha256=regplan['original_plan_sha256'],
              original_source_prefix=regplan['four_case_checkpoint'],original_prefix_end=prefix,
              continuing_fixture=regplan['fixture'],subsequent_checkpoint=later,cases={})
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
                owner=dict(producer_sha256=(regplan['original_driver_sha256'] if index<=prefix else digest(__file__)),
                           physical_first_zip=cases[name]['r']['zip_sha256'],fixture=name,
                           plan_sha256=(regplan['original_plan_sha256'] if index<=prefix else a.plan_sha256),index=index,theta_deg=reference['theta_deg'],direction=reference['direction'],
                           previous_state=state['prev'],initial_x_sha256=raw(state['x']),initial_d_sha256=raw(state['d']))
                files=sorted(dst.glob(f'{index:03d}-*.npz'))
                if index<=prefix:check(len(files)==1,'Missing truly computed predecessor in original prefix')
                if files:
                    check(len(files)==1 and digest(files[0])==files[0].stem.split('-')[1],'Conflicting transition records')
                    with np.load(files[0],allow_pickle=False) as z:
                        record=json.loads(z['record'].item());x=z['x'].copy();d=z['d'].copy()
                    check(record['owner']==owner and raw(x)==record['x_sha256'] and raw(d)==record['d_sha256'],
                          'Different predecessor or resumed physical field')
                else:
                    if time.monotonic()>=end:
                        info['stage']='partial time budget';flush();return 2
                    res,x,d=next_loaded_state(ex,state['x'],state['d'],theta)
                    res.update(index=index,direction=reference['direction'])
                    comp=compare(ex,p,(state['xr'][index],state['dr'][index],reference),(x,d,res),theta,index,state['factor'],state['scales'])
                    record=dict(owner=owner,x_sha256=raw(x),d_sha256=raw(d),current=res,comparison=comp)
                    b=BytesIO();np.savez_compressed(b,x=x,d=d,record=json.dumps(record,sort_keys=True,allow_nan=False))
                    data=b.getvalue();files=[dst/f'{index:03d}-{sha256(data).hexdigest()}.npz'];atomic(files[0],data)
                if index==prefix:
                    check(files[0].name==terminal,'Different last measured first producer transition')
                comp=record['comparison'];res=record['current']
                leaf=dict(index=index,theta_deg=reference['theta_deg'],field=files[0].name,
                          exact_state=comp['exact_state'],same_at_native_local_resolution=comp['conditional_same_history'],
                          stationary=res['stationary'],native_spectrum=res['stability_status'],
                          analytic_positive_used=res.get('analytic_native_spectrum',{}).get('used_for_this_transition'),amplitude_ratio=res['projected_amplitude_ratio'],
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
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--minutes',type=float,default=265.)
    ap.add_argument('--continuation',type=Path);ap.add_argument('--continuation-sha256')
    args=ap.parse_args()
    if bool(args.continuation)!=bool(args.continuation_sha256):ap.error('Incomplete signed continuation')
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True);save(args.out/'second_cycle_failure.json',
                dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]));raise

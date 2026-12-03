"""Continue the registered H.8 fixed synchronous return-80 surface candidate from its stored source gradient."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import member
from contact_source_path_inputs_4f20805d import archive
from contact_actual_fixed_sync_source_histories_4f20805d import physical_inputs,correct_one,recover


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different registered native source-read identities')
    plan=json.loads(a.plan.read_bytes());parent=plan['source_read_producer']
    path=BASE/plan['source_producer_plan']
    check(digest(path)==plan['source_producer_plan_sha256'] and
          digest(correct_one.__code__.co_filename)==plan['source_corrector_sha256'] and
          digest(archive.__code__.co_filename)==plan['archive_reader_sha256'],'Different original source-read recipe')
    initial_plan=json.loads(path.read_bytes())
    check(plan['original']==initial_plan['original'] and plan['thickness_mm']==initial_plan['thickness_mm']
          and set(plan['states'])==set(plan['correct']) and all(plan['states'][k]==initial_plan['states'][k] for k in plan['correct'])
          and not(set(plan['correct'])&set(initial_plan['correct'])),'Repeated or changed original historical selection')
    check(plan['correct']==['surface_candidate'] and plan['states']['surface_candidate']['index']==128
          and plan['states']['surface_candidate']['direction']=='decreasing' and plan['states']['surface_candidate']['theta_deg']==80.,
          'Expected the distinct registered return-80 surface candidate')
    cycle,rows=physical_inputs(initial_plan,a.grid_dir/'native-parents')
    runinfo,pack=archive(parent,a.grid_dir/'source-read-parent');seeds={};frame={}
    def copy_array(z,spec,where):
        member_path=where+spec['path'];check(Path(member_path).name.endswith('.npz') and
              not Path(member_path).is_absolute() and '..' not in Path(member_path).parts,'Unsafe signed array member')
        data=member(z,runinfo,member_path)
        check(sha256(data).hexdigest()==spec['npz_sha256'],'Different producer array '+member_path)
        with np.load(BytesIO(data),allow_pickle=False) as zf:v=zf['values'].copy()
        check(list(v.shape)==spec['shape'] and raw(v)==spec['raw_sha256'],'Different field or chart values '+member_path)
        dest=a.out/member_path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        return v
    with pack as z:
        doc=json.loads(member(z,runinfo,'fixed_sync_history_summary.json'))
        check(runinfo['outputs']['fixed_sync_history_summary.json']['sha256']==parent['summary_sha256']
              and doc['original']==plan['original'] and doc['plan_sha256']==plan['source_producer_plan_sha256']
              and doc['producer_sha256']==runinfo['script_sha256']==parent['worker_sha256'],'Different stored physical multi-field read')
        for k,shape in [('A',(7,627)),('W',(627,620)),('H0',(627,627))]:
            frame[k]=copy_array(z,doc['reference_arrays'][k],'')
            check(frame[k].shape==shape and raw(frame[k])==doc['frame'][k+'_sha256'],'Unregistered original chart '+k)
        for name,q in plan['states'].items():
            h=doc['histories'][name];sf=h['signed_source_fields'];obs=h['same_original_field_on_G5'];folder=sf['directory']+'/'
            x,d,g=(copy_array(z,sf['files'][key],folder) for key in ('x','d','shell_gradient'))
            check(folder=='original_source_fields/'+name+'/' and h['origin']==q and raw(x)==q['x_sha256']==obs['x_sha256']
                  and raw(d)==obs['d_sha256'] and np.array_equal(x,rows[name][0]) and np.array_equal(d,rows[name][1])
                  and g.shape==x.shape==(627,) and d.shape==(2,) and raw(g)==plan['material_gradient_sha256'][name]
                  and obs['source_rule']=='g5t512' and abs(sf['shell_energy_Nmm']/1000.-obs['shell_J'])<2.e-12,
                  'Signed G5 shell data have a different native row, chart or source value')
            seeds[name]=(x,d,g,sf)
    manifest_spec=json.loads(DEFAULT.read_bytes());m=BASE/manifest_spec['frozen_model_manifest']
    check(digest(m)==manifest_spec['frozen_model_manifest_sha256'],'Different geometry registration')
    manifest=json.loads(m.read_bytes())
    for n,dig in manifest['source_fields_sha256'].items():check(digest(a.cache/n)==dig,'Different material input '+n)
    receipt=dict(schema='q151-fixed-synchronous-saved-history-source-reception-v1',producer_sha256=digest(__file__),
          plan_sha256=a.plan_sha256,stage='signed saved native and material fields',original=plan['original'],
          source_read_parent=parent,reference_arrays=doc['reference_arrays'],frame=doc['frame'],
          histories={k:doc['histories'][k] for k in plan['correct']},branches={})
    restored,previous=recover(a,plan,receipt)
    check(all(np.array_equal(v,frame[k]) for k,v in restored.items()),'Resumed chart differs from actual measured source')
    receipt['branches']=dict(previous.get('branches',{}))
    def flush():save(a.out/'fixed_sync_history_summary.json',receipt)
    flush();end=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=end:raise TimeoutError('Outstanding independent historical equilibria are resumable')
    with tempfile.TemporaryDirectory(prefix='continued-fixed-synchronous-source-') as work:
        before=[Path(n).stem for n in cycle['model_source_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(work),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        seen=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(seen['actual_files_match_signed'],'Different loaded mechanics implementation')
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.K,p.M,p.nr,p.nt,p.contact_radial,p.contact_angular,p.penalty,p.radius,p.finger_stiffness,p.gtol)==
              (.8,'fixed','sync',12,8,16,128,48,1536,128.,10.,1.,2.e-5),'Different hand/actuator model')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        sh._geom=geom;sh._reference=frame['H0'];cp=Contact(sh,48,1536,p.radius);ex=Experiment(sh,cp,p)
        A,W=frame['A'],frame['W']
        check(np.max(np.linalg.norm(ex.constraint_rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10
              and np.linalg.matrix_rank(W)==620 and np.allclose(cp.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9)
              and np.isclose(sh.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Different measured constraint or spheres')
        ex.constraint_rows=A;ex.W=W
        contract=dict(A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(frame['H0']),geometry=manifest['source_fields_sha256'],
                      model=cycle['model_source_sha256'],source=plan['original'],producer_sha256=receipt['producer_sha256'],
                      source_read_summary_sha256=parent['summary_sha256'],K=12,M=8,h_mm=p.h,contact=[48,1536,p.penalty,p.finger_stiffness],
                      gap=p.gap,end=p.end)
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        receipt['actual_model_files']=seen
        ctx=SimpleNamespace(p=p,ex=ex,sh=sh,W=W,cp=cp,out=a.out,producer=receipt['producer_sha256'],identity=identity,
                            contract=contract,report=receipt,flush=flush,guard=guard)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        class SeededRule(ShellRule):
            def __call__(self,x):
                key=raw(x)
                if key in getattr(self,'pinned',{}) and key not in self.values:self.values[key]=self.pinned[key]
                return super().__call__(x)
        def rule(nt,cap,order,share):
            return SeededRule(StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,
                                         share*budget,a.tile_rings,guard),f'g{order}t{nt}')
        fine=rule(512,32,5,.66);fine.pinned={};mixed=rule(256,16,3,.34)
        try:
            actual={};controls={}
            for name in plan['correct']:
                x,d,g,sf=seeds[name];q=plan['states'][name];old=doc['histories'][name]['same_original_field_on_G5']
                ctrl=LoadedControl(sh,ex,cp,W,p,np.deg2rad(q['theta_deg']),identity)
                ctrl.refine_contact_switch=True
                before=fine.traversals;fine.bind_signed(x,sf['shell_energy_Nmm'],g,sf['shell_fields'])
                fine.pinned[raw(x)]=fine.values[raw(x)];cur=ctrl.read(fine,x,d)
                check(fine.traversals==before and len(cur[1])==620 and np.array_equal(d,np.zeros(2)) and np.allclose(cur[2]['finger_N'],old['finger_N'],atol=2.e-8,rtol=2.e-7)
                      and abs(cur[2]['projected_inf']-old['projected_inf'])<2.e-8 and
                      all(np.isclose(cur[2][k],old[k],atol=2.e-10,rtol=2.e-7) for k in
                          ('shell_J','contact_J','finger_J','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','C_over_C0','amplitude_ratio')),
                      'Replayed source field and changed driver identity disagree on actual physics')
                actual[name]=cur;controls[name]=ctrl
            receipt['geometry_sharing']=dict(registered_historical_fields=list(actual),new_shell_traversals_to_replay=fine.traversals,
                                              source='signed shell terms, with freshly recomputed both fixed-sphere reactions and the upper/lower actuator readings')
            flush()
            done=[]
            for name in plan['correct']:
                _,_,row=correct_one(ctx,name,plan['states'][name],rows[name],controls[name],fine,mixed,rule,actual[name])
                done.append(row['stage']=='complete')
            receipt['stage']='complete' if all(done) else 'one or more source equilibria unresolved';flush()
            return 0 if all(done) else 2
        finally:fine.stream.close();mixed.stream.close()


def main():
    pr=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):pr.add_argument('--'+k,type=Path,required=True)
    pr.add_argument('--plan-sha256',required=True);pr.add_argument('--minutes',type=float,default=270.)
    pr.add_argument('--tile-rings',type=int,default=4);pr.add_argument('--kernel-cache-mib',type=float,default=6500.)
    pr.add_argument('--resume-artifact-id',type=int);pr.add_argument('--resume-zip-sha256')
    a=pr.parse_args()
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256) or min(a.minutes,a.tile_rings)<=0:pr.error('Invalid restart or budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
               frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':sys.exit(main())

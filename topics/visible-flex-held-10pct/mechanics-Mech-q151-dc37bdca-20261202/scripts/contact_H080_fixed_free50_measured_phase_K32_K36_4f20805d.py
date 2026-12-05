"""Test the radial displacement space at the actual H080 outgoing 50 degree, fixed-gap equilibrium."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback
from types import SimpleNamespace
from time import monotonic

import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles

BASE=Path(__file__).resolve().parents[1]
require,publish=profiles.require,profiles.publish
def digest(path):
    return profiles.digest(Path(path))


def execute(a,registration,reg):
    import numpy as np
    from hashlib import sha256
    from contact_F15_30deg_fine_4f20805d import DEFAULT,check,raw,save
    from contact_H080_fixed_free50_phase_parent_4f20805d import parent,install,sample_check
    from contact_resume_4f20805d import freeze
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    qpath=BASE/registration['shell_and_fixture']
    check(digest(qpath)==registration['shell_and_fixture_sha256'],'Different physical chart registration')
    q=json.loads(qpath.read_bytes())
    for key,h in {**q['implementations'],**registration['implementations']}.items():
        check(digest(BASE/'scripts'/key)==h,'Different operator '+key)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    have=lambda path,h:check(digest(path)==h,'Different registered file '+str(path))
    if a.resume is not None:
        from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
        check(digest(a.resume)==a.resume_sha256,'Different radial continuation')
        rs=json.loads(a.resume.read_bytes());prior_run,pk=branch_archive(rs,a.grid_dir/'restart')
        check(prior_run['script_sha256']==digest(__file__) and a.registration_sha256 in prior_run['job']['args'],
              'Different radial producer or implementation')
        with pk as z:
            for path,rec in prior_run['outputs'].items():
                name=Path(path)
                if (name.parts[0] in ('reference_arrays','field') and name.suffix in ('.npz','.json') or
                    path in ('natural_radial_frame.json','initial_embedded_shell.npz')) and path in z.namelist():
                    check(not name.is_absolute() and '..' not in name.parts,'Invalid restart member')
                    dest=a.out/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,prior_run,path))
            if 'field/progress.json' in prior_run['outputs']:
                last=json.loads((a.out/'field'/'progress.json').read_bytes())
                check(digest(a.out/'field'/last['file'])==last['state_sha256'] and (a.out/'initial_embedded_shell.npz').is_file()
                      and (a.out/'natural_radial_frame.json').is_file(),'Missing measured checkpoint and its physical frame')
    p=parent(q['parent'],q['geometry_capture'],a.grid_dir/'parent')
    reference=registration['reference_field']
    rr,pack=archive(reference,a.grid_dir/'independent50')
    # The registered pad bank and the fixed-gap endpoint are members of this same archive.
    if a.weight_source:
        weight_owner=json.loads(a.weight_source.read_bytes())
        check(all(weight_owner[k]==reference[k] for k in ('run','case','source_sha','receipt_sha256','artifact_id','zip_sha256','zip_bytes')),
              'The radial endpoint and original fingertip quadrature have different owners')
        archive_name=str(reference['artifact_id'])+'.zip'
        existing=a.grid_dir/'independent50'/archive_name
        bank_folder=a.grid_dir/'original_weight_archive'
        bank_folder.mkdir(exist_ok=True,parents=True)
        try:
            os.link(existing,bank_folder/archive_name)
        except FileExistsError:
            pass  # The original archive reader checks this file's size and SHA before use.
    with pack as z:
        for name,h in reference['members'].items():
            check(rr['outputs'][name]['sha256']==h,'Different 50 degree reference '+name)
        sm=json.loads(member(z,rr,'radial_space_summary.json'));term=json.loads(member(z,rr,'field/terminal.json'))
        ptr=json.loads(member(z,rr,'field/progress.json'));spec=json.loads(member(z,rr,'field/spectrum.json'))
        fields=raw_arrays(z,rr,'field/'+term['endpoint']);xo,do=fields['x'],fields['d']
        md=json.loads(fields['metadata'].item());ref=term['final'];op=ptr['model_contract']
        parent_frame=json.loads(member(z,rr,'natural_radial_frame.json'))
        def read_frame(key,shape):
            rec=parent_frame['files'][key]
            arr=raw_arrays(z,rr,rec['path'])['values']
            check(arr.shape==shape and raw(arr)==rec['raw_sha256'] and rec['npz_sha256']==reference['members'][rec['path']],
                  'Different measured K32 reference block '+key)
            return arr
        F={'A_free':read_frame('A',(6,1659))}
        for key,cols in [('W',1653),('H0',1659)]:
            v=np.concatenate([read_frame(key+'_rows_'+str(i),(min(256,1659-i),cols)) for i in range(0,1659,256)])
            F['W_free' if key=='W' else key]=v
        check(all(raw(value)==parent_frame[k]==op[k] for k,value in [('A',F['A_free']),('W',F['W_free']),('H0',F['H0'])]) and
              sm['frame']==reference['members']['natural_radial_frame.json'] and sm['terminal']==reference['members']['field/terminal.json'],
              'Different completed K32 chart or terminal pointer')
        check(rr['job']==reference['job'] and rr['script_sha256']==reference['producer'] and sm['stage']==term['stage']=='complete' and
              sm['final']==ref==ptr['observed']==md['observed'] and op==md['model_contract'] and op['K']==32 and op['M']==8 and op['source_rule']=='g5t512' and
              term['origin']==ptr['origin']==md['origin'] and (term['origin']['index'],term['origin']['theta_deg'])==(10,50.) and
              raw(xo)==ref['x_sha256'] and raw(do)==ref['d_sha256'] and not np.any(do) and
              (xo.shape,do.shape)==((1659,),(2,)) and term['endpoint_sha256']==ptr['state_sha256']==reference['members']['field/'+term['endpoint']] and
              spec['owner']==[raw(xo),raw(do),term['operator']] and len(spec['spectrum']['sorted_eigenvalues'])==1653 and
              term['operator']==ref['operator_identity'] and ref['projected_inf']<=2e-5,'Different independent 50 degree field')
        RE={}
        for key,v in term['gradient_arrays'].items():
            item='field/'+v['path'];val=raw_arrays(z,rr,item)['values']
            check(v['npz_sha256']==reference['members'][item] and raw(val)==v['raw_sha256'],'Different reference derivative '+key)
            RE[key]=val
    rr,z=archive(q['native_cycle'],a.grid_dir/'native')
    with z:
        check(rr['outputs']['states.npz']['sha256']==registration['native_states_sha256'] and
              rr['outputs']['cycle.json']['sha256']==q['native_cycle_sha256'],'Different original history or alternate candidates')
        cycle=json.loads(member(z,rr,'cycle.json'))
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.8,16,128,12,8,'fixed','free',10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==p['geometry']==q['source_geometry']==reg['physical_geometry'] and
          (cycle['states'][10]['direction'],cycle['states'][10]['theta_deg'])==('increasing',50.) and
          q['original_pad']==[48,1536] and q['target_pad']==[96,3072],'Different physical hand or shell operator')
    param.contact_radial,param.contact_angular,param.penalty=96,3072,256.
    model=cycle['model_source_sha256']
    mf=json.loads(DEFAULT.read_bytes())
    have(BASE/mf['frozen_model_manifest'],mf['frozen_model_manifest_sha256'])
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    for k,h in p['geometry'].items():have(a.cache/k,h)
    A,W=F['A_free'],F['W_free']
    param.K=32
    end=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=end:raise TimeoutError('The accepted 1857-coordinate state, shell gradient and reference frame are retained')
    with tempfile.TemporaryDirectory(prefix='q151-h080-natural-fixed-free-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_held_finger_vector_4f20805d import finger_vectors
        from q151_ritz import D
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory geometry or shell physics implementation')
        geom=Q151Geometry.from_cache(a.cache);native=install(a.cache,a.grid_dir/'captured-native',p,geom)
        from contact_held_private_tile_transport_4f20805d import attach
        save(a.out/'captured_native_replay.json',sample_check(p,native,q['parent']))
        from contact_H080_fixed_free50_phase_K16_chart_4f20805d import enrich_radial_chart as make_K16
        from contact_H080_fixed_free50_phase_K20_chart_4f20805d import enrich_radial_chart as make_K20
        intermediate,native_in_16,_=make_K16(native)
        k20,rows16,_=make_K20(intermediate)
        from contact_H080_fixed_free50_phase_K24_chart_4f20805d import enrich_radial_chart as make_K24
        from contact_H080_fixed_free50_phase_K28_chart_4f20805d import enrich_radial_chart as make_K28
        k24, rows20, _ = make_K24(k20)
        k28, rows24, _ = make_K28(k24)
        from contact_H080_fixed_free50_phase_K32_chart_4f20805d import enrich_radial_chart as make_K32
        sh, rows28, _ = make_K32(k28)
        old_rows = rows28[rows24[rows20[rows16[native_in_16]]]]
        old_added=np.setdiff1d(np.arange(sh.size),old_rows)
        sh._reference=F['H0']
        check(np.array_equal(W[old_rows,:633],p['frame']['W_free']) and not np.any(W[old_added,:633])
              and np.array_equal(F['H0'][np.ix_(old_rows,old_rows)],p['frame']['H0']),
              'Different original K12 subset inside the measured K32 natural frame')
        actual=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==1))[:,None])
        check(A.shape==(6,1659) and W.shape==(1659,1653) and
              max(np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1e-7,'Different six upper controls')
        from contact_original_synchronous_pad_quadrature_4f20805d import original_pads
        weight_registration=dict(reg,fixture='H080-fixed-free',own_centers_sha256=op['centers'])
        cp=original_pads(a,weight_registration,Contact,sh,param.radius)
        masses=[raw(b.weights) for b in cp.bands]
        check(masses==reg['fine_weights'] and raw(cp.rest_centers)==op['centers'] and masses==op['fingertip_weights'],
              'Different moving fingertip weights or two physical centers')
        def whitening(rows):
            check(rows.shape==A.shape and np.allclose(rows,actual,rtol=1e-12,atol=1e-12),'Different free fixture')
            return W
        sh.whitener=whitening
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        check(raw(A)==op['A'] and raw(W)==op['W'] and raw(F['H0'])==op['H0'] and op['penalty']==256.,'Different reference frame or penalty')
        near=ShellRule(None,'g5t512');near.bind_signed(xo,1000*ref['shell_J'],RE['shell_gradient'],{k:ref[k] for k in
                 ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
        separate=LoadedControl(sh,ex,cp,W,param,np.deg2rad(50.),sha256(json.dumps(op,sort_keys=True).encode()).hexdigest())
        _,g50,f50=separate.read(near,xo,do)
        ec,gc,gd,tau,st=cp.value(xo,separate.theta,do,param.penalty)
        close=lambda u,v:np.allclose(u,v,rtol=2e-7,atol=2e-8)
        check(near.traversals==0 and separate.allowed(f50) and separate.operator_identity==term['operator'] and
              all(close(v,RE[k]) for k,v in [('contact_gradient',gc),('contact_travel_gradient',gd),('projected_total',g50),('fixed_gap_travel',do)]) and
              all(close(f50[k],ref[k]) for k in ('projected_inf','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N')) and
              [f['active_nodes'] for f in st['fingers']]==[f['active_nodes'] for f in term['hand']['fingers']],
              'Current operator failed the independent 50 degree source replay')
        save(a.out/'independent_50_reference.json',dict(source=reference['receipt_sha256'],endpoint=term['endpoint_sha256'],actual=f50,
             shell_traversals=near.traversals,role='Independent control comparison at index 10'))
        from copy import copy
        from contact_H080_fixed_free50_phase_K36_chart_4f20805d import enrich_radial_chart,complete_native_metric,added_work
        from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
        from contact_F15_ritz_order_map_4f20805d import nested_tangent
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_H080_fixed_free50_phase_finer_fingers_4f20805d import differences
        from contact_cycle_4f20805d import Isometry
        fine,kept,added=enrich_radial_chart(sh)
        A1=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
        frame_file=a.out/'natural_radial_frame.json'
        if frame_file.exists():
            saved=json.loads(frame_file.read_bytes());refs=saved['files']
            check(saved['parent']==reference['receipt_sha256'] and saved['source_registration']==a.registration_sha256,'Different stored reference-map owner')
            def take(name,shape):
                row=refs[name];path=a.out/row['path']
                check(digest(path)==row['npz_sha256'],'Different native block '+name)
                with np.load(path,allow_pickle=False) as pack:v=pack['values'].copy()
                check(v.shape==shape and raw(v)==row['raw_sha256'],'Different native values '+name)
                return v
            aa=take('A',(6,1863))
            check(np.allclose(A1,aa,rtol=2e-10,atol=2e-11),'Stored frame differs from current six rows')
            A1=aa
            W1=np.concatenate([take('W_rows_'+str(j),(min(256,1863-j),1857)) for j in range(0,1863,256)])
            fine._reference=np.concatenate([take('H0_rows_'+str(j),(min(256,1863-j),1863)) for j in range(0,1863,256)])
            check(all(raw(v)==saved[k] for k,v in [('A',A1),('W',W1),('H0',fine._reference)]) and
                  np.array_equal(W1[kept,:1653],W) and not np.any(W1[added,:1653]) and
                  np.array_equal(fine._reference[np.ix_(kept,kept)],F['H0']),'Different preserved physical frame')
        else:
            check(max(np.linalg.norm(A1[:,kept]-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                  'Retained upper control rows changed at K36')
            A1[:,kept]=A
            metric=complete_native_metric(fine,A,F['H0'],guard)
            W1,inc=nested_tangent(sh,fine,A,W,A1,kept,added)
            check(W1.shape==(1863,1857) and np.array_equal(W1[kept,:1653],W) and not np.any(W1[added,:1653]),'Retained allowed coordinates changed')
            frame_data={'A':A1}
            for key,value in [('H0',fine._reference),('W',W1)]:
                for j in range(0,1863,256):frame_data[key+'_rows_'+str(j)]=value[j:j+256]
            refs=preserve_arrays(a.out,frame_data)
            save(a.out/'natural_radial_frame.json',dict(source_registration=a.registration_sha256,
                  parent=reference['receipt_sha256'],A=raw(A1),W=raw(W1),H0=raw(fine._reference),files=refs,
                  native_combination=metric,physical_inclusion=inc))
        z=embed(xo,1863,kept)
        cp1=Contact(fine,96,3072,param.radius)
        for original_band,target_band,expected in zip(cp.bands,cp1.bands,masses):
            check(all(np.array_equal(getattr(original_band,k),getattr(target_band,k)) for k in ('q','u','side')) and
                  raw(original_band.weights)==expected and target_band.weights.shape==original_band.weights.shape and
                  np.array_equal(target_band.weights>0,original_band.weights>0) and
                  np.linalg.norm(target_band.weights-original_band.weights)<=2e-12*np.linalg.norm(original_band.weights),
                  'Different material support or quadrature on the enlarged chart')
            target_band.weights=original_band.weights
        check([raw(b.weights) for b in cp1.bands]==masses and raw(cp1.rest_centers)==raw(cp.rest_centers),
              'Target fingertip physical weights or rest centers changed')
        ex1=copy(ex);ex1.shell=fine;ex1.W=ex1.Wrel=W1;ex1.constraint_rows=A1;ex1.iso=Isometry(fine)
        p1=argparse.Namespace(**vars(param));p1.K=36;ex1.args=p1;ex1.contact=cp1
        contract=dict(parent=reference,original_operator=term['operator'],K=36,M=8,h_mm=.8,source_rule='g5t512',
                      theta_deg=50.,index=10,finger_grid=[96,3072],penalty=256.,gap='fixed',end='free',
                      retained_phase_labels=fine.enrichment,A=raw(A1),W=raw(W1),H0=raw(fine._reference),centers=raw(cp1.rest_centers),
                      fingertip_weights=masses,material_source=reg['physical_geometry'],native_reference=reference['receipt_sha256'],
                      implementation=digest(__file__))
        id_new=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        c=LoadedControl(fine,ex1,cp1,W1,p1,separate.theta,id_new);c.refine_contact_switch=True
        report=dict(stage='embedded actual parent',registration=a.registration_sha256,source=reference['receipt_sha256'],origin=term['origin'],
                    six_jet=audit_field(sh,fine,xo,kept),pose=pose_inclusion(sh,fine,ex,ex1,xo,z,kept),
                    original=ref,embedded_x=raw(z),original_x=raw(xo),fixed_d=raw(do),frame=digest(a.out/'natural_radial_frame.json'))
        write=lambda:save(a.out/'radial_space_summary.json',report)
        write()
        def emit(item):
            with (a.out/'radial_tangents.jsonl').open('a',encoding='utf-8') as fi:fi.write(json.dumps(item,separators=(',',':'))+'\n')
        cache={}
        def rule(order,nt,cap,fraction):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:cache['fixed_samples']=attach(stream,a.grid_dir,a.kernel_cache_mib,
                        dict(parent=raw(xo),frame=raw(W1),material=reg['physical_geometry'],nt=nt,order=order),guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            initial_file=a.out/'initial_embedded_shell.npz'
            if initial_file.exists():
                with np.load(initial_file,allow_pickle=False) as bank:
                    gs=bank['gs'].copy();buried=json.loads(bank['metadata'].item());work=buried['work']
                check(buried['operator']==c.operator_identity and buried['x']==raw(z) and
                      gs.shape==(1863,) and raw(gs)==work['target_gradient'] and np.array_equal(gs[kept],RE['shell_gradient']),
                      'Different initial source work or field')
            else:
                gs,work=added_work(high.stream,z,kept,added,RE['shell_gradient'],ref,guard)
                with tempfile.NamedTemporaryFile(dir=a.out,delete=False) as out:
                    np.savez_compressed(out,gs=gs,metadata=json.dumps(dict(operator=c.operator_identity,x=raw(z),work=work),sort_keys=True))
                    out.flush();os.fsync(out.fileno());temporary=Path(out.name)
                temporary.replace(initial_file)
            high.bind_signed(z,1000*ref['shell_J'],gs,{k:ref[k] for k in
                ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            high.stream=ShoulderMomentTangent(high.stream,emit)
            start=c.read(high,z,do);ec1,gc1,gd1,tau1,st1=cp1.value(z,c.theta,do,param.penalty)
            check(close(gc1[kept],gc) and close(gd1,gd) and close(tau1,tau) and close(ec1,ec) and
                  close(start[1][:1653],g50) and close(start[1],W1.T@(gs+gc1)) and
                  [v['active_nodes'] for v in st1['fingers']]==[v['active_nodes'] for v in st['fingers']]
                  and all(close(start[2][k],ref[k]) for k in
                    ('total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N')),
                  'Embedding changed contact, torques, complete retained gradient or energy')
            report.update(stage='actual added directions',added_work=work,full_initial=start[2],
                          old_projection_inf=float(np.max(abs(start[1][:1653]))),new_204_projection_inf=float(np.max(abs(start[1][1653:]))),
                          full_initial_gradient_sha256=raw(start[1]),initial_shell_sha256=raw(gs))
            write()
            result=stationary_field(a.out/'field',c,high,start,(z,do),term['origin'],contract,guard,rule,term['face'])
            report.update(stage=result['stage'],final=result['final'],terminal=digest(a.out/'field'/'terminal.json'))
            if result['stage']=='complete':
                report.update(spectrum_head=result['spectrum_head'],source_axes=result['source_axes'],
                              face_grid=result['face']['grid'],physics=compare_values(ref,result['final']),
                              faces=differences(term['face']['envelope'],result['face']['envelope']),
                              vectors=result['finger_vectors'],original_vectors=sm['vectors'])
            write();return 0 if result['stage']=='complete' else 2
        finally:
            if cache:save(a.out/'fixed_geometry_cache.json',cache)
            high.stream.close()


def main(a):
    require(digest(a.registration)==a.registration_sha256,'Different physical history registration')
    reg=json.loads(a.registration.read_bytes())
    base=BASE/reg['pad_profile']
    require(digest(base)==reg['pad_profile_sha256'] and digest(Path(profiles.__file__))==
            reg['implementations'][Path(profiles.__file__).name],'Different actual fingertip runtime')
    profile=json.loads(base.read_bytes())
    if a.weight_source:
        require(digest(a.weight_source)==a.weight_source_sha256,'Different donor quadrature registration')
        if a.stage=='select':
            argv=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile','registered_arrays','--stage','execute']
            return subprocess.run(argv).returncode
    if a.stage=='probe':return profiles.probe(a,profile)
    if a.stage=='execute':return execute(a,reg,profile)
    for name,overrides in [('native',{}),('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                           ('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                           ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):env[key]='1'
        argv=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        rc=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if rc not in (0,3):return rc
        if rc==0:return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No matching originally measured fingertip weights')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select');parser.add_argument('--profile',default='selection')
    parser.add_argument('--weight-source',type=Path);parser.add_argument('--weight-source-sha256')
    a=parser.parse_args()
    if bool(a.weight_source)!=bool(a.weight_source_sha256):parser.error('Incomplete material-weight registration')
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Provide a complete radial continuation registration')
    try:sys.exit(main(a))
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-5200:]))
        raise

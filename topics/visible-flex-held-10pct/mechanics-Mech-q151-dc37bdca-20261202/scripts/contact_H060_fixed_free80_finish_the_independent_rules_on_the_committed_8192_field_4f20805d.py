"""Continue the two independent rules and the original face on the committed H060/80 field."""
import argparse
import ast
from copy import copy
from hashlib import sha1, sha256
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PAIR='contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.py'
PHYS='contact_H060_fixed_free80_4197_from_its_complete_8192_gradient_and_4096_secants_4f20805d'
JOINT='contact_H060_80_two_radii_joint_parent_4f20805d'
TERMINAL='contact_source_higher_angular_terminal_4f20805d'
TILES='contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d'
SIGNED={PAIR:'9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8',
        PHYS+'.py':'0c008110556f853633cb922b886813d1451dd1c0ec6c44a3ac6611712cccc60c',
        JOINT+'.py':'e7f578e26ee65679fbe3abacc28ac1ef75d9f2fe8f4696fbcaf807fdf6e2fdd1',
        TERMINAL+'.py':'ff1c7704c61595a9e029bf38a6fc38ef389d9d68277b60a0656e199c0695de94',
        TILES+'.py':'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e'}
PREFIX='field/correct_8192/'
MARK='H060_fixed_free80_independent_source_origin.json'
RESULT='H060_fixed_free80_independent_material_sources_and_original_face.json'
CARRY='inherited_H060_same_field_source_and_face_records.json'
RULES=('g5t4096','g3t4096')


def check(value,message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def signed(pair):
    path=BASE/pair[0]
    check(digest(path)==pair[1],'Different signed input '+pair[0])
    return json.loads(path.read_bytes())


def put(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(value,separators=(',',':'),allow_nan=False)+'\n')
    tmp.replace(path)


def profile():
    path=HERE.with_name(PAIR)
    check(digest(path)==SIGNED[PAIR],'Different original paired implementation')
    defs=[n.value for n in ast.parse(path.read_text()).body if isinstance(n,ast.Assign) and
          any(isinstance(t,ast.Name) and t.id=='PROFILE' for t in n.targets)]
    check(len(defs)==1 and isinstance(defs[0],ast.Call) and isinstance(defs[0].func,ast.Name) and
          defs[0].func.id=='dict' and not defs[0].args,'Different numerical environment declaration')
    env={k.arg:ast.literal_eval(k.value) for k in defs[0].keywords}
    check(all(k and isinstance(v,str) for k,v in env.items()),'Invalid numerical environment')
    if any(os.environ.get(k)!=v for k,v in env.items()):
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],dict(os.environ,**env))


def settings(q):
    return {k:v for k,v in q.items() if k!='continued'}


def child_args(a,request,phys):
    registration=signed(request['reader_plan'])
    owner=signed(registration['physical_plan'])
    job=signed(owner['original_job'])
    check(owner['worker'][1]==digest(Path(phys.__file__)) and job['script']==Path(phys.__file__).name,
          'Different 4197 controller registration')
    argv=job['args']
    arg=lambda k:argv[argv.index(k)+1]
    path=arg('--plan')
    check(path.startswith('{task}/'),'Different physical plan path')
    child=copy(a)
    child.plan=BASE/path[7:];child.plan_sha256=arg('--plan-sha256')
    child.resume=BASE/owner['original_request'][0];child.resume_sha256=owner['original_request'][1]
    signed(owner['original_request'])
    check(digest(child.plan)==child.plan_sha256,'Different controller plan')
    child.tile_rings=int(arg('--tile-rings'));child.kernel_cache_mib=float(arg('--kernel-cache-mib'))
    child.checkpoint=child.checkpoint_sha256=None
    child.out=a.grid_dir/'registered_model_input';child.grid_dir=a.grid_dir/'original_model'
    return child


def restore(a,q,baseline,r,marker):
    from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
    current=r['current'];pointer=r['raw_pointer']
    check(r['verified_archive_read'] and r['archive']==baseline and current['step']==1 and
          pointer['record']==dict({k:current[k] for k in ('step','x','d','g','field')},member=current['member']['sha256']),
          'Different committed current field')
    files=q['source_434_members']
    for name,ref in ((PREFIX+'accepted.npz',current['member']),(pointer['source']['member'],pointer['source'])):
        check(files[name]==[ref['bytes'],ref['sha256']],'Different current member')
    row=r['independent_cursors']
    check(len(row)==1 and (row[0]['rule'],row[0]['done'],row[0]['total'])==(RULES[0],3040,4436) and
          files[PREFIX+RULES[0]+'_tiles.npz']==[row[0]['record']['bytes'],row[0]['record']['sha256']],
          'Different original independent cursor')
    later=q.get('continued')
    arc=baseline
    if later:
        arc=later['archive'];prior=signed(later['request']);job=signed(later['job'])
        check(settings(prior)==settings(q) and job['script']==HERE.name and job['args'][:4]==
              ['--plan','{task}/'+later['request'][0],'--plan-sha256',later['request'][1]] and
              arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],'Different postprocessing run')
    path=a.grid_dir/'signed_postprocessing_source.zip'
    archive_download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],'Different physical ZIP')
    cursors=a.out/'independent';cursors.mkdir(parents=True,exist_ok=True)
    capsule=a.out/'source434';capsule.mkdir(parents=True,exist_ok=True)
    previous={}
    with ZipFile(path) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate checkpoint member')
        if later:
            m=json.loads(z.read(MARK))
            check(m==dict(marker,request_sha256=later['request'][1]),'Different later checkpoint origin')
        for name,(size,sha) in files.items():
            leaf=Path(name).name
            data=z.read('source434/'+leaf if later else name)
            check(len(data)==size and sha256(data).hexdigest()==sha,'Different 434 '+name)
            (capsule/leaf).write_bytes(data)
        first=RULES[0]+'_tiles.npz'
        (cursors/first).write_bytes((capsule/first).read_bytes())
        if later:
            for tag in RULES:
                leaf=tag+'_tiles.npz'
                if 'independent/'+leaf in names:
                    (cursors/leaf).write_bytes(z.read('independent/'+leaf))
                elif tag==RULES[0]:
                    raise ValueError('Missing later primary independent cursor')
            for report in (CARRY,RESULT):
                if report in names:
                    value=json.loads(z.read(report))
                    check(value['origin']==marker,'Different later measured field')
                    previous.setdefault('source_results',{}).update(value.get('source_results',{}))
                    if value.get('face'):
                        previous['face']=value['face']
    if previous:
        put(a.out/CARRY,dict(previous,origin=marker))
    check(json.loads((capsule/'accepted.json').read_bytes())==pointer['record'],'Different original accepted pointer')
    put(a.out/MARK,dict(marker,request_sha256=a.plan_sha256))
    return previous


def run(a):
    import importlib
    import numpy as np
    for name,sha in SIGNED.items():
        check(digest(HERE.with_name(name))==sha,'Different source '+name)
    phys=importlib.import_module(PHYS)
    joint=importlib.import_module(JOINT)
    check(digest(a.plan)==a.plan_sha256,'Different single-field request')
    q=json.loads(a.plan.read_bytes())
    request=signed(q['request_448']);job=signed(q['job_448'])
    check(job['script']=='contact_H060_fixed_free80_restore_the_committed_8192_pointer_with_its_paired_archive_4f20805d.py'
          and job['args'][:4]==['--request','{task}/'+q['request_448'][0],'--request-sha',q['request_448'][1]]
          and request['paired_field_receipt']==q['receiver_447'],'Different original paired field request')
    r=signed(q['receiver_447']);arc=request['paired_archive']
    check((arc['run_id'],arc['job_id'],arc['archive_id'],arc['archive_bytes'],arc['archive_sha256'])==
          (47914206687,146959627476,16123084372,6391056,'9422a52f5f996f295d2d3785c17cfbe8d0f1efd2c21463c96986f5cc42a91967'),
          'Different registered step-one archive')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    marker=dict(worker=digest(HERE),base=sha256(json.dumps(settings(q),sort_keys=True,separators=(',',':')).encode()).hexdigest(),
                source_434=arc,receipt=q['receiver_447'],original_cycle_sha256=q['cycle'][1])
    prior=restore(a,q,arc,r,marker)
    capsule=a.out/'source434';target=a.out/'independent'
    old_report=json.loads((capsule/'response.json').read_bytes())
    current=r['current']
    check(old_report['stationary'] and old_report['source']=='g5t8192' and old_report['field']==current['field'] and
          (old_report['iterate_sha256'],old_report['x'],old_report['d'])==
          (current['member']['sha256'],current['x'],current['d']),'Different 434 stationary field response')
    doc=dict(origin=marker,stage='preparing registered model',old_native_145_states_npz_reread=False,
             new_equilibria=0,new_8192_material_tiles=0,current=current,source_results={},face=None)
    flush=lambda:put(a.out/RESULT,doc)
    flush()
    parents=[];entered=[]
    def read_cycle(q0,anchor):
        location=BASE/q['cycle'][0]
        data=location.read_bytes()
        check(len(data)==564003 and sha256(data).hexdigest()==q['cycle'][1] and
              sha1(b'blob 564003\0'+data).hexdigest()==q['cycle_git_blob'] and
              (q0['artifact_id'],q0['zip_bytes'],q0['zip_sha256'],q0['receipt_sha256'])==
              (15670344876,1337051,'31d53cd70618008583093104232e7a1dfda8a37c1d1818feb5e9b1df20a803e7',
               'ba8d5644a2b66088f88b654fb59937c1297e72dc5306da85a185af3b2c34cfea') and
              str(q0['run'])=='46979218720' and q0['case']=='resume-contact-h060-fixed-free-L2' and
              q0['source_sha']=='394640d9d1a79e4ce556fc6dba7dcfa969b0e94e','Different original fixed/free cycle')
        rec=json.loads(data);p=rec['parameters']
        check(len(rec['states'])==145 and (p['h'],p['gap'],p['end'],p['K'],p['M'])==(.6,'fixed','free',12,8)
              and (anchor['kind'],anchor['index'],anchor['theta_deg'],anchor['direction'])==
              ('registered-angular-peak',16,80,'increasing') and anchor['registered_control']['M']==28,
              'Different signed cycle or angular pressure anchor')
        parents.append(anchor['endpoint_sha256'])
        doc.update(cycle_member=q['cycle'],cycle_git_blob=q['cycle_git_blob'],model_anchor=anchor['endpoint_sha256'],
                   stage='signed fixed/free cycle read for registered M28 frame')
        flush()
        return rec

    body=inspect.getsource(joint.physical_parent)
    before="    native,_,_,ident=native_archive(pp['original'],folder)\n    orig=endpoint(reg,native,ident,folder);fr=orig['frame']"
    after="    native=read_cycle(pp['original'],reg)\n    orig=endpoint(reg,native,None,folder);fr=orig['frame']"
    body=phys.frozen_owner.prior.adapt(body,before,after)
    scope=dict(joint.physical_parent.__globals__,read_cycle=read_cycle)
    exec(compile(body,str(HERE)+'::registered_fixed_cycle_parent','exec'),scope)
    parent_builder=scope['physical_parent']
    keep=phys.frozen_owner.retain_model_receipt
    def model_only(source):
        source=keep(source)
        start="            measurement=fill(high,saved['fields']['shell_gradient'],f,'g5t4096')"
        stop="            previous_face=dict(grid=s['face_grid']"
        check(source.count(start)==source.count(stop)==1 and source.index(start)<source.index(stop),
              'Different old search warm start or registered face')
        return source[:source.index(start)]+"            start=None\n"+source[source.index(stop):]

    def post(folder,ctrl,parent,start,seed,origin,contract,guard,build,old_face,axes,proof):
        tiles=importlib.import_module(TILES)
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        check(not entered and len(parents)==1 and start is None and parent.name=='g5t4096' and
              ctrl.p.gtol==2e-5 and not ctrl.soft and ctrl.p.end=='free' and ctrl.W.shape==(4203,4197)
              and ctrl.A.shape==(6,4203) and origin['index']==16 and list(old_face['grid'])==[96,512],
              'Different controller, field or registered face')
        entered.append(True)
        raw=phys.raw
        high=build(5,8192,32,0.)
        try:
            initial=proof['complete_8192_rule']
            identity=dict(operator=ctrl.operator_identity,A=raw(ctrl.A),W=raw(ctrl.W),H0=raw(ctrl.shell._reference),
                          original_x=initial['actual']['x_sha256'],origin=origin,
                          original_gradient=initial['shell_gradient']['raw_sha256'],source=high.stream.rule,
                          source_kernel=proof['current_8192_cursor']['identity']['kernel'])
            frame=json.loads((folder.parent/'reference/frame.json').read_bytes())
            check(identity['H0']==frame['checks']['joint_H0_sha256'] and identity['A']==proof['physical_field']['frame']['A']
                  and identity['W']==proof['physical_field']['frame']['W'],'Different physical reference or held space')
            with np.load(capsule/'accepted.npz',allow_pickle=False) as f:
                m=json.loads(f['metadata'].item());x,d,g=(f[k].copy() for k in ('x','d','gradient'))
            check(m['identity']==identity and (raw(x),raw(d),raw(g))==(current['x'],current['d'],current['g'])
                  and (x.shape,d.shape,g.shape)==((4203,),(2,),(4203,)) and not np.any(d) and m['step']==1 and
                  (m['x'],m['d'],m['g'])==(current['x'],current['d'],current['g']) and m['field']==current['field']
                  and m['field']['source_rule']=='g5t8192','Different accepted vector, operator or correction origin')
            def no_integral(*args,**kwargs):
                raise ValueError('Attempt to reintegrate the committed 8192 field')
            with patch.object(high.stream,'evaluate',no_integral):
                high.bind_signed(x,m['shell_Nmm'],g,{k:m['field'][k] for k in phys.FIELDS})
                state=ctrl.read(high,x,d)
            check(high.traversals==0 and raw(state[1])==m['projected']==q['projected_total'] and
                  abs(state[0]/1000-m['field']['total_potential_J'])<1e-12 and ctrl.allowed(state[2]),
                  'Different signed primary force, energy or stationarity')
        finally:
            high.stream.close()
        doc.update(stage='committed 8192 primary verified',identity=identity,primary=m['field'],
                   projected_total=m['projected'],registered_face_grid=list(old_face['grid']))
        flush()

        for tag in RULES:
            rule=parent if tag==RULES[0] else build(3,4096,16,0.)
            try:
                file=target/(tag+'_tiles.npz')
                group=dict(root=identity,accepted=raw(x),check=tag)
                stream=rule.stream
                key=dict(group=group,source=stream.rule,state_sha256=[raw(x)],
                         scalar=digest(HERE.with_name('contact_parent_stream_rule_4f20805d.py')),
                         schedule_length=len(stream.schedule),material_rows_per_tile=len(stream.schedule[0][2]))
                def done(path):
                    _,meta=tiles.unpack(path,key)
                    count=meta['done']
                    check(isinstance(count,int) and 0<=count<=len(stream.schedule),'Different independent tile count')
                    return count
                if tag==RULES[0]:
                    check(done(capsule/file.name)==3040 and len(stream.schedule)==4436,
                          'Original G5 partial does not belong to this frame, source, point and schedule')
                number=done(file) if file.is_file() else 0
                check(tag!=RULES[0] or number>=3040,'A retained 4096 tile would be repeated')
                old=prior.get('source_results',{}).get(tag)
                if old:
                    check(number==len(stream.schedule) and old['checkpoint_sha256']==digest(file),
                          'Missing or different previously completed independent source')
                doc.update(stage='reading '+tag,current_rule=tag,starting_tile=number)
                flush()
                good,counts=tiles.shells(rule,[x],group,file,guard)
                check(good[0] and counts['restored']==number and counts['tiles_total']==len(stream.schedule)
                      and counts['newly_built']==len(stream.schedule)-number,'Incomplete independent material source')
                obs=ctrl.read(rule,x,d)[2]
                check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                      (current['x'],current['d'],identity['operator'],tag),'Different independent field or rule')
                result=dict(observed=obs,stationary=ctrl.allowed(obs),checkpoint_sha256=digest(file))
                if old:
                    check({k:old[k] for k in result}==result,'Restored independent response changed')
                doc['source_results'][tag]=dict(result,tiles=counts)
                flush()
            finally:
                if rule is not parent:
                    rule.stream.close()
        face_owner=dict(x=current['x'],d=current['d'],endpoint=current['member']['sha256'],
                        operator=identity['operator'],grid=list(old_face['grid']),index=origin['index'])
        face=prior.get('face')
        if face:
            check(face['owner']==face_owner and all(tag in prior['source_results'] for tag in RULES),
                  'Different previously completed face or source set')
        else:
            guard()
            _,_,_,_,hand=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            level=read_level(ctrl.shell,[('loaded',origin['index'],{'fingers':hand['fingers']},x,d)],*old_face['grid'])[0]
            face=dict(owner=face_owner,extrema=level['extrema'],envelope=envelope(level))
        doc.update(stage='two same-field independent rules and original face read',
                   current_rule=None,face=face,face_restored=bool(prior.get('face')))
        flush()
        return dict(stationary=True)

    def restored_frame(child):
        check(child.checkpoint is None,'Unexpected additional correction registration')
        file=child.out/'reference/frame.json'
        check(file.is_file(),'Missing registered 4203-coordinate frame')
        frame=json.loads(file.read_bytes())
        for key in ('cross','local_self','phase_modes'):
            spec=frame['arrays'][key]
            check(digest(file.parent/spec['path'])==spec['npz_sha256'],'Different stored model array '+key)

    child=child_args(a,request,phys)
    check(phys.old.physical_parent is joint.physical_parent,'Different bound pressure-parent constructor')
    with patch.object(phys.old,'physical_parent',parent_builder), \
         patch.object(phys.frozen_owner,'retain_model_receipt',model_only), \
         patch.object(phys,'restore_checkpoint',restored_frame),patch.object(phys,'solve',post):
        status=phys.run(child)
    check(status==0 and len(entered)==len(parents)==1 and doc['face'] and set(doc['source_results'])==set(RULES),
          'Single-field postprocessing did not finish')
    return 0


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True)
    p.add_argument('--minutes',type=float,default=270.)
    args=p.parse_args()
    try:
        profile()
        sys.exit(run(args))
    except Exception as exc:
        put(args.out/'H060_single_field_postprocessing_stop.json',
            dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

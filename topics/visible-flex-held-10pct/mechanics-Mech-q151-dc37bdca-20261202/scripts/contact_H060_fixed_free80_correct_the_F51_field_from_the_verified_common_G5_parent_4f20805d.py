"""Continue the H060/free 80-degree field in the registered F51 held space after a measured G5 failure."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
from types import FunctionType, SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H060-free80-F51-signed-parent-correction-v1'
ORIGIN = 'H060_F51_search_origin.json'
SUMMARY = 'H060_F51_field_sources_and_common_middle.json'


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with Path(path).open('rb') as f:
        h = sha256()
        for data in iter(lambda: f.read(1 << 20), b''):
            h.update(data)
        return h.hexdigest()


def local(ref):
    check(isinstance(ref,list) and len(ref)==2 and isinstance(ref[0],str), 'Missing signed local file')
    path = (BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path)==ref[1], 'Different signed file '+ref[0])
    return path


def doc(ref):
    return json.loads(local(ref).read_bytes())


def module(ref):
    path = local(ref)
    value = importlib.import_module(path.stem)
    check(Path(value.__file__).resolve()==path, 'Different Python module '+ref[0])
    return value


def save(path, value):
    path = Path(path)
    data = (json.dumps(value,separators=(',',':'),sort_keys=True,allow_nan=False)+'\n').encode()
    check(len(data)<100000, 'Registration exceeds the small-file limit')
    path.parent.mkdir(parents=True,exist_ok=True)
    pending = path.with_suffix('.writing')
    pending.write_bytes(data)
    pending.replace(path)


def request(ref):
    p = doc(ref)
    check(p['schema']==SCHEMA and p['entry']==[str(HERE.relative_to(BASE)),digest(HERE)],'Different F51 driver')
    # The unsigned future values are intentionally empty in the template.
    check(p['archive'] and p['completed_4197_receipt'] and p['completed_reader_request'] and
          p['registration_request'],'The measured common G5 and the signed F51 registration request are required')
    q = doc(p['registration_request'])
    sample = doc(p['registration_template'])
    for key in ('archive','completed_4197_receipt','completed_reader_request'):
        check(sample[key] is None and q[key]==p[key],'Different measured 4197 input '+key)
    check(q==dict(sample,archive=p['archive'],completed_4197_receipt=p['completed_4197_receipt'],
                  completed_reader_request=p['completed_reader_request']) and q['entry']==p['registration_worker'],
          'Different F51 geometry or source contract')
    for item in p['implementations']:
        local(item)
    return p


def producer(ref, run, source, attempt):
    p = request(ref)
    path = Path(ref[0])
    jobpath = path.with_name(path.stem+'_job.json')
    job = json.loads((BASE/jobpath).read_bytes())
    expected = ['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
                '--grid-dir','{grid}','--out','{out}','--minutes','270']
    check(job['script']==HERE.name and job['args']==expected,'Different F51 physical job')
    return dict(schema=SCHEMA,entry=p['entry'],request=ref,job=[str(jobpath),digest(BASE/jobpath)],case=job['name'],
                run_id=int(run),source_commit=source,run_attempt=int(attempt),registration=p['registration_request'],
                old_archive=p['archive'],old_receipt=p['completed_4197_receipt'],held_space=[4227,4221])


def checked_archive(spec, path):
    from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
    archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Different physical ZIP')


def restore_work(p,a):
    later = p['continued']
    if later is None:
        return
    arc = later['archive']
    prior = request(later['request'])
    check({k:v for k,v in p.items() if k!='continued'}=={k:v for k,v in prior.items() if k!='continued'},
          'Different physical field or F51 continuation')
    archive = a.grid_dir/'prior_F51.zip'
    checked_archive(arc,archive)
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())), 'Duplicate F51 archive member')
        mark = json.loads(z.read(ORIGIN))
        expected = producer(later['request'],arc['run_id'],arc['source_commit'],mark['run_attempt'])
        check(mark==expected and later['job']==expected['job'] and
              arc['archive_name']=='q151-extension-%d-%d-%s'%(mark['run_id'],mark['run_attempt'],mark['case']),
              'Different previous F51 producer')
        for info in z.infolist():
            if info.is_dir() or not info.filename.startswith('F51/'):
                continue
            name = PurePosixPath(info.filename)
            check(str(name)==info.filename and '..' not in name.parts and name.suffix in ('.json','.npz'),
                  'Unexpected F51 saved work name')
            if name.suffix=='.json':
                check(info.file_size<100000,'Oversize saved F51 JSON')
            dest = a.out/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists():
                with z.open(info) as orig:
                    h=sha256()
                    for blob in iter(lambda:orig.read(1<<20),b''):
                        h.update(blob)
                check(digest(dest)==h.hexdigest(),'Different pre-existing saved F51 work')
            else:
                with z.open(info) as orig,dest.open('xb') as f:
                    shutil.copyfileobj(orig,f,1<<20)


def embedded(stage, x):
    import numpy as np
    check(x.shape==(4203,), 'Different old physical vector')
    full=np.zeros(4227,dtype=x.dtype)
    full[stage.I]=x
    return full


def controller(stage, old, foot, reg, metadata):
    import numpy as np
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_F15_30deg_fine_4f20805d import raw
    bulk,shell,W,A=reg['bulk'],reg['shell'],reg['W'],reg['A']
    old_bulk=metadata['old_bulk']
    args=inspect.getclosurevars(old_bulk.sample.__func__).nonlocals
    base,geometry=args['old'],args['geom']
    check(old_bulk.sample.__func__.__module__=='contact_H060_two_radii_12_phase_geometry_4f20805d'
          and base.size==4119 and old_bulk.size==4131 and bulk.size==4155 and geometry is old_bulk._geom
          and (old.p.h,old.p.gap,old.p.end,old.p.radius,old.p.gtol,old.p.penalty)==(.6,'fixed','free',10.,2e-5,256.)
          and old.p.contact_radial==96 and old.p.contact_angular==3072 and old.theta==np.deg2rad(80.),
          'Different physical source chart, model or hand')
    def allowed(rows):
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different physical upper pose')
        return W
    shell.whitener=allowed
    try:
        ex=type(old.ex)(shell,None,old.p)
    finally:
        del shell.whitener
    ex.constraint_rows=A
    ex.W=ex.Wrel=W
    original=base._geom
    try:
        base._geom=geometry.source
        plain=type(old.cp)(bulk,96,3072,10.)
    finally:
        base._geom=original
    cp=augmented_contact(plain,shell,foot)
    contract=dict(schema=SCHEMA,old_operator=old.operator_identity,angle_index=16,
        physical=[4203,4227],allowed=[4197,4221],A=raw(A),W=raw(W),H0=raw(shell._reference),
        geometry=reg['registration']['geometry'][-1]['sha256'],patches=foot.patches,
        retained=raw(stage.I),added=raw(stage.J),registration=metadata['request'])
    token=sha256(stage.encoded(contract)).hexdigest()
    result=type(old)(shell,ex,cp,W,old.p,old.theta,token)
    check(not result.soft and result.operator_identity!=old.operator_identity and result.W.shape==(4227,4221)
          and result.A.shape==(6,4227),'Different F51 operator or allowed space')
    return result,contract


def stream_factory(reg,foot,folder,guard,rows):
    from contact_footprint_source_tangent_4f20805d import FootprintStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    class Physical(FootprintStream):
        def __init__(self,order,nt,cap):
            chart=reg['bulk']
            StreamedShell.__init__(self,chart,SimpleNamespace(geometry=chart._geom.source),None,
                                   'source',nt,None,cap,order,folder,0.,rows,guard)
            self.foot,self.size=foot,4227
    def build(order,nt,cap,part):
        key=(order,nt,cap)
        check(key in ((5,8192,32),(5,4096,32),(3,4096,16)) and part==0.,'Different signed material rule')
        return ShellRule(Physical(*key),'g%dt%d'%(order,nt))
    return build


def inherited_source(stage,p,archive,reg,foot,folder,guard,rule,obs,fields,energy_Nmm):
    from contact_F15_30deg_fine_4f20805d import raw
    from unittest.mock import patch
    import numpy as np
    tag=rule.name
    g,measured=stage.register_material_work(p['registration_request'],archive,reg,foot,tag,folder,guard)
    check(g.shape==(4227,) and np.isfinite(g).all() and raw(g[stage.J])==measured['added_work'] and
          raw(g[stage.I])==measured['retained_material_gradient'] and
          measured['owner']['rule']==rule.stream.rule, 'Different measured F51 material components')
    x=reg['x']
    rule.bind_signed(x,energy_Nmm,g,{k:obs[k] for k in fields})
    def refuse_integral(*args,**kwargs):
        raise ValueError('Already measured embedded material field')
    with patch.object(rule.stream,'evaluate',refuse_integral):
        u,stored,_=rule(x)
    check(u==energy_Nmm and raw(stored)==measured['embedded_gradient'],'Embedded source binding changed')
    return measured


def full_material(ctrl,rule,candidate,x,d,guard,origin):
    """Run the source stream's exact original scalar sums and full adjoint with an owned tile cursor."""
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    from types import MethodType
    stream=rule.stream
    leaf=candidate/'independent'/rule.name/'current_source_partial.npz'
    leaf.parent.mkdir(parents=True,exist_ok=True)
    key=dict(model=ctrl.operator_identity,origin=origin,rule=stream.rule,x=raw(x),d=raw(d),physical=4227,
             tiles=len(stream.schedule),rows=len(stream.schedule[0][2]),kernel=digest(Path(inspect.getfile(StreamedShell))))
    def resume(um,ub,g,area,peaks):
        if not leaf.exists():
            return 0,um,ub,g,area,peaks
        arrays,meta=unpack(leaf,key)
        done=meta['done']
        check(type(done) is int and 0<=done<=len(stream.schedule) and
              set(arrays)=={'energy','gradient','area','peaks'} and arrays['energy'].shape==(2,) and
              arrays['gradient'].shape==g.shape==(4227,) and arrays['area'].shape==(1,) and
              arrays['peaks'].shape==(3,2) and all(v.dtype==x.dtype for v in arrays.values()),
              'Different saved full F51 material accumulator')
        return done,*arrays['energy'],arrays['gradient'],arrays['area'][0],arrays['peaks']
    def checkpoint(done,um,ub,g,area,peaks):
        if done%32==0 or done==len(stream.schedule):
            packed(leaf,key,dict(energy=np.asarray([um,ub]),gradient=g,area=np.asarray([area]),peaks=peaks),done=done)
    if raw(x) in rule.values:
        return ctrl.read(rule,x,d)
    # Strict source SHA is registered in the request. Only the loop cursor and persistence change.
    from textwrap import dedent
    body=dedent(inspect.getsource(StreamedShell.evaluate))
    loop='    for i in range(len(self.schedule)):\n'
    body=replace_once(body,loop,
        '    first,um,ub,grad,area,peaks=resume(um,ub,grad,area,peaks)\n'
        '    for i in range(first,len(self.schedule)):\n')
    where='        area=min(area,float(np.min(j/ref_area)))\n'
    body=replace_once(body,where,where+'        checkpoint(i+1,um,ub,grad,area,peaks)\n')
    scope=dict(StreamedShell.evaluate.__globals__,resume=resume,checkpoint=checkpoint)
    exec(compile(body,str(HERE)+'::full_4227_material','exec'),scope)
    with patch.object(stream,'evaluate',MethodType(scope['evaluate'],stream)):
        return ctrl.read(rule,x,d)


def same_face(ctrl,x,d,origin,old_face,landmarks,read_level,envelope,target):
    from contact_F15_30deg_fine_4f20805d import raw
    owner=dict(operator=ctrl.operator_identity,x=raw(x),d=raw(d),step=digest(target/'accepted.npz'),
               index=origin['index'],grid=list(old_face['grid']))
    leaf=target/('face_'+owner['x']+'_'+owner['d']+'.json')
    def value_hash(value):
        return sha256(json.dumps(value,separators=(',',':'),sort_keys=True,allow_nan=False).encode()).hexdigest()
    if leaf.exists():
        rec=json.loads(leaf.read_bytes())
        value=rec['face']
        check(rec['owner']==owner and rec['face_sha256']==value_hash(value) and
              set(value)=={'grid','extrema','envelope'} and value['grid']==owner['grid'],'Different saved F51 face')
    else:
        level=read_level(ctrl.shell,[('loaded',origin['index'],{'fingers':landmarks['fingers']},x,d)],
                         *old_face['grid'])[0]
        value=dict(grid=old_face['grid'],extrema=level['extrema'],envelope=envelope(level))
        save(leaf,dict(owner=owner,face_sha256=value_hash(value),face=value))
    return value,dict(file=leaf.name,bytes=leaf.stat().st_size,sha256=digest(leaf))


def lift_partial(stage,p,archive,reg,rule,identity,target,folder,guard,receipt):
    """Lift a measured prefix at x1, then let the original full source loop start at its next tile."""
    import numpy as np
    from io import BytesIO
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    tag=rule.name
    c=receipt['cursors'].get(tag)
    if c is None or c['done']==0:
        return
    stream=rule.stream
    x=reg['x']
    with ZipFile(archive) as z,np.load(BytesIO(stage.zip_member(z,c['member'])),allow_pickle=False) as f:
        m=json.loads(f['metadata'].item())
        old={k:f[k].copy() for k in m['payload']}
    original=receipt['verified_primary']['receipt']['identity']
    cid=m['identity']
    check(m['payload']==c['payload']=={k:raw(v) for k,v in old.items()} and set(old)==
          {'U','G','area','lo','hi','valid'} and old['G'].shape==(1,4203) and old['U'].shape==(1,2) and
          old['valid'].tolist()==[True] and cid==c['identity'] and
          cid['group']==dict(root=original,accepted=receipt['accepted']['x'],check=tag) and
          cid['state_sha256']==[receipt['accepted']['x']] and cid['source']==stream.rule and
          cid['schedule_length']==c['total']==len(stream.schedule) and m['done']==c['done'] and
          0<m['done']<=len(stream.schedule) and cid['material_rows_per_tile']==len(stream.schedule[0][2]) and
          cid['scalar']==digest(HERE.with_name('contact_parent_stream_rule_4f20805d.py')),
          'Different measured old material prefix')
    next_key=dict(cid,group=identity,state_sha256=[raw(x)])
    if target.is_file():
        data,progress=unpack(target,next_key)
        check(m['done']<=progress['done']<=len(stream.schedule) and data['G'].shape==(1,4227),
              'Lost lifted old source work')
        return
    dest=folder/(tag+'_supplement_to_old_prefix.npz')
    extra_key=dict(kind='F51 new work on measured 4197 prefix',old=c['member'],next=next_key)
    start=0
    totals=np.zeros(26)
    if dest.is_file():
        kept,meta=unpack(dest,extra_key)
        start=meta['done']
        totals=kept['added_work_probe_and_energy']
        check(0<=start<=m['done'] and totals.shape==(26,), 'Invalid incremental material cursor')
    direction=np.sin(.827*(1+np.arange(4203)))
    direction/=np.linalg.norm(direction)
    for i in range(start,m['done']):
        guard()
        block,_=stream.block(i)
        v,_=stage._tile_work(block,x[stage.I],direction,i==0 or i+1==m['done'])
        totals+=v
        if (i+1)%32==0 or i+1==m['done']:
            packed(dest,extra_key,dict(added_work_probe_and_energy=totals),done=i+1)
    energy=float(old['U'][0].sum())
    probe=float(old['G'][0]@direction)
    check(abs(totals[-1]-energy)<=2e-8+2e-8*abs(energy) and
          abs(totals[-2]-probe)<=2e-8+2e-7*abs(probe),'Changed retained partial source work')
    g=np.empty((1,4227),dtype=old['G'].dtype)
    g[0,stage.I]=old['G'][0]
    g[0,stage.J]=totals[:24]
    old['G']=g
    packed(target,next_key,old,done=m['done'])
    save(folder/(tag+'_lifted_prefix.json'),dict(previous=c['member'],tiles=m['done'],new=extra_key,
         added_work=raw(g[0,stage.J]),old_gradient=raw(g[0,stage.I]),new_checkpoint=digest(target)))


def signed_independent(stage,p,archive,reg,foot,folder,guard,receipt,fields):
    from io import BytesIO
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import shells
    def evaluate(rule,states,group,target,test_guard):
        x,=states
        if raw(x)!=reg['registration']['embedded_x']:
            return shells(rule,states,group,target,test_guard)
        tag=rule.name
        c=receipt['cursors'].get(tag)
        record=receipt['current_sources'].get(tag)
        if c and c['done']==c['total'] and record:
            with ZipFile(archive) as z,np.load(BytesIO(stage.zip_member(z,c['member'])),allow_pickle=False) as f:
                meta=json.loads(f['metadata'].item())
                check(raw(f['U'])==meta['payload']['U']==c['payload']['U'] and f['U'].shape==(1,2),
                      'Different complete independent energy')
                energy=float(f['U'][0].sum())
            inherited_source(stage,p,archive,reg,foot,folder,guard,rule,record['observed'],fields,energy)
            return [True],dict(retained_4197_tiles=c['total'],new_full_4227_tiles=0,added_components=24)
        lift_partial(stage,p,archive,reg,rule,group,target,folder,guard,receipt)
        return shells(rule,states,group,target,test_guard)
    return evaluate


def replace_once(text,old,new):
    check(text.count(old)==1,'Different signed solver boundary: '+old[:80])
    return text.replace(old,new)


def search(phys,ctrl,build,guard,working,seed_state,high_seed,truth,old_face,independent):
    """Use the signed H060 search arithmetic with F51-owned states, material work and secants."""
    from contact_F15_30deg_fine_4f20805d import raw
    import numpy as np
    source=inspect.getsource(phys.solve)
    begin='        x,d,state=accepted(folder,ctrl,high,parent,proof)\n'
    cutoff="        step=0;pointer=target/'accepted.npz'\n"
    check(source.count(begin)==source.count(cutoff)==1 and source.index(begin)<source.index(cutoff),
          'Different original 4197-only initializer')
    source=source[:source.index(begin)]+'''        x,d,state,identity=read_expanded_start(high)
        def actual(candidate,tx,td):
            return trial_material(ctrl,high,candidate,tx,td,guard,origin)
'''+source[source.index(cutoff):]
    # Replaying earlier F51 decisions reconstructs the same contact anchors. The scalar
    # accumulator restores completed rule tiles; the stored step-0 parent is never re-integrated.
    start="        step=0;pointer=target/'accepted.npz'\n"
    end="        material=ctrl.W.T@(ctrl.shell._reference@ctrl.W)\n"
    check(source.count(start)==source.count(end)==1,'Different signed restart boundaries')
    source=source[:source.index(start)]+'''        step=0
        retain_state(target,identity,x,d,state,0,high)
        secants,groups=[],[]
'''+source[source.index(end):]
    source=replace_once(source,"source='g5t4096',gradient_source=","source='F51 natural Hessian, no inherited secants',gradient_source=")
    source=replace_once(source,"        for it in range(step,step+12):","        for it in range(step,previous_steps+12):")
    source=replace_once(source,"                vectors,_=unpack(bank,key);v=vectors['step']",
        "                assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=None,guard=guard)\n"
        "                vectors,_=unpack(bank,key);v=vectors['step']")
    source=replace_once(source,"x,d,state=tx,td,trial;write_state(target,", "x,d,state=tx,td,trial;retain_state(target,")
    source=replace_once(source,"                    packed(target/('accepted_secant_%d.npz'%it),",
        "                    retain_secant(target/('accepted_secant_%d.npz'%it),")
    source=replace_once(source,"save(target/('trial_%d_%d.json'%(it,j)),", "retain_trial(target/('trial_%d_%d.json'%(it,j)),")
    source=replace_once(source,"        save(target/'response.json',report)\n        if report",
        "        check(len(seen_steps)>=previous_steps+1,'A saved accepted F51 decision did not replay')\n"
        "        save(target/'response.json',report)\n        if report")
    source=replace_once(source,"has,_=shells(rule,[x],", "has,_=independent(rule,[x],")
    face_call="            level=read_level(ctrl.shell,[('loaded',origin['index'],{'fingers':landmarks['fingers']},x,d)],*old_face['grid'])[0]\n"
    face_put="            report['face']=dict(grid=old_face['grid'],extrema=level['extrema'],envelope=envelope(level))\n"
    source=replace_once(source,face_call+face_put,
        "            report['face'],report['face_source']=same_face(ctrl,x,d,origin,old_face,landmarks,read_level,envelope,target)\n")
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    def retain_secant(path,key,arrays,**kw):
        if path.exists():
            old,meta=unpack(path,key)
            check(set(old)==set(arrays) and all(raw(old[k])==raw(v) for k,v in arrays.items())
                  and all(meta[k]==v for k,v in kw.items()),'Different previously committed F51 secant')
        else:
            packed(path,key,arrays,**kw)
    def retain_trial(path,value):
        requested=value['source_cache']['relative_path']
        check(requested in trial_sources,'Missing observed material provenance')
        value=dict(value,source_cache=trial_sources.pop(requested))
        if path.exists():
            check(json.loads(path.read_bytes())==value,'Different previously observed F51 trial')
        else:
            save(path,value)
    seen_steps=[]
    target=working/'correct_8192'
    target.mkdir(parents=True,exist_ok=True)
    def retain_state(target_arg,identity,x,d,state,step,rule):
        check(target_arg==target and step==len(seen_steps),'Nonconsecutive F51 search replay')
        transactions=target/'history'
        node=transactions/('accepted_%04d'%step)
        node.mkdir(parents=True,exist_ok=True)
        path=node/'accepted.npz'
        flag=node/'accepted.json'
        if flag.exists():
            saved=json.loads(flag.read_bytes())
            check(digest(path)==saved['member'] and (saved['step'],saved['x'],saved['d'],saved['field'])==
                  (step,raw(x),raw(d),state[2]),'Different measured F51 state')
            with np.load(path,allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
                check(m['identity']==identity and m['projected']==raw(state[1]) and
                      raw(f['x'])==raw(x) and raw(f['d'])==raw(d) and
                      raw(f['gradient'])==saved['g']==raw(rule(x)[1]) and m['shell_Nmm']==rule(x)[0],
                      'Different saved F51 material or projected force')
        else:
            phys.write_state(node,identity,x,d,state,step,rule)
        if step>=previous_steps:
            for leaf in ('accepted.npz','accepted.json'):
                tmp=target/(leaf+'.writing')
                shutil.copyfile(node/leaf,tmp)
                tmp.replace(target/leaf)
        seen_steps.append(step)
    markers=sorted((target/'history').glob('accepted_*/accepted.json'))
    previous_steps=max(0,len(markers)-1)
    check([f.parent.name for f in markers]==['accepted_%04d'%k for k in range(len(markers))],
          'Incomplete F51 accepted-state prefix')
    fullx,fulld,state,identity=seed_state
    initial_key=raw(fullx)
    initial_u,initial_gradient,initial_fields=high_seed(fullx)
    anchor_source=dict(kind='registered embedded source',x=initial_key,
                       gradient=raw(initial_gradient),material_work=identity['embedded_source_member'])
    shell_sources={initial_key:anchor_source}
    trial_sources={}
    def trial_material(control,rule,candidate,x,d,test_guard,root_owner):
        key=raw(x)
        if key==initial_key and key not in rule.values:
            rule.bind_signed(fullx,initial_u,initial_gradient,initial_fields)
        leaf=candidate/'independent'/rule.name/'current_source_partial.npz'
        name=str(leaf.relative_to(target))
        if key in rule.values:
            check(key in shell_sources,'Missing original material source for the repeated point')
            trial_sources[name]=shell_sources[key]
            return control.read(rule,x,d)
        if key in shell_sources:
            prior=shell_sources[key]
            check(prior['kind']=='full scalar source','Unbound embedded F51 source')
            completed=target/prior['relative_path']
            check(completed.stat().st_size==prior['bytes'] and digest(completed)==prior['sha256'],
                  'Different previously measured F51 source archive member')
            # This SHA was recorded only after every tile and the full adjoint completed.
            old_candidate=completed.parents[2]
            check(completed==old_candidate/'independent'/rule.name/'current_source_partial.npz',
                  'Different measured candidate source path')
            measured=full_material(control,rule,old_candidate,x,d,test_guard,root_owner)
            check(raw(rule.values[key][1])==prior['gradient'],'Different restored full F51 gradient')
            trial_sources[name]=prior
            return measured
        try:
            measured=full_material(control,rule,candidate,x,d,test_guard,root_owner)
        except ValueError:
            record=dict(kind='rejected scalar field',x=key)
            if leaf.exists():
                record.update(relative_path=name,bytes=leaf.stat().st_size,sha256=digest(leaf))
            trial_sources[name]=record
            raise
        check(leaf.is_file(),'Missing completed F51 material cursor')
        record=dict(kind='full scalar source',x=key,rule=rule.name,relative_path=name,
                    bytes=leaf.stat().st_size,sha256=digest(leaf),gradient=raw(rule.values[key][1]))
        shell_sources[key]=record
        trial_sources[name]=record
        return measured
    def read_expanded_start(high):
        check(high is high_seed,'Different bound primary in expanded search')
        return fullx.copy(),fulld.copy(),state,identity
    parent=build(5,4096,32,0.)
    def original_rules(order,nt,cap,part):
        return high_seed if (order,nt,cap,part)==(5,8192,32,0.) else build(order,nt,cap,part)
    env=dict(phys.solve.__globals__,trial_material=trial_material,same_face=same_face,read_expanded_start=read_expanded_start,retain_state=retain_state,
             retain_trial=retain_trial,retain_secant=retain_secant,seen_steps=seen_steps,
             previous_steps=previous_steps,independent=independent)
    exec(compile(source,str(HERE)+'::signed_native_F51_search','exec'),env)
    proof=dict(complete_8192_rule=dict(actual=state[2]))
    try:
        return env['solve'](working,ctrl,parent,state,(fullx,fulld),truth,identity,guard,original_rules,old_face,[],proof)
    finally:
        parent.stream.close()


class ExpandedFieldReturned(BaseException):
    def __init__(self, report):
        self.report=report


def expanded_field(a,p,archive,stage,receipt,gate,oldctrl,parent,anchors,seed_x,d,meta,old_state,
                   old_identity,origin,old_face,guard,phys):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    work=a.out/'F51'
    old_bulk,foot=parent.stream.old,parent.stream.foot
    reg=stage.register(p['registration_request'],archive,a.cache,work/'geometry',old_bulk,foot,oldctrl.A,
                       oldctrl.W,oldctrl.shell._reference,seed_x,d,guard)
    check(raw(reg['x'])==reg['registration']['embedded_x'] and
          raw(seed_x)==gate['accepted'][0] and meta['projected']==raw(old_state[1]) and
          old_identity==receipt['verified_primary']['receipt']['identity'],
          'Different verified parent while entering the expanded field')
    ctrl,model=controller(stage,oldctrl,foot,reg,dict(old_bulk=old_bulk,request=p['registration_request']))
    rows=len(parent.stream.schedule[0][2])
    build=stream_factory(reg,foot,a.grid_dir,guard,rows)
    high=build(5,8192,32,0.)
    root=work/'field'
    workdir=work/'material'
    root.mkdir(parents=True,exist_ok=True)
    workdir.mkdir(exist_ok=True)
    accepted=receipt['accepted']
    try:
        check(high.stream.rule==old_identity['source'],'Changed primary physical material nodes or weights')
        supplement=inherited_source(stage,p,archive,reg,foot,workdir,guard,high,accepted['field'],
                                    phys.FIELDS,meta['shell_Nmm'])
        # The new contact object gets the exact old material configurations, embedded in index I.
        for v,t in anchors:
            ctrl.cp.value(embedded(stage,v),ctrl.theta,t,ctrl.p.penalty)
        fullx,fulld=reg['x'],reg['d']
        state=ctrl.read(high,fullx,fulld)
        previous=old_state[2]
        f=state[2]
        check(high.traversals==0 and np.allclose(state[1][:4197],old_state[1],rtol=2e-7,atol=2e-8)
              and abs(f['total_potential_J']-previous['total_potential_J'])<2e-10
              and abs(f['amplitude_ratio']-previous['amplitude_ratio'])<2e-10 and
              abs(f['drive_torque_Nm']-previous['drive_torque_Nm'])<2e-8 and
              (f['x_sha256'],f['d_sha256'],f['operator_identity'],f['source_rule'])==
              (raw(fullx),raw(fulld),ctrl.operator_identity,'g5t8192'),
              'Changed embedded H060 material/contact field or retained projected force')
        ident=dict(operator=ctrl.operator_identity,A=raw(ctrl.A),W=raw(ctrl.W),H0=raw(ctrl.shell._reference),
                   original_x=raw(fullx),original_gradient=supplement['embedded_gradient'],
                   embedded_source_member=dict(member='F51/material/'+supplement['source'],
                                               bytes=supplement['source_bytes'],sha256=supplement['sha256']),
                   source=high.stream.rule,source_kernel=digest(HERE.with_name('contact_parent_stream_rule_4f20805d.py')),
                   retained_source_kernel=old_identity['source_kernel'],parent=old_identity['operator'],
                   registration=p['registration_request'],model=model)
        truth=dict(index=16,x=raw(fullx),d=raw(fulld),donor=accepted['member']['sha256'],
                   parent=gate['accepted'][0],old_pressure_origin=origin,model=ctrl.operator_identity)
        result=dict(schema=SCHEMA,stage='expanded initial parent measured',old_4197=gate,
                    controller=model,identity=ident,initial=f,initial_status='expanded initial parent',
                    original_4197_projected=raw(old_state[1]),expanded_projected=raw(state[1]),
                    expanded_allowed=ctrl.allowed(f),added_projected_Nmm=state[1][4197:].tolist(),
                    expanded_contact_anchors=[raw(embedded(stage,v)) for v,t in anchors]+[raw(fullx)],
                    retained_source=supplement['retained_material_gradient'],added_work=supplement['added_work'],
                    initial_new_material_work=supplement['sha256'],inherited_4197_secant_count=0,
                    source_results={},face=None,adjacent_common_middle=None)
        save(a.out/SUMMARY,result)
        independent=signed_independent(stage,p,archive,reg,foot,workdir,guard,receipt,phys.FIELDS)
        report=search(phys,ctrl,build,guard,root,(fullx,fulld,state,ident),high,truth,old_face,independent)
        fields={tag:report[tag] for tag in ('g5t4096','g3t4096') if tag in report}
        result.update(stage='current 4221 field and available same-field sources',primary=report['field'],
                      primary_stationary=report['stationary'],accepted_sha256=report['iterate_sha256'],
                      source_results=fields,face=report.get('face'))
        if 'g5t4096' in fields:
            actual=fields['g5t4096']['observed']
            check((actual['x_sha256'],actual['d_sha256'],actual['operator_identity'],actual['source_rule'])==
                  (report['x'],report['d'],ctrl.operator_identity,'g5t4096'),
                  'Different current common G5 material point')
            peaks=actual['quadrature_strain_extrema']
            coarse=gate['current_4197']
            fine=max(abs(peaks['middle_min']),abs(peaks['middle_max']))
            relative=abs(fine-coarse)/fine if fine else None
            result['adjacent_common_middle']=dict(rule='g5t4096',quantity='middle_max_abs_strain',
                coarse_4197=coarse,fine_4221=fine,relative_to_4221=relative,limit=.02,
                threshold_satisfied=relative is not None and relative<=.02,
                old_source_stationary=gate['current_g5_stationary'],new_source_stationary=fields['g5t4096']['stationary'])
        result['same_field_sources_and_grid_present']=len(fields)==2 and bool(result['face'])
        result['all_three_source_residuals_within_gate']=bool(report['stationary'] and len(fields)==2 and
                                                            all(v['stationary'] for v in fields.values()))
        save(a.out/SUMMARY,result)
        return result
    finally:
        high.stream.close()


def live_parent(a,p,archive,stage,receipt,gate):
    replay=module(p['verified_parent_worker'])
    prior_ref=receipt['producer']['request']
    readback=doc(p['completed_reader_request'])
    check(receipt['producer']['entry']==p['verified_parent_worker']==readback['producer'] and
          prior_ref==readback['producer_request'] and receipt['producer']['job']==readback['producer_job']
          and replay.origin(prior_ref,p['archive']['run_id'],p['archive']['source_commit'],
                            receipt['producer']['run_attempt'])==receipt['producer'],
          'Different actual completed parent replay producer')
    oldq=replay.checked_request(prior_ref)
    cfg=oldq['replay_458']
    native=module(cfg['core'])
    evidence=doc(cfg['diagnostic'])
    diagnostic=module(cfg['diagnostic_worker'])
    warm=replay.select_replay(a,native,diagnostic,evidence,cfg['selection'])
    def from_completed_capsule(args,req,baseline,r,marker):
        # Private source reconstruction for the expanded driver. No original-job result is published.
        check(req==oldq and r['current']==receipt['accepted'] and
              r['archive']==baseline and req['receiver_447']==receipt['signed_447'],'Different original 434 capsule')
        folder=args.out/'source434'
        folder.mkdir(parents=True,exist_ok=True)
        with ZipFile(archive) as z:
            for relative,(size,h) in req['source_434_members'].items():
                name=Path(relative).name
                data=stage.zip_member(z,dict(member='source434/'+name,bytes=size,sha256=h))
                (folder/name).write_bytes(data)
        check(json.loads((folder/'accepted.json').read_bytes())==r['raw_pointer']['record'],
              'Different committed 434 field pointer')
        return {}
    def enter(ctrl,parent,anchors,x,d,m,state,identity,origin,face,guard,phys):
        result=expanded_field(a,p,archive,stage,receipt,gate,ctrl,parent,anchors,x,d,m,state,
                              identity,origin,face,guard,phys)
        raise ExpandedFieldReturned(result)
    source=inspect.getsource(native.run)
    source=replace_once(source,diagnostic.CALL,
        '                f51_parent_anchors=warm(folder,proof,seed,origin,contract,high,ctrl,x,d,g,m,q,identity,raw)\n'
        +diagnostic.CALL)
    source=replace_once(source,diagnostic.CHECK,diagnostic.CHECK+
        '            enter_f51_frame(ctrl,parent,f51_parent_anchors,x,d,m,state,identity,origin,old_face,guard,phys)\n')
    scope=dict(native.run.__globals__,restore=from_completed_capsule,warm=warm,enter_f51_frame=enter)
    exec(compile(source,str(HERE)+'::verified_old_parent','exec'),scope)
    child=copy(a)
    child.plan=local(prior_ref)
    child.plan_sha256=prior_ref[1]
    child.out=a.grid_dir/'old_parent_private_output'
    child.grid_dir=a.grid_dir/'old_parent_private_frame'
    try:
        scope['run'](child)
    except ExpandedFieldReturned as done:
        return done.report
    raise ValueError('The signed parent did not reach the verified current field')


def run(a):
    ref=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    p=request(ref)
    # The original profile handles any necessary re-entry before importing numerical modules.
    replay=module(p['verified_parent_worker'])
    core=replay.registered_module(replay.CORE,replay.CORE_SHA)
    FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
    stage=module(p['registration_worker'])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    arc=p['archive']
    path=a.grid_dir/'completed_4197.zip'
    checked_archive(arc,path)
    gate,*_=stage.common_source(p['registration_request'],path)
    receipt=doc(p['completed_4197_receipt'])
    mark=producer(ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    save(a.out/ORIGIN,mark)
    restore_work(p,a)
    result=live_parent(a,p,path,stage,receipt,gate)
    return 0 if (result['primary_stationary'] and result['same_field_sources_and_grid_present']) else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        sys.exit(run(args))
    except Exception as exc:
        import traceback
        save(args.out/'H060_F51_search_stop.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-4000:]))
        raise

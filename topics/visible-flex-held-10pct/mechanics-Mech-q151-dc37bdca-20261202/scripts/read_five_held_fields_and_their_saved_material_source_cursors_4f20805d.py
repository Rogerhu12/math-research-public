"""Read five held-shell numerical archives and distinguish their accepted fields from trial evaluations."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download

BASE=Path(__file__).resolve().parents[1]
HEX=r'[0-9a-f]{64}'
POS='positive_material_rules_and_measured_held_field.json'
SYNC='actual_return310_4096_correction_and_final_sources.json'


def check(ok, message):
    if not ok:raise ValueError(message)


def digest(b):return sha256(b).hexdigest()
def raw(v):return digest(np.ascontiguousarray(v).tobytes())
def encoded(obj):return (json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n').encode()
def save(p,obj):p.write_bytes(encoded(obj))


def signed(pair):
    data=(BASE/pair[0]).read_bytes()
    check(digest(data)==pair[1],'Changed registered file '+pair[0])
    return json.loads(data)


class Members:
    def __init__(self,z):
        self.z=z
        self.names=set(z.namelist())
        check(len(self.names)==len(z.infolist()),'Duplicate archive member')

    def read(self,name):
        data=self.z.read(name)
        return data,[name,len(data),digest(data)]

    def doc(self,name):
        data,ref=self.read(name)
        return json.loads(data),ref

    def arrays(self,name,keys):
        data,ref=self.read(name)
        with np.load(BytesIO(data),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            values=[f[k].copy() for k in keys]
        check(m['payload']==[raw(v) for v in values] and all(np.isfinite(v).all() for v in values),'Changed payload '+name)
        return m,values,ref

    def vector(self,folder,rec,n):
        name=folder+'/'+rec['path']
        data,ref=self.read(name)
        with np.load(BytesIO(data),allow_pickle=False) as f:v=f['values'].copy()
        check(ref[2]==rec['npz_sha256'] and raw(v)==rec['raw_sha256'] and
              v.shape==tuple(rec['shape'])==(n,) and np.isfinite(v).all(),'Changed force '+name)
        return v,ref+[rec['raw_sha256']]


def equilibrated(obs):
    return bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and obs['projected_inf']<=2.e-5)


def two_forces(b,folder,arrays,obs,geom,travel):
    n,w=geom
    shell,sref=b.vector(folder,arrays['shell_gradient'],n)
    projected,pref=b.vector(folder,arrays['projected_total'],w+travel)
    check(np.isclose(np.max(abs(projected)),obs['projected_inf'],rtol=2.e-7,atol=2.e-10),'Different projected force')
    return [sref,pref],projected


def stops(b):
    out={}
    for name in sorted(b.names):
        if '/' not in name and name.endswith('.json') and re.search(r'(stop|failure|incomplete)',name,re.I):
            doc,ref=b.doc(name)
            out[name]={'source':ref,'stop':{k:doc[k] for k in ('type','error','reason','message','trace','traceback','stage','exception') if k in doc}}
    return out


def compact_obs(obs):
    keep=('source_rule','x_sha256','d_sha256','operator_identity','proper_pose','constraint_residual','projected_inf',
          'membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J','finger_N','finger_travel_mm',
          'amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','quadrature_strain_extrema')
    return {k:obs[k] for k in keep if k in obs}


def accepted(b,q,sig,report,soft):
    x,d=q['x'],q['d'];history=[];pointer=None
    name='accepted_material_field.npz'
    if name in b.names:
        m,(xx,dd,s,y),ref=b.arrays(name,['x','d','secant_s','secant_y'])
        x,d=raw(xx),raw(dd);history=m['history'];n,w=q['W_shape']
        check(xx.shape==(n,) and dd.shape==(2,) and (soft or d==q['d']) and s.shape==y.shape==(len(history),w) and
              history and (history[-1]['x'],history[-1]['d'])==(x,d) and [r['i'] for r in history]==list(range(len(history)))
              and m['origin']==q['endpoint'] and m['plan']==sig and m['radius']>0,'Different accepted field')
        pointer=dict(source=ref,payload=m['payload'],radius=m['radius'])
    listed=report.get('accepted_updates',[])
    check(listed==history[:len(listed)],'Different persisted and reported update histories')
    return dict(x=x,d=d,history=history,state=pointer)


def trial_log(b,name,a,q,soft):
    if name not in b.names:return None
    data,ref=b.read(name);rows=[json.loads(line) for line in data.splitlines() if line.strip()]
    for t in rows:
        check(type(t['accepted']) is bool and t['alpha'] in [2.**(-j) for j in range(13)] and t['slope']<0 and
              (soft or t['d']==q['d']) and np.isfinite([t['energy_J'],t['residual']]).all(),'Different saved trial')
        if t['accepted'] and t['i']<len(a['history']):
            h=a['history'][t['i']]
            check(all(h[k]==t[k] for k in ('i','alpha','x','d','residual')),'Different accepted trial')
    return dict(source=ref,rows=rows)


def materials(b,q,a,soft,report,positive):
    base='material_fields' if positive else 'fields'
    pattern=re.compile(base+'/('+HEX+')_('+HEX+')/(g[35]t[0-9]+)(?:/|_measured\\.json$)')
    fields=sorted({m.groups() for name in b.names if (m:=pattern.match(name))})
    n,w=q['W_shape'];here=(a['x'],a['d']);history={(r['x'],r['d']) for r in a['history']}
    source_rows=[];current_sources={}
    for x,d,tag in fields:
        pair=(x,d);order=int(tag[1]);nt=int(tag[3:])
        check((soft or d==q['d']) and (nt==q['angular_background'] if positive else (order,nt) in ((5,4096),(5,2048),(3,2048))),
              'Different travel or material rule')
        root=base+'/'+x+'_'+d+'/'+tag
        row=dict(x=x,d=d,rule=tag,role='current' if pair==here else 'earlier accepted' if pair in history else
                 'initial' if pair==(q['x'],q['d']) else 'trial')
        for kind,name,keys in [('uniform',root+'/original_uniform_tiles/current_source_partial.npz',['sums','gradient','peaks']),
                               ('rectangles',root+'/material_rectangles.npz',['energy','gradient','counters'])]:
            if name not in b.names:continue
            m,v,ref=b.arrays(name,keys)
            if kind=='uniform':
                ident=json.loads(m['identity']);done,total=m['next_tile'],ident['tiles']
                check((ident['x'],ident['travel'],ident['operator'],ident['size'],ident['source']['order'],ident['source']['nt'])==
                      (x,d,q['operator'],n,order,nt) and [val.shape for val in v]==[(3,),(n,),(3,2)],'Different uniform integral')
                W,A=ident['W'],ident['A']
            else:
                ident=json.loads(m['field']);done,total=m['done'],m['total']
                check((ident['x'],ident['d'],ident['model'],ident['rule']['order'],ident['rule']['nt'],ident['orders'])==
                      (x,d,q['operator'],order,nt,[4,8]) and [val.shape for val in v]==[(3,2),(3,n),(5,)],'Different positive integral')
                if 'sites' in q:check(ident['sites']==q['sites'],'Different material sites')
                W,A=ident['W'],ident['A']
            check(0<=done<=total and all(isinstance(h,str) and re.fullmatch(HEX,h) for h in (W,A)),'Invalid material cursor')
            if report.get('W'):check((report['W'],report['A'])==(W,A),'Different measured material frame')
            row[kind]=dict(source=ref,done=done,total=total,remaining=total-done,W=W,A=A)
            if done<total or pair==here:row[kind]['array_sha256']=m['payload']
        record=root+('_measured.json' if positive else '/observed.json')
        if record in b.names:
            v,rec=b.doc(record)
            data=v['orders'] if positive else {tag:v};out={};projections={}
            for key,value in data.items():
                obs=value['actual'];expected=tag+'_rect'+key if positive else tag
                check((obs['source_rule'],obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(expected,x,d,q['operator']),
                      'Different measured source owner')
                if positive:check(key in ('4','8') and value['allowed']==equilibrated(obs),'Changed material gate')
                vec,projections[key]=two_forces(b,root+('/order_'+key if positive else ''),value['arrays'],obs,(n,w),2 if soft else 0)
                if pair==here:out[key]=dict(actual=compact_obs(obs),stationary=equilibrated(obs),force_members=vec)
            if positive:
                check(np.isclose(np.max(abs(projections['8']-projections['4'])),v['projected_difference_inf'],rtol=2.e-7,atol=2.e-10),
                      'Different projected quadrature difference')
            row.update(record=rec,residuals={k:val['actual']['projected_inf'] for k,val in data.items()})
            if pair==here:current_sources[tag]=out
        source_rows.append(row)
    return source_rows,current_sources


def trust_case(b,key,req,sig,out):
    positive=key!='H080_sync310';name=POS if positive else SYNC
    report,ref=b.doc(name) if name in b.names else ({},None)
    if positive:
        parent=req[{'H040_free75':'original_plan','H080_free50':'positive_request','H080_soft90':'physical_plan'}[key]]
        q=signed(parent)
        soft=q['fixture'][1]=='compliant'
        if key=='H080_free50':
            sig=parent[1]
            marker='retained_K36_window_replay.json'
            if marker in b.names:
                saved,where=b.doc(marker);previous=signed(q['previous_space'])
                check(saved['original_archive']==req['original_archive'] and saved['original_members']==req['original_member_hashes'],
                      'Different original K36 source')
                q=dict(q,sites=saved['parent']['material_windows']+[previous['sites'][k] for k in ('wide','new_window')])
                out['K36_replay']=where
        if report:
            check((report['operator'],report['original_field'],report['original_x'],report['original_d'],report['case'])==
                  (q['operator'],q['endpoint'],q['x'],q['d'],q['case']) and report['new_path_controls']==0,
                  'Different received field or mount')
    else:
        q=dict(req,d=raw(np.zeros(2)),W_shape=[3606,3599],A_shape=[7,3606])
        soft=False
        if report:
            check((report['operator'],report['original_field'],report['space'],report['original_4096']['x_sha256'],
                   report['original_4096']['d_sha256'])==(q['operator'],q['endpoint'],q['W_shape'],q['x'],q['d']),
                  'Different fixed return-310 material field')
    a=accepted(b,q,sig,report,soft);here=(a['x'],a['d'])
    out.update(material_frame=dict(shell_and_allowed=q['W_shape'],constraints=q['A_shape'][0],spring_coordinates=2 if soft else 0,
               initial_x=q['x'],initial_d=q['d'],endpoint=q['endpoint'],operator=q['operator']),
               producer_report=ref,reported_stage=report.get('stage'),accepted_field=a,
               trial_log=trial_log(b,'positive_source_trials.jsonl' if positive else 'actual_4096_trials.jsonl',a,q,soft),
               step_stop=report.get('step_stop'))
    progress,measured=materials(b,q,a,soft,report,positive)
    if not positive:
        origin=q['original_4096_document'];prior=signed(origin)
        check(origin[1]==q['report_sha256'] and prior['endpoint']==q['endpoint'] and prior['operator']==q['operator']
              and (prior['x'],prior['d'])==(q['x'],q['d']),'Different original complete 4096 material source')
        orig=prior['sources']['g5t4096'];folder='original_4096/independent/g5t4096'
        name=folder+'/current_source_partial.npz'
        if name in b.names:
            m,vv,ref=b.arrays(name,['sums','gradient','peaks'])
            ident=json.loads(m['identity'])
            check(m['next_tile']==ident['tiles'] and ident['x']==q['x'] and ident['travel']==q['d'] and
                  ident['operator']==q['operator'] and ident['source']['nt']==4096,'Different recovered 4096 integral')
            vectors,_=two_forces(b,folder,orig['complete_gradient_arrays'],orig['actual'],q['W_shape'],0)
            check(raw(vv[1])==vectors[0][-1],'Different original 4096 shell gradient')
            out['initial_complete_4096']=dict(source=origin,cursor=ref,done=m['next_tile'],total=ident['tiles'],
                force_members=vectors,actual=compact_obs(orig['actual']),stationary=orig['stationary'])
            if here==(q['x'],q['d']):
                measured['g5t4096']={'g5t4096':dict(actual=compact_obs(orig['actual']),stationary=orig['stationary'],force_members=vectors)}
        proposals=[]
        for fn in sorted(n for n in b.names if re.fullmatch(r'proposals/\d+\.npz',n)):
            data,ref=b.read(fn)
            with np.load(BytesIO(data),allow_pickle=False) as npz:
                mm=json.loads(npz['metadata'].item());delta=npz['delta']
                check(raw(delta)==mm['sha256'] and delta.shape==(3599,) and mm['owner']['operator']==q['operator'] and
                      mm['owner']['iteration']==int(Path(fn).stem),'Different saved return-310 direction')
            proposals.append(dict(source=ref,direction=mm['sha256'],owner=mm['owner'],shift=mm['shift']))
        out['proposals']=proposals
        out['final_comparisons']={}
        for tag,rec in report.get('same_field_sources',{}).items():
            obs=rec['actual']
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==(*here,q['operator'],tag)
                  and rec['stationary']==equilibrated(obs),'Different final independent source')
            out['final_comparisons'][tag]=dict(actual=compact_obs(obs),stationary=rec['stationary'],
                versus_4096=rec['versus_4096'],reactions=rec['reactions'])
    else:
        out['adjacent_material_outputs']=report.get('adjacent_material_outputs')
    if 'current' in report:
        obs=report['current'];out['last_reported_response']=compact_obs(obs)
        check(obs['operator_identity']==q['operator'],'Different current response owner')
    if report.get('faces'):
        field=[report.get('endpoint_x'),report.get('endpoint_d')] if positive else [report['current_x'],report['current_d']]
        check(tuple(field)==here and equilibrated(report['current']),'Different field for face samples')
    out.update(current_measured_sources=measured,material_progress=progress,face_grids=report.get('faces',{}),
               face_comparison=report.get('face_comparison'),signed_face_changes=report.get('signed_face_changes'))
    if key=='H080_free50' and 'actual_1866_and_1869_face_peak_and_source_comparisons.json' in b.names:
        o,ev=b.doc('actual_1866_and_1869_face_peak_and_source_comparisons.json')
        check(o['positive_field_x']==a['x'],'Different quarter-radius spatial comparison')
        out['space_comparison']={k:v for k,v in o.items() if k not in ('previous_space','original_face')};out['space_comparison_source']=ev


def short_case(b,reg,out):
    import contact_H020_soft_free295_actual_shorter_step_state_and_remaining_material_tiles_4f20805d as solver
    old=signed(reg['resume']);original=signed(old['original_registration']);prior=signed(old['measured_cursor'])
    bank=next(v for v in prior['source_groups'] if v['member'].endswith('/candidates.npz'))
    tiles=next(v for v in prior['source_groups'] if v['member'].endswith('/actual_tiles.npz'))
    frame=bank['identity']['frame'];short=reg['resume'][1]
    out['material_frame']=dict(shell_and_allowed=[1935,1929],constraints=6,spring_coordinates=2,
                               original_operator=frame['operator'],original_source='g5t4096')
    report_name='actual_4096_held_correction.json'
    report,ref=b.doc(report_name) if report_name in b.names else ({},None)
    out.update(producer_report=ref,reported_stage=report.get('stage'),current_field=None,material_progress=[],face_grids={})
    original_cursor='actual_295_short_step_material_cursor.json'
    if original_cursor in b.names:
        v,c=b.doc(original_cursor);out['previous_archive_read']=dict(source=c,archive=v['archive'],resume=v.get('resume'))
    if 'short_step_request.json' in b.names:
        proof,ref=b.doc('short_step_request.json')
        check(proof==dict(source=signed(reg['checkpoint'])['producer'][1],plan=short,physical_plan=reg['plan'][1]),
              'Different original short-step request')
        out['physical_request']=ref
    if 'peak_field/progress.json' not in b.names:return
    ptr,ref=b.doc('peak_field/progress.json');obs=ptr['observed'];here=[ptr['x_sha256'],ptr['d_sha256']]
    check(here==[obs['x_sha256'],obs['d_sha256']] and ptr['rule']==obs['source_rule']=='g5t4096' and
          obs['operator_identity']==original['operator']==frame['operator'],'Different accepted 295-degree field')
    state=solver.steps.received.state_array(b.z,'peak_field/'+ptr['file'],ptr)
    name='peak_field/saved_g5_'+here[0]+'.npz'
    gradient=None
    if name in b.names:
        data,gr=b.read(name)
        with np.load(BytesIO(data),allow_pickle=False) as npz:
            gm=json.loads(npz['metadata'].item());g=npz['gradient']
            check(g.shape==(1935,) and np.isfinite(g).all() and raw(g)==gm['g'] and
                  (gm['owner'],gm['x'])==(frame['operator'],here[0]),'Different saved 4096 shell gradient')
        gradient=gr+[gm['g']]
    out['current_field']=dict(pointer=ref,state=state,actual=compact_obs(obs),stationary=equilibrated(obs),gradient=gradient)
    parents,accepted=solver.history(b.z,b.names,short,original)
    check(here in parents[-2:],'Different saved short-step decision chain')
    out['accepted_updates']=[dict(record=row['record'],vector=row['vector'],observation=row['observation']) for row in accepted]
    for name in sorted(b.names):
        if re.fullmatch(solver.STEP_FOLDER+r'trials_[0-9]{3}_[0-9]{2}\.npz',name) or re.fullmatch(
                r'peak_field/scalar_sources/g[35]t[0-9]+/[a-f0-9]{64}/actual_tiles\.npz',name):
            v=solver.group(b.z,name,short,frame,tiles['identity']['source'])
            if 'parent' in v:
                i=int(Path(name).stem.split('_')[1]);check(i<len(parents) and v['parent']==parents[i],'Different trial parent')
            out['material_progress'].append(v)
    if accepted and gradient is None and accepted[-1]['observation']['x']==here[0]:
        marker,_=b.doc(accepted[-1]['record']['member'])
        group_name=solver.STEP_FOLDER+marker['group_file']
        meta,vals,evidence=solver.read_arrays(b.z,group_name)
        j=marker['index']
        check(meta['done']==meta['identity']['schedule_length'] and meta['identity']['group']==marker['group_key'] and
              marker['group_key']['points'][j]==here and vals['valid'][j],'Different source of the accepted short step')
        out['current_field']['gradient_from_accepted_trial']=dict(member=group_name,bytes=evidence['bytes'],sha256=evidence['sha256'],
            row=j,shell_gradient_sha256=raw(vals['G'][j]))
    for item in (bank,tiles):
        if item['member'] in b.names:
            _,ref=b.read(item['member'])
            check(ref[1:]==[item['bytes'],item['sha256']],'Different original reference proposal')
            out.setdefault('original_reference_members',[]).append(ref)
    for fn in ('retained_short_step_state.json','measured_original_4096_reference_trials.json'):
        if fn in b.names:
            v,ev=b.doc(fn);out[fn]={'source':ev,'reason':v.get('reason'),'trials':v.get('trial_fields')}
    events=[]
    for fn in sorted(n for n in b.names if n.startswith('peak_field/') and n.endswith('.jsonl')):
        data,ev=b.read(fn)
        lines=[json.loads(s) for s in data.splitlines() if s.strip()]
        trials=[r for r in lines if 'short_step' in r]
        events.append(dict(source=ev,total=len(lines),short_trials=trials))
    out['trial_logs']=events
    term='peak_field/terminal.json'
    if term in b.names:
        doc,ref=b.doc(term);final=doc.get('final',{})
        match=(final.get('x_sha256'),final.get('d_sha256'),final.get('operator_identity'),final.get('source_rule'))==(*here,frame['operator'],'g5t4096')
        out['terminal']=dict(source=ref,matches_current=match,stage=doc.get('stage'))
        if match:
            check(doc['endpoint_sha256']==ptr['state_sha256'] and doc['operator']==frame['operator'],'Different 295-degree terminal field')
            if doc.get('gradient_arrays'):
                dims={'shell_gradient':1935,'contact_gradient':1935,'contact_travel_gradient':2,'spring_gradient':2,'projected_total':1931}
                check(set(doc['gradient_arrays'])==set(dims),'Different released-finger terminal forces')
                out['terminal']['forces']={k:b.vector('peak_field',rec,dims[k])[1] for k,rec in doc['gradient_arrays'].items()}
            out['terminal'].update(actual=compact_obs(final),stationary=equilibrated(final))
            out['face_grids']=doc.get('face',{})
            for tag,row in doc.get('source_axes',{}).items():
                alt=row['actual']
                check((alt['x_sha256'],alt['d_sha256'],alt['operator_identity'],alt['source_rule'])==(*here,frame['operator'],tag),
                      'Different 295-degree independent material source')
                _,vec=b.vector('peak_field/independent/'+tag,row['shell_gradient'],1935)
                check(row['stationary']==equilibrated(alt),'Different independent 295-degree residual gate')
                out.setdefault('independent_sources',{})[tag]=dict(actual=compact_obs(alt),stationary=row['stationary'],gradient=vec)


def small_tables(out):
    # Every member is locatable in the one signed archive. Keep short relative leaf names in per-field tables.
    for row in out.get('material_progress',[]):
        if 'rule' not in row:continue
        base=('fields/' if out['case']=='H080_sync310' else 'material_fields/')+row['x']+'_'+row['d']+'/'+row['rule']
        for key in ('uniform','rectangles'):
            if key not in row:continue
            rec=row[key];name,size,sha=rec['source']
            rec['source']=[name.removeprefix(base+'/'),size,sha]
            if row['role']!='current' and rec['remaining']==0:
                rec.pop('array_sha256',None)
            if 'frame_A_W' not in out:out['frame_A_W']=[rec['A'],rec['W']]
            check([rec.pop('A'),rec.pop('W')]==out['frame_A_W'],'Different frame between material fields')
        if row.get('record'):row['record'][0]=row['record'][0][len(base):]
    if 'trial_log' in out and out['trial_log']:
        rows=out['trial_log']['rows'];keys=['i','alpha','slope','x','d','energy_J','residual','accepted']
        out['trial_log'].update(columns=keys,rows=[[r[k] for k in keys] for r in rows])
    for v in out.get('current_measured_sources',{}).values():
        for item in v.values():
            for ref in item['force_members']:
                ref[0]=ref[0].split('/reference_arrays/')[-1]
    # The signed member is retained when a historical trial repeats an already accepted field.
    for group in out.get('material_progress',[]):
        if 'raw_arrays' in group and group.get('remaining')==0 and group.get('parent')!=[out.get('current_field',{}).get('actual',{}).get(k) for k in ('x_sha256','d_sha256')]:
            group.pop('raw_arrays')
    if len(encoded(out))>14500:
        for log in out.get('trial_logs',[]):
            rows=log.get('short_trials',[])
            if rows:log.update(short_trial_count=len(rows),short_trials=rows[-2:])
        for row in out.get('material_progress',[]):
            if row.get('role') in ('trial','earlier accepted','initial') and row.get('record'):
                for k in ('uniform','rectangles'):
                    if row.get(k,{}).get('remaining')==0:row.pop(k)
        log=out.get('trial_log')
        if log and len(log['rows'])>6:
            log['full_row_count']=len(log['rows']);log['rows']=log['rows'][-6:]
    if len(encoded(out))>28000:
        logs=out.get('actual_trial_record_count',0)
        retained=[]
        for row in out.get('material_progress',[]):
            if row.get('role')=='trial' and row.get('record') and all(row.get(k,{}).get('remaining',0)==0 for k in ('uniform','rectangles')):
                logs+=1
            else:retained.append(row)
        if logs:
            out['completed_trial_evaluations_in_archive']=logs
            out['material_progress']=retained


def run(args):
    plan=signed([str(args.plan),args.plan_sha256]);args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True);errors=[]
    for case in plan['cases']:
        key=case['key'];arc=case['archive']
        out=dict(case=key,archive=arc,worker=case['worker'],input_parameters=case['parameters'],
                 new_equilibria=0,new_integrations=0)
        try:
            check(digest((BASE/case['worker'][0]).read_bytes())==case['worker'][1],'Different original numerical worker')
            regs=case['parameters'];original={k:signed(v) for k,v in regs.items()}
            with TemporaryDirectory(dir=args.grid_dir) as tmp:
                path=Path(tmp)/'physical.zip';archive_download(arc,path)
                with ZipFile(path) as z:
                    b=Members(z);out['producer_stop']=stops(b)
                    if key=='H020_free295':short_case(b,regs,out)
                    else:
                        main='request' if 'request' in regs else 'plan'
                        req=dict(original[main])
                        if key=='H080_sync310':req['original_4096_document']=case['original_4096_document']
                        trust_case(b,key,req,regs[main][1],out)
                    small_tables(out)
            out['archive_read_complete']=True
        except Exception as exc:
            import traceback
            out['archive_read_complete']=False;out['read_error']=dict(type=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-2000:])
            errors.append(key)
        check(len(encoded(out))<100000,'Oversize scientific summary for '+key)
        save(args.out/('actual_'+key+'_material_state.json'),out)
    if errors:raise ValueError('Incomplete archive verification: '+', '.join(errors))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

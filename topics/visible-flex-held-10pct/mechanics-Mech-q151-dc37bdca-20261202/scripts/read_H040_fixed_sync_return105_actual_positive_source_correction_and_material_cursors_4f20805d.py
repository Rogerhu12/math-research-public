"""Read accepted fields, separate line-search trials, and material cursors at return 105 degrees."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]
MAIN='positive_material_rules_and_measured_held_field.json'
OUTPUT='actual_H040_return105_positive_source_correction_and_material_cursors.json'
FIELD=re.compile(r'^material_fields/([0-9a-f]{64})_([0-9a-f]{64})/(g[35]t1024)(/|_measured\.json$)')


def check(ok,reason):
    if not ok:raise ValueError(reason)


def digest(b):return sha256(b).hexdigest()


def raw(a):return digest(np.ascontiguousarray(a).tobytes())


def signed(pair):
    b=(BASE/pair[0]).read_bytes()
    check(digest(b)==pair[1],'Different signed '+str(pair[0]))
    return json.loads(b)


def save(path,data):
    path.write_text(json.dumps(data,allow_nan=False,separators=(',',':'))+'\n')


def collect(z,p,physical,prior,result):
    names=set(z.namelist())
    check(len(names)==len(z.infolist()),'Duplicate archive member')
    refs={}
    def member(name):
        path=Path(name)
        check(not path.is_absolute() and '..' not in path.parts,'Invalid numerical member')
        b=z.read(name);refs[name]=[len(b),digest(b)];return b
    def doc(name):return json.loads(member(name))
    def arrays(name,keys):
        with np.load(BytesIO(member(name)),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            vals=[f[k].copy() for k in keys]
        check(m['payload']==[raw(v) for v in vals] and all(np.isfinite(v).all() for v in vals),
              'Different original accumulated arrays at '+name)
        return m,vals
    report=doc(MAIN) if MAIN in names else {}
    stops={name:doc(name) for name in sorted(names) if name.endswith('.json') and
           ('failure' in Path(name).name or name=='actual_positive_material_source_stop.json')}
    result.update(stop=stops,stage=report.get('stage'),original=prior['original_1024'],
                  original_endpoint=physical['endpoint'],original_source=physical['received'])
    current_x,current_d=physical['x'],physical['d'];history=[]
    if report:
        check(report['case']=='fixed_sync105' and report['origin']==prior['origin'] and
              (report['original_field'],report['original_x'],report['original_d'],report['operator'])==
              (physical['endpoint'],current_x,current_d,physical['operator']) and report['new_path_controls']==0,
              'Different retained fixture or original input')
    accepted='accepted_material_field.npz'
    if accepted in names:
        m,(x,d,s,y)=arrays(accepted,('x','d','secant_s','secant_y'))
        history=m['history'];current_x,current_d=raw(x),raw(d)
        check(x.shape==(657,) and d.shape==(2,) and np.array_equal(d,np.zeros(2))
              and s.shape==y.shape==(len(history),650) and len(history)>0 and
              (history[-1]['x'],history[-1]['d'])==(current_x,current_d) and
              [row['i'] for row in history]==list(range(len(history))) and
              m['origin']==physical['endpoint'] and m['plan']==p['physical_plan'][1] and m['radius']>0,
              'Different accepted displacement, secants or physical owner')
        result['accepted_state_file']=dict(member=accepted,bytes_sha256=refs[accepted],payload=m['payload'],radius=m['radius'])
    listed=report.get('accepted_updates',[])
    check(listed==history[:len(listed)],'Different reported and persisted accepted-control histories')
    result.update(last_persisted_x=current_x,last_persisted_d=current_d,accepted_updates=history,
                  reported_update_count=len(listed),actual_trials=[],measured_rules={},material_progress=[])
    trials='positive_source_trials.jsonl'
    result['trial_log_present']=trials in names
    if trials in names:
        rows=[json.loads(line) for line in member(trials).splitlines() if line.strip()]
        for row in rows:
            check(type(row['accepted']) is bool and 0<=row['i']<80 and row['alpha'] in [2.**-j for j in range(13)]
                  and row['slope']<0 and row['d']==physical['d'] and np.isfinite([row['energy_J'],row['residual']]).all(),
                  'Different persisted material trial')
        for t in rows:
            if t['accepted'] and t['i']<len(history):
                h=history[t['i']]
                check(all(t[k]==h[k] for k in ('i','x','d','alpha','residual')),
                      'Different Armijo decision and persisted update')
        result['actual_trials']=rows
    identities={tag:rec['field_identity'] for tag,rec in prior['sources'].items()}
    roots=sorted({m.groups()[:3] for name in names if (m:=FIELD.match(name))})
    def label(x):
        if x==current_x:return 'last persisted field'
        if x==physical['x']:return 'original field'
        if any(r['x']==x for r in history):return 'earlier accepted update'
        return 'trial evaluation'
    for xkey,dkey,tag in roots:
        ident=identities[tag];order=int(tag[1])
        check(dkey==physical['d'],'Different fixed travel')
        prefix='material_fields/'+xkey+'_'+dkey+'/'+tag
        row=dict(x=xkey,d=dkey,rule=tag,role=label(xkey))
        uniforms=prefix+'/original_uniform_tiles/current_source_partial.npz'
        if uniforms in names:
            m,(u,g,peaks)=arrays(uniforms,('sums','gradient','peaks'))
            own=json.loads(m['identity']);done=m['next_tile'];total=own['tiles']
            check((own['x'],own['travel'],own['operator'],own['W'],own['A'])==
                  (xkey,dkey,physical['operator'],ident['W'],ident['A']) and
                  own['source']['order']==order and own['source']['nt']==1024 and own['size']==657 and
                  own['execution']==p['worker'][1] and own['origin']==prior['origin'] and
                  g.shape==(657,) and u.shape==(3,) and peaks.shape==(3,2) and u[2]>0 and 0<done<=total,
                  'Different uniform-source cursor')
            row['uniform_tiles']=dict(done=done,total=total,payload=m['payload'],member=uniforms)
        rect=prefix+'/material_rectangles.npz'
        if rect in names:
            m,(e,g,counts)=arrays(rect,('energy','gradient','counters'))
            own=json.loads(m['field']);done=m['done'];total=m['total']
            check((own['x'],own['d'],own['model'],own['W'],own['A'])==(xkey,dkey,physical['operator'],ident['W'],ident['A'])
                  and own['rule']['order']==order and own['rule']['nt']==1024 and own['orders']==[4,8]
                  and own['sites']==physical['sites'] and e.shape==(3,2) and g.shape==(3,657) and counts.shape==(5,)
                  and 0<done<=total,'Different positive quadrature cursor')
            row['positive_rectangles']=dict(done=done,total=total,payload=m['payload'],
                                            member=rect,H0=own['H0'],base_gradient=own['material_gradient'])
        record=prefix+'_measured.json'
        if record in names:
            blob=doc(record);answers={};vectors={}
            for n in (4,8):
                item=blob['orders'][str(n)];obs=item['actual']
                check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                      (xkey,dkey,physical['operator'],tag+'_rect'+str(n)) and
                      item['allowed']==bool(obs['proper_pose'] and obs['constraint_residual']<1e-7 and obs['projected_inf']<=2e-5),
                      'Different measured source field or residual gate')
                for k,size in [('shell_gradient',657),('projected_total',650)]:
                    ref=item['arrays'][k];name=prefix+'/order_'+str(n)+'/'+ref['path']
                    with np.load(BytesIO(member(name)),allow_pickle=False) as f:v=f['values'].copy()
                    check(refs[name][1]==ref['npz_sha256'] and raw(v)==ref['raw_sha256'] and np.isfinite(v).all()
                          and v.shape==tuple(ref['shape'])==(size,),'Different measured '+k)
                    if k=='projected_total':vectors[n]=v
                check(np.isclose(max(abs(vectors[n])),obs['projected_inf'],rtol=2e-7,atol=2e-10),
                      'Different projected residual')
                if xkey==current_x:answers[str(n)]=dict(actual=obs,stationary=item['allowed'],arrays=item['arrays'])
            check(np.isclose(np.linalg.norm(vectors[8]-vectors[4],np.inf),blob['projected_difference_inf'],
                             rtol=2e-7,atol=2e-10),'Different adjacent projected gradients')
            row['record']=record;row['residuals']={n:v['actual']['projected_inf'] for n,v in blob['orders'].items()}
            if xkey==current_x:
                result['measured_rules'][tag]=dict(orders=answers,uniform=blob['uniform'],
                                                  projected_4_to_8_inf=blob['projected_difference_inf'])
        result['material_progress'].append(row)
    result['last_reported_response']=report.get('current')
    if 'endpoint_x' in report:
        check((report['endpoint_x'],report['endpoint_d'])==(current_x,current_d),'Different recorded final field')
    if 'faces' in report:
        check(report.get('endpoint_x')==current_x and result['measured_rules']['g5t1024']['orders']['8']['stationary']
              and set(report['faces'])=={'48x512','48x1024'},'Different accepted field or face grids')
    result['face_grids']=report.get('faces',{})
    result['adjacent_material_outputs']=report.get('adjacent_material_outputs')
    result['step_stop']=report.get('step_stop')
    result['member_sources']=refs


def run(a):
    p=signed([str(a.plan),a.plan_sha256]);physical=signed(p['physical_plan']);job=signed(p['job']);archive=p['archive']
    check(digest((BASE/p['worker'][0]).read_bytes())==p['worker'][1] and physical['case']=='fixed_sync105' and
          physical['W_shape']==[657,650] and physical['A_shape']==[7,657] and physical['correct'] and
          len(physical['sites'])==6 and job['script']==Path(p['worker'][0]).name and
          job['args'][:4]==['--plan','{task}/'+p['physical_plan'][0],'--plan-sha256',p['physical_plan'][1]] and
          archive['archive_name']=='q151-extension-'+str(archive['run_id'])+'-1-'+job['name'],'Different original physical job')
    prior=signed(physical['received'])
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    target=a.grid_dir/'original_650_positive_sources.zip'
    transport.archive_download(archive,target)
    check(target.stat().st_size==archive['archive_bytes'] and digest(target.read_bytes())==archive['archive_sha256'],
          'Different original numerical archive')
    result=dict(archive=archive,physical_plan=p['physical_plan'],physical_worker=p['worker'],new_path_controls=0,
                new_integrations=0,new_equilibria=0)
    try:
        with ZipFile(target) as z:collect(z,p,physical,prior,result)
    except Exception as exc:
        result.update(read_complete=False,verification_error=str(exc))
        save(a.out/OUTPUT,result)
        raise
    result['read_complete']=True
    save(a.out/OUTPUT,result)


if __name__=='__main__':
    import traceback
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('grid-dir','out','plan'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);a=cli.parse_args()
    try:run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_while_reading_original_positive_material_field.json',dict(
            type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-3500:]))
        raise

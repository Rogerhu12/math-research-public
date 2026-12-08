"""Read one genuine 657-coordinate membrane-space archive and register its reusable work."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import contact_H080_soft_sync90_linear_membrane_displacements_at_the_measured_654_middle_peak_4f20805d as w
import numpy as np

HERE=Path(__file__).resolve()
SCHEMA='q151-read-h080-sync90-middle-membrane-657-v1'
OUT='actual_H080_soft_sync90_657_middle_membrane_field_and_common_grid.json'
RESTORE='restore_H080_soft_sync90_657_middle_membrane_work.json'
check,raw=w.check,w.raw
HEX=r'[0-9a-f]{64}'


def member(z,name):
    body=z.read(name)
    return body,[name,len(body),sha256(body).hexdigest()]


def document(z,name):
    data,ref=member(z,name)
    return json.loads(data),ref


def arrays(z,name,keys,shapes):
    b,ref=member(z,name)
    m,values=w.array_file(b,keys)
    check([x.shape for x in values]==shapes,'Different saved array dimensions '+name)
    payload=[raw(x) for x in values]
    check(m['payload']==payload or m['payload']==dict(zip(keys,payload,strict=True)),
          'Different numerical payload '+name)
    return m,values,ref


def values(z,folder,ref,n):
    path=ref['path']
    check(path.startswith('reference_arrays/') and '..' not in Path(path).parts and
          (folder+'/'+path) in z.namelist(),'Missing physical numerical member')
    data,src=member(z,folder+'/'+path)
    check(src[2]==ref['npz_sha256'],'Different binary member '+src[0])
    with np.load(BytesIO(data),allow_pickle=False) as f:
        check(set(f.files)=={'values'},'Different saved vector member')
        v=f['values'].copy()
    check(v.shape==tuple(ref['shape'])==n and np.isfinite(v).all() and raw(v)==ref['raw_sha256'],
          'Different raw numerical member '+src[0])
    return v,src+[raw(v)]


def allowed(r):
    return bool(r['proper_pose'] and r['constraint_residual']<1e-7 and r['projected_inf']<=2e-5)


def check_job(p,q):
    job=w.signed(p['physical_job'])
    plan=p['physical_plan']
    res=p['previous_restore']
    args=['--plan','{task}/'+plan[0],'--plan-sha256',plan[1],'--cache','{cache}',
          '--grid-dir','{grid}','--out','{out}','--tile-rings','4','--minutes','270','--kernel-cache-mib','0']
    if res:
        args+=['--resume','{task}/'+res[0],'--resume-sha256',res[1]]
    arc=p['archive']
    check(arc and p['expected_execution']==[arc[k] for k in ('run_id','job_id','source_commit')] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          job['args']==args and job['script']==Path(q['entry'][0]).name,'Different physical job or archive')
    return arc


def geometry_and_frame(z,names,q,parent,p,report):
    work=w.WORK+'/'
    info={}
    if work+'geometry.json' not in names:
        return info
    geometry,gref=document(z,work+'geometry.json')
    site=geometry['site']
    peak=parent['face_grids']['48x512']['coordinates']['middle_min']
    v=np.array(geometry['principal_tangent'])
    tensor=np.array(geometry['middle_strain_tensor'])
    ev=np.array(geometry['principal_strains'])
    check(geometry['peak']==peak and (site['source_peak']['q'],site['source_peak']['u'],site['source_peak']['side'])==
          (peak['q'],peak['u_rad'],peak['side']) and geometry['cartesian_displacements']==3 and
          site['radius_mm']==w.signed(q['native_request'])['sites'][0]['radius_mm'] and
          v.shape==(2,) and tensor.shape==(2,2) and ev.shape==(2,) and ev[0]<=ev[1] and v[np.argmax(abs(v))]>=0 and
          np.isclose(ev[0],peak['strain'],rtol=2e-8,atol=2e-11) and
          np.allclose(tensor@v,ev[0]*v,rtol=2e-8,atol=2e-11) and
          np.isclose(geometry['dimensionless_derivative'],1,rtol=2e-8,atol=2e-11),
          'Different saved principal middle-strain geometry')
    info.update(geometry=geometry,geometry_source=gref,registration={})
    stored={}
    shapes={'g':(3,),'gram':(3,3),'source_map':(3,3),
            'cross':(654,3),'small':(3,3),'top':(654,3),'local':(3,3),'H':(650,650)}
    for loc,required in [('new_material_work/g5t512',{'g','gram','source_map'}),
                         ('new_material_work/g3t512',{'g','gram','source_map'}),
                         ('new_natural_frame',{'cross','small','top','local'}),('proposal_model',{'H'})]:
        name=work+loc+'/identity.json'
        if name not in names:
            continue
        ident,ref=document(z,name)
        own=ident['owner']
        if loc=='proposal_model':
            check(own['parent_W']==parent['frame']['W'] and own['parent_H0']==parent['frame']['H0'],
                  'Different old proposal frame')
        else:
            check(own['plan']==p['physical_plan'][1] and own['windows']==geometry and own['operator']==parent['operator'] and
                  (own['x'],own['d'])==tuple(parent['current_point']) and own['actual']==q['parent_receipt'] and
                  [own[k] for k in ('A','W','H0')]==[parent['frame'][k] for k in ('A','W','H0')],
                  'Different natural or material registration owner')
            if loc.startswith('new_material_work/'):
                check(own['rule']==loc.rsplit('/',1)[1],'Different incremental material rule')
        check(set(ident['arrays'])==required,'Different registered matrix or work set')
        refs={}
        for k,item in ident['arrays'].items():
            val,src=values(z,work+loc,item,shapes[k])
            refs[k]=src
            if loc=='new_natural_frame':
                stored[k]=src[-1]
            if k=='H':
                check(np.array_equal(val,val.T) and raw(val[:647,:647])==own['parent_model'] and
                      raw(val[647:,647:])==ident['info']['new_local_block'] and not np.any(val[:647,647:]),
                      'Different signed proposal block')
        info['registration'][loc]=dict(source=ref,arrays=refs)
    if work+'embedded_field.npz' in names:
        m,(x,d),src=arrays(z,work+'embedded_field.npz',('x','d'),[(657,),(2,)])
        check(m['parent']==q['parent_receipt'] and m['parent_operator']==parent['operator'] and
              m['parent_slices']==parent['frame'] and m['border']==stored and set(stored)=={'cross','small','top','local'} and
              raw(x[:654])==m['parent_x']==parent['current_point'][0] and not np.any(x[654:]) and
              raw(x)==m['x'] and raw(d)==m['d']==parent['current_point'][1] and
              m['operator']!=parent['operator'] and set(m['frame'])=={'W','A','H0'},
              'Different actual 654-zero extension, physical frame or natural blocks')
        info.update(embedded_field=src,point=[raw(x),raw(d)],operator=m['operator'],frame=m['frame'],
                    parent_slices=m['parent_slices'])
        if report and 'frame' in report:
            check(report['frame']==m['frame'] and report['operator']==m['operator'],'Different reported new frame')
    return info


def source_records(z,names,frame,p):
    root=w.WORK+'/material_fields/'
    expr=re.compile(re.escape(root)+'('+HEX+')_('+HEX+')/(g[35]t512)(?:/|_measured\\.json$)')
    found=sorted({m.groups() for n in names if (m:=expr.match(n))})
    rows={}
    if found:check('operator' in frame,'Material field without an embedded physical frame')
    for x,d,rule in found:
        base=root+x+'_'+d+'/'+rule
        row=dict(point=[x,d],rule=rule)
        seed=[x,d]==frame['point']
        component_gradients={}
        for key,name,keys,shapes in [
                ('uniform',base+'/original_uniform_tiles/current_source_partial.npz',('sums','gradient','peaks'),
                 [(3,),(657,),(3,2)]),
                ('rectangles',base+'/material_rectangles.npz',('energy','gradient','counters'),
                 [(3,2),(3,3 if seed else 657),(5,)])]:
            if name not in names:
                continue
            m,vals,ref=arrays(z,name,keys,shapes)
            component_gradients[key]=vals[1]
            if key=='uniform':
                own=json.loads(m['identity'])
                done,total=m['next_tile'],own['tiles']
                check(not seed and (own['x'],own['travel'],own['operator'],own['A'],own['W'],own['size'])==
                      (x,d,frame['operator'],frame['frame']['A'],frame['frame']['W'],657) and
                      (own['source']['order'],own['source']['nt'])==(int(rule[1]),512),
                      'Different full uniform cursor')
            else:
                own=json.loads(m['field'])
                done,total=m['done'],m['total']
                check(total==95 and own['orders']==[4,8] and (own['x'],own['d'],own['model'])==(x,d,frame['operator']) and
                      all(own[k]==frame['frame'][k] for k in ('A','W','H0')) and
                      (own['rule']['order'],own['rule']['nt'])==(int(rule[1]),512) and own['sites']==p['sites'],
                      'Different actual rectangle work cursor')
            check(type(done) is int and type(total) is int and 0<=done<=total,'Invalid material tile progress')
            if key=='rectangles' and 'uniform' in row:
                check(row['uniform']['remaining']==0 and own['material_gradient']==row['uniform']['payload'][1],
                      'Different completed uniform source of the retained positive rectangle cursor')
            row[key]=dict(done=done,total=total,remaining=total-done,owner_sha256=sha256(
                (m['identity'] if key=='uniform' else m['field']).encode()).hexdigest(),payload=m['payload'],source=ref)
        if base+'_measured.json' in names:
            doc,ref=document(z,base+'_measured.json')
            check(set(doc['orders'])=={'4','8'} and doc['meridional_spans']==95 and
                  row.get('rectangles',{}).get('remaining')==0 and (seed or row.get('uniform',{}).get('remaining')==0),
                  'Completed source without completed material cursor')
            if seed:check(doc['retained_force_source']==p['parent_receipt'] and doc['new_shell_work_columns']==3,
                          'Different retained uniform/positive work on the embedded field')
            row['source']=ref
            row['orders']={}
            projections={}
            for k,r in doc['orders'].items():
                a=r['actual']
                check((a['x_sha256'],a['d_sha256'],a['source_rule'],a['operator_identity'])==
                      (x,d,rule+'_rect'+k,frame['operator']) and r['allowed']==allowed(a),'Different material response')
                wh=base+'/order_'+k
                sg,shell=values(z,wh,r['arrays']['shell_gradient'],(657,))
                j=1 if k=='4' else 2
                corr=component_gradients['rectangles']
                if seed:
                    registration=frame['registration']['new_material_work/'+rule]['arrays']['g']
                    binary,_=member(z,registration[0])
                    with np.load(BytesIO(binary),allow_pickle=False) as af:
                        added=af['values'].copy()
                    previous=p['parent_sources'][rule+'_rect'+k]['force_members'][0][3]
                    check(raw(sg[:654])==previous and np.array_equal(sg[654:],added+corr[j]-corr[0]),
                          'Different embedded signed 654 components or actual new three derivatives')
                else:
                    check(np.array_equal(sg,component_gradients['uniform']+corr[j]-corr[0]),
                          'Different full 657-component material integration')
                v,proj=values(z,wh,r['arrays']['projected_total'],(652,))
                check(float(np.max(abs(v)))==a['projected_inf'],'Different actual projected force')
                row['orders'][k]=dict(actual=a,stationary=r['allowed'],shell_gradient=shell,projected_total=proj)
                projections[k]=v
            row['projected_4_to_8_inf']=float(np.max(abs(projections['4']-projections['8'])))
            if 'projected_difference_inf' in doc:
                check(np.isclose(row['projected_4_to_8_inf'],doc['projected_difference_inf'],rtol=2e-7,atol=2e-10),
                      'Different recorded projected source difference')
        rows[(x,d,rule)]=row
    return rows

def search(z,names,frame,rows,p,q):
    work=w.WORK+'/'
    start=frame.get('point')
    history=[]
    secants=None
    prefix=work+'surface_search/'
    accepted=work+'accepted_material_field.npz'
    cur=start
    active=None
    state=None
    if accepted in names:
        data,ref=member(z,accepted)
        m,vals=w.array_file(data,('x','d','secant_s','secant_y'))
        history=m['history']
        n=len(history)
        check(m['origin']==q['parent_terminal_sha256'] and m['plan']==p['physical_plan'][1] and
              m['payload']==[raw(v) for v in vals] and [v.shape for v in vals]==[(657,),(2,),(n,650),(n,650)] and
              all(r['i']==i for i,r in enumerate(history)), 'Different committed 657 field or secant prefix')
        cur=[raw(vals[0]),raw(vals[1])]
        check(n>0 and cur==[history[-1]['x'],history[-1]['d']],'Different committed current field')
        state=dict(source=ref,payload=m['payload'],radius=m['radius'],secant_count=n)
        secants=vals[2:]
    paths=sorted(n for n in names if n.startswith(prefix) and n.endswith('/direction.npz'))
    checks={}
    for path in paths:
        i=int(path.split('/')[-2])
        check(0<=i<=len(history) and i not in checks,'Invalid physical search index')
        parent=start if i==0 else [history[i-1]['x'],history[i-1]['d']]
        direction,vec,source=arrays(z,path,('x','d','g','delta'),[(657,),(2,),(652,),(652,)])
        g=raw(vec[2])
        delta=raw(vec[3])
        check(direction['plan']==p['physical_plan'][1] and direction['endpoint']==q['parent_terminal_sha256'] and
              direction['operator']==frame['operator'] and direction['i']==i and direction['g']==g and
              parent==[direction['x'],direction['d']]==[raw(vec[0]),raw(vec[1])],'Different saved direction')
        parent_response=rows[(*parent,'g5t512')]['orders']['8']
        check(parent_response['projected_total'][3]==g and
              parent_response['actual']['total_potential_J']*1000==direction['potential_Nmm'],
              'Different source for a saved direction')
        folder=path.rsplit('/',1)[0]+'/'
        slope=None
        if folder+'slope.json' in names:
            ss,sr=document(z,folder+'slope.json')
            own=ss['owner']
            check(own==dict(plan=p['physical_plan'][1],operator=frame['operator'],i=i,x=parent[0],d=parent[1],g=g,
                            delta=delta,energy_Nmm=direction['potential_Nmm']) and np.isfinite(ss['slope_Nmm']) and
                  ss['slope_Nmm']<0,'Different measured directional slope')
            slope=dict(value=ss['slope_Nmm'],source=sr)
        record=dict(i=i,parent=parent,g=g,delta=delta,radius=direction['radius'],shift=direction['shift'],
                    source=source,slope=slope,trials=[])
        chosen=[]
        actual_decisions=set()
        for tr in sorted(n for n in names if n.startswith(folder+'trial_') and n.endswith('.npz')):
            m,t,ref=arrays(z,tr,('x','d'),[(657,),(2,)])
            alpha=m['alpha']
            check(tr==folder+'trial_'+float(alpha).hex()+'.npz' and 0<alpha<=1 and
                  m['i']==i and m['plan']==p['physical_plan'][1] and m['operator']==frame['operator'] and
                  [m['parent'],m['travel']]==parent and m['delta']==delta,'Different saved trial')
            point=[raw(t[0]),raw(t[1])]
            out=dict(point=point,alpha=alpha,source=ref)
            resp=rows.get((*point,'g5t512'),{})
            out['progress']={k:resp[k] for k in ('uniform','rectangles','source') if k in resp}
            name=folder+'decision_'+float(alpha).hex()+'.json'
            if name in names:
                actual_decisions.add(name)
                dec,ref=document(z,name)
                trial=resp['orders']['8'];a=trial['actual']
                check(slope is not None and dec['i']==i and dec['alpha']==alpha and dec['parent']==parent and dec['trial']==point and
                      (dec['delta'],dec['parent_g'],dec['trial_g'])==(delta,g,trial['projected_total'][3]) and
                      dec['parent_Nmm']==direction['potential_Nmm'] and dec['trial_Nmm']==a['total_potential_J']*1000 and
                      dec['difference_Nmm']==dec['trial_Nmm']-dec['parent_Nmm'] and dec['slope_Nmm']==slope['value'] and
                      dec['armijo_work_Nmm']==1e-4*alpha*slope['value'] and dec['projected_inf']==a['projected_inf'] and
                      type(dec['accepted']) is bool and dec['accepted']==bool(a['proper_pose'] and
                      a['constraint_residual']<1e-7 and dec['difference_Nmm']<=dec['armijo_work_Nmm']),
                      'Different signed full Armijo decision')
                out['decision']=dict(record=dec,source=ref)
                if dec['accepted']:
                    chosen.append(dec)
            record['trials'].append(out)
        check(set(n for n in names if n.startswith(folder+'decision_') and n.endswith('.json'))==actual_decisions and
              len(chosen)<=1,'Decision without its actual trial or duplicate accepted step')
        record['trials'].sort(key=lambda r:-r['alpha'])
        if i<len(history):
            h=history[i]
            check(len(chosen)==1 and [h['x'],h['d']]==chosen[0]['trial'] and h['alpha']==chosen[0]['alpha'] and
                  h['residual']==chosen[0]['projected_inf'] and h['shift']==direction['shift'] and
                  np.array_equal(secants[0][i],h['alpha']*vec[3][:650]),
                  'Different committed material step or actual secant displacement')
            record['secant_y_raw']=raw(secants[1][i])
        else:
            active=record
        checks[i]=record
    check(all(i in checks for i in range(len(history))),'Missing committed direction or decision')
    return cur,history,state,active,[checks[i] for i in sorted(checks)]


def pages(out,stem,items):
    refs=[]
    page=[]
    def emit(items):
        path=out/(stem+str(len(refs)+1).zfill(3)+'.json')
        w.save(path,items)
        refs.append([path.name,path.stat().st_size,w.digest(path)])
    for item in items:
        if page and len(w.encoded(page+[item]))>45000:
            emit(page)
            page=[]
        page.append(item)
    if page:
        emit(page)
    return refs



def catalog(z):
    rows=[]
    for n in w.work_names(z):
        _,ref=member(z,n)
        rows.append(ref)
    return {r[0]:r for r in rows},sha256(w.encoded(rows)).hexdigest()


def progress_owner(z,name):
    uniform=name.endswith('/original_uniform_tiles/current_source_partial.npz')
    keys=('sums','gradient','peaks') if uniform else ('energy','gradient','counters')
    m,vals=w.array_file(z.read(name),keys)
    payload=[raw(v) for v in vals]
    check(m['payload']==payload,'Different numeric cursor payload '+name)
    owner=m['identity' if uniform else 'field']
    done=m['next_tile' if uniform else 'done']
    total=json.loads(owner)['tiles'] if uniform else m['total']
    check(type(done) is int and type(total) is int and 0<=done<=total,'Invalid retained cursor '+name)
    return owner,done,total,payload


def accepted_prefix(old,new,name):
    keys=('x','d','secant_s','secant_y')
    ma,aa=w.array_file(old.read(name),keys)
    mb,bb=w.array_file(new.read(name),keys)
    n=len(ma['history']);m=len(mb['history'])
    check(ma['payload']==[raw(v) for v in aa] and mb['payload']==[raw(v) for v in bb] and
          n<=m and ma['history']==mb['history'][:n] and
          (ma['origin'],ma['plan'])==(mb['origin'],mb['plan']) and
          aa[2].shape==aa[3].shape==(n,650) and bb[2].shape==bb[3].shape==(m,650) and
          [raw(v) for v in aa[2:]]==[raw(v[:n]) for v in bb[2:]],
          'Different inherited accepted history or actual secant rows')
    if n==m:
        check(ma['payload']==mb['payload'] and ma['radius']==mb['radius'],
              'Changed current field or radius at an unchanged accepted count')


def uncommitted_array(name,old_index):
    # preserve_arrays can write an individual array before its enclosing identity
    # or measured JSON is committed. It may write that unregistered array again.
    if '/reference_arrays/' not in name or not name.endswith('.npz'):
        return False
    folder=name.split('/reference_arrays/',1)[0]
    if re.fullmatch(w.WORK+r'/(?:new_natural_frame|new_material_work/g[35]t512|proposal_model)',folder):
        return folder+'/identity.json' not in old_index
    field=re.fullmatch('('+w.WORK+r'/material_fields/'+HEX+'_'+HEX+r'/g[35]t512)/order_[48]',folder)
    if field:
        return field.group(1)+'_measured.json' not in old_index
    return folder==w.WORK+'/terminal' and folder+'/field.npz' not in old_index


def old_work_coverage(old,new,prev,p,q):
    old_names,old_sig=catalog(old)
    current,new_sig=catalog(new)
    old_mark,origin=document(old,w.ORIGIN)
    check(prev['entry']==q['entry'] and prev['plan']==p['physical_plan'] and prev['parent']==q['parent_receipt'] and
          old_mark['entry']==q['entry'] and old_mark['schema']==w.SCHEMA and old_mark['plan']==p['physical_plan'] and
          old_mark['parent_receipt']==q['parent_receipt'] and origin[2]==prev['origin_sha256'] and
          (len(old_names),old_sig)==(prev['work_members'],prev['inventory_sha256']),
          'Different actual predecessor archive or prior restoration inventory')
    missing=sorted(old_names.keys()-current.keys())
    check(not missing,'Physical continuation lost '+str(len(missing))+' prior members; first '+str(missing[:1]))
    counts=dict(unchanged_bytes=0,changed_reports=0,advanced_cursors=0,
                equivalent_cursors=0,accepted_prefixes=0,uncommitted_arrays_rewritten=0,
                equivalent_terminal_members=0)
    deltas=[]
    partial=re.compile(w.WORK+'/material_fields/'+HEX+'_'+HEX+r'/g[35]t512/(?:original_uniform_tiles/current_source_partial|material_rectangles)\.npz')
    for name,prior_ref in old_names.items():
        current_ref=current[name]
        if prior_ref==current_ref:
            counts['unchanged_bytes']+=1
            continue
        if name==w.WORK+'/'+w.REPORT:
            counts['changed_reports']+=1
            continue
        if partial.fullmatch(name):
            ao,a,at,ap=progress_owner(old,name);bo,b,bt,bp=progress_owner(new,name)
            check(ao==bo and at==bt and a<=b and (a!=b or ap==bp),
                  'Regressed, re-owned or changed retained cursor '+name)
            counts['equivalent_cursors' if a==b else 'advanced_cursors']+=1
            deltas.append(dict(file=name,previous=a,current=b,total=at,owner_sha256=sha256(ao.encode()).hexdigest(),
                               previous_payload=ap,current_payload=bp))
            continue
        if name==w.WORK+'/accepted_material_field.npz':
            accepted_prefix(old,new,name)
            counts['accepted_prefixes']+=1
            continue
        if uncommitted_array(name,old_names):
            counts['uncommitted_arrays_rewritten']+=1
            continue
        if name==w.WORK+'/terminal/field.npz':
            a,av=w.array_file(old.read(name),('x','d'));b,bv=w.array_file(new.read(name),('x','d'))
            # Terminal NPZs may be serialized again on a resumed postprocessing pass.
            # The same physical field, force payloads, frame, and source owner must survive.
            af=a.pop('gradient_arrays');bf=b.pop('gradient_arrays')
            keys=('path','raw_sha256','shape')
            check(a==b and [raw(v) for v in av]==[raw(v) for v in bv] and set(af)==set(bf) and
                  all([af[k][t] for t in keys]==[bf[k][t] for t in keys] for k in af),
                  'Different old terminal field or force identities')
            counts['equivalent_terminal_members']+=1
            continue
        if name.startswith(w.WORK+'/terminal/reference_arrays/') and name.endswith('.npz'):
            with np.load(BytesIO(old.read(name)),allow_pickle=False) as a, np.load(BytesIO(new.read(name)),allow_pickle=False) as b:
                check(set(a.files)==set(b.files)=={'values'} and a['values'].shape==b['values'].shape and
                      raw(a['values'])==raw(b['values']),'Changed old terminal force member '+name)
            counts['equivalent_terminal_members']+=1
            continue
        raise ValueError('Changed immutable previous workspace member '+name)
    return (len(current),new_sig),dict(previous_archive=prev['archive'],previous_members=len(old_names),
                previous_inventory_sha256=old_sig,current_members=len(current),current_inventory_sha256=new_sig,
                previous_names_all_present=True,**counts),deltas


def receive(z,out,p,q,parent,original,arc,archive_dir):
    names=set(z.namelist())
    base=w.WORK+'/'
    result=dict(schema=SCHEMA,physical_plan=p['physical_plan'],physical_job=p['physical_job'],archive=arc,
                request=p['expected_execution'],parent_receipt=q['parent_receipt'],parent_report=q['parent_report'],
                read_complete=False,new_source_integrations=0,new_equilibria=0,continuation=None,
                previous_restore=p['previous_restore'],physical_origin=None)
    if w.STOP in names:
        result['physical_stop'],result['stop_source']=document(z,w.STOP)
    if p['previous_restore']:
        prev=w.signed(p['previous_restore'])
        check(prev['schema']==w.RESUME and prev['plan']==p['physical_plan'] and prev['parent']==q['parent_receipt'],
              'Different previous restoration source')
    else:
        prev=None
    if w.ORIGIN not in names:
        result['stage']='No committed physical origin; use the previous original restoration, if present'
        result['restore_to_use']=p['previous_restore']
        return result
    marker,ref=document(z,w.ORIGIN)
    check(marker==dict(schema=w.SCHEMA,entry=q['entry'],plan=p['physical_plan'],resume=p['previous_restore'],
          parent_receipt=q['parent_receipt'],parent_report=q['parent_report'],parent_restore=q['parent_restore'],
          parent_archive=q['parent_archive'],parent_terminal=parent['terminal']['source']),
          'Different outer physical marker')
    result['physical_origin']=ref
    work=w.work_names(z)
    fingerprint=None
    if prev:
        with w.archive(archive_dir,'previous657.zip',prev['archive']) as before:
            fingerprint,coverage,changed_cursors=old_work_coverage(before,z,prev,p,q)
        coverage['changed_cursor_pages']=pages(out,'H080_membrane_inherited_cursor_changes_',changed_cursors)
        result['previous_work_coverage']=coverage
    report={}
    if base+w.REPORT in names:
        report,rref=document(z,base+w.REPORT)
        check(report['parent']==q['parent_receipt'] and report['parent_report']==q['parent_report'] and
              report['parent_frame']==parent['frame'] and report['parent_operator']==parent['operator'] and
              [report['parent_x'],report['parent_d']]==parent['current_point'] and
              report['old_dimensions']==[654,647,2] and report['new_dimensions']==[657,650,2],
              'Different reported parent or displacement space')
        result.update(report_source=rref,stage=report['stage'],step_stop=report.get('step_stop'))
    frame=geometry_and_frame(z,names,q,parent,p,report)
    result['registered_geometry_and_frame']=frame
    source_contract=dict(sites=w.signed(q['native_request'])['sites'],parent_receipt=q['parent_receipt'],
                         parent_sources=parent['current_sources'])
    records=source_records(z,names,frame,source_contract)
    cur,hist,state,active,directions=search(z,names,frame,records,p,q)
    if prev:
        n=prev['accepted_count']
        check(len(hist)>=n and sha256(w.encoded(hist[:n])).hexdigest()==prev['history_sha256'],
              'Different previously committed 657 history')
    result.update(current_point=cur,accepted_updates=hist,accepted_state=state,
                  active_direction=active,source_pages=pages(out,'H080_membrane_material_records_',list(records.values())),
                  search_pages=pages(out,'H080_membrane_search_records_',directions))
    current={}
    if cur:
        current={rule:records[(*cur,rule)] for rule in w.RULES if (*cur,rule) in records}
    result['current_sources']=current
    primary=current.get('g5t512',{}).get('orders',{}).get('8')
    result['primary_stationary']=primary['stationary'] if primary else None
    result['initial_new_direction_work_Nmm']=None
    if frame.get('point'):
        seed=records.get((*frame['point'],'g5t512'),{}).get('orders',{}).get('8')
        if seed:
            data,_=member(z,seed['projected_total'][0])
            with np.load(BytesIO(data),allow_pickle=False) as f:
                added=f['values'][647:650].tolist()
            if 'added_projected_work_Nmm' in report:
                check(report['added_projected_work_Nmm']==added,'Different initial measured new-direction work')
            result['initial_new_direction_work_Nmm']=added
    terminal=base+'terminal/field.npz'
    faces={}
    if terminal in names:
        tr,ref=member(z,terminal)
        m,(x,d)=w.array_file(tr,('x','d'))
        check(primary and primary['stationary'] and [raw(x),raw(d)]==cur==[m['x'],m['d']] and
              m['operator']==frame['operator'] and m['field']==primary['actual'] and
              m['plan']==p['physical_plan'][1] and all(m['frame'][k]==frame['frame'][k] for k in ('A','W','H0')),
              'Different terminal field or its signed source')
        forces={}
        for k,size in (('shell_gradient',657),('projected_total',652),('contact_gradient',657),
                       ('contact_travel_gradient',2),('spring_gradient',2)):
            _,forces[k]=values(z,base+'terminal',m['gradient_arrays'][k],(size,))
        check(forces['shell_gradient'][3]==primary['shell_gradient'][3] and
              forces['projected_total'][3]==primary['projected_total'][3] and
              forces['spring_gradient'][3]==cur[1], 'Different terminal shell, projected or unit-spring force')
        result['terminal']=dict(source=ref,forces=forces)
        for nr,nt in ((24,512),(48,256),(48,512)):
            k=str(nr)+'x'+str(nt)
            n=base+'face_grids/'+k+'.json'
            if n not in names:
                continue
            doc,face_ref=document(z,n)
            check(doc['owner']==dict(x=cur[0],d=cur[1],operator=frame['operator'],grid=[nr,nt],origin=m['origin']),
                  'Different surface readout owner')
            face=doc['face'];envelope=face['envelope'];coords=face['coordinates']
            for side in ('middle','exterior','interior'):
                check(envelope[side+'_max_abs_strain']==max(abs(coords[side+'_min']['strain']),
                      abs(coords[side+'_max']['strain'])), 'Different saved face extrema')
            if doc['parent_source'] is not None:
                check(doc['parent_source']==q['parent_report'] and cur==frame['point'] and
                      face==parent['face_grids'][k],'Different reuse of terminal 654 surface')
            if k in report.get('face_grids',{}):
                check(face==report['face_grids'][k],'Different physical face report')
            faces[k]=dict(source=face_ref,owner=doc['owner'],face=face)
    result['face_grids']=faces
    required={rule+'_rect'+n for rule in w.RULES for n in ('4','8')}
    measured={rule+'_rect'+n:v for rule,row in current.items() for n,v in row.get('orders',{}).items()}
    for k,row in report.get('source_results',{}).items():
        check(k in measured and row['actual']==measured[k]['actual'] and row['stationary']==measured[k]['stationary'],
              'Different reported independent material result')
    result['four_source_residuals']={k:v['actual']['projected_inf'] for k,v in measured.items()}
    result['four_sources_stationary']=all(v['stationary'] for v in measured.values()) if set(measured)==required else None
    result['source_comparisons']={}
    if primary:
        keys=('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        for k,v in measured.items():
            a,b=v['actual'],primary['actual']
            c={s:w.compare(a[s],b[s],near_zero=s.endswith('_Nm')) for s in keys}
            for s in ('finger_N','finger_travel_mm'):
                c[s]=[w.compare(u,vv) for u,vv in zip(a[s],b[s],strict=True)]
            if k in report.get('source_results',{}):
                check(c==report['source_results'][k]['versus_primary'],'Different same-field source comparisons')
            result['source_comparisons'][k]=c
    cmp=None
    if '48x512' in faces:
        cmp=w.compare(parent['face_grids']['48x512']['envelope']['middle_max_abs_strain'],
                      faces['48x512']['face']['envelope']['middle_max_abs_strain'])
        if 'common_middle_654_to_657' in report:
            check(report['baseline_grid']==[48,512] and cmp==report['common_middle_654_to_657'],
                  'Different actual adjacent-space common middle-strain comparison')
    result.update(common_middle_654_to_657=cmp,postprocessing_complete=bool(set(measured)==required and len(faces)==3),
                  read_complete=True)
    if work:
        count,sig=fingerprint if fingerprint is not None else w.inventory(z,work)
        receipt=dict(schema=w.RESUME,entry=q['entry'],plan=p['physical_plan'],parent=q['parent_receipt'],
                     archive=arc,origin_sha256=ref_origin(z),work_members=count,inventory_sha256=sig,
                     accepted_count=len(hist),history_sha256=sha256(w.encoded(hist)).hexdigest())
        w.save(out/RESTORE,receipt)
        result['continuation']=[RESTORE,(out/RESTORE).stat().st_size,w.digest(out/RESTORE)]
    return result


def ref_origin(z):
    return sha256(z.read(w.ORIGIN)).hexdigest()


def run(a):
    p=w.signed(w.actual_ref(a.plan,a.plan_sha256))
    check(p['schema']==SCHEMA and p['entry']==[str(HERE.relative_to(w.BASE)),w.digest(HERE)],
          'Different membrane-space reader')
    q,parent,original=w.inputs(p['physical_plan'])
    check(p['producer']==q['entry'],'Different membrane-space producer')
    arc=check_job(p,q)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        stage=Path(folder)/'verified'
        stage.mkdir()
        try:
            with w.archive(Path(folder),'actual.zip',arc) as z:
                summary=receive(z,stage,p,q,parent,original,arc,Path(folder))
                w.save(stage/OUT,summary)
        except Exception as exc:
            w.save(a.out/OUT,dict(schema=SCHEMA,physical_plan=p['physical_plan'],physical_job=p['physical_job'],
                archive=arc,request=p['expected_execution'],read_complete=False,continuation=None,
                restore_to_use=p['previous_restore'],previous_restore=p['previous_restore'],
                new_source_integrations=0,new_equilibria=0,
                error=dict(type=type(exc).__name__,message=str(exc))))
            raise
        # Publish an automatic continuation only after both archives, the prior
        # work inventory, all numerical records, and the summary have been read.
        for src in sorted(stage.glob('*.json'),key=lambda path:(path.name==RESTORE,path.name==OUT,path.name)):
            dest=a.out/src.name
            tmp=dest.with_suffix('.tmp')
            tmp.write_bytes(src.read_bytes())
            tmp.replace(dest)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

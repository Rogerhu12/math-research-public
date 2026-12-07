"""Receive the accepted six-curvature field, measured sources and current trial integrals."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as files

check,raw=files.check,files.raw
REPORT='actual_H040_soft_free270_surface_curvature_space_and_measured_material_sources.json'
STOP='failure_2453_surface_curvature_field.json'
OUT='actual_H040_soft_free270_2453_accepted_field_and_material_tile_cursors.json'
ACCEPTED='accepted_material_field.npz'
HEX=r'[0-9a-f]{64}'
RULES={'g5t4096':(5,4096),'g3t4096':(3,4096),'g5t8192':(5,8192)}


def arrays(b,name,shapes):
    data,ref=b.read(name)
    with np.load(BytesIO(data),allow_pickle=False) as z:
        check(set(z.files)=={'metadata',*shapes},'Changed state members '+name)
        meta=json.loads(z['metadata'].item())
        v={k:z[k].copy() for k in shapes}
    for k,shape in shapes.items():
        check(v[k].shape==shape and np.isfinite(v[k]).all(),'Different saved array '+name+' '+k)
    check(meta['payload']=={k:raw(vv) for k,vv in v.items()},'Different search payload '+name)
    return meta,v,ref


def accepted(b,p,parent,report):
    if ACCEPTED not in b.names:
        initial=report.get('initial') if report else None
        point=[initial[k] for k in ('x_sha256','d_sha256')] if initial else None
        return [],point,None
    m,(x,d,s,y),ref=b.arrays(ACCEPTED,['x','d','secant_s','secant_y'])
    h=m['history'];point=[raw(x),raw(d)]
    check(x.shape==(2457,) and d.shape==(2,) and s.shape==y.shape==(len(h),2451) and
          m['origin']==parent['endpoint'] and m['plan']==p['original_plan'][1] and
          [step['i'] for step in h]==list(range(len(h))) and h and
          point==[h[-1]['x'],h[-1]['d']] and m['radius']>0,'Different accepted coordinates or secants')
    if report:
        past=report['accepted_updates']
        check(h[:len(past)]==past,'Different reported and committed histories')
    return h,point,dict(member=ref,payload=m['payload'],radius=m['radius'])


def search(b,p,report,history):
    out={}
    for name in sorted(b.names):
        match=re.fullmatch(r'surface_search/(\d+)/direction\.npz',name)
        if not match:continue
        i=int(match[1]);m,v,ref=arrays(b,name,{'x':(2457,),'d':(2,),'g':(2453,),'delta':(2453,)})
        field=report['initial'] if i==0 else history[i-1]
        prev=[field['x_sha256'],field['d_sha256']] if i==0 else [field['x'],field['d']]
        check(0<=i<=len(history) and [m['x'],m['d']]==prev==[raw(v['x']),raw(v['d'])] and
              m['g']==raw(v['g']) and m['plan']==p['original_plan'][1] and m['endpoint']==report['field'] and
              m['operator']==report['operator'] and m['i']==i,'Different persisted direction parent')
        out[i]=dict(i=i,parent=prev,gradient=m['g'],delta=raw(v['delta']),radius=m['radius'],shift=m['shift'],
                    potential_Nmm=m['potential_Nmm'],member=ref,trials=[])
    for name in sorted(b.names):
        match=re.fullmatch(r'surface_search/(\d+)/trial_(.+)\.npz',name)
        if not match:continue
        row=out[int(match[1])];m,v,ref=arrays(b,name,{'x':(2457,),'d':(2,)})
        alpha=float.fromhex(match[2]);point=[raw(v['x']),raw(v['d'])]
        check(m['i']==row['i'] and m['plan']==p['original_plan'][1] and m['operator']==report['operator'] and
              row['parent']==[m['parent'],m['travel']] and m['delta']==row['delta'] and m['alpha']==alpha and
              0<alpha<=1,'Different persisted trial')
        row['trials'].append(dict(point=point,alpha=alpha,member=ref))
    for i,row in out.items():
        row['trials'].sort(key=lambda t:-t['alpha'])
        if i<len(history):
            s=history[i]
            check(any(t['point']==[s['x'],s['d']] and t['alpha']==s['alpha'] for t in row['trials']),
                  'Missing accepted trial in saved direction')
    return [out[i] for i in sorted(out)]


def fields(b,report,point):
    cursors=[]
    measured={}
    for name in sorted(b.names):
        pattern=r'fields/('+HEX+')_('+HEX+r')/(g[35]t\d+)/(observed\.json|original_uniform_tiles/current_source_partial\.npz)'
        match=re.fullmatch(pattern,name)
        if not match:continue
        x,d,tag,kind=match.groups();order,nt=RULES[tag]
        if kind=='observed.json':
            rec,ref=b.doc(name);obs=rec['actual'];where=name.rsplit('/',1)[0]
            forces,g=b.vector(where,rec['arrays']['projected_total'],2453)
            shell,gs=b.vector(where,rec['arrays']['shell_gradient'],2457)
            check(rec['rule']==tag==obs['source_rule'] and obs['operator_identity']==report['operator'] and
                  (x,d)==(obs['x_sha256'],obs['d_sha256']) and
                  np.isclose(np.max(abs(forces)),obs['projected_inf'],rtol=2e-7,atol=2e-10),'Different material observation')
            measured[x,d,tag]=dict(source=ref,shell=gs,projected=g,stationary=files.equilibrated(obs),
                                    residual=obs['projected_inf'],actual=obs if [x,d]==point else None)
        else:
            head,(s,g,k),ref=b.arrays(name,['sums','gradient','peaks'])
            ident=json.loads(head['identity']);rule=ident['source'];n=head['next_tile']
            check((ident['x'],ident['travel'],ident['endpoint'])==(x,d,x) and ident['size']==2457 and
                  ident['origin']==report['origin'] and ident['operator']==report['operator'] and
                  (ident['A'],ident['W'])==(report['frame']['A'],report['frame']['W']) and
                  (rule['order'],rule['nt'])==(order,nt) and type(n) is int and 0<n<=ident['tiles'] and
                  (s.shape,g.shape,k.shape)==((3,),(2457,),(3,2)) and s[2]>0 and np.all(k[:,0]<=k[:,1]),
                  'Different material cursor')
            cursors.append(dict(x=x,d=d,rule=tag,next_tile=n,tiles=ident['tiles'],remaining=ident['tiles']-n,
                                schedule=ident['schedule'],payload=head['payload'],member=ref))
    for row in cursors:
        key=(row['x'],row['d'],row['rule'])
        if key in measured:
            check(row['remaining']==0 and row['payload'][1]==measured[key]['shell'][-1],
                  'Different completed material gradient')
    return cursors,measured


def read(b,p,parent):
    report,ref=b.doc(REPORT) if REPORT in b.names else ({},None)
    stop,stop_ref=b.doc(STOP) if STOP in b.names else (None,None)
    if report:
        check(report['field']==parent['endpoint'] and report['material_parent']==parent['measured_2447'] and
              report['new_dimensions']==[2457,2451,2] and report['old_dimensions']==[2451,2445,2] and
              report['old_operator']==parent['operator'] and report['origin']['index']==54,'Different curvature field')
    h,point,accepted_ref=accepted(b,p,parent,report)
    rows=search(b,p,report,h)
    cursors,observed=fields(b,report,point)
    if h:
        current=observed[(*point,'g5t4096')]
        check(h[-1]['residual']==current['residual'],'Different accepted G5 residual')
    by_rule={tag:v for (x,d,tag),v in observed.items() if [x,d]==point}
    terminal=None
    if 'terminal/field.npz' in b.names:
        data,endref=b.read('terminal/field.npz')
        with np.load(BytesIO(data),allow_pickle=False) as z:
            meta=json.loads(z['metadata'].item());xx=z['x'].copy();dd=z['d'].copy()
        obs=meta['observed'];reg=meta['gradient_arrays']
        check([raw(xx),raw(dd)]==point==[meta['x'],meta['d']]==[obs['x_sha256'],obs['d_sha256']] and
              xx.shape==(2457,) and dd.shape==(2,) and meta['plan']==p['original_plan'][1] and
              meta['parent']==parent['endpoint'] and meta['origin']==report['origin'] and
              meta['operator']==report['operator']==obs['operator_identity'] and files.equilibrated(obs) and
              all(meta['model_contract'][k]==v for k,v in report['frame'].items()) and
              by_rule['g5t4096']['actual']==obs,'Different terminal or projected stationarity')
        for key,size in [('shell_gradient',2457),('projected_total',2453),('contact_gradient',2457),
                         ('contact_travel_gradient',2),('spring_gradient',2)]:
            v,_=b.vector('terminal',reg[key],size)
            if key=='spring_gradient':check(np.array_equal(v,dd),'Different two spring forces')
            if key in ('shell_gradient','projected_total'):
                component=by_rule['g5t4096']['shell' if key=='shell_gradient' else 'projected']
                check(raw(v)==component[-1],'Different terminal and measured force')
        terminal=dict(member=endref,gradient_arrays=reg,model_contract=meta['model_contract'])
    for row in rows:
        for trial in row['trials']:
            measured=observed.get((*trial['point'],'g5t4096'))
            trial['observed_residual']=measured['residual'] if measured else None
    allowed={'new_natural_frame','new_material_work','fields','surface_search'}
    members={}
    for name in sorted(b.names):
        parts=Path(name).parts
        if name!=ACCEPTED and not (parts and parts[0] in allowed and Path(name).suffix in ('.npz','.json')):continue
        check(not Path(name).is_absolute() and '..' not in parts,'Invalid registered material member')
        _,size,digest=b.read(name)[1]
        members[name]=dict(bytes=size,sha256=digest)
    result=dict(entry=p['original_entry'][1],plan=p['original_plan'][1],endpoint=parent['endpoint'],archive=p['archive'],
                members=members,reported_source=ref,original_stop=stop,stop_member=stop_ref,accepted_member=accepted_ref,
                accepted_updates=h,current_point=point,current_sources=by_rule,initial=report.get('initial'),
                reported_current=report.get('current'),terminal=terminal,reported_endpoint=report.get('endpoint'),
                primary_stationarity=report.get('primary_stationarity'),reported_stage=report.get('stage'),
                independent_sources=report.get('source_results'),face_grids=report.get('face_grids'),
                angular_face_comparison=report.get('angular_face_comparison'),
                space_comparison=report.get('surface_and_load_comparison_2447_to_2453'),directions=rows,
                current_material_cursors=cursors)
    return result


def run(a):
    p=files.signed([str(a.plan),a.plan_sha256]);arc=p['archive']
    source=files.BASE/p['original_entry'][0];job=files.signed(p['original_job']);parent=files.signed(p['original_plan'])
    check(files.digest(source.read_bytes())==p['original_entry'][1] and job['script']==source.name and
          job['args'][:4]==['--plan','{task}/'+p['original_plan'][0],'--plan-sha256',p['original_plan'][1]] and
          arc and [arc['run_id'],arc['job_id'],arc['source_commit']]==p['expected_execution'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],'Different recorded run')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip';files.archive_download(arc,path)
        check(path.stat().st_size==arc['archive_bytes'] and files.digest(path.read_bytes())==arc['archive_sha256'],
              'Different archived material source')
        with ZipFile(path) as z:r=read(files.Members(z),p,parent)
    registers={k:r[k] for k in ('entry','plan','endpoint','archive','members')}
    files.save(a.out/'restore_2453_measured_field_and_material_sources.json',registers)
    del r['members']
    r['restore_receipt']={'file':'restore_2453_measured_field_and_material_sources.json',
                          'sha256':files.digest(files.encoded(registers))}
    files.save(a.out/OUT,r)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for arg in ('plan','grid-dir','out'):cli.add_argument('--'+arg,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

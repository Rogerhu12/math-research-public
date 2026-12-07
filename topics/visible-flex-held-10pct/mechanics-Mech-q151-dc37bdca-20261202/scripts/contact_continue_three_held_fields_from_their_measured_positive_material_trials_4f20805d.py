"""Continue a measured held-shell correction from its accepted field and signed material integrals."""
import argparse
from copy import copy
from hashlib import sha256
from importlib import import_module
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE=Path(__file__).resolve().parents[1]
HISTORY='held_material_search'
MARK='continued_held_material_source.json'

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def check(ok,text):
    if not ok:raise ValueError(text)

def signed(ref):
    path=BASE/ref[0]
    check(digest(path)==ref[1],'Changed signed field source '+ref[0])
    return json.loads(path.read_bytes())

def module(ref):
    path=BASE/ref[0]
    check(path.parent==BASE/'scripts' and digest(path)==ref[1],'Changed registered implementation')
    result=import_module(path.stem)
    check(Path(result.__file__).resolve()==path.resolve(),'Different imported implementation')
    return result

def copy_members(z,folder,own=False):
    names=z.namelist()
    check(len(names)==len(set(names)),'Duplicate numerical member')
    kept=[]
    for name in names:
        path=Path(name)
        if name!='accepted_material_field.npz' and not (
                path.parts[:1]==('material_fields',) and path.suffix in ('.json','.npz') or
                own and path.parts[:1]==(HISTORY,) and path.suffix in ('.json','.npz')):continue
        check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name,'Invalid stored field member')
        target=folder/path;target.parent.mkdir(parents=True,exist_ok=True)
        data=z.read(name);target.write_bytes(data)
        kept.append((name,len(data),sha256(data).hexdigest()))
    return kept

def open_archive(physical,spec,path):
    physical.download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Changed held-field archive')
    return ZipFile(path)

def recover(a,physical,receipt,p,source,marker):
    spec=source['archive'];regs=source['input_parameters']
    req=signed(regs['request'])
    with open_archive(physical,spec,a.grid_dir/'accepted_held_material_source.zip') as z:
        members=receipt.Members(z)
        measured=dict(case=source['case'],archive=spec,worker=source['worker'],input_parameters=regs,
                      new_equilibria=0,new_integrations=0,producer_stop=receipt.stops(members))
        receipt.trust_case(members,source['case'],req,regs['request'][1],measured)
        receipt.small_tables(measured);measured['archive_read_complete']=True
        check(json.loads(receipt.encoded(measured))==source,'Different accepted field, signed material cursors or observed stop')
        retained=copy_members(z,a.out)
    check(retained and any(row['stop'].get('type')=='TimeoutError' for row in source['producer_stop'].values()),
          'Different stop or material archive')
    new=a.out/MARK
    physical.save(new,dict(marker=marker,official_archive=spec,restored_count=len(retained),
        member_set_sha256=sha256(json.dumps(sorted(retained),separators=(',',':')).encode()).hexdigest(),
        accepted=source['accepted_field'],partial=marker['unfinished'],previous_trial_log=source.get('trial_log')))
    if p.get('restart_archive'):
        with open_archive(physical,p['restart_archive'],a.grid_dir/'later_held_material_source.zip') as z:
            check(json.loads(z.read(MARK))['marker']==marker,'Different continued source origin')
            copy_members(z,a.out,True)

class Search:
    def __init__(self,folder,source,marker,journal,np):
        self.folder,self.source,self.marker,self.journal,self.np=folder,source,marker,journal,np
        self.raw=journal.raw;self.current=source['accepted_field'];self.partial=marker['unfinished']
        self.rule=self.partial['rule']
        self.model=source['material_frame']
        self.soft=self.model['spring_coordinates']>0
        self.first_index=len(self.current['history'])
        self.n,w=self.model['shell_and_allowed'];self.ndof=w+self.model['spring_coordinates']
        self.completed={(r['x'],r['d']) for r in source['material_progress'] if r['rule']==self.rule and r.get('record')}
        self.record=None

    def probe(self,ctrl,x,d,step):
        raw=self.raw;probes=[];indices={};chain=True;reach=False
        target=(self.partial['x'],self.partial['d'])
        for j in range(13):
            alpha=2.**(-j)
            nx,nd=ctrl.trial(x,d,alpha*step);key=(raw(nx),raw(nd))
            found=key in self.completed or key==target
            pose=ctrl.ex.pose_branch(nx,ctrl.p.end=='sync')
            admissible=bool(pose['proper_pose'] and self.np.max(abs(ctrl.rows@nx))<1.e-7)
            probes.append(dict(j=j,x=key[0],d=key[1],admissible=admissible,retained=found))
            if reach:continue
            if not admissible:
                if key==target:chain=False
                continue
            if not found or key[0] in indices:chain=False
            if found:indices[key[0]]=[j,key[1]]
            if key==target:reach=True
        return probes,indices if chain and reach else {}

    def choose(self,ctrl,x,d,v,h,radius,i,direction):
        raw,np=self.raw,self.np
        current=(raw(x),raw(d));work=self.folder/str(i);path=work/'direction.npz'
        parent=dict(origin=self.marker,x=current[0],d=current[1],operator=ctrl.operator_identity,W=raw(ctrl.W),
            A=raw(ctrl.A),H0=raw(ctrl.shell._reference),i=i,radius=radius,projected=raw(v[1]),potential_Nmm=v[0])
        check(v[1].shape==(self.ndof,) and h.shape==(self.ndof,self.ndof) and
              np.isfinite(v[1]).all(),'Different force or tangent dimensions')
        if path.exists():
            meta,bank=self.journal.read_arrays(path,parent)
            step=bank['delta']
            check(raw(bank['x'])==current[0] and raw(bank['d'])==current[1] and raw(bank['gradient'])==parent['projected']
                  and step.shape==(self.ndof,) and raw(step)==meta['delta'] and float(step@v[1])<0,'Changed saved direction')
            self.record=meta
            return step,meta['shift']
        first=i==self.first_index
        probes=[];indices={};original=None
        if first:
            check(current==(self.current['x'],self.current['d']),'Different original accepted field')
            original,shift=direction(h,v[1],radius)
            probes,indices=self.probe(ctrl,x,d,original)
        if indices:
            step=original;kind='archived trial recovered'
        elif first:
            diag=abs(h.diagonal())
            den=np.maximum(diag,np.finfo(float).eps*max(1.,float(np.max(diag))))
            descent=-v[1]/den
            slope=float(descent@v[1]);curvature=float(descent@(h@descent));length=float(np.linalg.norm(descent))
            check(slope<0 and length>0 and np.isfinite([slope,curvature,length]).all(),'Invalid projected material descent')
            scale=radius/length
            if curvature>0:scale=min(scale,-slope/curvature)
            step=scale*descent;shift=0.;kind='new diagonal descent'
        else:
            step,shift=direction(h,v[1],radius);kind='accepted material secants'
        meta=dict(parent,mode=kind,shift=float(shift),delta=raw(step),slope_Nmm=float(step@v[1]),
                  original_delta=raw(original) if first else None,probes=probes,old_indices=indices)
        check(meta['slope_Nmm']<0 and step.shape==(self.ndof,) and np.isfinite(step).all(),'Different material direction')
        self.journal.write_arrays(path,meta,x=x,d=d,gradient=v[1],delta=step)
        self.journal.save(work/'direction.json',meta);self.record=meta
        return step,shift

    def trial(self,ctrl,x,d,alpha,delta,i):
        raw,np=self.raw,self.np;m=self.record
        check((i,raw(x),raw(d),raw(delta))==(m['i'],m['x'],m['d'],m['delta']),'Different trial origin')
        owner=dict(i=i,parent=m['x'],travel=m['d'],delta=m['delta'],operator=m['operator'],marker=self.marker,alpha=alpha)
        path=self.folder/str(i)/('trial_'+float(alpha).hex()+'.npz')
        if path.exists():
            _,bank=self.journal.read_arrays(path,owner)
            nx,nd=bank['x'],bank['d']
        else:
            nx,nd=ctrl.trial(x,d,alpha*delta)
            self.journal.write_arrays(path,owner,x=nx,d=nd)
        check(nx.shape==(self.n,) and nd.shape==(2,) and (self.soft or np.array_equal(nd,d)),'Changed travel or displacement')
        matches=[(q,dd) for q,(j,dd) in m['old_indices'].items() if alpha==2.**-j]
        if matches:check(matches==[(raw(nx),raw(nd))],'Different previous material trial coordinates')
        return nx,nd

    def lengths(self,ctrl,measure,x,d,delta,v,slope,i):
        initial=sorted((2.**-j for j,_ in self.record['old_indices'].values()),reverse=True) or [1.]
        alpha=initial[0];seen=set();np=self.np
        for j in range(13):
            if j<len(initial):alpha=initial[j]
            if not np.isfinite(alpha) or alpha<=0:break
            nx,nd=self.trial(ctrl,x,d,alpha,delta,i);key=(self.raw(nx),self.raw(nd))
            if key==(self.raw(x),self.raw(d)) or key in seen:break
            seen.add(key);yield alpha
            following=alpha/2
            rec=self.folder.parent/'material_fields'/(key[0]+'_'+key[1])/(self.rule+'_measured.json')
            if rec.is_file():
                _,other=measure(nx,nd,5)
                curvatures=[float((other[1]@delta-slope)/alpha),float(2*((other[0]-v[0])-alpha*slope)/alpha**2)]
                valid=[k for k in curvatures if np.isfinite(k) and k>0]
                if valid:following=min(following,-slope/max(valid))
            alpha=following

    def decision(self,i,alpha,nx,nd,other,v,slope,ok):
        self.journal.save(self.folder/str(i)/('decision_'+float(alpha).hex()+'.json'),
            dict(i=i,parent=self.record['x'],parent_d=self.record['d'],delta=self.record['delta'],alpha=alpha,
                 x=self.raw(nx),d=self.raw(nd),balance=other[2]['projected_inf'],mode=self.record['mode'],
                 difference_Nmm=other[0]-v[0],armijo_work_Nmm=1.e-4*alpha*slope,accepted=ok))

def corrected_function(original,search):
    body=inspect.getsource(original)
    edits=[
      ('delta,shift=direction(hc,v[1],radius)','delta,shift=search.choose(ctrl,x,d,v,hc,radius,it,direction)'),
      ('for j in range(13):\n                guard();alpha=2.**(-j)',
       'for alpha in search.lengths(ctrl,measure,x,d,delta,v,slope,it):\n                guard()'),
      ('nx,nd=ctrl.trial(x,d,alpha*delta)','nx,nd=search.trial(ctrl,x,d,alpha,delta,it)'),
      ('other[0]<=v[0]+1.e-4*alpha*slope','(other[0]-v[0])<=1.e-4*alpha*slope'),
      ("                with (a.out/'positive_source_trials.jsonl').open('a') as f:",
       "                search.decision(it,alpha,nx,nd,other,v,slope,ok)\n                with (a.out/'positive_source_trials.jsonl').open('a') as f:"),
      ('if alpha<.5:radius=max(1e-8,radius*.5)',
       "if search.record['mode']=='new diagonal descent':radius=max(1e-8,min(radius,2*alpha*float(np.linalg.norm(delta))))\n"
       "                elif alpha<.5:radius=max(1e-8,min(radius*.5,2*alpha*float(np.linalg.norm(delta))))"),
      ('None of the thirteen original Armijo trial lengths reduced the measured high-rule potential',
       'No measured positive material step was accepted at the current field')]
    for before,after in edits:
        check(body.count(before)==1,'Changed original positive material corrector')
        body=body.replace(before,after)
    scope=dict(original.__globals__,search=search)
    exec(compile(body,str(__file__)+'::held_material_correction','exec'),scope)
    return scope['after']

def run(a):
    p=signed([str(a.plan),a.plan_sha256])
    source=signed(p['received']);key=source['case'];req=source['input_parameters']['request']
    check(key==p['case'] and key in ('H040_free75','H080_soft90','H080_free50') and source['archive_read_complete'],
          'Different signed case or incomplete material archive')
    if key=='H040_free75':
        dispatch=module(signed(req)['original_dispatch'])
        if any(os.environ.get(k)!=v for k,v in dispatch.PROFILE.items()):
            os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**dispatch.PROFILE))
    producer=module(source['worker'])
    physical=producer.physical;original=physical.after
    check(digest(Path(physical.__file__))==p['source_worker_sha256'],'Different registered positive source operator')
    frame=source['material_frame']
    group=[row for row in source['material_progress'] if any(row.get(k,{}).get('remaining',0)>0 for k in ('uniform','rectangles'))]
    check(len(group)==1 and group[0]['role']=='trial' and group[0]['rule'].startswith('g5') and
          group[0]['x']==p['trial_x'] and group[0]['d']==p['trial_d'] and not source['face_grids'] and
          (source['accepted_field']['x'],source['accepted_field']['d'])==tuple(p['accepted']),
          'Different accepted field or unfinished trial')
    marker=dict(script=digest(__file__),received=p['received'],archive=source['archive'],worker=source['worker'],
                physical_request=req,operator=frame['operator'],original_endpoint=frame['endpoint'],
                accepted=p['accepted'],unfinished=group[0])
    def resume(child,case,ctrl,make,x,d,row,g,origin,contract,guard,stored):
        import numpy as np
        receipt=module(p['receipt_reader'])
        journal=module(p['state_journal'])
        check(child.out==a.out and ctrl.operator_identity==frame['operator']==case['operator'] and
              frame['shell_and_allowed']==list(ctrl.W.shape) and frame['constraints']==ctrl.A.shape[0] and
              frame['spring_coordinates']==(2 if ctrl.soft else 0) and
              [physical.raw(ctrl.A),physical.raw(ctrl.W)]==source['frame_A_W'] and
              (physical.raw(x),physical.raw(d))==(frame['initial_x'],frame['initial_d']) and
              g.shape==(ctrl.W.shape[0],) and case['correct'] and case['endpoint']==frame['endpoint'] and
              ctrl.p.gtol==2.e-5 and (not ctrl.soft or ctrl.stiffness==1.),
              'Different original displacement space, spring coordinates or primary source')
        recover(a,physical,receipt,p,source,marker)
        search=Search(a.out/HISTORY,source,marker,journal,np)
        return corrected_function(original,search)(child,case,ctrl,make,x,d,row,g,origin,contract,guard,stored)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    parent=copy(a);parent.request=BASE/req[0];parent.request_sha=req[1]
    with patch.object(physical,'after',resume):
        return producer.run(parent)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','out','grid-dir'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        (a.out/'continued_held_material_stop.json').write_text(json.dumps(dict(type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-5000:]),separators=(',',':'))+'\n')
        raise

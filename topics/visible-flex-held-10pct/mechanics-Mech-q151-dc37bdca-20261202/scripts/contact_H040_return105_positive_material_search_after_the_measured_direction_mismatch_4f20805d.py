"""Continue the return-105 material solve from a verified trial or the signed 650-direction field."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import platform
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d as previous

physical=previous.physical
check,raw,save=physical.check,physical.raw,physical.save
HERE=Path(__file__).resolve()
HISTORY='return105_direction_history'

def write_arrays(path,meta,**arrays):
    path.parent.mkdir(parents=True,exist_ok=True)
    meta=dict(meta,payload={k:raw(v) for k,v in arrays.items()})
    temp=path.with_suffix('.tmp')
    with temp.open('wb') as stream:
        np.savez_compressed(stream,metadata=np.array(json.dumps(meta,allow_nan=False)),**arrays)
    temp.replace(path)

def read_arrays(path,owner):
    with np.load(path,allow_pickle=False) as z:
        meta=json.loads(z['metadata'].item())
        arrays={k:z[k].copy() for k in z.files if k!='metadata'}
    check(all(meta[k]==v for k,v in owner.items()) and
          meta['payload']=={k:raw(v) for k,v in arrays.items()} and all(np.isfinite(v).all() for v in arrays.values()),
          'Different saved return-105 numerical state: '+path.name)
    return meta,arrays

def archived_runtime(z):
    name='W1_native_material_capture/capture.json'
    if name not in z.namelist():return None
    data=z.read(name);doc=json.loads(data)
    return dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest(),runtime=doc.get('runtime'),
                scope=doc.get('runtime_scope'),source_sha=doc.get('source_sha'),entry=doc.get('entry_sha256'))

class MaterialSearch:
    def __init__(self,out,model,rows,partial,marker):
        self.folder=out/HISTORY
        self.out,self.model,self.rows,self.partial,self.marker=out,model,rows,partial,marker
        self.record=None

    def choose(self,ctrl,x,d,v,h,radius,i,direction):
        parent=dict(marker=self.marker,operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),
            H0=raw(ctrl.shell._reference),i=i,x=raw(x),d=raw(d),gradient=raw(v[1]),energy_Nmm=v[0],radius=radius)
        work=self.folder/str(i)
        filename=work/'direction.npz'
        if filename.exists():
            meta,bank=read_arrays(filename,parent)
            step=bank['delta']
            check(step.shape==(650,) and raw(bank['x'])==parent['x'] and raw(bank['d'])==parent['d'] and
                  raw(bank['gradient'])==parent['gradient'] and float(step@v[1])<0,'Different stored descent direction')
            self.record=meta
            return step,meta['shift']
        first=(i==0 and parent['x']==self.model['x'] and parent['d']==self.model['d'])
        original=None;indices={};probes=[]
        if first:
            original,shift=direction(h,v[1],radius)
            for j in range(13):
                alpha=2.**-j
                nx,nd=ctrl.trial(x,d,alpha*original);q=raw(nx)
                if q in self.rows:
                    check(q not in indices and raw(nd)==self.rows[q]['d'],'Different original trial or travel')
                    indices[q]=j
                probes.append(dict(j=j,alpha=alpha,x=q,d=raw(nd),matched=(q in self.rows)))
        exact=bool(first and set(indices)==set(self.rows) and indices[self.partial]==max(indices.values()))
        # Keep all original matching requirements for the old cursor. A different direction has its own trial states.
        history_detail=None
        if exact:
            try:previous.recovered_trials(ctrl,x,d,original,self.rows,self.partial)
            except ValueError as exc:
                if str(exc)!='Missing earlier admissible trial':raise
                history_detail=str(exc);exact=False
        if exact:
            step=original
            mode='exact original dyadic search'
        elif not first:
            step,shift=direction(h,v[1],radius)
            mode='updated material secants after an accepted field'
        else:
            diag=np.abs(h.diagonal())
            floor=np.finfo(float).eps*max(1.,float(np.max(diag)))
            descent=-v[1]/np.maximum(diag,floor)
            nrm=float(np.linalg.norm(descent));slope=float(descent@v[1])
            curvature=float(descent@(h@descent))
            check(nrm>0 and np.isfinite([slope,nrm,curvature]).all() and slope<0,'Invalid diagonal material descent')
            scale=radius/nrm
            if curvature>0:scale=min(scale,-slope/curvature)
            step=scale*descent;shift=0.
            mode='new diagonally preconditioned projected gradient'
        meta=dict(parent,mode=mode,shift=float(shift),delta=raw(step),slope_Nmm=float(step@v[1]),
                  original_direction=raw(original) if first else None,rebuilt_trial_hashes=probes,
                  old_indices=indices if exact else {},observed_old_matches=indices,old_history_detail=history_detail,
                  unfinished_old_trial=self.partial,original_cursor_selected=exact,
                  contact_plus_reference_matrix=raw(h),selected_norm=float(np.linalg.norm(step)))
        check(step.shape==(650,) and np.isfinite(step).all() and meta['slope_Nmm']<0,'Non-descent trial direction')
        write_arrays(filename,meta,x=x,d=d,gradient=v[1],delta=step)
        save(work/'direction.json',meta);self.record=meta
        return step,shift

    def trial(self,ctrl,x,d,alpha,delta,i):
        record=self.record
        check(i==record['i'] and raw(delta)==record['delta'] and (raw(x),raw(d))==(record['x'],record['d']),
              'Different material-search parent')
        key=dict(parent_x=raw(x),parent_d=raw(d),delta=raw(delta),alpha=alpha,i=i,operator=record['operator'],
                 W=record['W'],A=record['A'],marker=self.marker)
        path=self.folder/str(i)/('trial_'+float(alpha).hex()+'.npz')
        if path.exists():
            _,bank=read_arrays(path,key);nx,nd=bank['trial_x'],bank['trial_d']
            check(nx.shape==(657,) and np.array_equal(nd,d),'Different recorded fixed-grip trial')
        else:
            nx,nd=ctrl.trial(x,d,alpha*delta)
            write_arrays(path,key,trial_x=nx,trial_d=nd)
        if record['old_indices']:
            required=[k for k,j in record['old_indices'].items() if alpha==2.**-j]
            if required:check(required==[raw(nx)] and raw(nd)==self.model['d'],'Different recovered source field')
        return nx,nd

    def lengths(self,ctrl,measure,x,d,delta,base,slope,i):
        initial=sorted([2.**-j for j in self.record['old_indices'].values()],reverse=True) or [1.]
        alpha=initial[0];past=set()
        for j in range(13):
            if j<len(initial):alpha=initial[j]
            if not np.isfinite(alpha) or alpha<=0:break
            nx,nd=self.trial(ctrl,x,d,alpha,delta,i)
            q=raw(nx)
            if q==raw(x) or q in past:break
            past.add(q)
            yield alpha
            record=self.out/'material_fields'/(q+'_'+raw(nd))/'g5t1024_measured.json'
            following=alpha*.5
            if record.exists():
                _,obs=measure(nx,nd,5)
                k_grad=float((obs[1]@delta-slope)/alpha)
                k_energy=float(2*((obs[0]-base[0])-alpha*slope)/alpha**2)
                positive=[k for k in (k_grad,k_energy) if np.isfinite(k) and k>0]
                if positive:following=min(following,-slope/max(positive))
            alpha=following

    def decision(self,i,alpha,nx,nd,trial,other,v,slope,ok):
        save(self.folder/str(i)/('decision_'+float(alpha).hex()+'.json'),
             dict(i=i,mode=self.record['mode'],parent_x=self.record['x'],x=raw(nx),d=raw(nd),
                  delta=self.record['delta'],alpha=alpha,balance=other[2]['projected_inf'],
                  difference_Nmm=other[0]-v[0],armijo_work_Nmm=1e-4*alpha*slope,
                  parent_Nmm=v[0],measured_Nmm=other[0],accepted=ok))

def later_files(a,spec,marker):
    pack=a.grid_dir/'same_return105_search.zip'
    physical.download(spec,pack)
    check(pack.stat().st_size==spec['archive_bytes'] and physical.digest(pack)==spec['archive_sha256'],
          'Different continuation archive')
    with ZipFile(pack) as z:
        names=z.namelist()
        check(len(names)==len(set(names)) and json.loads(z.read('return105_material_restart.json'))['marker']==marker,
              'Different saved correction source')
        for name in names:
            rel=Path(name)
            if not ((rel.parts[:1] in ((HISTORY,),('material_fields',)) and rel.suffix in ('.npz','.json')) or
                    name=='accepted_material_field.npz'):continue
            check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==name,'Invalid saved field path')
            dest=a.out/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(name))

def run(a):
    check(physical.digest(a.plan)==a.plan_sha256,'Different new correction request')
    p=json.loads(a.plan.read_bytes());failed=physical.signed(p['observed_stop'])
    check(failed['read_complete'] and failed['producer']==p['previous_worker'] and
          physical.digest(Path(previous.__file__))==p['previous_worker'][1] and
          failed['producer_stop']['error']=='The actual archived trial fields differ from the original direction and step lengths'
          and failed['member_comparison']==dict(previous=63,present=63,unchanged_count=63,changed={},added={},absent=[])
          and failed['persisted']['actual_updates']==[],'Different measured restart stop')
    original=physical.signed(failed['producer_plan']);a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    rows,model=previous.restore(a,original)
    center=failed['accepted_input']
    check(failed['prior_source']==original['measured'] and model['case']=='fixed_sync105' and
          (model['x'],model['d'],model['endpoint'],model['operator'])==
          (center['x'],center['d'],center['endpoint'],center['operator']) and
          model['W_shape']==[657,650] and model['A_shape']==[7,657] and model['correct'] and
          failed['starting_trial']['current']==failed['starting_trial']['previous']==rows[original['trial_x']],
          'Different actual 650-direction field, source or material cursor')
    # Both capture files describe their own interpreters; they are diagnostics only.
    with ZipFile(a.grid_dir/'original_positive_source_650.zip') as z:
        native=archived_runtime(z)
        original_pending='pending_positive_material_trial.npz' in z.namelist()
    spec=failed['archive'];pack=a.grid_dir/'failed_material_replay.zip';physical.download(spec,pack)
    check(pack.stat().st_size==spec['archive_bytes'] and physical.digest(pack)==spec['archive_sha256'],
          'Different original failed replay archive')
    with ZipFile(pack) as z:
        data=z.read('actual_positive_material_source_stop.json')
        check([len(data),sha256(data).hexdigest()]==failed['producer_stop_member'],'Different actual stop member')
        replay=archived_runtime(z)
        failed_pending='pending_positive_material_trial.npz' in z.namelist()
    marker=dict(script=physical.digest(HERE),observed=p['observed_stop'],original_plan=original['physical_plan'],
                original_source=original['measured'],field=center)
    runtime=dict(python=platform.python_version(),numpy=np.__version__,machine=platform.machine(),
        environment={k:os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
                     'OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})
    save(a.out/'return105_material_restart.json',dict(marker=marker,original_runtime=native,failed_runtime=replay,
         current_runtime=runtime,original_pending_vector=original_pending,failed_pending_vector=failed_pending))
    if p.get('later_archive'):later_files(a,p['later_archive'],marker)
    search=MaterialSearch(a.out,model,rows,original['trial_x'],marker)
    child=copy(a);child.plan=physical.BASE/original['physical_plan'][0];child.plan_sha256=original['physical_plan'][1]
    body=inspect.getsource(physical.after)
    def replace(old,new):
        nonlocal body
        check(body.count(old)==1,'Different registered material correction')
        body=body.replace(old,new)
    replace('delta,shift=direction(hc,v[1],radius)','delta,shift=search.choose(ctrl,x,d,v,hc,radius,it,direction)')
    replace('for j in range(13):\n                guard();alpha=2.**(-j)',
            'for alpha in search.lengths(ctrl,measure,x,d,delta,v,slope,it):\n                guard()')
    replace('nx,nd=ctrl.trial(x,d,alpha*delta)','nx,nd=search.trial(ctrl,x,d,alpha,delta,it)')
    replace('other[0]<=v[0]+1.e-4*alpha*slope','(other[0]-v[0])<=1.e-4*alpha*slope')
    replace('if alpha<.5:radius=max(1e-8,radius*.5)',
            "if search.record['mode']=='new diagonally preconditioned projected gradient':radius=max(1e-8,min(radius,2*alpha*float(np.linalg.norm(delta))))\n"
            "                elif alpha<.5:radius=max(1e-8,min(radius*.5,2*alpha*float(np.linalg.norm(delta))))")
    oldlog="                with (a.out/'positive_source_trials.jsonl').open('a') as f:"
    replace(oldlog,'                search.decision(it,alpha,nx,nd,trial,other,v,slope,ok)\n'+oldlog)
    replace("None of the thirteen original Armijo trial lengths reduced the measured high-rule potential",
            "No measured positive material step was accepted at the current field")
    env=dict(physical.after.__globals__,search=search)
    exec(compile(body,str(HERE)+'::measured_material_step','exec'),env)
    with patch.object(physical,'after',env['after']):
        return physical.run(child)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'actual_positive_material_source_stop.json',dict(type=type(exc).__name__,error=str(exc),
                                                                      trace=traceback.format_exc()[-5000:]))
        raise

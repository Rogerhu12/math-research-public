"""Resume a fixed-gap return-310 search with its measured three-column reference Gram."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d as previous

np=previous.np
BASE,raw,check=previous.BASE,previous.raw,previous.check
GROUP='return310_three_column_direction_model'
ORIGIN='return310_three_column_search_origin.json'
RULE='g5t4096'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require_file(ref):
    path=BASE/ref[0]
    check(digest(path)==ref[1],'Changed registered input '+ref[0])
    return path


def read(path):
    return json.loads(path.read_bytes())


class Search:
    def __init__(self,a,q):
        self.a,self.q=a,q
        self.group=a.out/GROUP
        self.receipt=previous.signed(q['current_receipt'])
        baseline=previous.signed(q['earlier_field'])
        job=previous.signed(q['physical_job'])
        arc=q['archive']
        check(arc and [arc[k] for k in ('run_id','job_id','source_commit')]==q['expected_execution'] and
              arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
              job['script']==Path(previous.__file__).name and job['args'][:4]==['--plan','{task}/'+q['physical_plan'][0],
              '--plan-sha256',q['physical_plan'][1]] and job['args'][-4:]==['--later','{task}/'+q['earlier_field'][0],
              '--later-sha256',q['earlier_field'][1]],'Different return-310 execution or original plan')
        receipt=self.receipt
        self.field=receipt['accepted_field']
        self.history=self.field['history']
        old=baseline['accepted_field']['history']
        check(receipt['archive']==arc and receipt['case']==baseline['case']=='H080_sync310' and receipt['archive_read_complete']
              and receipt['starting_measurement']==baseline['starting_measurement']
              and receipt['material_frame']==baseline['material_frame'] and receipt['frame_A_W']==baseline['frame_A_W']
              and self.history[:len(old)]==old and self.field['state']
              and [self.field[k] for k in ('x','d')]==receipt['current_x_d'],'Different measured accepted 4096 field or prefix')
        self.current_source=receipt['current_measured_sources'][RULE][RULE]
        check(self.current_source['actual']['operator_identity']==receipt['material_frame']['operator'] and
              [self.current_source['actual'][k] for k in ('x_sha256','d_sha256')]==receipt['current_x_d'],
              'Different primary source at recorded field')
        self.marker=dict(worker=digest(Path(__file__)),baseline=q['current_receipt'],original_execution=q['expected_execution'],
                         archive=arc,physical_plan=q['physical_plan'],original_frame=q['frame_receipt'],gram_source=q['frame_report'])
        self.later=q.get('continued_archive')
        self.committed=None
        self.projected=None
        self.fine=False
        self.old_phase=False
        self.switched=False
        self.pending=[]
        self.i=None

    def archives(self,z,out,case,extension):
        if extension and self.later:
            check(json.loads(z.read(ORIGIN))==self.marker,'Different three-column search or parent archive')
            names=z.namelist()
            for name in names:
                parts=Path(name).parts
                if not parts or parts[0]!=GROUP:continue
                path=Path(name)
                check(not path.is_absolute() and '..' not in parts and path.suffix in ('.npz','.json'),
                      'Unexpected three-column proposal member')
                dest=out/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(name))
        self.original_archives(z,out,case,extension)

    def restored(self):
        path=self.a.out/'accepted_material_field.npz'
        if not self.later:
            member=self.field['state']['source']
            check(path.name==member[0] and path.stat().st_size==member[1] and digest(path)==member[2],
                  'Different committed 381 field')
        with np.load(path,allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            x,d,s,y=(f[k] for k in ('x','d','secant_s','secant_y'))
            self.committed=[raw(x),raw(d)]
            hist=m['history'];self.i=len(hist)
            check(hist[:len(self.history)]==self.history and (self.later or hist==self.history) and
                  m['payload']==[raw(x),raw(d),raw(s),raw(y)] and s.shape==y.shape==(self.i,3599) and
                  self.committed==[hist[-1]['x'],hist[-1]['d']] and np.array_equal(d,np.zeros(2)),
                  'Different accepted 4096 field, fixed travel, or shell secants')
        if not self.later:
            check(self.committed==self.receipt['current_x_d'],'Different 381 field coordinates')
            for row in self.receipt['search']['current_or_pending_material']:
                if row['role']=='trial' and row['rule']==RULE and row['uniform']['remaining']:
                    rel,size,sha=row['uniform']['source']
                    folder=self.a.out/'fields'/(row['x']+'_'+row['d'])/RULE
                    check((folder/rel).stat().st_size==size and digest(folder/rel)==sha,'Different pending 4096 material cursor')
        folder=self.a.out/previous.HISTORY/str(self.i)
        # Read the original trial point rather than reconstructing x by another BLAS operation.
        for point in sorted(folder.glob('*/trial_*.npz')):
            with np.load(point,allow_pickle=False) as f:
                owner=json.loads(f['metadata'].item())['owner']
            if [owner['x'],owner['d']]!=self.committed:continue
            v=previous.read_bank(point,owner);tx,td=v['trial_x'],v['trial_d']
            sub=self.a.out/'fields'/(raw(tx)+'_'+raw(td))/RULE
            if (sub/'original_uniform_tiles/current_source_partial.npz').exists() and not (sub/'observed.json').exists():
                self.pending.append((tx,td))
        previous.save(self.a.out/ORIGIN,self.marker)

    def current(self,x,d,value,history,measure,guard):
        check([raw(x),raw(d)]==self.committed and len(history)==self.i and
              value[2]['operator_identity']==self.receipt['material_frame']['operator'] and value[2]['source_rule']==RULE,
              'Different restored operator, source or accepted field')
        if self.committed==self.receipt['current_x_d']:
            check(raw(value[1])==self.current_source['force_members'][1][-1],'Different committed projected total')
        for tx,td in self.pending:
            guard()
            try:
                measure(tx,td,5)
            except ValueError as exc:
                # Apply the same invalid-field rejection that the registered search uses on replay.
                if str(exc) not in ('Degenerate or nonfinite fine-rule field','Invalid deformed material shoulder',
                                    'Invalid material shell evaluation','Invalid original material rectangle'):raise

    def read_block(self,folder,name,report):
        meta=read(folder/'identity.json')
        ref=meta['arrays'][name];path=folder/ref['path']
        check(meta['owner']==report['source'] and Path(ref['path']).parts==('reference_arrays',name+'.npz')
              and digest(path)==ref['npz_sha256'],'Different measured '+name)
        with np.load(path,allow_pickle=False) as f:arr=f['values'].copy()
        check(list(arr.shape)==ref['shape'] and raw(arr)==ref['raw_sha256'],'Different raw '+name)
        return arr,dict(npz=ref['npz_sha256'],raw=ref['raw_sha256'],identity=digest(folder/'identity.json'))

    def reference(self,ctrl,native):
        report=previous.signed(self.q['frame_report'])
        proof=previous.signed(self.q['frame_receipt'])
        frame=self.receipt['material_frame'];W=ctrl.W
        check(proof['source']==report['source'] and proof['actual_field']['operator']==ctrl.operator_identity==frame['operator']
              and proof['actual_field']['sha256']==frame['endpoint'] and report['native_frame']['common_native_metric'] is False
              and report['native_frame']['native_schur_eigenvalues']==[0.,0.,0.] and report['source']['source']=='g5t2048'
              and W.shape==(3606,3599) and ctrl.A.shape==(7,3606) and not ctrl.soft and ctrl.p.end=='sync'
              and [raw(ctrl.A),raw(W)]==self.receipt['frame_A_W'],'Different signed frame or local coordinates')
        folder=self.a.grid_dir/'replay_3599'
        gram,gr=self.read_block(folder/'new_material_work','gram',report)
        v,vr=self.read_block(folder/'new_material_work','source_map',report)
        local,lr=self.read_block(folder/'new_natural_frame','local',report)
        top,tr=self.read_block(folder/'new_natural_frame','top',report)
        check(local.shape==gram.shape==(3,3) and np.array_equal(v,local) and np.array_equal(local,W[-3:,-3:]) and
              np.array_equal(top,W[:-3,-3:]) and not np.any(top) and not np.any(W[-3:,:-3]),
              'Different three-column natural map')
        updated=native.copy()
        updated[-3:,-3:]=local.T@gram@local
        updated=(updated+updated.T)/2
        self.projected=updated
        previous.save(self.group/'reference.json',dict(origin=self.marker,g5t2048_gram=gr,source_map=vr,local=lr,top=tr,
                      H0=raw(ctrl.shell._reference),W=raw(W),A=raw(ctrl.A),native_projected=raw(native),
                      native_three=raw(native[-3:,-3:]),fine_three=raw(updated[-3:,-3:]),corrected_reference=raw(updated)))

    def select(self,i,ctrl,x,d,steps,ys,update,native,Hs):
        path=self.group/('iteration_%d.json'%i)
        self.iteration_owner=dict(i=i,x=raw(x),d=raw(d),origin=self.marker)
        old=(self.a.out/'proposals'/('%d.npz'%i)).is_file()
        self.old_phase=old and not path.exists() and not self.switched
        if self.old_phase:
            self.fine=False
            return Hs
        first=self.projected is None
        if first:self.reference(ctrl,native)
        if path.exists():check(read(path)==self.iteration_owner,'Different saved three-column iteration')
        else:previous.save(path,self.iteration_owner)
        self.fine=True
        if first:
            Hs=self.projected
            for s,y in zip(steps,ys,strict=True):Hs=update(Hs,s,y)
        return Hs

    def iterations(self,start,limit):
        for i in range(start,limit):
            yield i
            if self.switched:
                self.switched=False
                yield i

    def exhausted(self):
        if self.old_phase:
            it=self.iteration_owner['i']
            previous.save(self.group/('iteration_%d.json'%it),self.iteration_owner)
            self.old_phase=False
            self.switched=True
            return True
        return False

    def mode(self,label):
        return label+'_fine_gram' if self.fine else label

    def proposal(self,folder,i,*args):
        return self.original_proposal(self.group if self.fine else folder,i,*args)

    def transform(self,text):
        sub=previous.replace
        text=sub(text,'    data,v=measure(x,d,5)\n    result.update(',
                 "    data,v=measure(x,d,5)\n    gram_search.current(x,d,v,result['accepted_updates'],measure,guard)\n    result.update(")
        text=sub(text,"range(len(result['accepted_updates']),80)","gram_search.iterations(len(result['accepted_updates']),80)")
        key='            hc,_,_,active=assemble_loaded('
        text=sub(text,key,'            Hs=gram_search.select(it,ctrl,x,d,steps,ys,update,baseHs,Hs)\n'+key)
        key="            if not accepted:\n                result['step_stop']"
        return sub(text,key,"            if not accepted:\n                if gram_search.exhausted():continue\n                result['step_stop']")


def run(a):
    q=previous.signed([str(a.request),a.request_sha256])
    for ref in (q['entry'],q['correction_entry'],q['common_after']):require_file(ref)
    import contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d as old
    check(require_file(q['entry']).resolve()==Path(previous.__file__).resolve() and
          require_file(q['correction_entry']).resolve()==Path(old.__file__).resolve() and
          require_file(q['common_after']).resolve()==Path(old.common.__file__).resolve(),'Different material search implementation')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    state=Search(a,q)
    if state.current_source['stationary'] and not state.later:
        previous.save(a.out/'existing_primary_equilibrium.json',dict(original_receipt=q['current_receipt'],x_d=state.receipt['current_x_d']))
        return
    child=copy(a);child.plan=require_file(q['physical_plan']);child.plan_sha256=q['physical_plan'][1]
    child.later=require_file(q['current_receipt']);child.later_sha256=q['current_receipt'][1]
    if state.later:
        child.later=a.grid_dir/'continued_search_archive.json'
        previous.save(child.later,dict(archive=state.later));child.later_sha256=digest(child.later)
    entry,params,restore=previous.receive(child,previous.signed(q['physical_plan']))
    state.original_archives=previous.archive_files
    def recover():
        with patch.object(previous,'archive_files',state.archives):
            restore()
        state.restored()
    src=inspect.getsource(previous.return310)
    src=previous.replace(src,'core=inspect.getsource(old.common.after)','core=gram_search.transform(inspect.getsource(old.common.after))')
    for anchor in ('def direction_file(mode,step):','def offer(mode,step,sh,alpha):','def log(step,alpha,obs,mode):'):
        src=previous.replace(src,anchor,anchor+'\n            mode=gram_search.mode(mode)')
    src=previous.replace(src,"latest['mode']=='diagonal'", "latest['mode'].startswith('diagonal')")
    ns=dict(previous.return310.__globals__,gram_search=state)
    exec(compile(src,str(require_file(q['entry']))+'::three_column_proposals','exec'),ns)
    state.original_proposal=old.proposal
    with patch.dict(old.common.after.__globals__,gram_search=state),patch.object(old,'proposal',state.proposal):
        return ns['return310'](child,entry,params,recover)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('request','cache','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha256',required=True)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=parser.parse_args()
    try:run(a)
    except Exception as exc:
        previous.save(a.out/'three_column_direction_stop.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4500:]))
        raise

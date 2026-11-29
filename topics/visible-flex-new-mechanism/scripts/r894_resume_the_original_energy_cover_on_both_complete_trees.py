"""Continue the same two raw-coordinate energy covers, with the original operands and an incremental frontier."""
import argparse
import heapq
import json
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns

from r885_complete_named_scientific_operands import Book,Pause,put,raw,sha
from r894_actual_whole_top_circle_certificate import World,ROOT
from r894_actual_top_rim_massive_response_and_raw_coframe_cover import prepare,pack,unpack
from r894_actual_raw_support_coframe_enclosures import QMEASURE


CELL='R894_full_top_marked_compact_energy_cell_in_true_raw_coframe'


class OriginalBook(Book):
    def __init__(self,root,identity,seconds,first):
        super().__init__(root,identity,seconds)
        self.first=first
        self.first_completed=None
    def unit(self,kind,key,call):
        unseen=not (self.units/(sha(raw([self.identity,kind,key]))+'.npz')).exists()
        if unseen and (kind!=CELL or (self.first_completed is None and [kind,key]!=self.first)):
            raise ValueError('a different unpaid operator would precede the natural continuation')
        value=super().unit(kind,key,call)
        if unseen and self.first_completed is None:self.first_completed=[kind,key]
        return value


class Tree:
    def __init__(self,cover,st,eta):
        self.cover=cover;self.eta=eta;self.arcs=st['angular_parts']
        if st['id']!=cover.id:raise ValueError('different selected certified pair')
        self.pending=deque(st['pending']);self.leaves={};self.heap=[];self.sequence=0
        self.up=Q(0);self.loss=Q(0);self.unresolved=0
        cover.partition(list(self.pending)+[item[0] for item in st['leaves']],self.arcs)
        for cell,val in st['leaves']:self.add(cell,val)
    def add(self,cell,val):
        key=tuple(cell)
        if key in self.leaves:raise ValueError('duplicate leaf in a complete original root')
        self.leaves[key]=val
        if val['enclosed']:
            self.up+=Q(val['up']);self.loss+=Q(val['down'])
            rank,score=0,Q(val['width'])
        else:
            self.unresolved+=1
            _,a,b,u,v=unpack(cell);rank,score=1,(b-a)*(v-u)
        # The original max(range(...),key=...) chooses its earliest equal leaf.
        heapq.heappush(self.heap,(-rank,-score,self.sequence,key));self.sequence+=1
    def decision(self):
        if self.pending or self.unresolved or not self.leaves:return None
        lower=self.cover.tests.twice_boundary.lo-self.loss;upper=self.up
        if upper<=0:raise ArithmeticError('nonpositive certified upper energy of the genuine top trace')
        gap=(lower-upper)/(lower+upper) if lower>upper else Q(0)
        return dict(exact_lower_energy=str(lower),exact_upper_rotated=str(upper),
                    relative_Gram_lower=str(gap),strict_rejection=gap>self.eta)
    def next_cell(self):
        if not self.pending:
            _,_,_,key=heapq.heappop(self.heap)
            val=self.leaves.pop(key)
            if val['enclosed']:
                self.up-=Q(val['up']);self.loss-=Q(val['down'])
            else:self.unresolved-=1
            i,u,v,a,b=unpack(key)
            if (v-u)/(self.cover.tests.cuts[i+1]-self.cover.tests.cuts[i])>=(b-a)*self.arcs:
                m=(u+v)/2;children=((i,u,m,a,b),(i,m,v,a,b))
            else:
                m=(a+b)/2;children=((i,u,v,a,m),(i,u,v,m,b))
            self.pending.extend(map(pack,children))
        return self.pending[0]
    def commit(self,cell,value):
        if cell!=self.pending.popleft():raise ValueError('frontier changed inside a paid atomic cell')
        self.add(cell,value)
    def materialize(self,validate):
        leaves=[[list(k),v] for k,v in self.leaves.items()]
        if validate:self.cover.partition(list(self.pending)+[k for k,_ in leaves],self.arcs)
        dec=self.decision()
        return dict(id=self.cover.id,registered_ancestor=self.cover.parent,canonical_spatial_world=self.cover.frame.identity,
            interpretation=QMEASURE,angular_parts=self.arcs,pending=list(self.pending),
            leaves=leaves,complete_cover=dec is not None,target_eta=str(self.eta),decision=dec,
            unresolved_area_cells=self.unresolved,certified_only_for_cells_with_positive_area=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True,type=Path);p.add_argument('--request-path',required=True,type=Path)
    args=p.parse_args();req=json.loads(args.request_path.read_bytes());cfg=json.loads(args.config.read_bytes())
    if req['source_sha256'][str(args.config)]!=sha(args.config.read_bytes()):raise ValueError('different stock finite schedule')
    donor=ROOT/'originals/r894-top84';receipt=json.loads((donor/'receipt.json').read_bytes())
    orig=json.loads((donor/'final.json').read_bytes());first=orig['unpaid_named_operand']
    run_id=sha(raw([req['source_sha256'],receipt['identity'],receipt['state'],receipt['ledger']]))
    cp=ROOT/'checkpoint.json'
    if cp.exists():
        st=json.loads(cp.read_bytes())
        if st.get('continuation_identity')!=run_id:raise ValueError('different resume address')
    else:
        st=json.loads((donor/'checkpoint.json').read_bytes())
        st.update(continuation_identity=run_id,within_batch=0,first_new_operand=None)
    parent_fees=(donor/'cost.jsonl').read_bytes()
    book=OriginalBook(ROOT,orig['identity'],cfg['seconds'],first)
    if book.fees.exists():
        rows=[json.loads(v) for v in book.fees.read_bytes().splitlines()]
        if rows and rows[0][0]!=sha(raw([book.identity,*first])):raise ValueError('different first new fee')
        if rows:book.first_completed=first
    world=World();trees={};start=monotonic_ns();eta=Q(cfg['target_eta']);err=None
    if st['spatial']['actual_parent']!=world.tag(None) or st['spatial']['names']!=list(map(list,world.names)) or st['spatial']['controls']!=world.values.tolist():
        raise ValueError('different actual R892/R891 combined world')
    for name in st['selected']:
        t=cfg['tests'][name];cuts=list(map(float,map(Q,cfg['radial_cuts'])))
        rule=(cuts,t['degree'],t['modes'],t['mass'],t['radial_order'],t['angles'],t['offset'])
        target,rd=prepare(book,world,None,rule,list(map(Q,t['rotation'])))
        finite=st['finite'][str(name)]
        if finite!=dict(estimated_ratio=float(rd['estimated_ratio']),trace=rd['trace'].tolist(),
                        bounds_id=target.id,finite_only=True):raise ValueError('different archived finite witness')
        trees[str(name)]=Tree(target,st['trees'][str(name)],eta)
    def save(validate=False):
        st['trees']={i:t.materialize(validate) for i,t in trees.items()}
        st['first_new_operand']=book.first_completed
        put(cp,st)
    try:
        if st['status'] not in ('strict_integrated_top_rim_response_rejects_this_physical_world','finite_cell_schedule_complete'):
            st['status']='active'
            while st['calls']<cfg['max_cell_reads']:
                k=str(st['selected'][st['turn']%len(st['selected'])]);t=trees[k]
                d=t.decision()
                if d and d['strict_rejection']:
                    st['last_complete'][k]=d;st['status']='strict_integrated_top_rim_response_rejects_this_physical_world';break
                cell=t.next_cell()
                rec=book.unit(CELL,[t.cover.id,cell],lambda:t.cover.bound(unpack(cell)))
                t.commit(cell,rec);st['calls']+=1;st['within_batch']+=1
                if st['within_batch']==cfg['cell_batch'] or st['calls']==cfg['max_cell_reads']:
                    d=t.decision()
                    if d:st['last_complete'][k]=d
                    st['turn']+=1;st['within_batch']=0
                    if d and d['strict_rejection']:
                        st['status']='strict_integrated_top_rim_response_rejects_this_physical_world';break
                if st['calls']%256==0:save()
            if st['status']=='active':st['status']='finite_cell_schedule_complete'
    except Pause:st['status']='checkpoint_with_unpaid_cell_or_test'
    except (ValueError,ArithmeticError) as exc:
        err=type(exc).__name__+': '+str(exc);st['status']='failed'
    save(validate=True)
    fresh=book.fees.read_bytes() if book.fees.exists() else b''
    (ROOT/'all-original-and-new-cost.jsonl').write_bytes(parent_fees+fresh)
    newrows=[json.loads(line) for line in fresh.splitlines()]
    tok=[row[0] for row in newrows];old_ids={json.loads(line)[0] for line in parent_fees.splitlines()}
    if len(tok)!=len(set(tok)) or old_ids.intersection(tok):raise ValueError('duplicate new scientific cost')
    out=dict(identity=run_id,continuation_identity=run_id,checkpoint_sha256=sha(cp.read_bytes()),original_identity=orig['identity'],selected=st['selected'],original_native=orig,
        original_full_receipt=receipt,parent_q=orig['parent_q'],original_query_count=orig['completed_tree_queries'],
        completed_tree_queries=st['calls'],within_batch=st['within_batch'],first_new_operand=book.first_completed,
        unpaid_named_operand=book.next,independent_trees={k:dict(leaf_count=len(v.leaves),pending=len(v.pending),
        unresolved=v.unresolved,decision=v.decision()) for k,v in trees.items()},last_complete=st['last_complete'],status=st['status'],
        new_units=len(newrows),exclusive_scientific_ns=sum(row[2] for row in newrows),this_process_new=book.new,
        reused_units=book.old,archive_io_ns=book.io,wall_ns=monotonic_ns()-start,checked_error=err,
        full_source_retained=True,prior_scientific_units_recomputed=0,whole_shell_qualification=False)
    put(ROOT/'final.json',out);print('R894_CONTINUED_EXACT_TOP_CELLS '+raw(out).decode(),flush=True)
    if err:raise RuntimeError(err)


if __name__=='__main__':main()

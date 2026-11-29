"""Native R832 object inheritance under its actual input and original completed-provider bytes."""
import json
import time
from pathlib import Path

import numpy as np
import r732_disk_solver as engine
import r775_two_metric_solver as source
import r811_completed_native_object_and_nested_payment as native
import r832_original_circulation_parent_and_full_native_transfer as previous
import r805_complete_angular_position as angular
import r835_positive_triangular_material_map as gauge


class MomentParent(native.Original):
    def __init__(self,root,identity,mer,cart,raw,mark,screw,ring,speed,circulation,level):
        self.root=Path(root)
        def read(n):return json.loads((self.root/(n+'.json')).read_bytes())
        self.input=read('input-identity');self.identity=engine.digest(engine.plain(self.input).encode())
        self.receipt=read('completed-provider-receipt');self.terminal=read('terminal');self.state=read('continuation')
        self.inventory={v[0] for v in read('member-inventory')};self.staged=read('staged-member-sha256')
        self.verified=set()
        for k in ('input-identity.json','continuation.json','terminal.json','cost.jsonl'):
            self.verify(k)
            if self.staged[k][1]!=self.receipt['native_member_sha256'][k]:
                raise ValueError('Different native R832 document or full cumulative cost.')
        st=self.state;term=self.terminal;opt=self.input['settings']
        if (self.identity!=identity or term['input_identity']!=identity or st['identity']!=identity
            or self.receipt['input_identity']!=identity or st['accepted']!=term['accepted']
            or st['index']!=term['phase_index'] or term['run'].split('-')[0]!=str(self.receipt['run_id'])
            or term['next']!=self.receipt['actual_saved_next'] or term['records']!=st['records']):
            raise ValueError('Different R832 complete scientific state, charge or original frontier.')
        true=dict(meridian=mer.identity,cartesian=cart.identity,angular=raw.identity,marked=mark.identity if mark else None,
                  screw=screw.identity if screw else None,ring=ring.identity if ring else None,speed=speed.identity if speed else None,circulation=circulation.identity if circulation else None,level=level)
        if any(opt[k]!=v for k,v in true.items()):raise ValueError('Original R832 fixed source or material ancestry differs.')
        for name,sha in self.input['sha256'].items():
            if source.hash_file(Path(__file__).parent/name)!=sha:raise ValueError('Different paid R832 interpreter: '+name)
        self.rows=[]
        for rec in st['records']:
            q=np.asarray(rec['q_values'],float)
            if engine.array_id(q)!=rec['metrics']['q']:raise ValueError('Different recorded R832 finite field.')
            self.rows.append((rec['phase'],rec['degree'],q,'recorded_R832_field'))
        if st['q'] is not None:
            q=np.asarray(st['q'],float);qid=engine.array_id(q)
            if self.receipt['current_q']!=qid:raise ValueError('Different retained original R832 controls.')
            if st['index']<len(st['donor_order']) and not st.get('needs_selection',False):
                self.rows.append((st['donor_order'][st['index']],st['degree'],q,'original_R832_active_field'))
        elif self.receipt['current_q'] is not None:raise ValueError('Missing retained R832 controls.')
        self.opening=dict(identity=self.identity,run=term['run'],all_cost=self.staged['cost.jsonl'],
                         accepted=st['accepted'],index=st['index'],next=term['next'],current=st['current'])

    def path(self,kind,key):
        if not kind.startswith(('r796_','r802_','r805_','r811_','r817_','r821_','r827_','r829_','r832_')):return None
        path='paid/'+kind+'-'+engine.digest(engine.plain([self.identity,kind,key]).encode())+'.npz'
        if path not in self.inventory:return None
        self.verify(path);return self.root/path


class Paid(previous.Paid):
    def __init__(self,*args,moment_parent,**kwargs):
        self.moment_parent=moment_parent
        super().__init__(*args,**kwargs)

    def filename(self,kind,key):
        item=self.moment_parent.path(kind,key) if self.moment_parent else None
        return item if item is not None else super().filename(kind,key)

    def get(self,kind,key,compute):
        start=time.monotonic();item=self.moment_parent.path(kind,key) if self.moment_parent else None
        if item is None:return super().get(kind,key,compute)
        value=self.moment_parent.load(kind,key,item);dt=time.monotonic()-start
        self.io+=dt;self.used_time(dt);self.now['inherited_R832_'+kind]+=1
        return value


def extend(q,d,half):
    q=np.asarray(q)
    for k in (3,5):
        old=angular.count(k,half)+22
        n=gauge.count(k)
        if len(q) in (old+n,old+n+1):
            return np.r_[previous.extend(q[:-n],d,half),gauge.extend(q[-n:],d)]
    raise ValueError('Unknown physical/R811 marked and positive material controls.')

def old_candidates(raw,mark,screw,ring,speed,circulation,moment,phase):
    ans=[]
    if moment is not None:
        ans.extend((kind,d,q) for ph,d,q,kind in moment.rows if ph==phase)
    for kind,d,q in previous.old_candidates(raw,mark,screw,ring,speed,circulation,phase):
        ans.append((kind,d,np.r_[q,0.,0.]))
    return ans

"""Native R849 object inheritance under its actual input and original completed-provider bytes."""
import json
import time
from pathlib import Path

import numpy as np
import r732_disk_solver as engine
import r775_two_metric_solver as source
import r811_completed_native_object_and_nested_payment as native
import r849_complete_stress_parent_and_original_transfer as previous
import r805_complete_angular_position as angular
import r835_positive_triangular_material_map as gauge
import r841_true_three_latitude_reference_fields as circles
import r842_full_period_shape_and_all_material_columns as returned
import r846_two_stress_balanced_world_position_columns as axial
import r849_world_transverse_position_and_all_controls as cap
import r850_installed_world_surface_and_transverse_primitive as modes


class VerticalParent(native.Original):
    def __init__(self,root,identity,mer,cart,raw,mark,screw,ring,speed,circulation,moment,registered,circle,returned,stress,level):
        self.root=Path(root)
        def read(n):return json.loads((self.root/(n+'.json')).read_bytes())
        self.input=read('input-identity');self.identity=engine.digest(engine.plain(self.input).encode())
        self.receipt=read('completed-provider-receipt');self.terminal=read('terminal');self.state=read('continuation')
        self.inventory={v[0] for v in read('member-inventory')};self.staged=read('staged-member-sha256')
        self.verified=set()
        for k in ('input-identity.json','continuation.json','terminal.json','cost.jsonl'):
            self.verify(k)
            if self.staged[k][1]!=self.receipt['native_member_sha256'][k]:
                raise ValueError('Different native R849 document or full cumulative cost.')
        st=self.state;term=self.terminal;opt=self.input['settings']
        if (self.identity!=identity or term['input_identity']!=identity or st['identity']!=identity
            or self.receipt['input_identity']!=identity or st['accepted']!=term['accepted']
            or st['index']!=term['phase_index'] or term['run'].split('-')[0]!=str(self.receipt['run_id'])
            or term['next']!=self.receipt['actual_saved_next'] or term['records']!=st['records']):
            raise ValueError('Different R849 complete scientific state, charge or original frontier.')
        true=dict(meridian=mer.identity,cartesian=cart.identity,angular=raw.identity,marked=mark.identity if mark else None,
                  screw=screw.identity if screw else None,ring=ring.identity if ring else None,speed=speed.identity if speed else None,circulation=circulation.identity if circulation else None,moment=moment.identity if moment else None,registered=registered.identity if registered else None,circle=circle.identity if circle else None,returned=returned.identity if returned else None,stress=stress.identity if stress else None,level=level)
        if any(opt[k]!=v for k,v in true.items()):raise ValueError('Original R849 fixed source or material ancestry differs.')
        for name,sha in self.input['sha256'].items():
            if source.hash_file(Path(__file__).parent/name)!=sha:raise ValueError('Different paid R849 interpreter: '+name)
        self.rows=[]
        for rec in st['records']:
            q=np.asarray(rec['q_values'],float)
            if engine.array_id(q)!=rec['metrics']['q']:raise ValueError('Different recorded R849 finite field.')
            self.rows.append((rec['phase'],rec['degree'],q,'recorded_R849_field'))
        if st['q'] is not None:
            q=np.asarray(st['q'],float);qid=engine.array_id(q)
            if self.receipt['current_q']!=qid:raise ValueError('Different retained original R849 controls.')
            if st['index']<len(st['donor_order']) and not st.get('needs_selection',False):
                self.rows.append((st['donor_order'][st['index']],st['degree'],q,'original_R849_active_field'))
        elif self.receipt['current_q'] is not None:raise ValueError('Missing retained R849 controls.')
        self.opening=dict(identity=self.identity,run=term['run'],all_cost=self.staged['cost.jsonl'],
                         accepted=st['accepted'],index=st['index'],next=term['next'],current=st['current'])

    def path(self,kind,key):
        if not kind.startswith(('r796_','r802_','r805_','r811_','r817_','r821_','r827_','r829_','r832_','r835_','r841_','r842_','r846_','r849_')):return None
        path='paid/'+kind+'-'+engine.digest(engine.plain([self.identity,kind,key]).encode())+'.npz'
        if path not in self.inventory:return None
        self.verify(path);return self.root/path


class Paid(previous.Paid):
    def __init__(self,*args,vertical_parent,**kwargs):
        self.vertical_parent=vertical_parent
        super().__init__(*args,**kwargs)

    def filename(self,kind,key):
        item=self.vertical_parent.path(kind,key) if self.vertical_parent else None
        return item if item is not None else super().filename(kind,key)

    def get(self,kind,key,compute):
        start=time.monotonic();item=self.vertical_parent.path(kind,key) if self.vertical_parent else None
        if item is None:return super().get(kind,key,compute)
        value=self.vertical_parent.load(kind,key,item);dt=time.monotonic()-start
        self.io+=dt;self.used_time(dt);self.now['inherited_R849_'+kind]+=1
        return value


def extend(q,d,half):
    q=np.asarray(q)
    for k in (3,5):
        prior=angular.count(k,half)+22+gauge.count(k)+circles.count(k)+returned.count(k)+axial.count(k)+cap.count(k);n=modes.count(k)
        if len(q) in (prior+n,prior+n+1):return np.r_[previous.extend(q[:-n],d,half),modes.extend(q[-n:],d)]
    raise ValueError('Unknown original source and three-circle shape coordinates.')

def old_candidates(raw,mark,screw,ring,speed,circulation,moment,registered,circle,returned_parent,stress_parent,vertical_parent,phase):
    ans=[]
    if vertical_parent is not None:ans.extend((kind,d,q) for ph,d,q,kind in vertical_parent.rows if ph==phase)
    for kind,d,q in previous.old_candidates(raw,mark,screw,ring,speed,circulation,moment,registered,circle,returned_parent,stress_parent,phase):
        ans.append((kind,d,np.r_[q,np.zeros(cap.count(d))]))
    return ans

"""Read-only R817 donor with exact identity and complete original frontier verification.

The mathematical R821 job writes a new journal. The optional prior screw
job owns each transferred object, including low-rank and zero-column cases.
"""
import json
import time
from pathlib import Path

import numpy as np
import r732_disk_solver as engine
import r775_two_metric_solver as source
import r811_completed_native_object_and_nested_payment as base
import r817_completed_marked_source_and_exact_native_payment as prior


class Screw(base.Original):
    def __init__(self,root,identity,meridian,cartesian,raw,marked,level):
        self.root=Path(root)
        def read(n):return json.loads((self.root/(n+'.json')).read_bytes())
        self.input=read('input-identity');self.identity=engine.digest(engine.plain(self.input).encode())
        self.state=read('continuation');self.terminal=read('terminal');self.receipt=read('completed-provider-receipt')
        self.inventory={z[0] for z in read('member-inventory')};self.staged=read('staged-member-sha256')
        st=self.state;term=self.terminal;settings=self.input['settings']
        expected={'meridian':meridian.identity,'cartesian':cartesian.identity,'angular':raw.identity,
                  'marked':None if marked is None else marked.identity,'level':level}
        if (self.identity!=identity or self.receipt['input_identity']!=identity or term['input_identity']!=identity
                or st['model']!='R817 literal full screw' or term['accepted']!=st['accepted']
                or term['phase_index']!=st['index'] or term['run'].split('-')[0]!=str(self.receipt['run_id'])
                or any(settings[k]!=v for k,v in expected.items())):
            raise ValueError('The staged screw source, material/references or actual original frontier differ.')
        self.verified=set()
        for name,expected in self.input['sha256'].items():
            if source.hash_file(Path(__file__).parent/name)!=expected:raise ValueError('Different R817 physical interpreter: '+name)
        for n in ('input-identity.json','terminal.json','continuation.json','cost.jsonl'):
            self.verify(n)
            if self.staged[n][1]!=self.receipt['native_member_sha256'][n]:
                raise ValueError('Wrong original administrative or scientific R817 document.')
        self.rows=[]
        for rec in st['records']:
            x=np.asarray(rec['q_values'],float)
            if engine.array_id(x)!=rec['q']:raise ValueError('Different original R817 record q.')
            self.rows.append((rec['phase'],rec['degree'],x,'completed_R817_record'))
        idx=st['index'];q=np.asarray(st['q'],float)
        if engine.array_id(q)!=self.receipt['current_q'] or term['active_operation']!=self.receipt['actual_saved_next']:
            raise ValueError('Different real screw vector or pending native unit.')
        if idx<len(st['phase_order']):self.rows.append((st['phase_order'][idx],st['degree'],q,'actual_R817_frontier'))
        self.opening=dict(identity=identity,run=term['run'],parent_settings=settings,phase_index=idx,
                accepted=st['accepted'],current=st['current'],active_operation=term['active_operation'],
                last_q=engine.array_id(q),all_original_cost=self.staged['cost.jsonl'])

    def path(self,kind,key):
        if not kind.startswith(('r796_','r802_','r805_','r811_','r817_')):return None
        rel='paid/'+kind+'-'+engine.digest(engine.plain([self.identity,kind,key]).encode())+'.npz'
        if rel not in self.inventory:return None
        self.verify(rel);return self.root/rel


class Paid(prior.Paid):
    def __init__(self,*args,original,marked,screw):
        self.screw=screw
        super().__init__(*args,original=original,marked=marked)

    def filename(self,kind,key):
        if self.screw is not None:
            path=self.screw.path(kind,key)
            if path is not None:return path
        return super().filename(kind,key)

    def get(self,kind,key,compute):
        t=time.monotonic()
        path=self.screw.path(kind,key) if self.screw is not None else None
        if path is None:return super().get(kind,key,compute)
        value=self.screw.load(kind,key,path);dt=time.monotonic()-t
        self.io+=dt;self.used_time(dt);self.now['inherited_R817_'+kind]+=1
        return value


def actual_candidates(raw,marked,screw,phase):
    values=[]
    for src,padding in ((screw,12),(marked,18),(raw,18)):
        if src is None:continue
        for ph,d,v,kind in src.rows:
            if ph==phase:values.append((kind,d,np.r_[v,np.zeros(padding)]))
    return values


def extend(q,degree,half):
    return np.r_[prior.extend(q[:-12],degree,half),q[-12:]]


def verify_selection_source(src):
    if (src.state.get('current') is None and not src.state.get('records') and not src.state.get('accepted')):
        raise ValueError('The selected natural donor has no observed or accepted material state.')

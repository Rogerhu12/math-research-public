"""Verified R811 natural output and read-through native material and journal ownership for R817."""
import json
import time
from pathlib import Path

import numpy as np
import r732_disk_solver as engine
import r775_two_metric_solver as source_tools
import r805_complete_angular_position as angular
import r811_completed_native_object_and_nested_payment as previous


class Marked(previous.Original):
    def __init__(self,root,identity,angular_parent,level):
        self.root=Path(root)
        def read(name):return json.loads((self.root/(name+'.json')).read_bytes())
        self.input=read('input-identity');self.identity=engine.digest(engine.plain(self.input).encode())
        self.state=read('continuation');self.terminal=read('terminal');self.receipt=read('completed-provider-receipt')
        self.staged=read('staged-member-sha256');self.inventory={x[0] for x in read('member-inventory')}
        t=self.terminal
        if (self.identity!=identity or self.receipt['input_identity']!=identity or t['input_identity']!=identity
             or t['native_parent']['input_identity']!=angular_parent.identity or
             self.input['settings']['angular']!=angular_parent.identity or self.input['settings']['level']!=level
             or t['accepted']!=self.state['accepted'] or t['phase_index']!=self.state['index']):
            raise ValueError('Different R811 position, native ancestor or continuation.')
        self.verified=set()
        for name,expected in self.input['sha256'].items():
            if source_tools.hash_file(Path(__file__).parent/name)!=expected:
                raise ValueError('Different interpreter of an R811 material object: '+name)
        for n in ('terminal.json','continuation.json','input-identity.json','cost.jsonl'):self.verify(n)
        self.rows=[]
        for rec in self.state['records']:
            x=np.asarray(rec['q_values'],float)
            if engine.array_id(x)!=rec['q']:raise ValueError('Wrong original R811 finite parameter array.')
            self.rows.append((rec['phase'],rec['degree'],x,'retained_R811_record'))
        ix=self.state['index'];order=self.state['phase_order']
        if ix<len(order):self.rows.append((order[ix],self.state['degree'],np.asarray(self.state['q'],float),'last_R811'))
        self.opening=dict(identity=identity,run=t['run'],original_R805=t['native_parent'],phase_index=ix,
                          accepted=t['accepted'],pending=t['active_operation'],cost=self.staged['cost.jsonl'],
                          last_q=engine.array_id(np.asarray(self.state['q'],float)))

    def path(self,kind,key):
        if not kind.startswith(('r796_','r802_','r805_','r811_')):return None
        rel='paid/'+kind+'-'+engine.digest(engine.plain([self.identity,kind,key]).encode())+'.npz'
        if rel not in self.inventory:return None
        self.verify(rel)
        return self.root/rel


class Paid(previous.Paid):
    def __init__(self,*args,original,marked):
        self.marked=marked
        super().__init__(*args,original=original)

    def filename(self,kind,key):
        if self.marked is not None:
            path=self.marked.path(kind,key)
            if path is not None:return path
        return super().filename(kind,key)

    def get(self,kind,key,compute):
        start=time.monotonic();path=self.marked.path(kind,key) if self.marked is not None else None
        if path is None:return super().get(kind,key,compute)
        value=self.marked.load(kind,key,path);dt=time.monotonic()-start
        self.io+=dt;self.now['inherited_R811_'+kind]+=1;self.used_time(dt)
        return value


def extend(q,degree,half):
    for source in (3,5):
        n=angular.count(source,half)
        if len(q) in (n+6,n+7):
            return np.r_[angular.extend(q[:n],degree,half),q[n:]]
    raise ValueError('Non-native screw vector at the refinement boundary.')

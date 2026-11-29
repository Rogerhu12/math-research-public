"""R811. Verify selected completed R805 bytes; count nested scientific and I/O work separately."""
import json
import os
import tempfile
import time
from pathlib import Path

import numpy as np

import r732_disk_solver as engine
import r775_two_metric_solver as source_tools
import r805_complete_angular_position as position


class Original:
    def __init__(self,root,identity,cartesian,meridian,level):
        self.root=Path(root)
        def read(name):return json.loads((self.root/(name+'.json')).read_bytes())
        self.input=read('input-identity');self.identity=engine.digest(engine.plain(self.input).encode())
        self.state=read('continuation');self.terminal=read('terminal')
        self.receipt=read('completed-provider-receipt')
        self.staged=read('staged-member-sha256')
        self.inventory={v[0] for v in read('member-inventory')}
        if (self.identity!=identity or self.receipt['input_identity']!=identity or
            self.terminal['input_identity']!=identity or self.terminal['parent_cartesian']!=cartesian or
            self.terminal['original_meridian']!=meridian or self.terminal['phase_index']!=self.state['index'] or
            self.terminal['accepted']!=self.state['accepted'] or self.input['settings']['level']!=level):
            raise ValueError('Different completed original R805 run, material, level or next state.')
        self.verified=set()
        for name,expected in self.input['sha256'].items():
            if source_tools.hash_file(Path(__file__).parent/name)!=expected:
                raise ValueError('Different interpreter of a previously paid material object: '+name)
        for name in ('terminal.json','continuation.json','input-identity.json','cost.jsonl'):
            self.verify(name)
        self.rows=[]
        for rec in self.state['records']:
            x=np.asarray(rec['q_values'],float)
            if engine.array_id(x)!=rec['q']:raise ValueError('Wrong R805 recorded complete parameter vector.')
            self.rows.append((rec['phase'],rec['degree'],x,'completed'))
        idx=self.state['index'];order=self.state['phase_order']
        if idx<len(order):
            self.rows.append((order[idx],self.state['degree'],np.asarray(self.state['q'],float),'last_saved'))
        self.opening=dict(input_identity=identity,terminal=self.terminal['run'],
            accepted=self.state['accepted'],phase_index=idx,active_operation=self.terminal.get('active_operation'),
            pending_q=engine.array_id(np.asarray(self.state['q'],float)),all_current_original_cost=self.staged['cost.jsonl'])

    def verify(self,member):
        if member in self.verified:return
        path=self.root/member
        if member not in self.inventory or member not in self.staged or not path.is_file():
            raise ValueError('A required original paid member was not staged: '+member)
        size,sha=self.staged[member]
        if path.stat().st_size!=size or source_tools.hash_file(path)!=sha:
            raise ValueError('Original archive member size or SHA differs: '+member)
        self.verified.add(member)

    def path(self,kind,key):
        # All new R811 objects (and its new coordinates, costs and schedule)
        # are owned by the child. Only the immutable named native components
        # are eligible under the parent's bound scientific source closure.
        if not kind.startswith(('r802_','r805_','r796_')):return None
        semantic=[self.identity,kind,key]
        rel='paid/'+kind+'-'+engine.digest(engine.plain(semantic).encode())+'.npz'
        if rel not in self.inventory:return None
        self.verify(rel)
        return self.root/rel

    def load(self,kind,key,path):
        with np.load(path,allow_pickle=False) as h:
            head=json.loads(h['meta'].tobytes())
            if head['semantic']!=json.loads(engine.plain([self.identity,kind,key])):
                raise ValueError('Completed original material object has a different semantic label.')
            return engine.Pack.decode(head['tree'],h)

    def seeds(self,phase,degree,half):
        vals=[]
        for ph,d,q,kind in self.rows:
            if ph==phase and d<=degree:
                vals.append((kind,d,position.extend(q,degree,half)))
        return vals


class Paid(engine.Paid):
    """Every completed child operation keeps its own exclusive compute and archive time.

    The outer operation can request prerequisite material rows without losing
    its original identity. A stop keeps the actual innermost pending operation.
    """
    def __init__(self,*args,original):
        self.parent=original;self.frames=[]
        super().__init__(*args)

    def filename(self,kind,key):
        donor=self.parent.path(kind,key)
        if donor is not None:return donor
        return super().filename(kind,key)

    def used_time(self,dt):
        if self.frames:self.frames[-1]['children']+=dt

    def get(self,kind,key,compute):
        start=time.monotonic();donor=self.parent.path(kind,key)
        if donor is not None:
            out=self.parent.load(kind,key,donor);dt=time.monotonic()-start;self.io+=dt
            self.now['inherited_R805_'+kind]+=1;self.used_time(dt);return out
        path=super().filename(kind,key);semantic=[self.identity,kind,key]
        if path.exists():
            with np.load(path,allow_pickle=False) as z:
                head=json.loads(z['meta'].tobytes())
                if head['semantic']!=json.loads(engine.plain(semantic)):raise ValueError('Wrong R811 material object.')
                value=engine.Pack.decode(head['tree'],z)
            dt=time.monotonic()-start;self.io+=dt;self.used_time(dt);self.now['reused_'+kind]+=1
            return value
        if compute is None:raise FileNotFoundError(path)
        event=dict(kind=kind,key=key,run=self.run);previous=self.current;self.current=event
        self.guard()
        self.now['started_'+kind]+=1;self.append('cost.jsonl',{**event,'event':'start'})
        turn=dict(children=0.);self.frames.append(turn);t=time.monotonic()
        try:
            value=compute()
        except BaseException as exc:
            spent=max(0.,time.monotonic()-t-turn['children'])
            self.append('cost.jsonl',{**event,'event':'deferred' if isinstance(exc,engine.ClockStop) else 'failed',
                                      'error':repr(exc),'scientific_seconds':spent})
            self.frames.pop();self.used_time(time.monotonic()-start)
            raise
        dt=max(0.,time.monotonic()-t-turn['children'])
        self.frames.pop();pack=engine.Pack();t=time.monotonic();tree=pack.encode(value)
        data=engine.plain(dict(semantic=semantic,tree=tree)).encode()
        with tempfile.NamedTemporaryFile(dir=self.data,delete=False,suffix='.npz') as f:
            name=f.name
            try:np.savez_compressed(f,meta=np.frombuffer(data,dtype=np.uint8),**pack.arrays)
            except BaseException:
                os.unlink(name);raise
        os.replace(name,path);io=time.monotonic()-t;self.io+=io;self.now['finished_'+kind]+=1
        self.append('cost.jsonl',{**event,'event':'saved','file':path.name,'bytes':path.stat().st_size,
                                  'scientific_seconds':dt,'archive_seconds':io})
        self.used_time(time.monotonic()-start);self.current=previous
        return value

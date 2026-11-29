"""Read completed original R796 objects under their full native input identity.

A different grid does not borrow a Gram/J receipt from the old grid. The
entire previous run and its ledger remain available through the provider;
this reader consumes only true byte matches and keeps the original q vectors.
"""
import json
from pathlib import Path
import numpy as np

import r775_two_metric_solver as original
import r796_whole_position_solver as predecessor


engine=original.engine


class Donor:
    def __init__(self,root,identity,meridian):
        self.root=Path(root)
        doc=lambda name:json.loads((self.root/(name+'.json')).read_bytes())
        self.inventory={v[0] for v in doc('member-inventory')}
        self.staged=doc('staged-member-sha256')
        self.input=doc('input-identity')
        self.identity=engine.digest(engine.plain(self.input).encode())
        self.state=doc('continuation');self.terminal=doc('terminal');self.provider=doc('completed-provider-receipt')
        if (self.identity!=identity or self.terminal['input_identity']!=identity
                or self.provider['input_identity']!=identity
                or self.terminal['original_parent_identity']!=meridian
                or self.terminal['accepted']!=self.state['accepted']
                or self.terminal['phase_index']!=self.state['index']):
            raise ValueError('incorrect completed R796 source or original R791 material')
        for name,sha in self.input['sha256'].items():
            if original.hash_file(Path(__file__).parent/name)!=sha:
                raise ValueError('R796 completed object interpreter changed: '+name)
        self.rows=[]
        for row in self.state['records']:
            q=np.asarray(row['q_values'],float)
            if engine.array_id(q)!=row['q']:
                raise ValueError('R796 original stored parameter vector differs')
            self.rows.append((row['phase'],row['degree'],q,'finished'))
        i=self.state['index']
        if i<len(predecessor.PHASES):
            q=np.asarray(self.state['q'],float)
            self.rows.append((predecessor.PHASES[i],self.state['degree'],q,'last_saved'))
        self.material=None;self.half=None

    def maybe(self,kind,key):
        semantic=[self.identity,kind,key]
        path=self.root/'paid'/(kind+'-'+engine.digest(engine.plain(semantic).encode())+'.npz')
        rel='paid/'+path.name
        if not path.is_file():
            if rel in self.inventory:raise ValueError('an existing R796 object was not staged: '+path.name)
            return None
        if rel not in self.staged or self.staged[rel][0]!=path.stat().st_size:
            raise ValueError('wrong staged R796 member size: '+path.name)
        with np.load(path,allow_pickle=False) as z:
            header=json.loads(z['meta'].tobytes())
            if header['semantic']!=semantic:
                raise ValueError('R796 original paid key differs: '+kind)
            return engine.Pack.decode(header['tree'],z)

    def admission(self,phase,degree,half):
        n=predecessor.position.count(degree,half)
        return [(kind,np.r_[q,np.zeros(n-len(q))]) for t,d,q,kind in self.rows
                if t==phase and d<=degree and len(q)<=n]


    def previous_qualification(self,phase,degree,q):
        from r802_native_grid_transfer import original_degrees
        for d,val in original_degrees(q,degree,self.half):
            for row in self.state['records']:
                if (row['phase']==phase and row['degree']==d and row['q']==engine.array_id(val)
                        and row.get('physical') is not None):
                    return row
        return None

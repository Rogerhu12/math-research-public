"""Recoverable numerical units for R851. Each successful unit stays an ordinary NumPy archive."""
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np

def plain(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def aid(q):
    a=np.ascontiguousarray(q,dtype='<f8')
    return dict(dtype='<f8',shape=list(a.shape),sha256=sha(a.tobytes()))

def save_json(p,obj):
    t=p.with_suffix('.part')
    t.write_text(plain(obj)+'\n')
    t.replace(p)

def flattened(obj,arrays):
    if isinstance(obj,np.ndarray):
        i=len(arrays);arrays[str(i)]=obj
        return {'@':i}
    if isinstance(obj,np.generic):return obj.item()
    if isinstance(obj,tuple):return {'@@':[flattened(v,arrays) for v in obj]}
    if isinstance(obj,list):return [flattened(v,arrays) for v in obj]
    if isinstance(obj,dict):return {k:flattened(v,arrays) for k,v in obj.items()}
    return obj

def rebuild(o,data):
    if isinstance(o,dict):
        if set(o)=={'@'}:return data[str(o['@'])]
        if set(o)=={'@@'}:return tuple(rebuild(v,data) for v in o['@@'])
        return {k:rebuild(v,data) for k,v in o.items()}
    if isinstance(o,list):return [rebuild(v,data) for v in o]
    return o

class ClockStop(Exception):pass

class Book:
    def __init__(self,root,identity,budget):
        self.root=Path(root);self.bin=self.root/'units'
        self.bin.mkdir(parents=True,exist_ok=True)
        self.ident=sha(plain(identity).encode());path=self.root/'input-identity.json'
        if path.is_file() and json.loads(path.read_text())!=identity:raise ValueError('changed R851 input')
        save_json(path,identity)
        self.start=time.monotonic();self.budget=budget;self.next=None
        self.run=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
        self.rows=self.root/'cost.jsonl';self.saved=0;self.used=0;self.sci=0.;self.io=0.
        self.index={};self.closed_domain={}
        if self.rows.exists():
            for line in self.rows.read_bytes().splitlines():
                row=json.loads(line)
                if row['event']=='saved':self.index[row['file']]=row
                elif row['event']=='failed' and row.get('domain') and 'file' in row:self.closed_domain[row['file']]=row
    def log(self,value):
        with self.rows.open('a') as out:out.write(plain(value)+'\n')
    def unit(self,kind,key,compute):
        name=kind+'-'+sha(plain([self.ident,kind,key]).encode())+'.npz'
        path=self.bin/name
        if name in self.closed_domain:raise ValueError(self.closed_domain[name]['error'])
        if path.is_file():
            t=time.monotonic()
            with np.load(path,allow_pickle=False) as d:
                meta=json.loads(bytes(d['meta']).decode())
                if meta['id']!=self.ident or meta['kind']!=kind or meta['key']!=key:raise ValueError('unit identity')
                v=rebuild(meta['data'],d)
            if name not in self.index:
                row=dict(event='saved',kind=kind,key=key,file=name,run=meta['run'],
                         seconds=meta['seconds'],bytes=path.stat().st_size,recovered_after_rename=True)
                self.log(row);self.index[name]=row
            self.io+=time.monotonic()-t;self.used+=1
            return v
        if name in self.index:raise FileNotFoundError("recorded original R851 unit missing: "+name)
        self.next=dict(kind=kind,key=key)
        if time.monotonic()-self.start>=self.budget:raise ClockStop
        self.log(dict(event='start',kind=kind,key=key,run=self.run))
        t=time.monotonic()
        try:v=compute()
        except Exception as error:
            if isinstance(error,ClockStop):raise
            elapsed=time.monotonic()-t;self.sci+=elapsed
            row=dict(event='failed',kind=kind,key=key,file=name,error=repr(error),seconds=elapsed,domain=isinstance(error,(ValueError,FloatingPointError)))
            self.log(row)
            if row['domain']:self.closed_domain[name]=row
            raise
        dt=time.monotonic()-t;self.sci+=dt;t=time.monotonic()
        arrays={};doc=dict(id=self.ident,kind=kind,key=key,run=self.run,seconds=dt,data=flattened(v,arrays))
        arrays['meta']=np.frombuffer(plain(doc).encode(),dtype=np.uint8)
        tmp=path.with_suffix('.part')
        with tmp.open('wb') as f:np.savez_compressed(f,**arrays)
        tmp.replace(path)
        row=dict(event='saved',kind=kind,key=key,file=name,run=self.run,seconds=dt,bytes=path.stat().st_size)
        self.log(row);self.index[name]=row;self.saved+=1;self.io+=time.monotonic()-t;self.next=None
        return v

"""Pinned completed-parent input and exclusive, recoverable R858 interval charges."""
import hashlib
import json
import os
import time
from pathlib import Path
from collections import Counter
import numpy as np
from r851_native_paid_book import aid,plain,sha,rebuild,flattened,save_json,ClockStop


def digest_file(path):
    h=hashlib.sha256()
    with path.open('rb') as src:
        for chunk in iter(lambda:src.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()


def adopt_compact(root,opt,pin):
    """The small source is the one completed R851 receiver, not another parent-log download."""
    if opt.get('members'):return opt
    def admin(name,expected):
        path=root/name
        if path.stat().st_size!=expected['bytes'] or digest_file(path)!=expected['sha256']:
            raise ValueError('different administrative receipt '+name)
        return json.loads(path.read_bytes())
    r=admin('complete-r851-natural-provider.json',pin)
    if (r['source']!=opt['completed_parent'] or r['source_identity']!=opt['parent_identity'] or
            r['actual_complete_final_vector']!=opt['q_identity'] or r['new_science']!=0):
        raise ValueError('wrong completed compact source')
    selected=admin('selected-original-units.json',r['selected-original-units.json'])
    files={k:{j:v[j] for j in ('bytes','sha256')} for k,v in selected.items()}
    files.update(r['original_state'])
    files.update({'cost.jsonl':r['all_costs'],'final.json':r['native_final']})
    return dict(opt,members=files)

def original(root,opt):
    """Read only a verified extract of a completed full archive, never the original solver."""
    files=opt['members'];base=root.resolve()
    if not files:raise ValueError('need original member checksums')
    def get(name):
        path=(root/name).resolve()
        if base not in path.parents or name not in files:raise ValueError('unbound original member')
        t=files[name]
        if path.stat().st_size!=t['bytes'] or digest_file(path)!=t['sha256']:
            raise ValueError('different completed original member '+name)
        return path
    ident=json.loads(get('input-identity.json').read_bytes());finger=sha(plain(ident).encode())
    cp=json.loads(get('checkpoint.json').read_bytes());final=json.loads(get('final.json').read_bytes())
    if final['current']!=cp or final['identity']!=finger or finger!=opt['parent_identity']:
        raise ValueError('different final or continuation state')
    costs=get('cost.jsonl')
    events=Counter();elapsed={};wanted=None
    netkind={'R851':'physical_tangent_shoulder_complete_control_net',
             'R855':'balanced_complete_deep_wall_shoulder'}[opt['kind']]
    with costs.open('rb') as inp:
        for line in inp:
            row=json.loads(line);ev=row['event'];events[ev]+=1
            if ev in ('saved','failed'):elapsed[ev]=elapsed.get(ev,0.)+row['seconds']
            if ev=='saved' and row['kind']==netkind and row['key']==opt['net_key']:
                if wanted is not None:raise ValueError('duplicate native net record')
                wanted=row
    name=netkind+'-'+sha(plain([finger,netkind,opt['net_key']]).encode())+'.npz'
    if not wanted or wanted['file']!=name:raise ValueError('recorded control-net identity')
    path=get('units/'+name)
    with np.load(path,allow_pickle=False) as obj:
        meta=json.loads(bytes(obj['meta']).decode())
        if (meta['id'],meta['kind'],meta['key'])!=(finger,netkind,opt['net_key']):
            raise ValueError('native NPZ identity')
        net=rebuild(meta['data'],obj)
    q=np.asarray(cp['q'],dtype='<f8')
    design=np.asarray(json.loads(get('frozen-metric.json').read_bytes())['coefficients'],dtype='<f8')
    if (aid(q)!=cp['q_identity'] or aid(design)!=cp['frozen'] or
            not np.array_equal(q[-len(design):],design) or aid(q)!=opt['q_identity']):
        raise ValueError('different full spatial vector or frozen metric')
    return net,q,dict(parent=opt['completed_parent'],fingerprint=finger,member_sha256=files,
          original_events=dict(events),original_seconds=elapsed,original_final_units=final['new_units'],
          original_final_scientific_seconds=final['scientific_seconds'],q=aid(q),frozen_g=aid(design),
          no_original_J_trial_or_geometry_replayed=True)


class Paid:
    def __init__(self,root,identity,budget):
        self.root=root;self.bin=root/'units';self.bin.mkdir(parents=True,exist_ok=True)
        path=root/'input-identity.json'
        if path.exists() and json.loads(path.read_bytes())!=identity:raise ValueError('changed successor inputs')
        save_json(path,identity);self.id=sha(plain(identity).encode())
        self.start=time.monotonic();self.budget=budget;self.io=0.;self.cost=0.
        self.rows=root/'cost.jsonl';self.stack=[];self.new=0;self.used=0;self.next=None
        self.run=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
        self.saved={}
        if self.rows.exists():
            with self.rows.open('rb') as f:
                for line in f:
                    row=json.loads(line)
                    if row['event']=='saved':self.saved[row['file']]=row

    def log(self,row):
        with self.rows.open('a') as f:f.write(plain(row)+'\n')

    def unit(self,kind,key,compute):
        key=json.loads(plain(key));name=kind+'-'+sha(plain([self.id,kind,key]).encode())+'.npz'
        path=self.bin/name;start=time.monotonic();parent=self.stack[-1] if self.stack else None
        try:
            if path.exists():
                with np.load(path,allow_pickle=False) as data:
                    m=json.loads(bytes(data['meta']).decode())
                    if (m['id'],m['kind'],m['key'])!=(self.id,kind,key):raise ValueError('corrupt paid unit')
                    v=rebuild(m['data'],data)
                if name not in self.saved:
                    row=dict(event='saved',file=name,kind=kind,key=key,seconds=m['seconds'],
                             bytes=path.stat().st_size,run=m['run'],recovered_after_rename=True)
                    self.log(row);self.saved[name]=row
                self.io+=time.monotonic()-start;self.used+=1
                return v
            if name in self.saved:raise FileNotFoundError('missing paid successor unit '+name)
            if not self.stack and time.monotonic()-self.start>=self.budget:
                self.next=[kind,key];raise ClockStop
            self.log(dict(event='start',run=self.run,kind=kind,key=key,file=name))
            sub=[0.];self.stack.append(sub);begin=time.monotonic()
            try:
                v=compute()
            except Exception as error:
                dt=time.monotonic()-begin-sub[0];self.cost+=dt
                self.log(dict(event='failed',run=self.run,kind=kind,key=key,file=name,seconds=dt,error=repr(error)))
                raise
            finally:
                self.stack.pop()
            dt=time.monotonic()-begin-sub[0];self.cost+=dt;io=time.monotonic()
            arr={};meta=dict(id=self.id,run=self.run,kind=kind,key=key,seconds=dt,data=flattened(v,arr))
            arr['meta']=np.frombuffer(plain(meta).encode(),dtype=np.uint8)
            temp=path.with_suffix('.part')
            with temp.open('wb') as f:np.savez_compressed(f,**arr)
            temp.replace(path)
            row=dict(event='saved',run=self.run,kind=kind,key=key,file=name,seconds=dt,bytes=path.stat().st_size)
            self.log(row);self.saved[name]=row;self.new+=1;self.io+=time.monotonic()-io
            return v
        finally:
            if parent is not None:parent[0]+=time.monotonic()-start

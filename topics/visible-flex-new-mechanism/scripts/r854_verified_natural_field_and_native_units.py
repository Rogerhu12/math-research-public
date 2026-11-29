"""Read the selected natural R847 state and obtain its native arrays by immutable key.

The provider and supply directory are prepared from the full original archive. Never
re-evaluate an extant key whose bytes are unavailable. Only exact-operator shared
keys may cross this boundary; new analytic/Jacobian receipts have distinct names.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import zipfile

import numpy as np
from r785_actual_matched_pose_search import arrays
from r825_paid_cap_and_material_carrier import token
from r847_actual_finite_tilt_scalar_material_solve_20261129 import Book,sha,Station,parsed


def exact(path,record):
    raw=path.read_bytes()
    if len(raw)!=record['bytes'] or sha(raw)!=record['sha256']:
        raise ValueError('different original bytes: '+str(path))
    return raw


class Parent:
    def __init__(self,directory,provider):
        self.directory=Path(directory);self.pin=provider
        self.final=json.loads(exact(self.directory/'final.json',provider['native']['final.json']))
        self.units={}
        raw=exact(self.directory/'units.jsonl',provider['native']['units.jsonl'])
        for line in raw.splitlines():
            row=json.loads(line);key=row['key']
            if key in self.units or row['fingerprint']!=provider['fingerprint'] or row['seconds']<0:
                raise ValueError('mixed or duplicated original scientific unit')
            self.units[key]=row
        f=self.final
        if (f['fingerprint']!=provider['fingerprint'] or f['native_units']!=len(self.units)
                or f['new_science_seconds']!=sum(v['seconds'] for v in self.units.values())):
            raise ValueError('inconsistent original scientific costs')
        if f['kind'] not in ('terminal','paid_partial','scientific_error'):
            raise ValueError('require an actually finished source job')
        rec=json.loads((self.directory/'archive-receipt.json').read_bytes())
        if not (rec['verified_zip_sha256']==provider['archive']['artifact_sha256']
                and rec['verified_zip_bytes']==provider['archive']['artifact_bytes']
                and rec['source_run']==provider['archive']['run_id'] and rec['new_scientific_evaluations']==0):
            raise ValueError('missing complete archive transport receipt')
        self.archive=zipfile.ZipFile(self.directory/'original.zip')
        self.prefix=rec['member_prefix']
        self.select()

    def select(self):
        f=self.final;selected=[]
        for k,v in self.units.items():
            m=re.fullmatch(r'r847_s(\d+)_offset_(\d+)_(?:i\d+_[0-9a-f]{24}_(?:design|same_g)_accepted|real_seed_accept_\d+)',k)
            if m:selected.append((int(m[1]),int(m[2]),k,v['data']))
        if len(selected)!=f['accepted']:
            raise ValueError('different original acceptance count')
        if selected:
            self.stage,self.level,self.event,d=selected[-1]
            if d!=f['last_acceptance']:raise ValueError('different genuine last accepted point')
            self.x=np.array(d['x'],float);self.obs=d['obs'];self.trust=d.get('trust')
            self.kind='actual_last_accepted'
        else:
            if f['last_acceptance'] is not None:raise ValueError('incorrect zero-acceptance receipt')
            lines=(f.get('actual') or {}).get('history',[])
            candidates=[line for line in lines if line.get('begin',{}).get('regular') and not line['accepted']]
            if candidates:
                line=candidates[-1];self.stage=int(line['stage'])
                self.level=sum(t['stage']==self.stage for t in lines[:next(i for i,v in enumerate(lines) if v is line)])
                self.x=np.array(line['initial_q'],float);self.obs=line['begin']
                self.kind='original_observed_initial_zero_acceptance'
            else:
                # A cooperative interruption has actual=None. Only the originally
                # installed base for that very stage can serve as a zero-acceptance
                # source. Do not prefer an arbitrary last/read trial.
                seeds=[]
                for key in self.units:
                    m=re.fullmatch(r'r847_s(\d+)_one_same_label_parent_minus_new_zero_world_([0-9a-f]+)',key)
                    if not m:continue
                    s=int(m[1]);tok=m[2];stem=f'r847_s{s}_offset_'
                    for name in self.units:
                        w=re.fullmatch(stem+rf'(\d+)_(0x[0-9a-f.]+p[+\-]\d+)_{tok}_work',name)
                        independent=name[:-4]+'independent'
                        if not w or independent not in self.units:continue
                        seeds.append((s,int(w[1]),key,name,independent,tok))
                for s,j,key,w,i,tok in sorted(seeds,reverse=True):
                    if not bool(self.original_npz(key)['regular']):continue
                    left=self.original_npz(w);right=self.original_npz(i)
                    if not bool(left['regular']) or not bool(right['regular']):continue
                    x=left['x']
                    if not np.array_equal(x,right['x']) or token(x)!=tok:continue
                    self.stage,self.level,self.x=s,j,x.copy()
                    self.obs=dict(regular=True,work=json.loads(bytes(left['work'])),
                                  independent=json.loads(bytes(right['independent'])))
                    self.kind='verified_original_installed_base_zero_acceptance_partial'
                    break
                else:raise ValueError('no complete paid initial field available at the actual frontier')
            self.event=None;self.trust=None
        self.tag=f'r847_s{self.stage}_offset_{self.level}'
        freezes=[v['data'] for k,v in self.units.items() if k.endswith('_actual_frozen_metric')]
        etas={float(z['eta']) for z in freezes}
        if len(etas)>1:raise ValueError('original journal contains different frozen materials')
        self.frozen=next(iter(etas),None)
        actual=f.get('actual') or {}
        if 'frozen' in actual and actual['frozen']!=self.frozen:
            raise ValueError('inconsistent original fixed metric')

    def original_npz(self,key):
        rec=self.units[key]['data']
        name='a_'+hashlib.sha256(key.encode()).hexdigest()+'.npz'
        if rec['kind']!='npz' or rec['name']!=name:raise ValueError('invalid original NPZ receipt')
        raw=self.archive.read(self.prefix+name)
        if len(raw)!=rec['bytes'] or sha(raw)!=rec['sha256']:raise ValueError('different original base field')
        with np.load(io.BytesIO(raw),allow_pickle=False) as z:return {k:z[k] for k in z.files}

    def info(self):
        f=self.final
        return dict(selection=self.kind,original_event=self.event,stage=self.stage,level=self.level,
            x=self.x.tolist(),x_binary=hashlib.sha256(np.asarray(self.x,dtype='<f8').tobytes()).hexdigest(),
            frozen=self.frozen,original_frontier=f['next'],original_kind=f['kind'],costs={k:f[k] for k in
            ('native_units','new_science_seconds','full_columns','complete_outer_spectra','accepted',
             'allocation_wall','prior_r836_units','prior_r825_units','failed_962_included')})

    def supply(self,key,dest):
        rec=self.units[key]['data'];name=rec['name'];path=dest/name
        if name!='a_'+hashlib.sha256(key.encode()).hexdigest()+'.npz' or rec['kind']!='npz':
            raise ValueError('different native R847 payload key')
        if path.exists():
            with path.open('rb') as already:h=hashlib.file_digest(already,'sha256').hexdigest()
            if path.stat().st_size!=rec['bytes'] or h!=rec['sha256']:
                raise ValueError('corrupt inherited native array '+key)
        else:
            tmp=path.with_suffix('.inheriting');h=hashlib.sha256();n=0
            with self.archive.open(self.prefix+name) as src,tmp.open('wb') as out:
                for buf in iter(lambda:src.read(2**20),b''):
                    h.update(buf);n+=len(buf);out.write(buf)
            if n!=rec['bytes'] or h.hexdigest()!=rec['sha256']:
                tmp.unlink();raise ValueError('archived byte identity mismatch '+key)
            os.replace(tmp,path)
        return rec


class Overlay(Book):
    def __init__(self,root,fp,seconds,parent):
        super().__init__(root,fp,seconds);self.parent=parent;self.parent_keys=set()
        self.alias=root/'adopted.jsonl'
        if self.alias.exists():self.parent_keys={json.loads(l)['key'] for l in self.alias.read_bytes().splitlines()}
        self.checked=set();self.read_seconds=0.

    def once(self,key,fn):
        if key.startswith('r847_') and key in self.parent.units:
            import time
            start=time.monotonic()
            if key not in self.checked:
                self.parent.supply(key,self.root);self.checked.add(key)
            obj=self.parent.units[key]
            if key not in self.parent_keys:
                with self.alias.open('a') as out:out.write(json.dumps(obj,separators=(',',':'))+'\n')
                self.parent_keys.add(key)
            elapsed=time.monotonic()-start;self.read_seconds+=elapsed
            if getattr(self,'active_frames',[]):self.active_frames[-1]+=elapsed
            return obj['data']
        return super().once(key,fn)


class PhysicalStation(Station):
    def __init__(self,b,field,stage,j,offset,offset_id,mu,cfg,frozen,parent_offset):
        self.stage=stage;self.j=j;self.offset_id=offset_id
        tag=f'r847_s{stage}_offset_{j}' if parent_offset else f'r854_s{stage}_offset_{j}_'+offset_id
        super().__init__(b,field,tag,offset,mu,cfg,frozen)
    def state(self,x):
        # The eliminated finite scalar is independent of the offset.
        from r847_actual_finite_tilt_scalar_material_solve_20261129 import admissible
        return arrays(self.b,f'r847_s{self.stage}_complete_scalar_'+token(x),
                      lambda:admissible(lambda:self.f.payload(x)))


def restore_station(b,field,cfg):
    p=b.parent;s,j=p.stage,p.level
    prefix=f'r847_s{s}_one_same_label_parent_minus_new_zero_world_'
    hits=[]
    for key in p.units:
        if key.startswith(prefix):
            q=arrays(b,key,lambda:None)
            if bool(q['regular']):hits.append((key,q))
    if len(hits)!=1:raise ValueError('require one actually installed complete same-label offset')
    key,off=hits[0];mu=cfg['stages'][s]['offset_levels'][j]
    st=PhysicalStation(b,field,s,j,off,key[len(prefix):],mu,cfg,p.frozen,True)
    x=p.x
    if len(x)!=field.space.dim or (p.frozen is not None and field.space.components(x)[1]!=p.frozen):
        raise ValueError('selected material parameters disagree with their frozen source')
    expected=[f'r847_s{s}_complete_scalar_'+token(x)]+[st.tag+'_'+float(mu).hex()+'_'+token(x)+'_'+lab
                                                        for lab in ('work','independent')]
    if not all(k in p.units for k in expected):
        raise ValueError('selected genuine parent lacks an already-paid full scalar or one of its two actual reads')
    base=st.pair(x)
    if parsed(base)!=p.obs or not np.array_equal(st.state(x)['x'],x):
        raise ValueError('selected position and its actual original observations disagree')
    return st,key,base

"""Persist the true R764 slope channels, reuse matching original R766 scalar material rows."""
import base64
import hashlib
import io
import json
import os
import time
from pathlib import Path
import numpy as np
import scipy
from r728_closed_spinor_continuation_20261128 import PaidBook,PaidPause
from r738_real_macro_reference import Base
from r766_paid_positive_metric_source import OriginalCalibration
from r764_positive_slope_material import material as geodesic_material,material_integral
from r767_integrated_material_rows import (R764_BASE_SHA,digest,layout,radius_plan,
                                           prepare,material_values)
from r772_true_cap_rows import RayPool

from r772_read_original_scalar_archive import GC_ID,scalar_archive

SLOPE_KEYS=('w','wp','E','Ep','m','mr')


class Book(PaidBook):
    def __init__(self,req,opt,limit,elapsed,counts):
        self.hashlib,self.os,self.elapsed,self.counts=hashlib,os,elapsed,counts
        self.limit,self.reserve=limit,opt['reserve_seconds']
        self.root=Path(os.environ['RUNNER_TEMP'])/'r772-paid';self.root.mkdir(exist_ok=True)
        self.ledger_file=self.root/'ledger.json'
        sem=dict(schema='R772-physical-cap-gauge-native-rays-v1',
                 sources={k:v for k,v in req['source_sha256'].items() if k.endswith('.py')},
                 config=opt,donors=req['completed_sources'],base=R764_BASE_SHA,
                 runtime=[np.__version__,scipy.__version__])
        fid=hashlib.sha256(json.dumps(sem,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if self.ledger_file.exists():
            self.ledger=json.loads(self.ledger_file.read_bytes())
            if self.ledger['fingerprint']!=fid:raise ValueError('Different full physical R772 state.')
            counts.update(self.ledger['counts'])
        else:
            self.ledger=dict(schema=sem['schema'],fingerprint=fid,semantic=sem,kept={},retired={},
                counts={},unit_max_seconds={},runs=[],cumulative_seconds=0.,latest_state=None,pending=None,context={})
        self.prior_seconds=self.ledger['cumulative_seconds']
        self.ledger['runs'].append(dict(id=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
                                 attempt=os.environ.get('GITHUB_RUN_ATTEMPT')))
        directed_file=self.root/'canonical-rays.jsonl'
        self.directed={}
        if directed_file.is_file():
            for line in directed_file.read_bytes().splitlines():
                row=json.loads(line);key=row['key']
                if row['fingerprint']!=fid or key in self.directed:raise ValueError('Different or duplicate paid directed cap unit.')
                self.directed[key]=row['value']
        self.directed_out=directed_file.open('a',buffering=1)
        self.counts['all_directed_logical_ray_units']=len(self.directed)
        self.flush()
    def direct_once(self,key,fn):
        if key in self.directed:return self.directed[key]
        if self.elapsed()+self.reserve+2>=self.limit:
            self.ledger['pending']=dict(key=key,unit='true_ray',context=self.ledger['context'])
            self.flush();raise PaidPause(key)
        start=time.perf_counter();v=fn()
        # Nested expensive subintervals already wrote their own completed units.
        row=dict(fingerprint=self.ledger['fingerprint'],key=key,value=v,inclusive_seconds=time.perf_counter()-start)
        self.directed_out.write(json.dumps(row,separators=(',',':'),allow_nan=False)+'\n')
        self.directed[key]=v;self.counts['all_directed_logical_ray_units']=len(self.directed)
        return v
    def retire_accepted_model(self,tag):
        # Preserve all charged raw columns and completed TSQR/SVD records.
        return


def calibration(count):
    path=Path(__file__).resolve().parent.parent/'computations'/'r764-r738-source-angular64.json'
    old=json.loads(path.read_bytes())
    data=base64.b64decode(old['base64'],validate=True)
    if len(data)!=610 or hashlib.sha256(data).hexdigest()!=R764_BASE_SHA:
        raise ValueError('Wrong original R738 angular source.')
    with np.load(io.BytesIO(data),allow_pickle=False) as archive:
        raw=json.loads(archive['meta'].tobytes())
        right=np.array(archive[raw['right']['@array']],copy=True)
    return Base(64,OriginalCalibration(dict(M=raw['M'],right=right)),count)


class PhysicalSource:
    def __init__(self,req,book,base):
        self.book,self.base,self.req=book,base,req
        self.rows={};self.old={}
        root=Path(os.environ['RUNNER_TEMP'])/'r772-input'
        self.root=root
        self.old=scalar_archive(root,book)
        donor_path=Path(__file__).resolve().parent.parent/'computations'/'request-r745-thick-true-two-valley-kernel-20261128.json'
        self.rays=RayPool(root,json.loads(donor_path.read_bytes()),book)
        self.source_sha=req['source_sha256']
        folder=Path(__file__).resolve().parent.parent/'computations'
        source=json.loads((folder/'r766-original-three-stage-natural-terminal-20261128.json').read_bytes())
        if source['original']['fingerprint']!=GC_ID:raise ValueError('Wrong original reference center.')
        self.source=source['terminal']['genuine_source']
        for key in list(book.ledger['kept']):
            if key.startswith('r772_new_physical_radii_'):self.insert(book.load(key))
    def insert(self,data):
        r=data['r']
        if data['radius_sha256']!=digest(r):raise ValueError('Wrong paid W/Wp source radii.')
        for x,row in zip(r,zip(*(data[k] for k in SLOPE_KEYS))):
            t=tuple(float(v) for v in row)
            if self.rows.setdefault(float(x),t)!=t:raise ValueError('Two true material observations disagree.')
    def acquire(self,r):
        r=np.asarray(r)
        miss=np.array(sorted(set(map(float,r)).difference(self.rows)))
        if len(miss):
            def evaluate():
                data=geodesic_material(self.base,miss)
                E,Ep=data['E'],data['Ep'];m=np.sqrt(E);mr=data['w']*data['wp']/m
                reused=0
                for i,x in enumerate(miss):
                    val=self.old.get(float(x))
                    if val is None:continue
                    if (m[i],mr[i],E[i],Ep[i])!=val[:4]:raise ArithmeticError('Same-r original R766 scalar values disagree.')
                    m[i],mr[i],E[i],Ep[i]=val[:4];reused+=1
                self.book.counts['new_R764_original_missing_W_Wp_radii']+=len(miss)
                self.book.counts['same_radius_original_R766_scalar_rows_reused']+=reused
                self.book.counts['slope_call_incidental_E_Ep_arithmetic_at_paid_radius']+=reused
                return dict(r=miss,radius_sha256=digest(miss),w=data['w'],wp=data['wp'],E=E,Ep=Ep,m=m,mr=mr,
                            original_R766_scalar_rows=reused)
            self.insert(self.book.once('r772_new_physical_radii_'+digest(miss),'read',evaluate))
        a=np.asarray([self.rows[float(x)] for x in r])
        return {k:a[:,i] for i,k in enumerate(SLOPE_KEYS)}

    def grid(self,grid,labels,opt,order,depth):
        r=grid.r;M=self.base.M;h=opt['high_zero_window']
        mat=self.acquire(r)
        def integrated():
            if not hasattr(grid,'independent_order'):return material_integral(grid,-mat['w'])
            nodes,weights=np.polynomial.legendre.leggauss(grid.independent_order)
            half=np.diff(r)/2;mid=(r[:-1]+r[1:])/2
            rr=mid[:,None]+half[:,None]*nodes
            evaluated=self.acquire(rr.ravel());masses,_=material_values(evaluated)
            values=masses.reshape(rr.shape)@weights*half
            prefix=np.r_[0.,np.cumsum(values)]
            mass,_=material_values(mat)
            return dict(material_I=((r-r[0])*mass-prefix)/(r[-1]-r[0]),
                        independent_gauss_rule_order=grid.independent_order,
                        actual_integrated_mass_radii=rr.size)
        rule=str(getattr(grid,'independent_order','edge'))
        integ=self.book.once('r772_genuine_mass_I_'+rule+'_'+digest(r),'read',integrated)
        if not np.isfinite(integ['material_I']).all() or np.max(abs(integ['material_I']))>.395:
            raise FloatingPointError('The actual sampled material I/.395 exceeds its registered power bound.')
        cal=dict(material_I=integ['material_I'],high_zero_window=h,M=M,material_definition='R764-positive-cutoff',
                 r772_runtime_counts=self.book.counts)
        ds=sorted({d for d,j,k in labels if d>=100}|{100,200});sets=set();points=[]
        for degree in ds:
            row=layout(degree,h);section=tuple(row['cuts'])
            if section in sets:continue
            sets.add(section);points.extend(radius_plan(r,row,order,row['kind']=='high'))
        pts=np.unique(np.concatenate([np.ravel(x) for x in points]));mm=self.acquire(pts)
        folded={Path(k).name:v for k,v in self.source_sha.items()}
        names=('r764_positive_slope_material.py','r738_negative_tail_and_macro_source.py','r738_real_macro_reference.py')
        raw='|'.join([*(folded[k] for k in names),float(M).hex(),R764_BASE_SHA,np.__version__])
        mu,mp=material_values(mm)
        shared=dict(r=pts,mu=mu,mu_prime=mp,radial_sha256=digest(pts),material_identity=hashlib.sha256(raw.encode()).hexdigest())
        rr=prepare(grid,mat,cal,labels,order,self.book,self.source_sha,np.arcsin(.27),self.base,[shared])
        if rr['shared_material_table_keys']:raise ArithmeticError('An unseen radius escaped the actual shared W/Wp registry.')
        cal['r767_receipt']=rr
        cal['r772_ray_packet']=self.rays.field(grid,mat,depth)
        return mat,cal

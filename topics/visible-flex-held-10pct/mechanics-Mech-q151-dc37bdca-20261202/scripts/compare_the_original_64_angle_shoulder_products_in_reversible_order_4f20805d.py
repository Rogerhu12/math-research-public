"""Measure original shoulder jets with tiled Fourier contractions.

Only the natural geometry is sampled. No old equilibrium, strain sample,
energy integral or material corrector is computed here.
"""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
from types import FunctionType,MethodType
from unittest.mock import patch
import traceback

for key in ('OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
FIXED={
    "geometry": [
        "scripts/q151_geometry.py",
        "56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d"
    ],
    "tiled": [
        "scripts/contact_common_phase_carrier_fields_4f20805d.py",
        "0ed47fd24da0de712c694d1a3823393b3d35912147988fc12b00877e48c6c5ae"
    ],
    "tables": [
        "scripts/reuse_H040_original_Fourier_tables_within_one_shoulder_angle_grid_4f20805d.py",
        "1525a47fc8815a3d422b2438c3d2f28523ce2857b815cfaf20009420a75bcbb6"
    ],
    "quadrature": [
        "scripts/amplitude_radial_equilibrium_4f20805d.py",
        "fb4436dcedd425a3856973e361a68fe3b3adbfee41ce9d72766f90afdf2e99d6"
    ],
    "provider": [
        "scripts/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.py",
        "48542cb87e8c183e802b716116b9f1ea13d9474b78fc8a73ca006cb4c8589db8"
    ],
    "specification": [
        "parameters/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.json",
        "d89bfe3b36b3741f9ac63ec35878700462bc189a4681e227a5011c6c01d8d830"
    ]
}
OUT='observed_shoulder_jet_bit_patterns_and_timings.json'
CASE='measure-two-jet-angular-products-with-reversible-expression-order'


def need(test,why):
    if not test: raise ValueError(why)


def local(ref):
    path=(BASE/ref[0]).resolve()
    need(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest()==ref[1],
         'Different source '+ref[0])
    return path


def module(ref):
    path=local(ref)
    m=importlib.import_module(path.stem)
    need(Path(m.__file__).resolve()==path,'Different imported source')
    return m


class Tables:
    """Only reuse exactly matching angle bytes; retain no radial coefficients."""
    def __init__(self,limit):
        self.by_angle={}
        self.modes={}
        self.limit=limit
        self.current=None
        self.live={}
        self.stats=dict(new=0,in_call=0,prior_angle=0,bytes=0,products=0)

    def table(self,psi,modes,trig):
        if psi is not self.current:
            self.current=psi
            self.live={}
        k=(id(modes),trig)
        if k in self.live:
            self.stats['in_call']+=1
            return self.live[k]
        need(modes is self.modes.setdefault(id(modes),modes),'Changed modes')
        key=(k,psi.dtype.str,psi.shape,psi.tobytes()) if psi.shape[0]==1 else None
        value=self.by_angle.get(key)
        if value is None:
            self.stats['new']+=1
            value=trig((psi[0,:,None] if key else psi[:,:,None])*modes)
            if key and self.stats['bytes']+value.nbytes+len(key[-1])<=self.limit:
                self.by_angle[key]=value
                self.stats['bytes']+=value.nbytes+len(key[-1])
        else:
            self.stats['prior_angle']+=1
        self.live[k]=value
        return value

    def multiply(self,rows,mat):
        n,m=mat.shape
        need(n%64==0 and n>0,'Not an original 64-angle group')
        self.stats['products']+=n//64
        return (rows@mat.reshape(-1,64,m).transpose(0,2,1)).transpose(1,0,2).reshape(len(rows),n)

def batched(tiled,limit):
    src=tiled.source
    need(type(src).__name__=='Q151Geometry' and type(tiled).__name__=='TiledGeometry'
         and Path(inspect.getfile(type(tiled))).resolve()==local(FIXED['tiled'])
         and sha256(Path(inspect.getfile(type(src))).read_bytes()).hexdigest()==FIXED['geometry'][1],
         'Different natural material chart')
    g=copy(src)
    f=g._shoulder.__func__
    original=inspect.getsource(f.__globals__['_fourier'])
    old=original
    # Replace the short inner pattern first so the inverse edits are unique.
    changes=(("trig(psi[:,:,None]*modes)","tables.table(psi,modes,trig)"),
             ("rows@trig(psi[0,:,None]*modes).T","tables.multiply(rows,tables.table(psi,modes,trig))"))
    for a,b in changes:
        need(old.count(a)==1 and b not in old,'Unknown Fourier expression')
        old=old.replace(a,b)
    check=old
    for a,b in reversed(changes):
        check=check.replace(b,a)
    need(check==original,'Nonlocal angular source change')
    tables=Tables(limit)
    env=dict(f.__globals__,tables=tables)
    exec(compile(old,str(HERE)+'::original_products','exec'),env)
    h=FunctionType(f.__code__,env,f.__name__,f.__defaults__,f.__closure__)
    g._shoulder=MethodType(h,g)
    def jets(chart,q,u,**kwargs):
        if chart!='shoulder' or len(u)%64 or kwargs.get('reference','q151')!='q151':
            return tiled.jets(chart,q,u,**kwargs)
        out=np.empty((6,len(q),len(u),3))
        for i in range(0,len(q),2):
            out[:,i:i+2]=g.jets(chart,q[i:i+2],u,**kwargs)
        return out
    return jets,tables

def digest(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def compare(q,u,alpha,side,tiled,new,previous):
    cfg=dict(side=side,alpha=float(np.deg2rad(alpha)),markers=False)
    def measured(jets):
        t=perf_counter()
        data=jets('shoulder',q,u,**cfg)
        return data,perf_counter()-t
    ref,t0=measured(tiled.jets)
    tables,short=previous.scoped_shoulder(tiled.source)
    with patch.object(tiled.source,'_shoulder',short):
        live,tlive=measured(tiled.jets)
    startup,tc=measured(new)
    reused,tw=measured(new)
    hashes=list(map(digest,(ref,live,startup,reused)))
    need(all(ref.shape==v.shape==(6,len(q),len(u),3) and v.dtype==np.float64 and np.isfinite(v).all()
             for v in (ref,live,startup,reused)),'Unexpected geometry')
    delta=np.abs(ref-reused)
    return dict(n=len(u),rings=len(q),phase_deg=alpha,side=side,q_raw=digest(q),u_raw=digest(u),
                python_seconds=[t0,tlive,tc,tw],raw=hashes,bitwise=len(set(hashes))==1,
                scalar_count=int(ref.size),
                differing_values_by_component=np.count_nonzero(ref.view('u8')^reused.view('u8'),axis=(1,2,3)).tolist(),
                maximum_abs_by_component=delta.max(axis=(1,2,3)).tolist(),
                infinity_by_component=np.abs(ref).max(axis=(1,2,3)).tolist(),
                hot_vs_live=tlive/tw)


def test_fields(a,p,r,flush):
    from contact_resume_4f20805d import freeze
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    # The registered shell and its four inputs, without reference-stiffness assembly.
    req=module(FIXED['provider'])
    config,_=req.request(FIXED['specification'])
    root,manifest,_=req.registrations(config)
    r['fields']=root['geometry']
    for name,expected in root['geometry'].items():
        need(sha256((a.cache/name).read_bytes()).hexdigest()==expected,'Different material source')
    with TemporaryDirectory(prefix='geometry-only-') as td:
        prev=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        r['loaded']=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),prev)
        need(r['loaded']['actual_files_match_signed'],'Different frozen model')
        geom=Q151Geometry.from_cache(a.cache)
        tiled=module(FIXED['tiled']).TiledGeometry(geom)
        quadrature=module(FIXED['quadrature'])
        previous=module(FIXED['tables'])
        new,store=batched(tiled,p['maximum_table_mib']*2**20)
        r['tables']=store.stats
        for nt in p['angular']:
            rule=quadrature.RadialRule(geom,5,nt,32)
            q=rule.axes['shoulder'][0]
            r['rules'].append(rule.meta)
            lift=float(geom.data['lift_width'])
            s0,s1=np.searchsorted(q,[lift,.75*geom.L])
            for start,degree,side in [(0,0.,1),(2,0.,-1),(max(0,int(s0)-1),7.5,1),
                   (int(s0)+2,7.5,-1),(int(s1)//2,112.5,1),(int(s1)//2+4,112.5,-1),
                   (int(s1)-1,41.25,1),((int(s1)+len(q))//2,48.75,-1),
                   (len(q)-2,172.5,1),(len(q)-1,3.75,-1)]:
                d=compare(q[start:start+2],rule.u,degree,side,tiled,new,previous)
                r['checks'].append(dict(first=start,**d))
                flush()
        r['complete']=True
        r['all_sampled_bytes_equal']=all(row['bitwise'] for row in r['checks'])
        flush()


def run(a):
    p=json.loads(a.plan.read_bytes())
    ref=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    need(local(ref)==a.plan.resolve() and p['entry']==[str(HERE.relative_to(BASE)),sha256(HERE.read_bytes()).hexdigest()]
         and p['fixed']==FIXED and p['case']==os.environ['CASE']==CASE and
         p['angular']==[1024,2048,4096] and p['maximum_table_mib']==384,'Different test')
    a.out.mkdir(exist_ok=True,parents=True)
    r=dict(request=ref,entry=p['entry'],run_id=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
           new_equilibria=0,new_material_integrals=0,complete=False,checks=[],rules=[],
           order=['original','current_four_tables','batched_first','batched_repeat'],
           scope='Comparison on saved source coordinates, not a mesh convergence or production speed claim.')
    def flush():
        raw=(json.dumps(r,allow_nan=False,separators=(',',':'))+'\n').encode()
        need(len(raw)<98000,'Large comparison')
        tmp=a.out/(OUT+'.partial')
        tmp.write_bytes(raw)
        tmp.replace(a.out/OUT)
    try:
        test_fields(a,p,r,flush)
    except Exception as exc:
        r.update(error=str(exc)[:600],trace=traceback.format_exc()[-2400:])
        flush()
        raise


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','out'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

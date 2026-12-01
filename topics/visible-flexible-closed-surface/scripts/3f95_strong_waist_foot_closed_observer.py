"""Restartable six-chart observer for a literal chain of f105 closed return positions."""
import argparse
from importlib import import_module
import json
import mmap
from resource import RUSAGE_SELF, getrusage
from pathlib import Path

import numpy as np

T=import_module('3f95_strong_waist_tensor_return_steps')
D=T.D


def rows(f,j,nr):
    x=np.unique(np.r_[np.linspace(0,1,nr),(np.arange(nr-1)+.37)/(nr-1),.045,.21,.81,.979])
    if j in (1,4):
        for r in (1.02,f.rb):
            v=(f.m.rf-r)/f.m.flat if j==1 else (r-1)/f.m.flat
            x=np.unique(np.r_[x,np.clip(v+np.array([-1e-5,0,1e-5]),0,1)])
    return x


def measure(z,metric):
    v=np.stack((z[1],z[2]),axis=-2)
    I=v@v.swapaxes(-1,-2)
    ia=np.linalg.inv(np.linalg.cholesky(I))
    n=np.cross(z[1],z[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
    ll,mm,nn=[np.sum(n*a,axis=-1) for a in z[3:]]
    ii=np.stack((ll,mm,mm,nn),axis=-1).reshape(I.shape)
    eig=np.linalg.eigvalsh(ia@ii@ia.swapaxes(-1,-2))
    lg=np.linalg.inv(np.linalg.cholesky(metric))
    gram=lg@I@lg.swapaxes(-1,-2)-np.eye(2)
    return np.max(abs(np.linalg.eigvalsh(gram)),axis=-1),eig


def run(f,wing,grid,folder,limit=None):
    nr,nu,nt=grid
    us=2*np.pi*(np.arange(nu)+.263)/nu
    hs=np.linspace(0,np.pi/3,nt)
    folder.mkdir(exist_ok=True)
    identity=[f.physical,f.original.metric_id,list(grid),D.C.sha(__file__)]
    terms=('gram','curvature','fixed_branch_margin','exact_curvature_budget_debt')
    records=[];new_count=0
    for j in range(6):
        x=rows(f,j,nr)
        signs={}
        for ti,h in enumerate(hs):
            name=folder/f'chart-{j}-phase-{ti:02d}.json'
            if limit is not None and new_count >= limit:
                return
            if name.exists():
                a=json.loads(name.read_text())
                if a['identity']!=identity:
                    raise ArithmeticError('different observer or actual physical chain')
                records.append(a);continue
            # Keep at most ten actual radial rows of tangent/curvature data.
            # phase-zero branch signs come from the same physical controls.
            best={}
            for start in range(0,len(x),10):
                v=x[start:start+10]
                g,_,kg=f.original.geometry(j,v,us)
                gram,eig=measure(f.six(j,v,us,h),g)
                if start not in signs:
                    eig0=eig if ti==0 else measure(f.six(j,v,us,0.),g)[1]
                    signs[start]=np.where(eig0.sum(axis=-1)>=0,1.,-1.)
                sign=signs[start]
                sr=np.where(sign>0,eig[...,0],-eig[...,1])
                for key,val in zip(terms,(gram,np.max(abs(eig),axis=-1),
                    np.where(kg>1e-10,sr,np.inf),np.where(kg>1e-10,np.maximum(0.,kg/2.7-sr),-np.inf))):
                    small=key==terms[2]
                    ix=np.unravel_index((val.argmin if small else val.argmax)(),val.shape)
                    value=float(val[ix])
                    if np.isfinite(value) and (key not in best or (value<best[key][0] if small else value>best[key][0])):
                        best[key]=[value,[j,float(v[ix[0]]),float(us[ix[1]]),float(h)]]
                if hasattr(wing.c._mmap,'madvise'):
                    wing.c._mmap.madvise(mmap.MADV_DONTNEED)
            rec=dict(identity=identity,j=j,phase=ti,values=best)
            temp=name.with_suffix('.part');temp.write_text(json.dumps(rec));temp.replace(name)
            records.append(rec)
            new_count+=1
            D.report('closed-return-chart-phase',chart=j,phase=ti,peak=best['gram'][0],
                     rss_kib=getrusage(RUSAGE_SELF).ru_maxrss)
        D.report('closed-return-chart-finished',chart=j,phases=nt,physical=f.physical)
    best={}
    for key in terms:
        vals=[a['values'][key] for a in records if key in a['values']]
        best[key]=(min if key==terms[2] else max)(vals,key=lambda z:z[0])
    D.report('complete-checkpointed-return-observer',identity=identity,values=best,
             samples=int(sum(len(rows(f,j,nr)) for j in range(6))*nu*nt),
             joins=D.C.H.H.checks(f))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('field','exterior','folder'):
        p.add_argument(key,type=Path)
    p.add_argument('--cache',type=Path)
    p.add_argument('--previous',type=Path,nargs='*',default=[])
    p.add_argument('--repair',type=Path);p.add_argument('--grid',type=int,nargs=3,default=[89,153,19])
    p.add_argument('--limit',type=int)
    a=p.parse_args()
    base=T.B.Family(a.field,a.exterior,cache=a.cache);f=base
    for path in a.previous:f=D.Family(f,path)
    if a.repair:f=import_module('3f95_strong_waist_return_curvature_repair').Family(f,a.repair)
    run(f,base.wing,a.grid,a.folder,a.limit)

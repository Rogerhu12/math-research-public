"""Authenticated R772 read-only parent, distinct R782 durable ledger and complete FD witnesses."""
import hashlib
import json
import os
import time
from pathlib import Path
import numpy as np
import scipy
from r728_closed_spinor_continuation_20261128 import PaidBook,PaidPause
from r772_original_sources_and_state import Book as OriginalBook


PARENT='ba7eb4e991453fd51410f743fd9e724fa3390cf8033de56da61c69bb7b1d88f2'
LEDGER='5fc4efb97395234f17646972533de7c5ab265bc42b84268f07f0b0d77ab86abd'
RUN='46191711478'
HEAD='b59662c6a697fbf578f8b19f87f0322616e45fb6'
BANK='s00_i000_model_'


class Original(PaidBook):
    def __init__(self,folder):
        self.hashlib=hashlib;self.root=folder
        raw=(folder/'ledger.json').read_bytes()
        if hashlib.sha256(raw).hexdigest()!=LEDGER or len(raw)!=31471:raise ValueError('Wrong R772 parent ledger.')
        self.ledger=json.loads(raw)
        if (self.ledger['fingerprint']!=PARENT or len(self.ledger['kept'])!=137 or
            not any(z['id']==RUN and z['source']==HEAD for z in self.ledger['runs'])):
            raise ValueError('The named R772 J endpoint is absent or incomplete.')
    def direct(self):
        out={}
        with (self.root/'canonical-rays.jsonl').open() as stream:
            for line in stream:
                v=json.loads(line)
                if v['fingerprint']!=PARENT or v['key'] in out:raise ValueError('Wrong old directed-science row.')
                out[v['key']]=v['value']
        if len(out)!=self.ledger['counts']['all_directed_logical_ray_units']:raise ValueError('Incomplete old ray ledger.')
        return out


class Book(OriginalBook):
    def __init__(self,req,opt,limit,elapsed,counts):
        self.hashlib,self.os,self.elapsed,self.counts=hashlib,os,elapsed,counts
        self.limit,self.reserve=limit,opt['reserve_seconds']
        tmp=Path(os.environ['RUNNER_TEMP'])
        self.parent=Original(tmp/'r782-original')
        self.root=tmp/'r782-paid';self.root.mkdir(exist_ok=True)
        self.ledger_file=self.root/'ledger.json'
        sem=dict(schema='r782-stable-circle-true-resume-v1',parent=PARENT,
                 sources=req['source_sha256'],geometry=opt,archives=req['completed_sources'],
                 runtime=[np.__version__,scipy.__version__])
        ident=hashlib.sha256(json.dumps(sem,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if self.ledger_file.is_file():
            self.ledger=json.loads(self.ledger_file.read_bytes())
            if self.ledger['fingerprint']!=ident:raise ValueError('Different R782 continuation.')
            counts.update(self.ledger['counts'])
        else:
            # Preserve every original in the read-only parent. Algebraically affected
            # model rows and observations get NEW overlay keys at their normal entry.
            inherited={k:v for k,v in self.parent.ledger['kept'].items() if not k.startswith(BANK)}
            self.ledger=dict(schema=sem['schema'],fingerprint=ident,semantic=sem,kept=inherited,retired={},
                             counts={},unit_max_seconds={},runs=[],cumulative_seconds=0.,latest_state=None,pending=None,context={})
        self.prior_seconds=self.ledger['cumulative_seconds']
        self.ledger['runs'].append(dict(id=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
                                        attempt=os.environ.get('GITHUB_RUN_ATTEMPT','1')))
        self.directed=self.parent.direct()
        path=self.root/'canonical-rays.jsonl'
        if path.exists():
            for ln in path.read_bytes().splitlines():
                v=json.loads(ln)
                if v['fingerprint']!=ident or v['key'] in self.directed:raise ValueError('Duplicate/incompatible directed row.')
                self.directed[v['key']]=v['value']
        self.directed_out=path.open('a',buffering=1)
        self.counts['all_directed_logical_ray_units']=len(self.directed)
        self.flush()
    def load(self,key):
        if (self.root/(key+'.npz')).is_file():return super().load(key)
        if key not in self.ledger['kept'] or self.ledger['kept'][key]!=self.parent.ledger['kept'].get(key):
            raise ValueError('R782 overlay missing '+key)
        return self.parent.load(key)


def revised_columns(book,grid,sp,x,opt,v,nlocal,j0,j1):
    tag=BANK+f'cols_{j0:05d}_{j1:05d}'
    old=book.parent.load(tag)
    if (old['height'],old['first'],old['stop'])!=(len(v),j0,j1):raise ValueError('Original column layout changed.')
    start=nlocal+3*len(grid.r);stop=start+4*len(grid.phi)
    oldblock=np.zeros((len(v),j1-j0))
    oldblock[old['kept_rows']]=old['values']
    J=oldblock.copy()
    changed=[]
    for j in range(j0,j1):
        if j in grid.circle.columns:
            h=2.e-24
            y=x.astype(complex);y[j]+=1j*h
            high=grid.circle.weighted(y,opt).imag/h;changed.append(j)
        else:
            high=np.zeros(stop-start)
        J[start:stop,j-j0]=high
    ix=np.flatnonzero(np.any(J!=0,axis=1))
    return dict(kept_rows=ix,values=J[ix],height=len(v),first=j0,stop=j1,
                inherited_parent=tag,replaced_64_indices=[start,stop],local_complex_columns=changed,
                original_high_vs_new_norm=float(np.linalg.norm(J[start:stop]-oldblock[start:stop])))


def check_directions(book,field,sp,x,opt,active,nlocal,v,action,image,bank):
    d=np.cos(.901*np.arange(1,sp.size+1));d/=np.linalg.norm(d)
    nr,N=len(field.r),len(field.phi);g0=nlocal+3*nr;g1=g0+4*N;g2=g1+54*N
    native=np.broadcast_to((np.arange(active.shape[1])//N)[None,:],active.shape)[active]
    groups=np.empty(len(v),np.int8);groups[:nlocal]=np.where(native<3,0,np.where(native<6,1,2))
    groups[nlocal:g0]=3;groups[g0:g1]=4;groups[g1:g2]=5;groups[g2:]=6
    names=('Gram','Cartesian_curl','cones','period','normalized_high_c_and_cphi','raw_cap_traces','projected_lengths')
    image0=book.parent.load(BANK+'unweighted_Jd') if bank==BANK else None
    def describe(obs):
        return np.r_[obs['rows'][active],obs['global_rows']]
    errors=[];reports=[]
    # Both offsets differ from R772's 2e-6 and 4e-7. Store actual vectors
    # so differences of scientific representations can be localized on any resume.
    for i,e in enumerate((1.6e-6,8.e-7)):
        pair=[]
        for sign in (-1,1):
            key=bank+f'R782_direction_{i}_{int(sign>0)}'
            def evaluate():
                obs=field.evaluate(sp,x+sign*e*d,opt,False)
                return dict(rows=describe(obs),old_high=obs['R782_old_high_rows'],
                            canonical_high=obs['R782_full_frame_stable_high_rows'],direction=d,step=e,sign=sign)
            pair.append(book.once(key,'new_direction',evaluate))
        fd=(pair[1]['rows']-pair[0]['rows'])/(2*e)
        old=(pair[1]['old_high']-pair[0]['old_high'])/(2*e)
        direct=(pair[1]['canonical_high']-pair[0]['canonical_high'])/(2*e)
        denom=max(1e-15,np.linalg.norm(image))
        err=float(np.linalg.norm(fd-image)/denom)
        reports.append(dict(step=e,whole_relative=err,paired_residuals_stored=True,
            groups_vs_whole_Jd={n:float(np.linalg.norm((fd-image)[groups==i])/denom) for i,n in enumerate(names)},
            independent_world_normal_vs_local_high_derivative=float(np.linalg.norm(direct-fd[g0:g1])/denom),
            old_tangent_vs_local_high_derivative=float(np.linalg.norm(old-fd[g0:g1])/denom),
            true_world_vs_local_high_at_perturbed_parameters=[float(np.max(abs(z['canonical_high']-z['rows'][g0:g1]))) for z in pair],
            old_style_full_FD_vs_original_Jd=(None if image0 is None else float(np.linalg.norm(
                np.r_[fd[:g0],old,fd[g1:]]-image0)/max(1e-15,np.linalg.norm(image0))))))
        errors.append(err)
    receipt=dict(reports=reports,original_threshold=opt['fd_tolerance'],
                 original_scalar_only_centered=([book.parent.load(BANK+'centered'+str(i)) for i in range(2)] if bank==BANK else None),
                 original_full_J_columns_recomputed=0 if bank==BANK else None)
    book.once(bank+'R782_verified_directions','metadata',lambda:receipt)
    if (min(errors)>opt['fd_tolerance'] or
        min(z['independent_world_normal_vs_local_high_derivative'] for z in reports)>opt['fd_tolerance']):
        raise ArithmeticError('Complete independent stable-circle direction gate remains unresolved.')
    return receipt

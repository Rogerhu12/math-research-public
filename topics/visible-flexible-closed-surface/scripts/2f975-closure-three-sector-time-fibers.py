"""Directed Cartesian jets for the added D3 or C3 physical space-time control fibers."""
import hashlib
import importlib
import importlib.util
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import tempfile

import numpy as np

src=Path(__file__).with_name('2f975-closure-three-sector-physical-jets.py')
spec=importlib.util.spec_from_file_location('physical_jets',src);J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
A=J.A;F,C,T,S,I=A.F,A.C,A.T,A.S,A.I


def trig_at(angle,cos):
    if cos:angle+=Q(1,2)
    q=angle%2;sign=1 if q<=1 else -1
    if q>1:q-=1
    q=min(q,1-q)
    return sign*S.D.small_trig(C.rat(q)*S.D.PI)


def time_weights(l,r,kind):
    def trig(q,cos):
        center=q*(l+r)/2;pad=C.rat(q*(r-l)/2)*S.D.PI
        return trig_at(center,cos)+I(-pad.h,pad.h)
    out=[I(1),trig(1,True)]
    if kind=='c3-five':out.extend([trig(1,False),trig(2,True),trig(2,False)])
    return out


def pack(even,odd,indices,m,n):
    """Exact signed copies into native world cosine and sine coefficient blocks."""
    ans=np.zeros((len(indices),2*m+1,3));a=np.flatnonzero(indices)
    ans[a,0,2]=even[:,0]
    for k in range(1,m+1):
        if k%3==0:
            ans[a,k,2]=even[:,k]
            if odd is not None:ans[a,m+k,2]=-odd[:,k-1]
        else:
            sign=1 if k%3==1 else -1
            ans[a,k,0]=even[:,k];ans[a,m+k,1]=sign*even[:,k]
            if odd is not None:
                ans[a,m+k,0]=-odd[:,k-1];ans[a,k,1]=sign*odd[:,k-1]
    if ans.shape[0]!=n+1:raise ValueError('equator multiplicity three expected')
    return ans


class Fibers:
    def __init__(self,native,metric,overlay,packet,kind,arc):
        modules={'d3-two':'2026-12-02-2f975-fixed-three-sector-spacetime-steps','c3-two':'2026-12-02-2f975-fixed-c3-two-angular-phases',
                 'c3-five':'2026-12-02-2f975-fixed-c3-five-time-columns'}
        mod=importlib.import_module(modules[kind])
        self.kind=kind
        with np.load(packet,allow_pickle=False) as z:
            n=int(z['spans']);m=int(z['degree']);raw=z['c']
            seed=importlib.import_module('2026-12-02-2f975-fixed-three-developable-rim-sectors').Family(native,metric,overlay,float(z['k']))
            family=mod.Family(seed,n,m,raw)
            if family.physical!=str(z['physical']) or family.metric_id!=str(z['metric']):raise ValueError('foreign tensor receipt')
            if seed.physical!='e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5':raise ValueError('foreign seed')
            self.physical=family.physical;self.metric=family.metric_id;self.archive=hashlib.sha256(Path(packet).read_bytes()).hexdigest()
            ix=family.ix;nt=5 if kind=='c3-five' else 2
            data=raw if nt==5 else np.stack(np.split(raw,2,axis=1))
            if data.shape!=(nt,int(ix.sum()),m+1 if kind=='d3-two' else 2*m+1):raise ValueError('wrong fiber shape')
            self.coeff=[]
            with np.load(native,allow_pickle=False) as parent:roots=parent['roots'];eps=parent['eps']
            T.Arc=lru_cache(maxsize=1)(T.Arc)
            with tempfile.TemporaryDirectory() as d:
                for i,row in enumerate(data):
                    xyz=pack(row[:,:m+1],None if kind=='d3-two' else row[:,m+1:],ix,m,n)
                    p=Path(d)/f'fiber-{i}.npz';np.savez(p,c=xyz.reshape(-1,3),spans=n,ks=np.arange(1,m+1),equator_multiplicity=3,roots=roots,eps=eps)
                    co=T.Coeff(p,arc);C.exact_at(co.arc);self.coeff.append(co)
        self.ks=np.arange(1,m+1)
        self.parent=seed
        self.model=family
    def radial(self,sub,ph,side,flat):
        return [c.params(sub,ph,side,flat) for c in self.coeff]
    def add(self,physical,radial,table,left,right):
        # The time-dependent corrective XYZ is rotated by h in the physical
        # evaluator. Its components in the frame at theta+h are thus exactly
        # the native theta-frame jets, with no additional spatial derivative.
        times=[time_weights(l,r,self.kind) for l,r in zip(left,right)]
        weights=[I(np.array([a[k].l for a in times])[None,None,:],np.array([a[k].h for a in times])[None,None,:])
                 for k in range(len(radial))]
        out=[[q for q in a] for a in physical]
        for coeff,w in zip(radial,weights):
            y=T.jets(coeff,table)
            for i,v in enumerate(y):
                for a,z in enumerate(v):out[i][a]=out[i][a]+J.add_time_axis(z)*w
        return out

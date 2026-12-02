"""Validate whole-time geometry, chirality and the four elliptic circles for an actual Bernstein trajectory."""
import argparse
from contextlib import redirect_stdout
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib
import io
import json
import math
from pathlib import Path
import sys
import tempfile

import numpy as np


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('scripts','native','reference','original','overlay','release','warp','out'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--arc',type=int,default=2560);ap.add_argument('--angles',type=int,default=6144)
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    jj=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof')
    G=importlib.import_module('2026-12-02-2f975-fixed-r436-global-geometry-transfer')
    try:base=importlib.import_module('r476_chiral_certificate')
    except ModuleNotFoundError:base=importlib.import_module('fdae-r476-chiral-certificate')
    TT=jj.T;II=jj.I
    with np.load(a.release,allow_pickle=False) as d:
        if str(d['time_coordinate'])!='Bernstein-i_d(t), h=pi*t/3 on [0,1]' or not bool(d['cyclic_threefold']):raise ValueError('foreign temporal trajectory')
        time=d['temporal'];nt=len(time);m=len(d['ks']);n=int(d['spans']);mu=int(d['equator_multiplicity'])
        if nt<2 or not np.isfinite(time).all() or not np.array_equal(d['ks'],np.arange(1,m+1)):raise ValueError('missing native time/space controls')
        pr={k:d[k] for k in d.files if k not in ('temporal','time_coordinate')}
    dat=time.reshape(nt,n+mu-2,2*m+1,3);lo=np.pad(dat.min(axis=0),((3,3),(0,0),(0,0)));hi=np.pad(dat.max(axis=0),((3,3),(0,0),(0,0)))
    actual=hashlib.sha256(time.tobytes()).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        first=Path(tmp)/'first.npz';rout=Path(tmp)/'common.json';pr['c']=time[0];np.savez(first,**pr)
        ori=jj.Local
        class TimeLocal(ori):
            @lru_cache(maxsize=None)
            def __getitem__(self,span):
                j=span+self.n if span<0 else span
                W=TT.six_weights(j,self.inv,self.n,self.mult)
                left=j+(self.mult-1 if 2*j>=self.n else 0)
                raw=[II(x,y) for x,y in zip(lo[left:left+6],hi[left:left+6],strict=True)]
                b=TT.stack([sum(TT.rat(w)*z for w,z in zip(row,raw,strict=True)) for row in W])
                d=(b[1:]-b[:-1])*(5*self.n);e=(d[1:]-d[:-1])*(4*self.n);f=(e[1:]-e[:-1])*(3*self.n)
                return [b,d,e],[TT.floorv(d),TT.floorv(e),TT.floorv(f)]
        jj.Local=lambda path,arc:TimeLocal(path,arc) if Path(path)==first else ori(path,arc)
        args=['interval_time_hull']
        for key in ('scripts','native','reference','original','overlay','warp'):args+=['--'+key,str(getattr(a,key))]
        args+=['--release',str(first),'--out',str(rout),'--arc',str(a.arc),'--angles',str(a.angles)]
        argv=sys.argv
        try:
            sys.argv=args
            with redirect_stdout(io.StringIO()):base.main()
        finally:jj.Local=ori;sys.argv=argv
        rr=json.loads(rout.read_text())
    # Four circles and complex phase were enclosed with the common actual
    # Bernstein-in-time control hull. Replace the single control's magnitude
    # and k=3 positivity records by exact bounds from EVERY time coefficient.
    old,oks=G.controls(a.original);new,nks=G.controls(a.overlay)
    if oks!=nks:raise ValueError('overlay radial grids differ')
    diff=[[x-y for x,y in zip(r,s,strict=True)]for r,s in zip(new,old,strict=True)]
    ref,rk=G.controls(a.reference)
    ah,ad=G.bounds(diff,nks);rh,rd=G.bounds(ref,rk)
    knots=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(mu-1))
    arc=TT.Arc(a.arc);L=Q(float(arc.L.l))
    with np.load(a.original) as z:cap=Q(float.fromhex(json.loads(str(z['identity']))['cap_hex']))
    trim=L-2*(cap-Q('1.02'));mer=1-(rd[0]+rd[1])/L;az=Q('1.02')-rh[1]
    mat=Q(185220032082396606602181,10**24);eps=Q('.000056664')
    end=int(Q(float((TT.rat(cap-Q('1.02'))/arc.L).h))*n)
    inv=TT.inv_q([[math.comb(5,i)*Q(j,5)**i*(1-Q(j,5))**(5-i) for i in range(6)] for j in range(6)])
    bounds=[];positive=[]
    for raw in dat:
        ck=np.zeros_like(raw);ck[:,0,2]=raw[:,0,2];even=np.zeros((len(raw),m+1));odd=even.copy();even[:,0]=raw[:,0,2]
        for k in range(1,m+1):
            if k%3==0:
                even[:,k]=ck[:,k,2]=raw[:,k,2];odd[:,k]=ck[:,m+k,2]=raw[:,m+k,2]
            else:
                sig=1 if k%3==1 else -1;even[:,k]=ck[:,k,0]=raw[:,k,0];odd[:,k]=ck[:,k,1]=raw[:,k,1]
                ck[:,m+k,1]=sig*raw[:,k,0];ck[:,m+k,0]=-sig*raw[:,k,1]
        if not np.array_equal(ck,raw):raise ValueError('a native time control breaks cyclic parity')
        rows=[]
        for mode in (even,odd):
            y=[[Q(float(u)) for u in r] for r in np.pad(mode,((3,3),(0,0)))]
            if any(any(r) for i,r in enumerate(y) if knots[i]<=Q(1,2)<=knots[i+6]):raise ValueError('material anchor moved at temporal control')
            rows.append(y)
        he,de=G.bounds(rows[0],knots);ho,do=G.bounds(rows[1],knots)
        sup=sum(ah)+sum(he)+sum(ho);su=sum(k*x for row in (ah,he,ho) for k,x in enumerate(row))
        sv=sum(ad)/trim+(sum(de)+sum(do))/L
        bounds.append((sup,sv,su,(sv/mer+su/az)/(1-eps)))
        for upper in (False,True):
            for off in range(end+1):
                j=n-1-off if upper else off;start=j+(mu-1 if 2*j>=n else 0)
                z=[r[3] for r in rows[0][start:start+6]]
                bc=[sum(w*x for w,x in zip(l,z,strict=True)) for l in TT.six_weights(j,inv,n,mu)]
                if upper:bc.reverse()
                if min(bc)<0 or max(bc)<=0 or (off>0 and bc[0]<=0) or bc[-1]<=0:raise ValueError(('lost shoulder positivity',off))
                positive.append(bc[-1])
    sup,sv,su,lip=map(max,zip(*bounds))
    diam=Q('3.69317385')+2*sup;witness=Q('.16')-2*sup
    if not (2*lip<1 and 2*sup<Q('.370') and mat/diam>Q(1,20) and witness>0):raise ValueError('uniform embedding or visibility test')
    out=dict(archive=hashlib.sha256(a.release.read_bytes()).hexdigest(),temporal=actual,temporal_degree=nt-1,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             metric=rr['reference'],warp=rr['warp'],arc=a.arc,angles=a.angles,curved=rr['curved'],flat=rr['flat'],chirality=rr['chirality'],
             positive_bernstein_ends=str(min(positive)),geometry={k:str(v) for k,v in dict(sup=sup,sv=sv,su=su,intrinsic=lip,diameter=diam,
                         material_over_D=mat/diam,image_test=witness).items()})
    a.out.write_text(json.dumps(out)+'\n');print(json.dumps(dict(temporal=actual,geometry={k:float(Q(x)) for k,x in out['geometry'].items()},
                      curved=rr['curved'],flat=rr['flat'],chirality=rr['chirality'])),flush=True)


if __name__=='__main__':main()

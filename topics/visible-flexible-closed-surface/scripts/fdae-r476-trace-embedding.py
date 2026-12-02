"""Verify whole-time embedding, visibility, preserved witness controls and nonplanar shoulders of an actual Bernstein trajectory."""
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
    TT=jj.T;II=jj.I
    with np.load(a.release,allow_pickle=False) as d:
        if str(d['time_coordinate'])!='Bernstein-i_d(t), h=pi*t/3 on [0,1]' or not bool(d['cyclic_threefold']):raise ValueError('foreign temporal trajectory')
        time=d['temporal'];nt=len(time);m=len(d['ks']);n=int(d['spans']);mu=int(d['equator_multiplicity'])
        if nt<2 or not np.isfinite(time).all() or not np.array_equal(d['ks'],np.arange(1,m+1)):raise ValueError('missing native time/space controls')
        pr={k:d[k] for k in d.files if k not in ('temporal','time_coordinate')}
    dat=time.reshape(nt,n+mu-2,2*m+1,3)
    actual=hashlib.sha256(time.tobytes()).hexdigest()
    def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
    if sha(a.native)!='257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f' or sha(a.original)!='b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8' or sha(a.reference)!='275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5':
        raise ValueError('different R436 physical packet')
    with np.load(a.original) as z,np.load(a.overlay) as y:
        for k in ('spans','ks','eps','roots','equator_multiplicity','physical','identity','remap'):
            if not np.array_equal(z[k],y[k]):raise ValueError(('different physical charts',k))
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
    family=ax.CurvedFamily(a.native,a.reference,a.overlay)
    with np.load(a.warp) as z:wid=hashlib.sha256(z['coeff'].tobytes()).hexdigest()
    if wid!='53cce18eeebe74a0609b5fee7611797f3312dce5073e590ffa03a3d797b4c3de' or str(pr['warp'])!=wid or str(pr['metric'])!=family.metric_id or str(pr['overlay'])!=family.field_id:raise ValueError('wrong metric, overlay, or marking')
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
    bounds=[];positive=[];trace_derivatives=[Q(0),Q(0)]
    # Extract the same material-coordinate jets from BOTH adjoining quintic
    # Bezier cells at the multiplicity-three equator. Check every actual
    # temporal/Fourier scalar, allowing transverse derivatives to be nonzero.
    j=n//2
    wl=TT.six_weights(j-1,inv,n,mu);wr=TT.six_weights(j,inv,n,mu)
    ends=[]
    for W,left,side in [(wl,j-1,False),(wr,j+mu-1,True)]:
        vals=(W[0],W[1],W[2]) if side else (W[-1],W[-2],W[-3])
        value,near,far=vals;s=1 if side else -1
        first=[s*5*n*(y-x) for x,y in zip(value,near,strict=True)]
        second=[20*n*n*(z-2*y+x) for x,y,z in zip(value,near,far,strict=True)]
        ends.append((left,(value,first,second)))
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
            extracted=[]
            for left,ws in ends:
                extracted.append([[sum(w*y[left+i][k] for i,w in enumerate(vec) if w) for k in range(m+1)] for vec in ws])
            if extracted[0]!=extracted[1] or any(extracted[0][0]):raise ValueError('left/right C2 jet or exact equatorial position trace')
            for i in (0,1):trace_derivatives[i]=max(trace_derivatives[i],max(map(abs,extracted[0][i+1])))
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
             metric=family.metric_id,warp=wid,arc=a.arc,equator_max_first_second_q=list(map(str,trace_derivatives)),
             positive_bernstein_ends=str(min(positive)),geometry={k:str(v) for k,v in dict(sup=sup,sv=sv,su=su,intrinsic=lip,diameter=diam,
                         material_over_D=mat/diam,image_test=witness).items()})
    a.out.write_text(json.dumps(out)+'\n');print(json.dumps(dict(temporal=actual,geometry={k:float(Q(x)) for k,x in out['geometry'].items()})),flush=True)


if __name__=='__main__':main()

"""Directed angular cells in u=xi-delta, for continuing a physical curvature frontier."""
import argparse
from functools import lru_cache
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import tempfile

import numpy as np

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

R=module('3f95_short_waist_rolled_child_radius')
G,V=R.G,R.V
E=V.E
I=E.I
LEGACY='077d7cac8958fafadd00585bd78ddb0cdb3b5b9d601cbefe1348aeeb8008bddd'

def trig(n,j,k,delta):
    angle=int(k)*delta
    assert np.max(E.sup(angle))<1.57
    sd,cd=E.S.D.small_trig(angle),E.S.D.small_trig(angle,True)
    mid_c,mid_s=(E.trig(n,j,int(k),cos=t,width=False) for t in (True,False))
    half=int(k)*E.PI/n
    return E.unit(E.wide(mid_c*cd+mid_s*sd,half)),E.unit(E.wide(mid_s*cd-mid_c*sd,half))

def harmonics(n,ks):
    _,_,_,delta,cu,su=E.analytic(n)
    modes=[(int(k),*trig(n,np.arange(n),k,delta)) for k in ks]
    mats=[]
    for d in range(3):
        cs=[];sn=[]
        for k,c,s in modes:
            a,b=((c,s),(-s,c),(-c,-s))[d]
            cs.append(k**d*a);sn.append(k**d*b)
        mats.append(V.T.stack([I(np.full(n,int(d==0)))]+cs+sn))
    return cu,su,mats

def edges(path,n):
    assert G.sha(path)==E.expected
    with np.load(path,allow_pickle=False) as f:c=f['coeff']
    assert c.shape==(97,3,109,3) and not np.any(c[0]) and np.isfinite(c).all()
    gamma,e,A,delta,cu,su=E.analytic(n)
    j=np.arange(n);m=c[-1]
    sums=[[[I(0) for v in range(3)] for d in range(3)] for a in range(3)]
    for k in range(109):
        C,S=trig(n,j,k,delta)
        for a in range(3):
            for v in range(3):
                re,im=m[a,k,v].real,m[a,k,v].imag
                if re==im==0:continue
                for d,(r,i) in enumerate(((re,im),(-im,re),(-re,-im))):
                    sums[a][d][v]=sums[a][d][v]+((1 if k==0 else 2)*k**d)*(I(r)*C-I(i)*S)
    left=[gamma,e,A]
    right=[]
    dr=E.rat(E.rb-E.r0)
    for a in range(3):
        layer=[]
        for d in range(3):
            corr=E.tolocal(sums[a][d],cu,su)
            native=(V.U.add(gamma[d],V.U.add(V.U.scales(dr,e[d]),V.U.scales(dr.square()/2,A[d]))),V.U.add(e[d],V.U.scales(dr,A[d])),A[d])[a]
            layer.append(V.U.add(native,corr))
        right.append(layer)
    C,S=trig(n,j,3,delta)
    f=E.S.flat(E.rat((E.rb-E.r0)*10))[9:]
    for a in range(3):
        z=E.rat(E.S.eps*10**a)*f[a]
        old=[z*(E.rat(Q(-707,1000))+E.rat(Q(1,40))*C),-z*E.rat(Q(3,40))*S,-z*E.rat(Q(9,40))*C]
        for d in range(3):
            left[a][d][2]=-left[a][d][2]
            right[a][d][2]=-right[a][d][2]-old[d]
    return left,right,C,S

def main(o):
    assert G.sha(R.__file__)==LEGACY
    sha=G.sha(__file__)
    prev=json.loads(o.prior.read_text())
    assert G.sha(o.prior)==o.expected and prev['consumer'] in (LEGACY,sha)
    prev_id=prev['consumer']
    assert prev['budget']['source']==prev_id and prev['identity']['sources'][1]==prev_id
    assert not prev['complete'] and prev['total_width']=='13/5'
    # Existing paid leaves keep their own proofs. The physical field and its
    # parameters stay identical. Only the evaluator of the remaining leaves changes.
    binding=G.sha(o.prior)
    prev['budget']['source']=prev['consumer']=prev['identity']['sources'][1]=sha
    if prev_id==sha:assert prev['signed_phase_source']==sha
    R.__file__=__file__
    G.angles=harmonics;E.read_edges=edges
    E.analytic=lru_cache(maxsize=1)(E.analytic)
    with tempfile.TemporaryDirectory() as td:
        proxy=Path(td)/'inherit.json'
        proxy.write_text(json.dumps(prev)+'\n');o.prior=proxy;o.mode='front'
        R.run(o)
    out=json.loads(o.out.read_text())
    out.update(parent_receipt=binding,parent_evaluator=prev_id,signed_phase_source=sha)
    o.out.write_text(json.dumps(out)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('seed','field','size','prior','out'):p.add_argument(k,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',required=True,type=int)
    p.add_argument('--arc',type=int,default=32768)
    main(p.parse_args())

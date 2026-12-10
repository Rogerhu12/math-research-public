"""Insert both P6 meridian point evaluations *before* eliminating their bubbles."""
import argparse
import contextlib
import io
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r634_independent_terminal_directions as independent
from r623_ordered_turn_material_reactions import basis,original_inputs,segment,TURN,radial_file

old=independent.old
K=independent.K
P=independent.P
N=old.N

class LocalRows:
    def __init__(self,e,side,wing,l,r):
        self.e=e
        lo,hi=map(F,TURN[wing])
        l,r=map(F,(l,r))
        assert l<lo<=hi<r and r-l>F('1e-7')
        phi=basis(l,(lo+hi)/2,r)
        step=1<<62
        a=F(3260954456333195553,step)
        b=a+F(1,step)
        assert a*a<F(1,2)<b*b
        sign=(-1 if not wing else -side)
        self.val=[]
        for v in phi:
            pair=tuple(map(float,(sign*v/2,sign*v*(a+b)/4)))
            assert abs(F(pair[0])-sign*v/2)<F(1,2**52)
            assert max(abs(F(pair[1])-sign*v*z/2) for z in (a,b))<F(1,2**52)
            self.val.append(pair)
        self.wing=wing
        print('P6_ROOT',wing,'width',float(r-l),'bracket',float(hi-lo),
              'polynomialTracePrice',float(3*(hi-lo)/np.sqrt(float(r-l))),flush=True)

    def __getitem__(self,key):
        e,i=key
        assert e==self.e
        z=np.zeros((N,P))
        j=np.arange(N)
        z[j,self.wing*K+j]=self.val[i][1]
        z[0,self.wing*K]=self.val[i][0]
        return z

def side_run(root,side,out):
    options=original_inputs(root/'material',side)
    rd=radial_file(options['radial'])
    nodes=np.r_[rd[:,0],rd[-1,1]]
    buf=io.BytesIO();np.save(buf,nodes,allow_pickle=False)
    assert old.hashlib.sha256(buf.getvalue()).hexdigest()==old.MESH_SHA
    ordinary=old.install
    def insert(state,which,rot,check,where):
        e,b=state[:2]
        assert which==side and np.array_equal(rot,independent.second(None))
        if e not in old.ROOTS or b!=e+1:return ordinary(state,which,rot,check,where)
        wing=old.ROOTS.index(e)
        src=SimpleNamespace(scale=1.,sha=[check],cols=P,
                body=LocalRows(e,side,wing,nodes[e],nodes[b]))
        o=SimpleNamespace(**options,which=side,scale=6,slices=5,first=e,end=b,
                          source_arrays=None,out=where)
        with contextlib.redirect_stdout(io.StringIO()) as log:
            segment(o,source=src)
        for line in log.getvalue().splitlines():
            if line.startswith('completed'):print(line,flush=True)
        return where
    old.install=insert
    try:old.side_run(root,side,out)
    finally:old.install=ordinary

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['side','join'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int,choices=[-1,1])
    z=p.parse_args()
    if z.action=='side':side_run(z.root,z.side,z.out)
    else:independent.joint(z.root,z.out)

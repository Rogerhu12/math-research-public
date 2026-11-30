"""Continue the exact physical geometry frontier, selecting only its requested angular cells."""
from pathlib import Path
import argparse
import importlib.util
import json
import tempfile
import numpy as np

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

X=module('3f95_short_waist_rolled_signed_phase')
Arc=module('3f95_short_waist_rolled_exact_arc_cells')
G,E,V,I,Q,trig=X.G,X.E,X.V,X.I,X.Q,X.trig
Arc.G,Arc.S,Arc.I,Arc.rat=G,V.S,I,V.rat
signed=G.sha(X.__file__)
assert signed=='41b5356cf2302978c241000c1b948273ee2556b2a7ea39a251ea3fab6a9aa0fe'
assert G.sha(Arc.__file__)=='60f3ed3eb32a2e8cd1c415e1d6bcab1b41122ab4fdfcf79ca10fb89e51f436f7'

class Indexed:
    def __init__(self,x,lookup):
        self.x=x;self.lookup=lookup
    def __getitem__(self,key):
        if isinstance(key,tuple):
            other,ids=key
            idx=self.lookup[ids];assert np.all(idx>=0)
            return self.x[other,idx]
        idx=self.lookup[key];assert np.all(idx>=0)
        return self.x[idx]

def select(x,ids):
    if isinstance(x,list):return [select(v,ids) for v in x]
    return x[ids] if np.ndim(x.l) else x

def indexed(x,lookup):
    if isinstance(x,list):return [indexed(v,lookup) for v in x]
    if np.ndim(x.l):return Indexed(x,lookup)
    return Indexed(I(np.broadcast_to(x.l,(np.sum(lookup>=0),)),np.broadcast_to(x.h,(np.sum(lookup>=0),))),lookup)

def harmonics(n,ks,ids,lookup):
    _,_,_,delta,cu,su=E.analytic(n)
    delta=delta[ids]
    modes=[(int(k),*trig(n,ids,k,delta)) for k in ks]
    mats=[]
    for d in range(3):
        cs=[];sn=[]
        for k,c,s in modes:
            a,b=((c,s),(-s,c),(-c,-s))[d]
            cs.append(k**d*a);sn.append(k**d*b)
        mats.append(V.T.stack([I(np.full(len(ids),int(d==0)))]+cs+sn))
    return indexed(cu[ids],lookup),indexed(su[ids],lookup),indexed(mats,lookup)

def edges(path,n,ids,lookup):
    assert G.sha(path)==E.expected
    with np.load(path,allow_pickle=False) as f:c=f['coeff']
    assert c.shape==(97,3,109,3) and not np.any(c[0]) and np.isfinite(c).all()
    gamma,e,A,delta,cu,su=E.analytic(n)
    gamma,e,A=select(gamma,ids),select(e,ids),select(A,ids)
    delta,cu,su=delta[ids],cu[ids],su[ids]
    j=ids;m=c[-1]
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
    return tuple(indexed(v,lookup) for v in (left,right,C,S))


def run(o):
    own=G.sha(__file__);parent=G.sha(o.prior)
    assert parent==o.expected
    history=json.loads(o.prior.read_text())
    prev=history['consumer']
    assert prev in (signed,own) and history['signed_phase_source']==prev
    assert history['budget']['source']==history['identity']['sources'][1]==prev
    assert not history['complete']
    ratio,rem=divmod(o.angles,history['ang'])
    assert ratio>=1 and rem==0
    needed=np.zeros(o.angles,dtype=bool)
    for _,_,_,ranges in history['angular_frontier']:
        for lo,hi in ranges:needed[lo*ratio:hi*ratio]=True
    ids=np.flatnonzero(needed)
    lookup=np.full(o.angles,-1,dtype=int);lookup[ids]=np.arange(len(ids))
    print('active_angles',len(ids),'of',o.angles,flush=True)
    X.harmonics=lambda n,ks:harmonics(n,ks,ids,lookup)
    X.edges=lambda path,n:edges(path,n,ids,lookup)
    G.NativeArc=Arc.Arc
    X.__file__=__file__
    history['consumer']=history['signed_phase_source']=history['budget']['source']=history['identity']['sources'][1]=own
    with tempfile.TemporaryDirectory() as td:
        proxy=Path(td)/'exact-prior.json'
        proxy.write_text(json.dumps(history)+'\n')
        o.prior=proxy;o.expected=G.sha(proxy)
        X.main(o)
    result=json.loads(o.out.read_text())
    result.update(parent_receipt=parent,parent_evaluator=prev,angle_count=len(ids),arc_source=G.sha(Arc.__file__))
    o.out.write_text(json.dumps(result)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','size','prior','out'):p.add_argument(name,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',required=True,type=int);p.add_argument('--arc',type=int,default=32768)
    run(p.parse_args())

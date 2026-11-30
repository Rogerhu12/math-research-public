"""Keep the signs of each matrix entry through the full spacetime Bernstein bound."""
import argparse
import inspect
import json
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
U=load('3f95_strong_unequal_packet_child_gram')
S=load('3f95_strong_unequal_packet_sixth')
def native_errors():
    n=U.N.native();a=n['a1'];t=U.N.T
    v=[n['dx'],a*n['y1'],a*(n['z1']-n['amax']*t*U.N.W*n['m1'])]
    w=[n['dy'],n['b']+t*t/2,n['b']*t+t**3/6]
    return v,w,min(1,(1-n['dx'])**2)-n['dx']*n['dy']

def transform(src):
    def edit(a,b):
        nonlocal src
        if src.count(a)!=1:raise ValueError(('source hook',a))
        src=src.replace(a,b)
    l=src.index("    source=HERE/'3f95_strong_eight_fourth_order_remainder.cjs'")
    h=src.index('    upper=',l)
    prepare=src[l:h]
    part=prepare[prepare.index('    d=Q('):]
    # Keep this hook for the exact-material rebind performed by the enclosing consumer.
    prepare="    source=HERE/'3f95_strong_eight_fourth_order_remainder.cjs'\n    fourth=SIXTH()\n"+part
    src=src[:l]+src[h:]
    edit('    for i in range(0,len(xs),13):',prepare+
         "    re,rf,rg=[np.nextafter(float(j),np.inf) for j in r]\n    for i in range(0,len(xs),13):")
    edit('maxrad[ii]+=bd','maxrad[ii]=np.nextafter(maxrad[ii]+bd,np.inf)')
    edit('a0,bb,d0=np.moveaxis(B,-1,0);v=(abs(a0+d0)+np.hypot(a0-d0,2*bb))/2',"""a0,bb,d0=np.moveaxis(B,-1,0)
            g2=2*(abs(bb)+rf)
            pos=(a0+d0+re+rg+np.hypot(a0-d0+re-rg,g2))/2
            neg=(-a0-d0+re+rg+np.hypot(-a0+d0+re-rg,g2))/2
            v=np.maximum(pos,neg)""")
    edit('((Q.from_float(peak)+discrete)/factor+max(r[0]+r[1],r[1]+r[2]))/lo','(Q.from_float(peak)+discrete)/(factor*lo)')
    return src

def run(o):
    U.G.extras=native_errors
    body=inspect.getsource(U.run)
    old='source=inspect.getsource(G.proof)'
    if body.count(old)!=1:raise ValueError('enclosing proof')
    body=body.replace(old,'source=transform(inspect.getsource(G.proof))')
    old='ns=dict(vars(G),ENDPOINT=N.END,FLAT=N.FL)'
    if body.count(old)!=1:raise ValueError('absolute-majorant binding')
    body=body.replace(old,'ns=dict(vars(G),ENDPOINT=N.END,FLAT=N.FL,SIXTH=SIXTH)')
    ns=dict(vars(U),transform=transform,SIXTH=S.reduced)
    exec(compile(body,str(__file__),'exec'),ns)
    return dict(ns['run'](o),signed_consumer=U.N.J.filehash(__file__),sixth_source=U.N.J.filehash(S.__file__))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+')
    p.add_argument('--sub',type=int,default=1);p.add_argument('--phase',type=int,default=128)
    print(json.dumps(run(p.parse_args())),flush=True)

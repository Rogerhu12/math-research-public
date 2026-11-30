"""Cover literal near-even child controls on both sides without modifying their bytes."""
import argparse,inspect,json,importlib.util
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
HERE=Path(__file__).resolve().parent
def module(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
G=module('3f95_strong_eight_child_correlated_gram');B=module('3f95_strong_eight_child_closed_geometry')
def explicit(fields):
    doc=inspect.getsource(G.inputs)
    shape='not np.array_equal(c,c[:,::-1]*[1.,-1.,1.]) or '
    if doc.count(shape)!=1:raise ValueError('physical loader')
    n=dict(vars(G));exec(compile(doc.replace(shape,''),str(__file__),'exec'),n)
    ids,Fs=n['inputs'](fields);eps=Q(0);checked=0
    for c,m,tx,ty in Fs:
        ref=c[:,::-1]*[1.,-1.,1.];where=np.argwhere(c!=ref);checked+=len(where)
        gap=max((abs(Q.from_float(float(c[tuple(k)]))-Q.from_float(float(ref[tuple(k)]))) for k in where),default=Q(0))
        h=min(b-a for t in (tx,ty) for a,b in zip(t,t[1:]) if b>a)
        # Each five-degree derivative is an exact positive blend of scaled adjacent control differences.
        eps+=60*(2*m+1)*gap/h
    return ids,Fs,eps,checked
def run(o):
    ids,fs,eps,checked=explicit(o.files);B.G.inputs=G.inputs=lambda f:(ids,fs)
    if o.geometry:
        return dict(B.proof(o.files),parity_differing_controls=checked)
    r=G.proof(o);rad=Q(r['whole_upper'],r['units']);oldv,oldu,lo=G.extras()
    # For the positive field each physical column has norm <=1+native extras+literal first derivatives. Together the full Jacobian has norm <3.
    db=r['derivative_bounds']
    if 1+sum(oldv)+Q('.01')+sum(map(Q.from_float,db[0]))>=Q('1.3') or 1+sum(oldu)+Q('.05')+sum(map(Q.from_float,db[1]))>=Q('1.3'):raise ValueError('column bound')
    rad+=(6*eps+eps**2)/lo
    return dict(r,whole_upper=G.I(rad).h,approx=float(rad),parity_derivative_upper=float(eps),parity_differing_controls=checked)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--sub',type=int,default=1);p.add_argument('--phase',type=int,default=64);p.add_argument('--geometry',action='store_true');print(json.dumps(run(p.parse_args())),flush=True)

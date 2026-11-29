"""All quintic second derivative and material-polar Hessian bounds for the nonlinear increments."""
import importlib.util
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('2ecf-prufer-macro-harmonic-certificate.py');sp=importlib.util.spec_from_file_location('cert',p);c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c)

def coefficient_bounds(data,coeff):
    raw=json.loads(Path(data).read_text());m=raw['fundamental'];R=np.asarray(raw['rows'])[:,3]
    assert m==3 and raw['slope']==.000055
    z=np.load(coeff);v=z['delta'];d=z['derivative'];dd=z['second']
    h=c.sub(c.exact(R[1:,None,None]),c.exact(R[:-1,None,None]));h2=c.mul(h,h)
    # Difference and derivative first, avoiding cancellation of the common offset v_l.
    diff=c.sub(c.exact(v[1:]),c.exact(v[:-1]))
    ht0,ht1=c.div(c.mul(h,c.exact(d[:-1])),c.exact(5)),c.div(c.mul(h,c.exact(d[1:])),c.exact(5))
    at0,at1=c.div(c.mul(h2,c.exact(dd[:-1])),c.exact(20)),c.div(c.mul(h2,c.exact(dd[1:])),c.exact(20))
    zero=np.zeros(v[:-1].shape);B=[c.exact(zero),ht0,c.add(c.mul(c.exact(2),ht0),at0),
        c.add(c.sub(diff,c.mul(c.exact(2),ht1)),at1),c.sub(diff,ht1),diff]
    D=[c.div(c.mul(c.exact(5),c.sub(b,a)),h) for a,b in zip(B,B[1:])]
    DD=[c.div(c.mul(c.exact(4),c.sub(b,a)),h) for a,b in zip(D,D[1:])]
    top=lambda X: np.maximum.reduce([np.max(np.maximum(abs(l),abs(r)),axis=0) for l,r in X])
    p0=top([c.add(x,c.exact(v[:-1])) for x in B]);p1=top(D);p2=top(DD)
    exact=lambda x:[Q.from_float(float(t)) for t in x]
    rr=[sum(exact(row)) for row in p2]
    md=[m*j for j in range(v.shape[2])]
    def tangential(x):
        a,b,c0=[exact(row) for row in x]
        return [sum(k*y+z for k,y,z in zip(md,a,b)),sum(y+k*z for k,y,z in zip(md,a,b)),sum(k*y for k,y in zip(md,c0))]
    def angular2(x):
        a,b,c0=[exact(row) for row in x]
        return [sum((k*k+1)*y+2*k*z for k,y,z in zip(md,a,b)),sum((k*k+1)*z+2*k*y for k,y,z in zip(md,a,b)),sum(k*k*y for k,y in zip(md,c0))]
    r0=Q('.838');q0=tangential(p0);q1=tangential(p1);q2=angular2(p0)
    ru=[a/r0+b/r0**2 for a,b in zip(q1,q0)]
    uu=[a/r0**2+sum(exact(row))/r0 for a,row in zip(q2,p1)]
    out=[[float(y) for y in x] for x in (rr,ru,uu)]
    # Compare against strict fixed rational budgets in normalized material Cartesian coordinates.
    limits=[[Q('1e-8'),Q('1e-8'),Q('.03')],[Q('1e-8'),Q('1e-8'),Q('1e-7')],[Q('1e-8'),Q('1e-8'),Q('1e-7')]]
    return dict(display=out,pass_budget=all(y<b for X,L in zip((rr,ru,uu),limits) for y,b in zip(X,L)))

if __name__=='__main__': print(json.dumps(coefficient_bounds(sys.argv[1],sys.argv[2]),indent=2))

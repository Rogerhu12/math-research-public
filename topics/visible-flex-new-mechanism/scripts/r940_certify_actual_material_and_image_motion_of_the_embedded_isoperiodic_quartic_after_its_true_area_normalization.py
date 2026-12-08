"""Certify endpoint motion after the unknown, rigorously bounded affine period correction."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import marks

def q(x):
    return F(float(x))

def upper_sqrt(a):
    scale=2**72
    return F(isqrt((a.numerator*scale**2)//a.denominator)+1,scale)

def lower_sqrt(a):
    return 1/upper_sqrt(1/a) if a else F(0)

def as_rational(x):
    return [q(v) for v in x]

def mob(x,b):
    nn=sum(y*y for y in x)
    d=1-2*sum(u*v for u,v in zip(x,b))+nn*sum(v*v for v in b)
    if d<=0:raise ArithmeticError('ambient map pole')
    return [(u-nn*v)/d for u,v in zip(x,b)]

def endpoint_world(k,z,W,L,b,shift):
    xx=[x+y for x,y in zip(z,shift)]
    x=marks.exact_at(W[k],xx)
    x=[sum(x[j]*L[i][j] for j in range(3)) for i in range(3)]
    return mob(x,b)

def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    am={}
    for f in root.glob('all-area-controls-*.txt'):
        for ln in f.read_text().splitlines():
            x=ln.split();i=int(x[0]);assert i not in am
            am[i]=[q(t) for t in x]
    data=np.load(root/'geometry-reserved-canonical-conformal-controls.npz')
    c=data['coeff'];witnesses=json.loads((root/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    labels=np.load(root/'retained-canonical-witness-labels.npz');z=labels['labels']
    pred=np.load(root/'physical-quartic-predictor-and-intrinsic-period-data.npz')['predictors'][:,6:].reshape(-1,5,3,3)
    assert len(am)==len(c)-1 and np.array_equal(pred[0,0],np.eye(3)) and not c[0].any()
    W=np.memmap(root/'canonical-period-world-knots.bin',dtype='<f8',mode='r').reshape(-1,81,89,3)
    marks.N,marks.M=81,89
    A0lo,A0hi=am[0][7:9];Atlo,Athi=am[len(c)-2][15:17]
    assert 0<A0lo<=A0hi and 0<Atlo<=Athi
    bound=F(2603661,10**6)
    delta=upper_sqrt(F(5))*F(34791,10**9);B=upper_sqrt(sum(q(a)**2 for a in c[-1,:3]))
    beta=B*bound;eps=beta*delta/(1-beta)
    nominal_lo=lower_sqrt(A0lo/Athi);nominal_hi=upper_sqrt(A0hi/Atlo)
    true_lo=nominal_lo*(1-eps)**2/(1+delta);true_hi=nominal_hi*(1+eps)**2/(1-delta)
    scale=(nominal_lo+nominal_hi)/2
    normerr=delta*bound/((1-beta)*(1-(1+delta)*beta))
    terr=true_hi*normerr+max(abs(true_hi-scale),abs(true_lo-scale))*bound/(1-beta)
    param=data['diameter_cap'].item()
    # The earlier entire D0 certificate used a rational 2.665 cap, expanded to the reporting cap 2.66501.
    cap=F(266501,100000);assert abs(param-float(cap))<2e-12
    mats=[[as_rational(row) for row in pred[0,0]],[as_rational(row) for row in pred[-1,-1]]]
    states=[(0,mats[0],as_rational(c[0,:3]),as_rational(c[0,3:])),(-1,mats[1],as_rational(c[-1,:3]),as_rational(c[-1,3:]))]
    # True initial state uses A(0)=I, b(0)=0, scale=1. Every final material point is within terr of scale*Psi_b(L4 W).
    pos={}
    def point(state,i):
        if (state,i) not in pos:
            k,L,b,shift=states[state];r=endpoint_world(k,as_rational(z[i]),W,L,b,shift)
            pos[state,i]=r if state==0 else [v*scale for v in r]
        return pos[state,i]
    posq=marks.POS_Q
    snaperr=upper_sqrt(F(3))/(2*posq);result=[]
    for record in witnesses:
        ids=record['labels'];weights=[max(0,int(round(v*1.e8))) for v in record['weights']]
        xy=[np.array([[round(v*posq) for v in point(k,i)] for i in ids],dtype=np.int64) for k in (0,1)]
        # The exact Sylvester test is monotone in the proposed RMS lower bound.
        lo,hi=0,int(1.8*1.e5)
        while hi-lo>1:
            m=(lo+hi)//2;mins=marks.verify(*xy,weights,record['sign'],F(m,100000))
            if min(mins)>0:lo=m
            else:hi=m
        lb=F(lo,100000)-2*snaperr-terr
        result.append(dict(sign=record['sign'],rho=float(lb/cap),strict_ratio=str(lb/cap),
                            witness_labels=ids,weights=weights,positive_minors=[float(x) for x in marks.verify(*xy,weights,record['sign'],F(lo,100000))]))
    raw=labels['terminal'];ids=ConvexHull(raw).vertices
    d=squareform(pdist(raw[ids]));i,j=map(int,ids[list(np.unravel_index(d.argmax(),d.shape))])
    a,b=point(1,i),point(1,j)
    mindiam=lower_sqrt(sum((u-v)**2 for u,v in zip(a,b)))-2*terr
    de=(mindiam-cap)/2
    if min(r['rho'] for r in result)<=.30 or de<=0:raise ArithmeticError('motion certificate did not clear threshold')
    report=dict(initial_diameter_cap=str(cap),terminal_true_diameter_lower=str(mindiam),
                image_motion_lower=str(de),image_motion_decimal=float(de),rational_marked_terminal_pair=[i,j],
                scale=[float(true_lo),float(true_hi)],all_point_terminal_world_error=float(terr),motions=result)
    (out/'actual-corrected-physical-endpoint-motion-witnesses.json').write_text(json.dumps(report))
    print('true corrected quartic embedded physical endpoint motion',[(r['sign'],r['rho']) for r in result],
          'terminal diameter',float(mindiam),'image lower',float(de),'uniform terminal position error',float(terr),flush=True)

if __name__=='__main__':main()

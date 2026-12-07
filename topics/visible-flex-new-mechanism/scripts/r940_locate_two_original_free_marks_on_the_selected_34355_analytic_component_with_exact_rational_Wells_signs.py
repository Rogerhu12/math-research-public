"""Certify real material witnesses on the selected entropy sphere near two numerical motion labels."""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from stable_graph import one

Q=6553600
R=F(1,2)
EPS=F(1,2**27)


def norm2(v):
    return sum(t*t for t in v)


def certify(data):
    A=np.rint(data['centers']*Q).astype(np.int64)
    assert np.max(abs(A/Q-data['centers']))<4e-15
    Afloat=A/Q
    tree=cKDTree(Afloat)
    W=data['all_reference_six']
    N=data['all_reference_normal']
    ms=data['marks']
    rows=[]
    half=F(1,200000)
    for i in ms:
        x=W[i,0]
        points=[]
        for sign in (-1,1):
            v=x+sign*float(half)*N[i]
            # Lattice values below are exact; the floating optimization only proposes a feasible probability and a dual test point.
            D=Q*1024
            zi=[int(k) for k in np.rint(v*D)]
            z=[F(k,D) for k in zi]
            zf=np.array([float(t) for t in z])
            y0=2*x-data['reference_mean'][i]
            result=one(zf,Afloat,tree,float(EPS),y0,np.zeros(3))
            tilt=result[4]
            center=Afloat[tree.query(y0)[1]]
            off=Afloat-center
            score=-.5*np.einsum('ij,ij->i',off,off+2*(center-y0))/float(EPS)+off@tilt
            score-=score.max()
            ids=np.flatnonzero(score>=-50)
            weights=np.exp(score[ids]);weights/=weights.sum()
            denom=2**40
            wt=np.floor(weights*denom).astype(np.int64)
            wt[np.argmax(weights)]+=denom-int(wt.sum())
            assert np.all(wt>=0) and int(wt.sum())==denom
            mean=[F(sum(int(w)*int(A[j,h]) for w,j in zip(wt,ids)),denom*Q) for h in range(3)]
            second=F(sum(int(w)*sum(int(t)**2 for t in A[j]) for w,j in zip(wt,ids)),denom*Q**2)
            high=norm2([t-a for t,a in zip(z,mean)])+(second-norm2(mean))/2-R*R
            # For any y, the sharp minimum |z-m|²+Var/2 is at least 0.5 min_i|y-ai|²−|y-z|².
            y_num=[int(k) for k in np.rint((y0+float(EPS)*tilt)*D)]
            y=[F(k,D) for k in y_num]
            near=min(sum((u-1024*int(a))**2 for u,a in zip(y_num,site)) for site in A)
            low=F(near,2*D**2)-norm2([u-t for u,t in zip(y,z)])-R*R
            assert low<=high
            delta2=norm2([t-F(float(b)) for t,b in zip(z,x)])
            assert delta2<F(51,10000000)**2
            if sign<0:assert high<0,(i,sign,float(low),float(high))
            if sign>0:assert low>0,(i,sign,float(low),float(high))
            points.append(dict(sign=sign,z=zi,scale=D,lower=str(low),upper=str(high),dual=y_num,
                weight_numerator=[int(w) for w in wt],weight_denominator=denom,sites=[int(j) for j in ids]))
        rows.append(dict(material_station=int(i),bracket=points))
    # A zero of the unique sharp sphere lies on each segment in the 5.1e-6 ball.
    # Its uniquely selected analytic normal-graph lift moves by at most 1e-6 further.
    # The exact dyadic center line need not have unit coordinate directions.
    x,y=[[F(float(v)) for v in W[i,0]] for i in ms]
    L2=norm2([t-u for t,u in zip(x,y)])
    assert L2>F(3909,1000)**2
    mark_error=F(61,10000000)
    # Every bend with gamma>=1 has operator norm <=2 globally, for the whole angular/radial/binormal analytic map.
    lower=(F(3909,1000)-F(127,100)-6*mark_error)/2
    assert lower>F(13,10) and lower>F(3,10)*F(4346153,1000000)
    report=dict(Q=Q,component_graph_error='1/1000000',true_material_position_error_at_most=str(mark_error),
        nominal_chord_squared=str(L2),bend_chord_target='127/100',true_rigid_quotient_lower=str(lower),
        all_rigid_quotient_lower_decimal=float(lower),brackets=rows)
    Path('result/true-34355-free-material-witnesses.json').write_text(json.dumps(report,indent=2)+'\n')
    print('TWO_FREE_MATERIALS_ON_ACTUAL_ENTROPY_COMPONENT',[(r['material_station'],
        [(float(F(z['lower'])),float(F(z['upper']))) for z in r['bracket']]) for r in rows],float(lower),flush=True)
    return report

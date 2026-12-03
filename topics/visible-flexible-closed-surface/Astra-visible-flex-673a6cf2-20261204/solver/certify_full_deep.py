"""Uniform full-inner transfer using original R209 true slopes and exact spline hulls."""
from fractions import Fraction as Q
from math import comb
import argparse
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.interpolate import BSpline
from certify_deep import bernstein_pieces, boxmp, deriv, ivmp, rational_terms, restricted, up
from deep_xyz import digest, EXPECTED_G

Q0=Q(1,100000)
RC=Q(1671,10**13)
SLOPE=Q(3015,1000)
LENGTH_LO=Q(5727,100) # full lower unit-chart length exceeds 57.27
K=Q(2304076008151647,5668530730983664)
R=Q(float(.295))
def coef_hulls(knots,c,modes,length,fast,low=None,high=None):
    c=np.asarray(c).reshape(3,-1,modes+1)
    raw=np.pad(c.transpose(1,0,2).reshape(c.shape[1],-1),((3,3),(0,0)))
    if fast:
        sp=BSpline(knots,raw,5)
        return np.array([np.max(abs(sp.derivative(d).c),axis=0).reshape(3,-1)/length**d for d in range(3)])
    t,bz=bernstein_pieces(knots,raw)
    hull=np.zeros((3,3,modes+1),dtype=object)
    for (lo,hi),b in zip(zip(t,t[1:]),bz):
        if low is not None and (hi<=low or lo>=high):continue
        for col in range(b.shape[1]):
            ctrl=b[:,col].tolist()
            for order in range(3):
                if low is None:extr=ctrl
                else:extr=restricted(ctrl,(max(lo,low)-lo)/(hi-lo),(min(hi,high)-lo)/(hi-lo))
                idx=order,col//(modes+1),col%(modes+1)
                hull[idx]=max(hull[idx],max(map(abs,extr))/(hi-lo)**order/length**order)
                ctrl=deriv(ctrl)
    return hull

def correction_bounds(knots,c,modes,length,fast=False,low=None,high=None):
    h=coef_hulls(knots,c,modes,length,fast,low,high)
    rc=float(RC) if fast else RC
    axes=[]
    for i,p in enumerate((3,3,2)):
        freq=np.arange(modes+1)*2+(i<2);b,d,e=h[:,i]
        vals=[sum(b),sum((p+freq)*b+d),sum(p*(p-1)*b+(2*p-1)*d+e),
              sum(freq*((p-1)*b+d)),sum((freq*freq+p)*b+d)]
        axes.append(vals)
    D=sum(max(row[2]+row[3],row[4]+row[3])*rc**(p-2) for row,p in zip(axes,(3,3,2)))
    C0=sum(row[0]*rc**p for row,p in zip(axes,(3,3,2)))
    C1=sum(row[1]*rc**(p-1) for row,p in zip(axes,(3,3,2)))
    if fast:return dict(hessian_op_upper=float(D),displacement_upper=float(C0),differential_upper=float(C1))
    return D,C0,C1,sum(a[1] for a in axes[:2]),axes[2][1]

def diff(terms):
    d=[dict(((i,j),c) for i,j,c in ax) for ax in terms]
    d[0].pop((1,0));d[1].pop((0,1))
    for degree,coef in ((2,-K/2),(4,K/(6*R**2)),(6,-K/(30*R**4))):
        for j in range(degree//2+1):
            xy=(degree-2*j,2*j)
            d[2][xy]=d[2].get(xy,Q(0))-coef*comb(degree//2,j)
    return d

def main(a):
    assert digest(a.geometry.read_bytes())==EXPECTED_G
    mp.iv.dps=65
    length=Q(6651308478187641903,10**17)-11
    L=ivmp(length)-mp.iv.log(ivmp((R-Q(float(.245)))/R))
    assert boxmp(L).l>float(LENGTH_LO)
    assert boxmp(ivmp(Q0)*mp.iv.exp(-11)).h<float(RC)
    raw=np.load(a.field);m=int(raw['inner_modes'])
    assert raw['inner_upper_s']==-11 and digest(raw['c'].astype('<f8').tobytes())==a.expected_outer_sha
    knots=raw['inner_knots']
    assert np.all(knots[:6]==0) and np.all(knots[-6:]==1) and np.all(np.diff(np.unique(knots))>0)
    X=correction_bounds(knots,raw['inner_c'],m,LENGTH_LO)
    O=correction_bounds(raw['knots'],raw['c'],int(raw['modes']),Q(1),False,Q(-12),Q(-11))
    terms=diff(rational_terms(a.repo.resolve(),a.work.resolve()))
    # For a scalar homogeneous degree-n term with coefficient c, |grad| <= n|c|r^(n-1)
    # and the Euclidean Hessian operator norm <= n(n-1)|c|r^(n-2).
    # The diagonal quadratic of the vertical component admits the exact operator norm.
    hessB=Q(0);hor=Q(0);vert=Q(0)
    Hs=Q(5,16); Hss=Q(1,6) # |S5''|<6, log width is 6, hence <1/6.
    extra=2*Hs+(Hss+Hs)/2
    for index,terms_axis in enumerate(terms):
        p=(3,3,2)[index]
        for (i,j),v in terms_axis.items():
            n=i+j
            if not v:continue
            assert n>=p
            D1=(2*n+Hs)*abs(v)*RC**(n-p)
            if index<2:hor+=D1
            else:vert+=D1
            if index==2 and n==2:continue
            hessB+=(n*(n-1)+2*n*Hs+Hss+Hs)*abs(v)*RC**(n-2)
    assert terms[2].get((1,1),0)==0
    q2=max(abs(2*terms[2].get(x,0)) for x in ((2,0),(0,2)))
    hessB+=q2*(1+extra)
    hor+=X[3]+O[3];vert+=X[4]+O[4]
    # Product with the rotational map: the only first-order horizontal strain
    # comes from horizontal correction. Vertical cross term <=2 |w| |Delta grad z|.
    E=(2*hor+hor**2*RC**2+2*SLOPE*vert+vert**2)*RC**2
    curvature=(SLOPE+hessB+X[0]+O[0])/(1-E)
    assert curvature<Q('3.28326902') and E<Q('8.166582e-15')
    def outward(x):return float(up(float(x)))
    print(json.dumps(dict(parent_outer_sha=a.expected_outer_sha,inner_field=digest(raw['inner_c'].astype('<f8').tobytes()),active_chart_log=[float(boxmp(-L-11).l),-11.],
        inner_hessian=outward(X[0]),outer_overlapping_hessian=outward(O[0]),baseline_hessian_increment=outward(hessB),
        delta_displacement=outward(X[1]),delta_differential=outward(X[2]),radius_upper=outward(RC),true_native_and_log_gram=outward(E),
        normalized_gram_uniform=outward(E/RC**2),true_native_and_log_curvature=outward(curvature),
        affected_log_cells=sum(1 for l,h,row in json.loads(a.geometry.read_bytes())['log_bernstein'] if Q(l)-Q(6651308478187641903,10**17)<-11),
        original_parent_deep_relative_bound=(8.166582e-15 if a.expected_outer_sha=='d62f5a4023b5b695094ce2fa9406f79ba605188980c65ceaa87b031c047b17b9' else None))),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('repo','work','field','geometry'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--expected-outer-sha',default='d62f5a4023b5b695094ce2fa9406f79ba605188980c65ceaa87b031c047b17b9')
    main(p.parse_args())

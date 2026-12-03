"""Directed normalized Gram at true fixed native and log points of all inner levels."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from certify_deep import ivmp, rational_terms, bernstein_pieces, deriv
from certify_full_deep import diff,R
from deep_xyz import EXPECTED_G,digest

def val(x):return ivmp(Q(x))
def bez(c,x):
    while len(c)>1:c=[a*(1-x)+b*x for a,b in zip(c,c[1:])]
    return c[0]
def spline(f):
    ar=np.load(f);nm=int(ar['inner_modes'])+1
    c=np.pad(ar['inner_c'].reshape(3,-1,nm).transpose(1,0,2).reshape(-1,3*nm),((3,3),(0,0)))
    return (*bernstein_pieces(ar['inner_knots'],c),nm)
def jet(pack,y,L,theta):
    if pack is None:return [(val(0),val(0))]*3
    knots,ctrl,nm=pack
    idx=next(i for i,(l,h) in enumerate(zip(knots,knots[1:])) if val(l)<y and y<val(h))
    lo,h=knots[idx:idx+2];t=(y-val(lo))/val(h-lo);result=[]
    for axis,p in enumerate((3,3,2)):
        v=val(0);w=val(0)
        for mode in range(nm):
            coef=ctrl[idx][:,axis*nm+mode].tolist()
            f=bez([val(v) for v in coef],t)
            df=bez([val(v) for v in deriv(coef)],t)/val(h-lo)/L
            k=2*mode+(axis<2);ang=k*theta
            A,Ap=(mp.iv.sin(ang),k*mp.iv.cos(ang)) if axis==1 else (mp.iv.cos(ang),-k*mp.iv.sin(ang))
            v+=(df+p*f)*A;w+=f*Ap
        result.append((v,w))
    return result
def metric(x,angle,pack,terms,cells):
    B=val(Q(6651308478187641903,10**17));sf=-B+mp.iv.log(val((R-Q(float(.245)))/R));L=-11-sf
    s=val(x)-B;y=(s-sf)/L;r=val(Q(1,100000))*mp.iv.exp(s)
    if x<0:
        # From |w'|<=3.015 and the exact template/log cut at r_i.
        q=mp.iv.exp(val(-x));delta=val(Q(3015,1000))*(q-1)
        a=val(cells[0][2][0])*q+mp.iv.mpf([-1,1])*delta
    else:
        l,h,ctrl=next((l,h,c) for l,h,c in cells if l<=x<=h)
        a=bez([val(v) for v in ctrl],val((x-l)/(h-l)))
    assert s< -12
    t=(s-sf)/6
    if t>1:H=val(1);Hs=val(0)
    else:H=t**3*(10-15*t+6*t**2);Hs=5*t**2*(1-t)**2
    theta=mp.iv.pi*angle.numerator/angle.denominator;co=mp.iv.cos(theta);si=mp.iv.sin(theta)
    vs=[];ws=[]
    for axis,(p,(v,w)) in enumerate(zip((3,3,2),jet(pack,y,L,theta))):
        for (i,j),c in terms[axis].items():
            if not c:continue
            n=i+j;A=co**i*si**j
            D=(j*co**(i+1)*si**(j-1) if j else 0)-(i*co**(i-1)*si**(j+1) if i else 0)
            cc=val(c)*r**(n-p)
            v+=(n*H+Hs)*cc*A;w+=H*cc*D
        vs.append(v);ws.append(w)
    vx,vy,vz=vs;wx,wy,wz=ws;rr=r*r;d=1+(r*a)**2
    E=(2*(co*vx+si*vy)+rr*(vx**2+vy**2)+vz*(vz-2*a))/d
    F=(co*wx+si*wy-si*vx+co*vy+rr*(vx*wx+vy*wy)+(vz-a)*wz)/mp.iv.sqrt(d)
    G=2*(-si*wx+co*wy)+rr*(wx**2+wy**2)+wz**2
    op=abs((E+G)/2)+mp.iv.sqrt(((E-G)/2)**2+F**2)
    return [float(np.nextafter(float(op.a),-np.inf)),float(np.nextafter(float(op.b),np.inf))]
def main(a):
    mp.iv.dps=60
    q=a.geometry.read_bytes();assert digest(q)==EXPECTED_G
    cells=[(Q(l),Q(h),list(map(Q,c))) for l,h,c in json.loads(q)['log_bernstein']]
    terms=diff(rational_terms(a.repo.resolve(),a.work.resolve()))
    packs=[None]+[spline(p) for p in a.fields]
    for x,ang in [(Q(-1,100000),Q(0)),(Q(-1,100000),Q(1,2)),(Q(1),Q(0)),(Q(10),Q(1,2)),(Q(25),Q(0)),(Q(45),Q(1,2))]:
        values=[metric(x,ang,p,terms,cells) for p in packs]
        strict=all(v[0]>w[1] for v,w in zip(values,values[1:]))
        print(json.dumps(dict(x=str(x),angle_pi=str(ang),normalized_spectral=values,strict=strict)),flush=True)
        assert strict
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('repo','work','geometry'):p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--fields',type=Path,nargs='+',required=True)
    main(p.parse_args())

"""Certify a nonzero physical displacement of the whole quartic torus using its original chart and exact Fourier coefficients."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json
import numpy as np

def mul(a,b,maxord):
    return [sum((a[j]*b[k-j] for j in range(max(k-len(b)+1,0),min(k,len(a)-1)+1)),Q(0)) for k in range(maxord+1)]

def vector_coefficients(c):
    return [Q.from_float(abs(float(x.real)))+Q.from_float(abs(float(x.imag))) for x in c]

def wave_jet(c,modes):
    # Sum over all two-dimensional Taylor coefficients at each order.
    v=vector_coefficients(c)
    return [sum((x*(Q(44,7)*int(np.abs(k).sum()))**j/factorial(j) for x,k in zip(v,modes)),Q(0)) for j in range(3)]

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    raw=json.loads((prev/'whole-quartic-third-order-physical-chart.json').read_text())
    assert raw['slabs']==75 and raw['open']==0 and raw['least_singular']>.93 and raw['cross']>4.7
    assert all(x<y for x,y in zip(raw['upper_by_order'],[3,14,204,6347]))
    data=np.load(prev/'one-common-covector-and-independent-time-normal-physical-controls.npz')
    modes=data['modes'];al=data['alpha'];fc=data['normals'];ts=data['node_times']
    assert al.shape==(len(modes),2) and fc.shape==(len(ts),len(modes),1) and np.all(np.diff(ts)>0)
    # The available true initial area is between 4.7 and 98. The unscaled
    # composite has tangent singular factors in [.85,1.18] relative to the raw surface.
    low,high=Q(85,100),Q(118,100);smin,smax=Q(18,100),Q(55,10)
    b=Q(1,40);amax=Q(1001,1000);amin=Q(999,1000);beta=3*b*amax
    assert low < amin/(1+beta)**2 and high>amax/(1-beta)**2
    assert smin**2< Q(47,10)/(98*high**2) and smax**2>98/(Q(47,10)*low**2)
    mu=Q(14,100);cross=Q(1,10)
    assert mu<smin*low*Q(93,100) and cross<smin**2*low**2*Q(47,10)
    # Sum norms of Taylor coefficients of Z=AY at each spatial order.
    z=[amax*Q(2**k,factorial(k))*v for k,v in enumerate((3,14,204,6347))]
    zz=mul(z,z,3);dn=[2*b*z[k]+b*b*zz[k] for k in range(4)]
    invd=[1/(1-beta)**2]
    for k in range(1,4):
        invd.append(invd[0]*sum(dn[j]*invd[k-j] for j in range(1,k+1)))
    num=[p+b*q for p,q in zip(z,zz)];X=[smax*p for p in mul(num,invd,3)]
    # For i=1 or 2 the total order-k coefficient of the i-th partial
    # of X is bounded by (k+1) times that of order k+1 of X.
    T=[(k+1)*X[k+1] for k in range(3)]
    C=mul(T,T,2);e=mul(C,C,2)
    h=[1/cross,e[1]/(2*cross**3),e[2]/(2*cross**3)+3*e[1]**2/(8*cross**5)]
    N=mul(C,h,2);N[0]=Q(1)
    dual=mul(mul(T,N,2),h,2);dual[0]=1/mu
    aa=[wave_jet(al[:,j],modes) for j in (0,1)]
    ff=[wave_jet(x[:,0],modes) for x in fc]
    fj=[max(row[k] for row in ff) for k in range(3)]
    aj=[aa[0][k]+aa[1][k] for k in range(3)]
    w=[x+y for x,y in zip(mul(dual,aj,2),mul(N,fj,2))]
    M0=w[0];M1=2*w[1]/mu
    # Γ(v,u)=T^+ X''[v,u]. For unit world directions the coordinate
    # speeds have norm <=1/mu. Each world Hessian entry is <=2 X[2].
    M2=(4*w[2]+16*X[2]*w[1]/mu)/mu**2
    r=Q(266501,1000000);diam=Q(2665,1000);c=Q(22,21)
    L=max(c*M1,2*M0/r)
    H=max(c*c*M2+c**3*M1/(3*r),4*M0/r**2+2*M1/r)
    expo=0;s=Q(1)
    while s*L>=1 or (1-s*L)**2 < (diam+2*s*M0)*(1/r+s*H)/10 or 2*s*M0>=Q(1,10000):
        s/=2;expo+=1
    assert any(c!=0 for c in al.ravel()) or any(c!=0 for c in fc.ravel())
    report=dict(dyadic_step_exponent=expo,certified_original_reach=str(r),certified_original_diameter=str(diam),
        numerical_display_only=dict(M0=float(M0),M1=float(M1),M2=float(M2),L=float(L),H=float(H),
            lower_reach=float((1-s*L)**2/(1/r+s*H)),upper_new_initial_diameter=float(diam+2*s*M0),
            motion_loss=float(2*s*M0)),fields=list(data.files))
    print('nonzero true whole-time displacement preserves the required two-sided tube and both movements',report,flush=True)
    (out/'explicit-small-world-displacement-on-the-complete-thick-quartic-family.json').write_text(json.dumps(report))
if __name__=='__main__':main()

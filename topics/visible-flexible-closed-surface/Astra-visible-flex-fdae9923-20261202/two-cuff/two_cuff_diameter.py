"""Exact rational whole-position envelope for fifth-order two-cuff fields."""
from fractions import Fraction as F
from math import ceil,isqrt
import argparse,hashlib
import numpy as np

def run(path,N):
    src=np.load(path);keys=src['keys'];coeff=src['coeff']
    assert N%2==0
    # Input geometry was given by these decimal parameters in the analytic definition.
    length=F(str(float(src['length'])));width=F(str(float(src['width'])));b=F(str(float(src['b'])))
    P=F(7,10);BI=F(23,100);H=F(11,100);piL=F(31415926535897932,10**16);piU=F(31415926535897933,10**16)
    raw=[(int(j),int(m),int(c),F(float(x))) for (j,m,c),x in zip(keys,coeff)]
    degree,mode=map(int,keys[:,:2].max(0))
    slope=[[F(0)]*(mode+1) for _ in range(3)]
    for j,m,c,x in raw:slope[c][m]+=abs(x)*(24+2*j*j)
    sint=[];cost=[]
    for i in range(N//2+1):
        y=F(i,N);t=y*y*(3-2*y);lo=t*piL;hi=t*piU
        sint.append(hi-lo**3/6+hi**5/120)
        cost.append(1-lo*lo/2+hi**4/24)
    # Baseline r is monotone. Integrate in both halves by upper rectangles.
    r=[P];z=[H]
    for i in range(N):
        k=i+1 if i<N//2 else N-i
        r.append(r[-1]+length*sint[k]/N)
        if i<N//2:z.append(z[-1]+length*cost[i]/N)
    var=8*piU*length*width**3/3
    R=r[-1]+var
    dI=P*BI;dO=piU*R*b/6
    k2abs=piU*(1 if width else 3)
    l3=length*k2abs/3;l4=length*piU/2
    # f'_outer <= (6/pi)(1+8/e) < 7.54.
    cur=[2*BI,F(754,100)*b]
    dev=[cur[0]/(1-cur[0])+BI,cur[1]/(1-cur[1])+b]
    zdev=[max((1-v)**-2-1,1-(1+v)**-2) for v in cur]
    top=F(0);where=-1
    for i in range(N):
        left,right=F(i,N),F(i+1,N);mid=(left+right)/2;u=2*mid-1
        pol=[F(1),u]; w=(4*mid*(1-mid))**6
        for j in range(2,degree+1):pol.append(((2*j-1)*u*pol[-1]-(j-1)*pol[-2])/j)
        harmon=[[F(0)]*(mode+1) for _ in range(3)]
        for j,m,c,v in raw:harmon[c][m]+=w*pol[j]*v
        A=[sum(abs(a)+d/(2*N) for a,d in zip(h,g)) for h,g in zip(harmon,slope)]
        q=lambda y:1-10*y**3+15*y**4-6*y**5
        dxy=q(left)*dI+(1-q(right))*dO
        dz=F(0)
        for side,(lo,t) in enumerate(((left,right),(1-right,1-left))):
            decay=(1-lo)**8
            av=l3*(t**3+8*t**4+36*t**5)+l4*(t**4+8*t**5)
            ad=10*t**3+65*t**4+246*t**5
            dxy+=decay*(av*dev[side]+ad*(dI+dO))
            dz+=decay*t**5*length*k2abs*k2abs*zdev[side]/10
        k=min(i+1,N-i,N//2)
        Rcell=r[i+1]+var
        Zcell=z[k]+var
        val=(Rcell+A[0]+dxy)**2+(A[1]+dxy)**2+(Zcell+A[2]+dz)**2
        if val>top:top=val;where=i
    top=max(top,(P+dI)**2+H**2,(R+dO+F(1,10**12))**2+(H+F(1,10**12))**2)
    # Conditional small radial marker heights <=1e-12 may be included in D.
    bnd=4*top
    d=isqrt((bnd.numerator*10**6)//bnd.denominator)
    while F(d,1000)**2<bnd:d+=1
    material=4*P*BI/3-16*P*BI**3/105
    print('coeff',hashlib.sha256(coeff.astype('<f8').tobytes()).hexdigest(),'N',N,'cell',where,'diameter_milli',d,'material_ratio_millionths',int(material*10**9/d))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('--cells',type=int,default=512);a=p.parse_args();run(a.path,a.cells)

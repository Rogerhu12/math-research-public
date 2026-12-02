"""Exact diameter bound through finite rational polynomial and trigonometric envelopes."""
import argparse
from fractions import Fraction as F
import hashlib
import math
import numpy as np

S=10**7
PI_LO=F(31415926535897932,10**16)
PI_HI=F(31415926535897933,10**16)
ceil=math.ceil
floor=math.floor


def trig_unit(x,cos):
    """Integer approximation divided by S, absolute error at most 2/S."""
    x=x%2
    if x>1: return trig_unit(2-x,cos)*(1 if cos else -1)
    if x>F(1,2): return trig_unit(1-x,cos)*(-1 if cos else 1)
    a=x*PI_HI
    term=F(1) if cos else a
    res=term
    for k in range(1,11):
        term=-term*a*a/((2*k-1+int(not cos))*(2*k+int(not cos)))
        res+=term
    assert abs(term)*a*a/(21*22)+PI_HI-PI_LO < F(1,S)
    return floor(res*S)


def main(path,ny,nu):
    assert ny%2==0
    src=np.load(path)
    keys,coeff=src['keys'],src['coeff']
    print('coefficient_sha256',hashlib.sha256(coeff.astype('<f8').tobytes()).hexdigest(),flush=True)
    degree,mode=map(int,keys[:,:2].max(0))
    rows=[(int(j),int(m),int(c),F(float(a))) for (j,m,c),a in zip(keys,coeff)]
    p,b,H,L=F(7,10),F(23,100),F(11,100),F(19,10)
    # X_approx=pe^{iu} + pb/6 exp(3iu) + pb/2 exp(-iu).
    source_err=PI_HI*p*b*b/8
    mvals=np.arange(mode+1)
    trig=np.empty((2,mode+1,nu),dtype=np.int64)
    for m in range(mode+1):
        for iu in range(nu):
            arg=F(m*(2*iu+1),nu)
            for c in (0,1): trig[c,m,iu]=trig_unit(arg,c==0)
    assert int(np.max(np.abs(trig)))<=S
    curvature=[[F(0) for _ in mvals] for _ in range(3)]
    for j,m,c,a in rows:
        curvature[c][m]+=abs(a)*(400+48*j*j+4*j**4)
    sy=[]; cy=[]
    for i in range(ny+1):
        y=F(i,ny)
        phi=y*y*(3-2*y)
        sy.append(trig_unit(phi,False))
        cy.append(trig_unit(phi,True))
    # Upper/lower reference height and radius at the left endpoint.
    rL=rU=p
    zL=zU=H
    big=0; worst=None
    for i in range(ny):
        d=F(1,2*ny)
        y=F(2*i+1,2*ny); t=2*y-1
        pp=[F(1),t]; dp=[F(0),F(1)]
        for j in range(2,degree+1):
            pp.append(((2*j-1)*t*pp[-1]-(j-1)*pp[-2])/j)
            dp.append(((2*j-1)*(t*dp[-1]+pp[-2])-(j-1)*dp[-2])/j)
        w=64*(y*(1-y))**3
        dw=192*y*y*(1-y)**2*(1-2*y)
        mid=[[F(0) for _ in mvals] for _ in range(3)]
        first=[[F(0) for _ in mvals] for _ in range(3)]
        for j,m,c,a in rows:
            mid[c][m]+=a*w*pp[j]
            first[c][m]+=a*(dw*pp[j]+2*w*dp[j])
        q=1-10*y**3+15*y**4-6*y**5
        qp=-30*y*y*(1-y)**2
        # |q''|<=60 suffices everywhere.
        for c,a in ((0,2*p*b/3),(1,-p*b/3)):
            mid[c][1]+=q*a
            first[c][1]+=qp*a
        rL1=rL+L*F(min(sy[i],sy[i+1])-2,S*ny)
        rU1=rU+L*F(max(sy[i],sy[i+1])+2,S*ny)
        zL1=zL+L*F(min(cy[i],cy[i+1])-2,S*ny)
        zU1=zU+L*F(max(cy[i],cy[i+1])+2,S*ny)
        radial_lo=(min(rL,rL1),0,min(zL,zL1))
        radial_hi=(max(rU,rU1),0,max(zU,zU1))
        qleft=F(i,ny); qleft=1-10*qleft**3+15*qleft**4-6*qleft**5
        coord=[]
        for c in range(3):
            err=qleft*source_err if c<2 else F(0)
            for m,a in enumerate(mid[c]):
                curve=curvature[c][m]
                if m==1 and c<2: curve+=60*(2*p*b/3 if c==0 else p*b/3)
                err+=(abs(first[c][m])+d*curve)*d
                err+=abs(a)*(F(2,S)+m*PI_HI/nu)
            # Coefficient truncation is strictly below 1/S per harmonic.
            err+=F(mode+1,S)
            coeffi=np.array([floor(v*S) for v in mid[c]],dtype=np.int64)
            mat=trig[int(c==1)]
            assert sum(abs(int(a)) for a in coeffi)*S < 2**62
            raw=coeffi@mat
            lo=raw//S+floor((radial_lo[c]-err)*S)
            hi=-((-raw)//S)+ceil((radial_hi[c]+err)*S)
            coord.append(np.maximum(np.abs(lo),np.abs(hi)))
        assert sum(int(a.max())**2 for a in coord) < 2**62
        norm=coord[0]**2+coord[1]**2+coord[2]**2
        if norm.max()>big:
            big=int(norm.max()); worst=(i,int(norm.argmax()))
        rL,rU,zL,zU=rL1,rU1,zL1,zU1
    # Cylinder enclosure; the round outer radius is exactly r(1).
    big=max(big,ceil(S**2*(rU*rU+H**2)),ceil(S**2*((p+p*b)**2+H**2)))
    mm=ceil(math.isqrt(4*big*1000**2)//S)
    while (mm*S)**2<4*big*1000**2: mm+=1
    print('grid',ny,nu,'worst_shell_cell',worst,'D_upper_milli',mm,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('path')
    parser.add_argument('--radial',type=int,default=256)
    parser.add_argument('--angular',type=int,default=128)
    args=parser.parse_args()
    main(args.path,args.radial,args.angular)

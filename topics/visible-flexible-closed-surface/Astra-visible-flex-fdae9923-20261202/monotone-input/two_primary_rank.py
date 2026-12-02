"""A strictly positive rank minor for the full material initial metric and all raw phases."""
import argparse
import hashlib
from fractions import Fraction as F
import numpy as np
from two_primary_cuffs import Family
from two_primary_bounds import I,dyad,meridian,correction_coefficients,ab,kfactor

def audit(n):
    f=Family();sp=f.sp;digest=hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest()
    phys=meridian(n);r,z,dr,dz,*_=phys
    B=correction_coefficients({'knots':sp.t,'coeff':sp.c},n,False)
    R=[dyad(F(17,100)),r[-1]]
    disks=[];conv=[];speeds=[]
    for i,rad in zip([0,-1],R):
        amp=[dyad(F(float(sp.c[i,3*j]))) for j in range(2)]
        lam=[a*dyad(F(m*m-1,m))/rad for a,m in zip(amp,(3,12))]
        L=ab(lam[0])+ab(lam[1])
        conv.append(1-3*ab(lam[0])-12*ab(lam[1]))
        # The derivative and primitive of the exact linearized section differ
        # from the stored dyadic B_m by at most m|err_m| and |err_m|.
        err=[ab(dyad(F(float(sp.c[i,3*j+1])))+a*dyad(F(1,m))) for j,(a,m) in enumerate(zip(amp,(3,12)))]
        disks.append(rad*kfactor()*L.sq()*.5+sum(err))
        speeds.append(rad*L.sq()*.5+sum(e*(m+1) for e,m in zip(err,(3,12))))
    dy=np.arange(n)[:,None]/n
    XY=[ab(B[1][:,j,None])+ab(B[1][:,3+j,None]) for j in (0,1,2)]
    br,bz=I(np.zeros_like(dy)),I(np.zeros_like(dy))
    bt=r
    for j,m in enumerate((3,12)):
        A,T,H=(B[0][:,3*j+k,None] for k in range(3))
        br=br+ab(m*A+T);bz=bz+m*ab(H);bt=bt-ab(A+m*T)
    for i,w in enumerate((F(7,20),F(3,10))):
        active=dy<=float(w)+1e-12 if i==0 else dy+1/n>=1-float(w)-1e-12
        ds=I(np.where(active,disks[i].b,0.))*dyad(F(15,8)/w)
        da=I(np.where(active,speeds[i].b,0.))
        XY[0]=XY[0]+ds;XY[1]=XY[1]+ds;br=br+da;bt=bt-da
    mer=(dr.sq()+dz.sq()).sqrt()
    ar=mer-(ab(dr)*XY[0]+ab(dz)*XY[2])/mer
    bu=(ab(dr)*br+ab(dz)*bz)/mer
    det=ar*bt-XY[1]*bu
    low=F(float(det.a.min()))
    cv=[F(float(v.a.min())) for v in conv]
    print('whole shell angular-meridional projected area lower',digest,low,float(low),'ar',ar.a.min(),'bt',bt.a.min(),
          'cuff convex tangent-turn lower',cv,[float(x) for x in cv],flush=True)
    assert ar.a.min()>0 and bt.a.min()>0 and low>0 and min(cv)>0

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--radial',type=int,default=4096)
    audit(p.parse_args().radial)

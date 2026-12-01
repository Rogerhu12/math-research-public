"""Genuine coupled odd/even turning-radius receivers; all radial cells and angles."""
import argparse
import runpy
from pathlib import Path
from fractions import Fraction as F
import numpy as np

N=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-full-root-native.py')))
E=4.83e-9;X=1e-5;ZA=3.424e-9;Z=6.667889e-9
MU=1.00000000001;MD=.99999999999
def su(x):
    y=np.sqrt(x)*MU
    assert np.all(y*y*MD>=x)
    return y
def sl(x):
    y=np.sqrt(x)*MD
    assert np.all(y*y*MU<=x)
    return y
def cu(x):
    y=np.cbrt(x)*MU
    assert np.all(y*y*y*MD>=x)
    return y
def cl(x):
    y=np.cbrt(x)*MD
    assert np.all(y*y*y*MU<=x)
    return y
def lnup(x):
    # Upper log_+; use positive atanh series on the exactly extracted mantissa.
    x=np.maximum(1.,x*MU);m,j=np.frexp(x);m*=2;j-=1
    z=(m-1)/(m+1);u=z*z
    return ((j*.693147180559946+2*z*(1+u/3+u*u/(5*(1-u))))*MU+1e-14)
def kr(d):return .5*lnup(1+1/d)
def install(vals,i,v):
    for k,b in enumerate(v):vals[k][i]=b

def solve(block):
    lab=[b[0] for b in block]+[block[-1][1]];n=len(block)
    out=lab.index(N['glue']);T=N['T'];root=N['root0'];dh=[r-l for l,r,_ in block]
    dt=np.array([float(v)*MU for v in dh]);l=np.array([float(v) for v in lab[:-1]]);r=np.array([float(v) for v in lab[1:]])
    keys=block[1][2]
    d={k:np.array([float(v.get(k,1))* (MD if k in ('xlo','mlo','speed','wc') else MU) for _,_,v in block]) for k in keys}
    xl,xh=d['xlo'],d['xhi'];ml,mh=d['mlo'],d['mhi'];wc,hr=d['wc'],d['rest']
    # Segment zero has an uncertain real lower root; every use of it has a
    # separate analytic receiver. Only its optical upper is used in far cells.
    Tfirst=float(lab[1]-root)*MU
    xl[0]=0;xh[0]=11*Tfirst*su(Tfirst)*MU
    dtlo=np.array([float(v)*.9999999999 for v in dh])
    ro=[F(0)]
    for (ll,rr,v),h in zip(block,dh):ro.append(ro[-1]+v.get('speed',0)*h)
    rl=np.array([float(v)*MD for v in ro]);rh=np.array([float(v)*MU for v in ro])
    # All other basic operations below are on positive normal binary64 values;
    # subtractive distances and the numerator of the cutoff use widened endpoints.
    # Every numerical upper is additionally inflated before it enters an iterate.
    mat=[np.zeros((out,n)) for _ in range(12)]
    Uu,Uv,Vu,Vv,UQ,UR,VQ,VR,UQ2,UR2,VQ2,VR2=mat
    known=np.zeros((2,out));extra=[]
    nor=[float(b[2].get('D',1))*h for b,h in zip(block,dt)]
    den=1-sum(nor)*MU/2;assert den>.8
    flow=MU/den
    for i in range(out):
        fix=lab[i+1]
        end=max(F('.31'),fix+F('.025'));start=end-F('.015')
        chi=np.maximum(0,np.minimum(1,(float(end)*MU-l*MD)/(.015*MD)))
        chp=np.where((r*MU>float(start)*MD)&(l*MD<float(end)*MU),MU/.015,0)
        near=np.maximum.reduce([np.zeros(n),rl[i]-rh[1:],rl[:-1]-rh[i+1]])*MD
        distant=near>0;dist=np.where(distant,near,1.)
        iSmall=lab[i]-N['root1']<4*T
        small=(r<=float(root+12*T)) if iSmall else (np.arange(n)==0)
        small[0]=True
        # Include the whole selected initial group in the analytic upper.
        ts=float(max(lab[j+1] for j in np.nonzero(small)[0])-root)*MU
        tt=float(lab[i+1]-root)*MU
        if iSmall:
            assert ts<13*float(T) and tt<4.2*float(T)
            gB=6.5*su(tt);gH=25*su(tt)
            KK=2*ts*(lnup(1/ts)+4);Kmp=6.1*su(ts)*(2*lnup(1/ts)+6)
            ho=.32
        else:
            ho=cu(xh[i])/ml[i]
            ds=near[0];assert ds>0
            br=.372*cu(xh[0]*xh[i])**2/(ds*cl(ds)**2)
            gB=br*ts;gH=1.2*su(ts)+(10/3)*gB
            kk=kr(ds)+kr(xl[i])
            KK=ts*kk;Kmp=8*su(ts)*kk
        # The first true 1.3e-7 has G1,G2 <=3 on either component, D<.1,
        # the known vector <=2e-7 in each component, mu<=8 sqrt(t).
        MUH=8*su(ts)*gH;MM=1400*su(ts)*gH
        ga=2*gB+MUH
        ec=[5*KK,5*KK+Kmp,ho*(3*ga+.8*gB),ho*(3*ga+.2*MUH+MM)]
        kn=[KK*4e-7,ho*(ga*2e-7+MM*ZA)]
        extra.append((small,ec))
        # Shared ordinary signed diagonal of the half-plane kernel under true h.
        b0,b1=xl[i],xh[i];norm=ho
        # A harmless positive denominator on j=0, excluded from all matrices.
        xx=xl.copy();xx[0]=xh[0]/4
        M=np.minimum(cu(xh)**2,cu(b1)**2)/xx
        product=xh*b1
        bfar=.372*cu(product)**2/(dist*cl(dist)**2)
        if b0>0:
            weight=1/sl(cl(xx*b0))
            z=su(product)
            blog=.16*weight*(1.076*(.6+lnup(z/dist))+1.39)
            Bp=np.minimum(blog,bfar)*MU
            # Integral kernel average at an edge contact; for an observation
            # inside the cell the two half-intervals are paid independently.
            klog=lnup(z/(d['speed']*dtlo*MD))
            diag=.32*weight*(1.076*(1.6+klog)+1.39)
            Bp=np.where(distant,Bp,diag)
        else:
            Bp=bfar
        H=(M+(10/3)*Bp)*MU
        D,dm=d['D'],d['dm']
        dz=kr(dist)+kr((xx+b0)*MD)
        # Integral of log(1+1/(sigma*t)) is <= width*(1+log(1+1/(sigma*width))).
        # Exactly the same complete interval may serve an observation inside.
        dz=np.where(distant,dz,1+lnup(1+1/(d['speed']*dtlo*MD))+kr((xx+b0)*MD))
        dk=1/sl(8*dist)+1/sl(8*(xx+b0)*MD)
        q=np.maximum(1,mh);pt=dt*chi
        # Raw coefficients use separate component suprema through the iterations.
        rv1=norm*dt*(chi*(2*Bp*d['u1']+mh*H*d['u2']+D*8*Bp)+chp*2*Bp)
        rv2=norm*dt*(chi*(2*Bp*d['v1']+mh*H*d['v2']+D*2*mh*H+dm*H)+chp*mh*H)
        ru1=dz*dt*(chi*(d['u1']+mh*d['u2']+4.143*D)+chp)
        ru2=dz*dt*(chi*(d['v1']+mh*d['v2']+4.143*mh*D+d['mp'])+chp*mh)
        kgU=dz*pt*(d['g1']+mh*d['g2'])
        kgV=norm*dt*(chi*(2*Bp*d['g1']+mh*H*d['g2']+dm*H*ZA)+chp*mh*H*ZA)
        # Periodized angular L2 weights. The central copy uses L1*Linf,
        # and the remaining translated weighted derivative tails have an explicit sum.
        tail=cu(product)**2
        def ang(a,b,c):return su(1.571*a*(b+32*tail*c)*MU)
        ly=ang(2*Bp,(5/3)*Bp/dist,1);lx=ang(H,(.667/xx+1.667/dist)*Bp,1+1/xx)
        lly=ang(6*Bp,8*Bp/dist,2);llx=ang(H,(1.112/xx+6.112/dist)*Bp,2*(1+1/xx))
        cv=norm*(chi*(ly*d['gc1']+mh*lx*d['gc2']+D*(ly+lly+mh*(lx+llx))+dm*lx)+chp*(ly+mh*lx))
        cu0=dk*(chi*(d['gc1']+mh*d['gc2']+4.143*q*D+d['mp'])+chp*q)
        # When norms of the output are taken over its angle, each input translation
        # has composition L2 norm at most flow. The simpler L1 angular weights apply.
        cv2=flow*norm*(chi*(2*Bp*d['gc1']+mh*H*d['gc2']+D*(8*Bp+2*mh*H)+dm*H)+chp*(2*Bp+mh*H))
        cu2=flow*dz*(chi*(d['gc1']+mh*d['gc2']+4.143*q*D+d['mp'])+chp*q)
        for vv in (rv1,rv2,ru1,ru2,kgV,kgU,cv,cu0,cv2,cu2): vv[small]=0
        # L2 at a diagonal can use the average weights for a raw integral only;
        # its charged square would not be bounded by the square of that average.
        blocked=(~distant)&(~small)
        for vv in (cv,cu0,cv2,cu2):vv[~distant]=0;vv[small]=0
        for arr,vv in ((Uu,ru1),(Uv,ru2),(Vu,rv1),(Vv,rv2)):
            arr[i]=vv*1.00000001
        known[:,i]=[sum(kgU)*MU+kn[0],sum(kgV)*MU+kn[1]+ZA]
        for cc,qr,lr in ((cv,VQ,VR),(cu0,UQ,UR),(cv2,VQ2,VR2),(cu2,UQ2,UR2)):
            qr[i]=(cc**2)*dt/wc*1.00000001;lr[i]=cc*dt*hr*1.00000001
            lr[i,blocked]=np.inf
    assert all(np.all(np.isfinite(a)) for a in (Uu,Uv,Vu,Vv,UQ,VQ,UQ2,VQ2,known))
    # One full E fee (or wholly raw) for every distinct output/component.
    for l2 in (False,True):
        u=np.full(n,6.5e-7 if l2 else X);v=np.full(n,6.5e-7+Z if l2 else X)
        if l2:qr=[UQ2,VQ2];lr=[UR2,VR2];amp=flow
        else:qr=[UQ,VQ];lr=[UR,VR];amp=1.
        for it in range(12):
            nu=[]
            for j,(m1,m2) in enumerate(((Uu,Uv),(Vu,Vv))):
                raw=(m1*u+m2*v)*amp;best=np.sum(raw,axis=1)*MU
                for tau in [2.**k*1e-10 for k in range(-15,12)]:
                    alt=E**2/(2*tau)+np.minimum(raw,lr[j]+.5*tau*qr[j]).sum(axis=1)
                    best=np.minimum(best,alt*1.00000001)
                for i,(mask,rr) in enumerate(extra):
                    best[i]+=amp*(rr[2*j]*max(u[mask])+rr[2*j+1]*max(v[mask]))*1.00000001
                nu.append((best+known[j])*1.00000001)
            u[:out]=np.minimum(u[:out],nu[0]);v[:out]=np.minimum(v[:out],nu[1])
        result=su(nu[0]**2+nu[1]**2) if l2 else nu[0]+nu[1]
        peak=int(np.argmax(result));lb,rb=lab[peak:peak+2]
        print('root through',N['glue'],'ordinary L2' if l2 else 'sum of pointwise suprema','enclosure',result[peak],
              'peak radials',float(lb),float(rb),'cells',out,'sources',n,flush=True)
        assert result[peak]<(6.5e-7 if l2 else X)

def main():
    pp=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):pp.add_argument(k,type=Path)
    solve(N['prepare'](pp.parse_args()))

if __name__=='__main__':main()

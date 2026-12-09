"""Green kernels with positive radial and angular coefficients varying by time interval."""
import argparse
from pathlib import Path

import numpy as np

from material_terminal_north_robin_transport import J,PAY,run


PAD=2e-14


def one_minus_exp(t):
    """Enclose 1-exp(-t) for nonnegative binary64 t below 20000."""
    if np.min(t)<0 or np.max(t)>20000:raise ArithmeticError('exponential range')
    y=t*(2.**-20)
    # Alternating Taylor bounds for (1-exp(-y))/y at 0 <= y < .02.
    term=np.ones_like(y)
    series=term.copy()
    for k in range(1,11):
        term=term*y/(k+1)
        series=series+term if k%2==0 else series-term
    extra=term*y/12
    lo=np.maximum(0.,y*(series-extra-PAD)*(1-PAD))
    hi=np.minimum(1.,y*(series+PAD)*(1+PAD))
    # The double-angle identity is increasing on [0,1]. Padding each
    # elementary evaluation outward also covers IEEE subnormals.
    for _ in range(20):
        lo=np.maximum(0.,lo*(2-lo)*(1-PAD)-1e-280)
        hi=np.minimum(1.,hi*(2-hi)*(1+PAD)+1e-280)
    return lo,hi


def exp_bounds(x):
    lo,hi=one_minus_exp(np.maximum(0.,x))
    return np.maximum(0.,(1-hi)*(1-PAD)-1e-280),np.minimum(1.,(1-lo)*(1+PAD)+1e-280)


def factor(b,lo,hi,klo,khi):
    el,_=exp_bounds((2*khi*hi)*(1+PAD))
    _,eu=exp_bounds(np.maximum(0.,2*klo*lo*(1-PAD)))
    return np.maximum(0.,1+b*np.where(b>=0,eu,el))+2*PAD


def diagonal(klo,khi,lamlo,a,h,rL0,rL1,rR0,rR1,zlo,zhi):
    prod=np.maximum.reduce([rL0*rR0,rL0*rR1,rL1*rR0,rL1*rR1])+PAD
    den=1-prod*np.where(prod>=0,zhi*zhi,zlo*zlo)-4*PAD
    if np.min(den)<=1e-7:raise ArithmeticError('inconclusive local reflections')
    best=np.zeros((4,len(klo)))
    sources=np.linspace(0.,h,17);targets=np.linspace(0.,h,9)
    sl=np.maximum(0.,sources[:-1,None]-2e-13);sr=np.minimum(h+2e-13,sources[1:,None]+2e-13)
    dh=sr-sl+2e-14
    overlap_mass=2*one_minus_exp(khi*dh*.5*(1+PAD))[1]/klo
    disjoint_mass=one_minus_exp(khi*dh*(1+PAD))[1]/klo
    for tl,tr in zip(targets[:-1],targets[1:]):
        tl=max(0.,tl-2e-13);tr=min(h+2e-13,tr+2e-13)
        dist=np.maximum(0.,np.maximum(sl-tr,tl-sr)-2e-14)
        eu=exp_bounds(klo*dist*(1-PAD))[1]
        w=eu*np.where((sr>=tl)&(sl<=tr),overlap_mass,disjoint_mass)/(2*den)
        low=np.minimum(tl,sl);high=np.minimum(tr,sr)
        yl=np.maximum(0.,h-np.maximum(tr,sr)-2e-13);yh=np.maximum(0.,h-np.maximum(tl,sl)+2e-13)
        lp=factor(rL1,low,high,klo,khi);lm=factor(-rL0,low,high,klo,khi)
        rp=factor(rR1,yl,yh,klo,khi);rm=factor(-rR0,yl,yh,klo,khi)
        left=sl<=tr;right=sr>=tl
        G=w*lp*rp/lamlo
        K=w*lm*rm*khi
        S=w*np.maximum(np.where(left,lm*rp,0.),np.where(right,lp*rm,0.))/a
        T=w*np.maximum(np.where(left,lp*rm,0.),np.where(right,lm*rp,0.))
        best=np.maximum(best,[q.sum(axis=0) for q in (G,K,S,T)])
    return best*PAY+1e-200


def reflection(lam0,lam1,y,p):
    # r=(lambda*y-p)/(lambda*y+p) is increasing in its first product.
    x0=lam0*y[0]*(1-PAD);x1=lam1*y[1]*(1+PAD)
    return (np.maximum(-1.,(x0-p[1])/(x0+p[1])-5*PAD),
            np.minimum(1.,(x1-p[0])/(x1+p[0])+5*PAD))


def variable_kernels(X,radial,angular,far,cap,dirichlet=False):
    count=len(radial)
    h=np.diff(X);a=radial[:,None];d=angular[:,None]
    k=J[1:]*np.sqrt(d/a);lam=J[1:]*np.sqrt(a*d)
    k0=k*(1-PAD);k1=k*(1+PAD);lm0=lam*(1-PAD);lm1=lam*(1+PAD)
    if h.min()<1e-6 or count>128:raise ArithmeticError('collar precision')
    u0=k0*np.maximum(0.,h[:,None]-3e-13)*(1-PAD)
    u1=k1*(h[:,None]+3e-13)*(1+PAD)
    w0=one_minus_exp(u0)[0];w1=one_minus_exp(u1)[1]
    z0=np.maximum(0.,(1-w1)*(1-PAD));z1=np.minimum(1.,(1-w0)*(1+PAD)+1e-280)
    S0=one_minus_exp(2*u0)[0]/2;S1=one_minus_exp(2*u1)[1]/2
    C0=(1-S1)*(1-PAD);C1=(1-S0)*(1+PAD)
    # exp(-u)*cosh(u), exp(-u)*sinh(u), exp(-u)*(cosh(u)-1)
    # are C, S and (1-exp(-u))**2/2. All transfer entries are positive.
    hh=[np.zeros((2,count+1,354)) for _ in range(4)]
    phi,pp,psi,ps=hh
    if dirichlet:
        pp[:,0]=1.
    else:
        phi[:,0]=1.
        pp[:,0]=.143429934*J[1:]*np.array([1-PAD,1+PAD])[:,None]
    ps[:,-1]=1.
    def advance(y,p,i,o,n):
        y[0,n]=(C0[i]*y[0,o]+S0[i]*p[0,o]/lm1[i])*(1-4*PAD)
        p[0,n]=(S0[i]*lm0[i]*y[0,o]+C0[i]*p[0,o])*(1-4*PAD)
        y[1,n]=(C1[i]*y[1,o]+S1[i]*p[1,o]/lm0[i])*(1+4*PAD)
        p[1,n]=(S1[i]*lm1[i]*y[1,o]+C1[i]*p[1,o])*(1+4*PAD)
    for i in range(count):
        advance(phi,pp,i,i,i+1)
        j=count-1-i;advance(psi,ps,j,j+1,j)
    if np.any(phi[0,-1]<1e-8) or not all(np.isfinite(v).all() for v in hh):
        raise ArithmeticError('invalid scaled positive Wronskian')
    W=phi[0,-1]
    half=w1*w1/2*(1+PAD)
    def integrals(y,p):
        return ((y*S1+p*half/lm0)/k0*(1+5*PAD),
                (y*half+p*S1/lm0)*(1+5*PAD))
    IP,DP=integrals(phi[1,:-1],pp[1,:-1]);IS,DS=integrals(psi[1,1:],ps[1,1:])
    # attenuation[i,j] bounds exp(-integral(k)) between interfaces i and j.
    attenuation=np.ones((count+1,count+1,354))
    for j in range(count):
        attenuation[:j+1,j+1]=attenuation[:j+1,j]*z1[j]*(1+PAD)+1e-280
    H=h+3e-13
    resistance=np.r_[np.cumsum((H/radial)[::-1])[::-1],0.]*PAY
    tensor=np.zeros((4,count,count,355));fw=np.empty((2,count,355));bc=fw.copy()
    for i in range(count):
        fi=phi[1,i+1];fp=pp[1,i+1];si=psi[1,i];sp=ps[1,i]
        fw[0,i]=np.r_[1.,fi*attenuation[i+1,count]/W]
        fw[1,i]=np.r_[0.,fp*attenuation[i+1,count]/W]
        bc[0,i]=np.r_[resistance[i],si*attenuation[0,i]/W]
        bc[1,i]=np.r_[1.,sp*attenuation[0,i]/W]
        for j in range(count):
            if j<i:
                tensor[:,i,j,1:]=np.array([si*IP[j],sp*DP[j],si*DP[j],sp*IP[j]])*attenuation[j+1,i]/W
                tensor[:,i,j,0]=[resistance[i]*H[j],0.,0.,H[j]]
            elif j>i:
                tensor[:,i,j,1:]=np.array([fi*IS[j],fp*DS[j],fi*DS[j],fp*IS[j]])*attenuation[i+1,j]/W
                tensor[:,i,j,0]=[resistance[j]*H[j],0.,H[j]/radial[j],0.]
            else:
                rl=reflection(lm0[i],lm1[i],phi[:,i],pp[:,i])
                rr=reflection(lm0[i],lm1[i],psi[:,i+1],ps[:,i+1])
                tensor[:,i,j,1:]=diagonal(k0[i],k1[i],lm0[i],radial[i],h[i],*rl,*rr,z0[i],z1[i])
                tensor[:,i,j,0]=[resistance[i]*H[i],0.,H[i]/radial[i],H[i]]
    if dirichlet:
        # For the mean mode the resistance coordinate is exactly affine for
        # homogeneous solutions. K is the smooth part of the mixed kernel.
        lower=np.sum(np.maximum(0.,h-3e-13)/radial)/PAY
        if lower<=0:raise ArithmeticError('zero resistance')
        cumulative=np.r_[0.,np.cumsum(H/radial)]*PAY
        fw[0,:,0]=np.minimum(1.,cumulative[1:]/lower);fw[1,:,0]=1/lower
        bc[0,:,0]=np.minimum(1.,resistance[:-1]/lower);bc[1,:,0]=1/lower
        for i in range(count):
            for j in range(count):
                small=min(i,j);large=max(i,j)
                tensor[:,i,j,0]=[H[j]*cumulative[small+1]*resistance[large]/lower,
                                 H[j]/(radial[j]*lower),H[j]/radial[j],H[j]]
        return tensor*PAY+1e-200,fw*far*PAY,bc*cap*PAY,fw*PAY,bc*PAY
    return tensor*PAY+1e-200,fw*far*PAY,bc*cap*PAY,fw*PAY


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--part',type=int,required=True)
    args=p.parse_args();run(args.root,args.out,args.part,kernel=variable_kernels)

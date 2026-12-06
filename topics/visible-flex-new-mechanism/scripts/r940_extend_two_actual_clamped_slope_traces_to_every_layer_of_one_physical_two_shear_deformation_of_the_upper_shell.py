"""Build two C2 physical shear fields with traces of the selected finite-thickness tail."""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

import closed


def tail_nodes(o,m,depth):
    layers=[];z=0.;gamma=.125
    for j in range(depth,-1,-1):
        ell=.125/2**j
        def rhs(v,y):
            Q,R=closed.slope_value(ell,v,True,128.)
            k=m*m-1
            return [k*ell*y[0]-m*m*Q*y[1],k*R*y[0]-m*m*ell*y[1]]
        w=np.array([z,1.]);vv=[];yy=[]
        for left,right in zip([0.,.375,.5,.875],[.375,.5,.875,1.]):
            sol=solve_ivp(rhs,(left,right),w,method='DOP853',dense_output=True,rtol=8.e-12,atol=5.e-14)
            if not sol.success:raise ValueError(sol.message)
            v=np.linspace(left,right,8)[:-1];vv.extend(v);yy.extend(sol.sol(v).T);w=sol.y[:,-1]
        vv.append(1.);yy.append(w)
        layers.append((ell,np.array(vv),np.array(yy),w[1]));z=w[0]/(8*w[1])
    gain=1.;rows=[]
    def append(rad,q,qr,U,H):
        k=m*m-1
        ur=(-k*U+m*m*q*H)/rad;hr=ur/q
        urr=(-(k+1)*ur+m*m*(qr*H+q*hr))/rad;hrr=(urr-hr*qr)/q
        rows.append((rad,[[U,H],[ur,hr],[urr,hrr]]))
    for ell,v,y,amplifier in layers[::-1]:
        gain/=amplifier
        for s,state in zip(v,y):
            # A shared seam is represented by one value and two derivatives.
            if s==1. and rows:continue
            rad=o.body.r0*np.exp(-ell*(1+s))
            Q,_=closed.slope_value(ell,s,True,128.)
            q=.125*ell**2*Q
            dQ=0.
            if .375<s<.5 or .875<s<1.:
                high=1. if s<.5 else 4.;low=ell**2/128.
                v0=1-(s-.375)/.125 if s<.5 else (s-.875)/.125
                wp=30*v0**2*(1-v0)**2/.125*(-1 if s<.5 else 1)
                dQ=2*wp*(high-low)*Q/(Q+high*low/Q)
            qr=-.125*ell*dQ/rad
            append(rad,q,qr,gamma*ell**3*gain*state[0],gain*state[1])
    # The inner endpoint is inserted explicitly from the saved flare entry below.
    return rows, gamma*.25**3*z


def source(o,m,saved):
    rr,uapprox=tail_nodes(o,m,5);r1=o.body.r1;r0=o.body.r0
    rr=[e for e in rr if e[0]>r1+1.e-12]
    k=m*m-1;j=int(np.where(saved['m']==m)[0][0])
    use=saved['stations'];tab=saved['AC'];M=len(saved['m'])
    for v in np.linspace(0.,.43,28):
        ct,st,rate=o.body.flare.at(v);rad=r1-o.rf*o.body.flare.curve(v)[0];q=st/ct
        A=np.interp(v,use,tab[j]);C=np.interp(v,use,tab[M+j])
        U=m*rad*(A*st+C*ct)/k;H=rad*(A*ct-C*st)/m
        ur=(-k*U+m*m*q*H)/rad;hr=ur/q
        qr=-rate/(o.lengths[1]*ct**3)
        urr=(-(k+1)*ur+m*m*(qr*H+q*hr))/rad;hrr=(urr-hr*qr)/q
        rr.append((rad,[[U,H],[ur,hr],[urr,hrr]]))
    ue,he=rr[-1][1][0]
    # Below the stored regular portion the extensions are new genuine spatial
    # design functions. No pole boundary condition is attributed to them.
    zero=[[0.,0.],[0.,0.],[0.,0.]]
    rr.extend([(r0,zero),(.42*o.a,zero),(.91*o.a,[[ue,he],[0.,0.],[0.,0.]]),
               (1.02*o.a,[[ue,he],[0.,0.],[0.,0.]])])
    rr.sort(key=lambda v:v[0])
    knots=np.array([p[0] for p in rr]);jets=[p[1] for p in rr]
    if np.diff(knots).min()<1.e-12:raise ValueError(('duplicate radial trace',np.diff(knots).min()))
    S=BPoly.from_derivatives(knots,jets);S1=S.derivative();S2=S.derivative(2)
    A=max(abs(S.c[:,:,1]).max(),1.e-7)
    B=(1+1/m)*abs(S1.c[:,:,0]).max()+(m+2)*abs(S.c[:,:,0]).max()/knots[0]
    scale=8.*(A+B+1.e-4)
    return (m,knots[0],knots[-1],S,S1,S2,scale),dict(m=m,entries=len(knots),
            bound_H=A/scale,bound_horizontal_gradient=B/scale,
            entrance_ratio_error=float(abs(uapprox-saved['U'][j])),normalization=scale)


def install(o,p):
    saved=np.load(next(Path(p).rglob('natural-flare-full-transfer.npz')))
    q=[source(o,m,saved) for m in [2,3]]
    o.waves=[a for a,b in q];return [b for a,b in q]


def move_upper(o,Z,amps,ops):
    field,mul,shift,smooth,unary=ops;xx,yy,zz=Z.transpose(2,0,1)
    Cx=np.zeros_like(xx);Cy=np.zeros_like(xx);H=np.zeros_like(xx)
    for w,amp in zip(o.waves,amps):
        m,lo,hi,S,S1,S2,mag=w
        rad=np.hypot(xx[:,0],yy[:,0]);valid=(rad>lo)&(rad<hi)
        if not valid.any():continue
        x=xx[valid];y=yy[valid]
        rad2=mul(x,x)+mul(y,y);r=rad[valid];rho=unary(rad2,r,1/(2*r),-1/(4*r**3))
        inv=unary(rho,1/r,-1/r**2,2/r**3);co=mul(x,inv);si=mul(y,inv)
        ct=co.copy();st=si.copy()
        for j in range(1,m):ct,st=mul(ct,co)-mul(st,si),mul(st,co)+mul(ct,si)
        if m==3:ct,st=st,-ct
        V=S(r);D=S1(r);E=S2(r)
        U=unary(rho,V[:,0],D[:,0],E[:,0])*(amp/mag)
        h=unary(rho,V[:,1],D[:,1],E[:,1])*(amp/mag)
        Cx[valid]+=mul(U,mul(co,ct)+mul(si,st)/m)
        Cy[valid]+=mul(U,mul(si,ct)-mul(co,st)/m)
        H[valid]+=mul(h,ct)
    # A positive vertical scalar reparametrization first, then a contraction
    # perturbation of the identity on each horizontal plane at its NEW height.
    cut=smooth(shift(zz,1.48)/1.32)
    zn=zz+mul(cut,H);cut2=smooth(shift(zn,1.48)/1.32)
    return np.stack([xx+mul(cut2,Cx),yy+mul(cut2,Cy),zn],axis=2)

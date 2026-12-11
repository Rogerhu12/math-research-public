"""Screen actual C2 polar spheres with two explicit Pöschl--Teller zero modes."""
import json
import os
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln


def profile(s,scale):
    root=np.sqrt(s)
    end=14/root
    y=np.unique(np.r_[np.linspace(0,4,140*scale+1),np.linspace(4,10,48*scale+1),
                      np.linspace(10,end,64*scale+1)])
    def rhs(y,v):
        u,lr,integ,lw=v
        t=np.tanh(root*y)
        p=t/root
        q=.5*(1-t*t)-p*p
        return [-q-u*u,-u,np.exp(2*lr),2*(u-p)]
    sol=solve_ivp(rhs,(0,end),[0,0,0,0],method='DOP853',rtol=8e-13,atol=2e-14,
                  dense_output=True)
    if not sol.success:raise RuntimeError(sol.message)
    u,lr,I,lw=sol.sol(y)
    p=np.tanh(root*y)/root
    q=.5*(1-s*p*p)-p*p
    r=np.exp(lr);w=np.exp(lw);h=r*r*w
    return y,tuple(v[:,None] for v in (u,I,p,q,r,w,h))


def geometry(data,amp,L,nq,roll=False):
    u,I,p,q,r,w,h=data
    a=amp
    ang=np.linspace(0,np.pi,nq)
    C,S=np.cos(ang)[None],np.sin(ang)[None]
    u1=-q-u*u
    v=-u-2*p
    k0=(u+p/2)/L
    k1=u*v/L
    k2=(-2*p*u1-4*u*q-2*u*u1+2*u*u*p)/L
    h2=-3*q+2*u*u+4*u*p
    X=r*(1+a*h*C)
    Y=-a*r*h*S/2
    Z=L*I+a*h*k0*C
    # Endpoints C=+/-1 give the azimuthal supremum of |F| at each y.
    D=2*np.sqrt(np.max(X[:,[0,-1]]**2+Z[:,[0,-1]]**2))
    ux=-u+a*h*v*C;uy=-a*h*v*S/2;uz=L+a*w*k1*C
    vx=-1.5*a*h*S;vy=1.;vz=-2*a*w*k0*S
    cx=vy*uz-vz*uy
    cy=vz*ux-vx*uz
    cz=vx*uy-vy*ux
    area=np.sqrt((r*cx)**2+(r*cy)**2+cz**2)
    nx,ny,nz=cx/area,cy/area,cz/area
    e=ux**2+uy**2+(r*uz)**2
    f=ux*vx+uy*vy+r*r*uz*vz
    g=vx**2+1+(r*vz)**2
    b11=nx*(q+2*u*u+a*h*h2*C)-ny*a*h*h2*S/2+nz*(-2*L*u+a*w*k2*C)
    b12=-nx*1.5*a*h*v*S-ny*u-2*nz*a*w*k1*S
    b22=nx*(-1-3*a*h*C)-ny*1.5*a*h*S-4*nz*a*w*k0*C
    H=(b11*g-2*b12*f+b22*e)/(2*area**2)
    K=(b11*b22-b12*b12)/area**2
    cv=abs(H)+np.sqrt(np.maximum(0,H**2-K))
    mx=float(np.max(cv));idx=np.unravel_index(np.argmax(cv),cv.shape)
    row=dict(e=a,Lambda=L,Dsample=float(D),mark_ratio=float(2*a/D),
             max_curvature=mx,focal_ratio=float(1/(mx*D)),
             maximum_index=[int(i) for i in idx],pole_abs_max=float(np.max(cv[-1])),
             waist_abs_max=float(np.max(cv[0])))
    if not roll:return row
    nh=r*r*(nx*nx+ny*ny)
    nz2=nz*nz
    B=r*(X*nx+Y*ny)
    A=Z*nz
    def feasible(rad):
        left=B-rad*nh;coef=A-rad*nz2
        if np.any((coef==0)&(left<=0)):return None
        pos=coef>0;neg=coef<0
        lo=max(0.,np.max(-left[pos]/coef[pos],initial=0))
        hi=np.min(-left[neg]/coef[neg],initial=np.inf)
        if not lo<hi:return None
        return lo+1 if np.isinf(hi) else (.5*hi if lo==0 else np.sqrt(lo*hi))
    lower,upper=0.,max(1,float(D))
    eta=feasible(0.)
    if eta is not None:
        for i in range(24):
            mid=.5*(lower+upper)
            v=feasible(mid)
            if v is None:upper=mid
            else:lower,eta=mid,float(v)
    row.update(weighted_support_ratio=float(lower/D),eta=eta,
               sampled_tube_ratio=float(min(1/mx,lower)/D))
    return row


def main():
    n=int(os.environ['PELL_WORD'])
    m=4*n+6
    ratio=Fraction(2*m,n*(n+1))
    s=float(ratio)
    # Neumann logarithmic derivative of P_nu^{-mu} at zero gives the exact J
    # for y=sqrt(s)*x, with y used for the normalized geometry above.
    mu=1/s
    nu=(np.sqrt(1+4*(1+s/2)/s**2)-1)/2
    gp=lambda x:gammaln(x)
    # P_nu^{-mu}(0) / P_{nu-1}^{-mu}(0)
    logratio=(gp((2-nu+mu)/2)+gp((1+nu+mu)/2)
              -gp((1-nu+mu)/2)-gp((2+nu+mu)/2))
    J=np.exp(logratio)/((mu-nu)*np.sqrt(s))
    y,data=profile(s,1)
    rows=[]
    amplitudes=[.20,.235,.255,.275,.29,.305,.315,.324,.332]
    for e in amplitudes:
        for lam in np.linspace(.37,1.24,40):
            row=geometry(data,e,float(lam),49)
            row['necessary_quality']=min(5*row['mark_ratio'],10*row['focal_ratio'])
            rows.append(row)
    rows.sort(key=lambda z:-z['necessary_quality'])
    yf,fine=profile(s,4)
    fine_rows=[]
    for old in rows[:24]:
        row=geometry(fine,old['e'],old['Lambda'],193,True)
        row['quality']=min(5*row['mark_ratio'],10*row['sampled_tube_ratio'])
        row['curvature_y']=float(yf[row['maximum_index'][0]])
        fine_rows.append(row)
    fine_rows.sort(key=lambda z:-z['quality'])
    result=dict(n=n,m=m,s_num=ratio.numerator,s_den=ratio.denominator,J_gamma=float(J),
                J_integrated=float(data[1][-1,0]),lambda1_lower=float(ratio**2/(2*ratio.numerator*(1+2*np.sqrt(1+s/2)+s))),
                number_coarse=len(rows),best=fine_rows[0],fine=fine_rows,coarse=rows)
    Path('pell_geometry.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    print('PELL_BODY',json.dumps({k:v for k,v in result.items() if k not in ('fine','coarse')},allow_nan=False),flush=True)
if __name__=='__main__':main()

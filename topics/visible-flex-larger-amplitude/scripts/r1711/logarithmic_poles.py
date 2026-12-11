"""Screen actual C2 polar spheres with two explicit Pöschl--Teller zero modes."""
import json
import os
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln


def profile(s,d,scale):
    root=np.sqrt(s)
    end=max(20/root,40.)
    y=np.unique(np.r_[np.linspace(0,4,140*scale+1),np.linspace(4,10,48*scale+1),
                      np.linspace(10,end,80*scale+1)])
    def rhs(y,z):
        v,lH,u,lG,I,lW=z
        t=np.tanh(root*y)
        p=t/root
        ds=d*(1-t*t)
        q=.5*(1-t*t)-p*p
        return [ds-v*v,v,-q+.75*ds-u*u,u,np.exp(-2*lG),-2*p+2*u-v]
    sol=solve_ivp(rhs,(0,end),[0,0,0,0,0,0],method='DOP853',rtol=8e-13,atol=2e-14,
                  dense_output=True)
    if not sol.success:raise RuntimeError(sol.message)
    v,lH,u,lG,I,lW=sol.sol(y)
    p=np.tanh(root*y)/root
    ds=d*(1-s*p*p)
    q=.5*(1-s*p*p)-p*p
    r=np.exp(lH-lG);w=np.exp(lW);h=w*r*r*np.exp(-2*lH)
    invH2=np.exp(-2*lH)
    return y,tuple(z[:,None] for z in (u,I,p,q,r,w,h,v,ds,invH2))


def geometry(data,amp,L,nq,roll=False):
    u,I,p,q,r,w,h,t,ds,invH2=data
    a=amp
    ang=np.linspace(0,np.pi,nq)
    C,S=np.cos(ang)[None],np.sin(ang)[None]
    u1=-q+.75*ds-u*u
    t1=ds-t*t
    v=-u-2*p
    k0=(u+p/2-.75*t)/L
    k1=(u-t)*v/L
    k2=( (t-2*p)*(u-t)*v+(u1-t1)*v+(u-t)*(-u1-4*(q+p*p)) )/L
    h2=-3*q-.75*ds+2*u*u+4*u*p
    X=r*(1+a*h*C)
    Y=-a*r*h*S/2
    Z=L*I+a*(r*r*w)*k0*C
    # Endpoints C=+/-1 give the azimuthal supremum of |F| at each y.
    D=2*np.sqrt(np.max(X[:,[0,-1]]**2+Z[:,[0,-1]]**2))
    ux=t-u+a*h*v*C;uy=-a*h*v*S/2;uz=L*invH2+a*w*k1*C
    vx=-1.5*a*h*S;vy=1.;vz=-2*a*w*k0*S
    cx=vy*uz-vz*uy
    cy=vz*ux-vx*uz
    cz=vx*uy-vy*ux
    area=np.sqrt((r*cx)**2+(r*cy)**2+cz**2)
    nx,ny,nz=cx/area,cy/area,cz/area
    e=ux**2+uy**2+(r*uz)**2
    f=ux*vx+uy*vy+r*r*uz*vz
    g=vx**2+1+(r*vz)**2
    b11=nx*(q+ds/4+2*u*(u-t)+a*h*h2*C)-ny*a*h*h2*S/2+nz*(-2*L*u*invH2+a*w*k2*C)
    b12=-nx*1.5*a*h*v*S+ny*(t-u)-2*nz*a*w*k1*S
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
    n=96
    frac=Fraction(os.environ['LIOUVILLE_WORD'])
    s=float(frac)
    allrows=[]
    for k in range(0,23):
        m=4*n+6-4*k
        d=(2*frac*n*(n+1)+2*m*(2*n+1)-m*m)/(Fraction(m*m,2)-2)
        if not 0<d<1:continue
        y,data=profile(s,float(d),1)
        rows=[]
        for e in (.29,.309,.322,.332):
            for lam in np.linspace(.41,.89,33):
                row=geometry(data,e,float(lam),41)
                row['necessary_quality']=min(5*row['mark_ratio'],10*row['focal_ratio'])
                rows.append(row)
        rows.sort(key=lambda z:-z['necessary_quality'])
        allrows.append(dict(m=m,d_num=d.numerator,d_den=d.denominator,
                            J=float(data[1][-1,0]),coarse=rows))
    ranking=sorted([(w['coarse'][0]['necessary_quality'],i) for i,w in enumerate(allrows)],reverse=True)
    for need,i in ranking[:6]:
        w=allrows[i]
        d=Fraction(w['d_num'],w['d_den'])
        y,dat=profile(s,float(d),4)
        fine=[]
        for old in w['coarse'][:6]:
            for e in [old['e']]:
                for lam in old['Lambda']+np.array([-.006,0,.006]):
                    row=geometry(dat,e,float(lam),129,True)
                    row['quality']=min(5*row['mark_ratio'],10*row['sampled_tube_ratio'])
                    row['curvature_y']=float(y[row['maximum_index'][0]])
                    fine.append(row)
        w['fine']=sorted(fine,key=lambda z:-z['quality'])
    best=max((w for w in allrows if 'fine' in w),key=lambda w:w['fine'][0]['quality'])
    z=dict(n=n,m=best['m'],s_num=frac.numerator,s_den=frac.denominator,
           d_num=best['d_num'],d_den=best['d_den'],J=best['J'],best=best['fine'][0],
           bodies=len(allrows),coarse_per_body=132,fine_rows_per_top_body=18)
    print('LIOUVILLE_BODY',json.dumps(z,allow_nan=False),flush=True)
    Path('liouville_geometry.json').write_text(json.dumps(dict(summary=z,records=allrows),allow_nan=False)+'\n')
if __name__=='__main__':main()

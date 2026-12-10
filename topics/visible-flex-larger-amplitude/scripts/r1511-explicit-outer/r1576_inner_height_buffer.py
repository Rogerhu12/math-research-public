"""Physical interior height buffers on the two fixed R1576 radial mothers."""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
from numpy.polynomial import Legendre
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.optimize import least_squares

OUT=Path('physical_inner_buffer_native')
OUT.mkdir(exist_ok=True)
a0=2.2456111384299042
h=P([1.,0.,a0,0.,-3.,0.,2.3])
xpoly=P([0.,1.]);y=P([0.,1.]);hh=h(1-y)
basis=[(4*xpoly*(1-xpoly))**3*Legendre.basis(i).convert(kind=P)(2*xpoly-1)
       for i in range(4)]
K=np.array([3.,15.]);J=np.array([2.,4.])
RIM=np.array([1.,0.,1.,0.])


def ivp(fun,a,b,z,ds=None,dense=False):
    v=solve_ivp(fun,(a,b),z,method="DOP853",rtol=1.3e-10,atol=2e-12,
                max_step=abs(b-a)/(ds or 10),dense_output=dense)
    if not v.success:raise RuntimeError(v.message)
    return v


def radius(x):
    d=1-x*x;t=np.sqrt(d);u=h(x);v=h.deriv()(x);z=h.deriv(2)(x);ww=h.deriv(3)(x)
    r=t*u;rp=t*v-x*u/t
    rpp=t*z-2*x*v/t-u/t**3
    rppp=t*ww-3*x*z/t-3*v/t**3-3*x*u/t**5
    return r,rp,rpp,rppp


def basic(x,z):
    r,rp,rpp,_=radius(x)
    return np.stack([z[1::2],-K*rpp*z[::2]/r],axis=1).ravel()


def regular():
    den=4*(2-y)**2*hh
    num=(y-4)*hh+8*(1-y)*(2-y)*hh.deriv()+4*y*(2-y)**2*hh.deriv(2)
    nn=20;g=[]
    for k in range(nn):
        g.append(((num.coef[k] if k<len(num.coef) else 0.)-sum(den.coef[i]*g[k-i] for i in range(1,min(k,den.degree())+1)))/den.coef[0])
    cls=(J+1)/2
    powers=np.ones((2,nn+1))
    for n in range(1,nn+1):
        powers[:,n]=-K*sum(g[k]*powers[:,n-1-k] for k in range(n))/(n*(n-1+2*cls))
    ys=.008
    def values(Y):
        pp=[P(row) for row in powers]
        b=np.array([u(Y) for u in pp]);bp=np.array([u.deriv()(Y) for u in pp])
        return np.stack([Y**cls*b,-Y**(cls-1)*(cls*b+Y*bp)],axis=1).ravel()
    sol=ivp(basic,1-ys,.26,values(ys),ds=64,dense=True).sol
    def get(x):
        if np.ndim(x)==0:return values(1-x) if x>=1-ys else sol(x)
        return np.stack([get(t) for t in x],axis=-1)
    return get,powers


class Window:
    def __init__(self,l,u,cen,pole):
        self.l=l;self.u=u;self.cen=cen;self.pole=pole
        self.left=cen(l)
        t=pole(u).reshape(2,2).copy();t[:,1]*=1-u
        self.target=t/np.linalg.norm(t,axis=1)[:,None]
        self.bc=np.array([np.pad(b.coef,(0,10-len(b.coef))) for b in basis])
        self.vc=np.array([np.pad(b.deriv().coef,(0,10-len(b.deriv().coef))) for b in basis])/(u-l)
        self.cache={}
    def coeff(self,x):
        t=(x-self.l)/(self.u-self.l)
        p=t**np.arange(10)
        return self.bc@p,self.vc@p
    def solve(self,params,extract=False):
        key=tuple(params)
        if not extract and key in self.cache:return self.cache[key]
        l=self.l;u=self.u
        hh0,hh1,hh2=h.coef,h.deriv().coef,h.deriv(2).coef
        def dg(x,z):
            t=(x-l)/(u-l);basis,db=self.coeff(x)
            v=params@basis;vp=params@db
            ph=np.polynomial.polynomial.polyval(x,hh0);ph1=np.polynomial.polynomial.polyval(x,hh1)
            ph2=np.polynomial.polynomial.polyval(x,hh2);dx=1-x*x
            rx=-x/dx+ph1/ph
            rr=-1/dx**2-2*x*ph1/(dx*ph)+ph2/ph
            a=z[:8].reshape(2,4);ap=z[8:16].reshape(2,4)
            az=vp*ap-K[:,None]*(rr-vp*rx)*a
            az[:,1:]+=np.outer(ap[:,0]+K*rx*a[:,0],db[:3])
            zvel=np.exp(v)/(u-l)
            return np.r_[ap.ravel(),az.ravel(),zvel,zvel*basis[:3]]
        ini=np.zeros(20)
        ini[:8].reshape(2,4)[:,0]=self.left[::2]
        ini[8:16].reshape(2,4)[:,0]=self.left[1::2]
        v=ivp(dg,l,u,ini,ds=12,dense=extract)
        if extract:return v.sol
        z=v.y[:,-1];a=z[:8].reshape(2,4);ap=z[8:16].reshape(2,4)*(1-u)
        den=np.hypot(a[:,0],ap[:,0]);t=self.target
        wr=t[:,1,None]*a-t[:,0,None]*ap
        f=wr[:,0]/den
        df=wr[:,1:]/den[:,None]-f[:,None]*(a[:,0,None]*a[:,1:]+ap[:,0,None]*ap[:,1:])/den[:,None]**2
        val=np.r_[f,z[16]-1];jac=np.vstack([df,z[17:]])
        self.cache[key]=val,jac
        return val,jac
    def controls(self,X,params):
        t=np.clip((X-self.l)/(self.u-self.l),0.,1.)
        vals=[]
        for j in range(3):
            vals.append(sum(e*b.deriv(j)(t)/(self.u-self.l)**j for e,b in zip(params,basis))
                             *((X>self.l)&(X<self.u)))
        return vals


def audit(win,params,H):
    x=np.sin(np.linspace(0,np.pi/2,341))[:-1]
    x=np.unique(np.r_[x,np.linspace(win.l,win.u,301),np.linspace(win.u,.998,91)])
    # Glue only inside a true unmodified outer window near the regular pole.
    # Both branches solve precisely the same equation there.
    u=win.u;v=u+(1-u)*.16
    sol=win.solve(params,True)
    zsol=sol(u);old=np.stack([zsol[:8].reshape(2,4)[:,0],zsol[8:16].reshape(2,4)[:,0]],axis=1)
    exterior=ivp(basic,u,v,old.ravel(),ds=16,dense=True).sol
    pr=win.pole(u).reshape(2,2); wt=np.array([1.,1-u])
    scale=np.sum(pr*old*wt**2,axis=1)/np.sum((pr*wt)**2,axis=1)
    raw=win.pole(x).reshape(2,2,-1)*scale[:,None,None]
    before=np.zeros_like(raw);im=x<win.l;ib=(x>=win.l)&(x<=u);ic=(x>u)&(x<v)
    before[:,:,im]=win.cen(x[im]).reshape(2,2,-1)
    zbuf=sol(x[ib]);before[:,0,ib]=zbuf[:8].reshape(2,4,-1)[:,0]
    before[:,1,ib]=zbuf[8:16].reshape(2,4,-1)[:,0]
    before[:,:,ic]=exterior(x[ic]).reshape(2,2,-1);before[:,:,x>=v]=raw[:,:,x>=v]
    v0,v1,v2=win.controls(x,params)
    r,r1,r2,r3=radius(x);Z1=H*np.exp(v0);Z2=Z1*v1
    z=cumulative_simpson(Z1,x=x,initial=0.)
    coeff=(r2-v1*r1)/r
    coeff1=(r3-v2*r1-v1*r2)/r-coeff*r1/r
    def ajets(ar):
        a,b=ar[:,0],ar[:,1]
        c=v1*b-K[:,None]*coeff*a
        d=v2*b+v1*c-K[:,None]*(coeff1*a+coeff*b)
        return np.array([a,b,c,d])
    left=ajets(before);right=ajets(raw)
    ts=np.clip((x-u)/(v-u),0.,1.);el=P([0,0,0,0,35,-84,70,-20])
    blends=[el.deriv(k)(ts)/(v-u)**k for k in range(4)]
    from math import comb
    aa=[]
    for k in range(4):
        aa.append(left[k]+sum(comb(k,l)*blends[l]*(right[k-l]-left[k-l]) for l in range(k+1)))
    a,ap,app,appp=aa
    M=(J*J)[:,None];k=K[:,None]
    nu=r*ap+k*r1*a;nu1=r*app+(k+1)*r1*ap+k*r2*a
    nu2=r*appp+(k+2)*r1*app+(2*k+1)*r2*ap+k*r3*a
    f=-nu/(M*Z1);fp=-(nu1-v1*nu)/(M*Z1)
    fpp=-(nu2-2*v1*nu1+(v1**2-v2)*nu)/(M*Z1)
    speed=np.hypot(r1,Z1);curv=(r1*Z2-r2*Z1)/speed**3
    support=(r*Z1-z*r1)/speed
    q=np.arange(72)*2*np.pi/72
    cs=np.cos(J[:,None]*q);sn=np.sin(J[:,None]*q)
    cPole=H/h(1)**2;polefactor=3*scale[0]/(4*H*np.sqrt(2)*h(1))
    def metric_price(weights):
        normal=[]
        def plane(Ar,Az,Af):
            return np.stack([np.einsum('j,jn,jq->nq',weights,Ar,cs),
                             np.einsum('j,jn,jq->nq',weights,Az,sn),
                             np.einsum('j,jn,jq->nq',weights,Af,cs)],axis=-1)
        X=plane(a,-a/J[:,None],f);X[...,0]+=r[:,None];X[...,2]+=z[:,None]
        dx=plane(ap,-ap/J[:,None],fp);dx[...,0]+=r1[:,None];dx[...,2]+=Z1[:,None]
        dq=np.stack([np.einsum('j,jn,jq->nq',weights,(1/J-J)[:,None]*a,sn),
                     np.zeros((len(x),len(q))),
                     np.einsum('j,jn,jq->nq',weights,-J[:,None]*f,sn)],axis=-1)
        dq[...,1]+=r[:,None]
        dxx=plane(app,-app/J[:,None],fpp);dxx[...,0]+=r2[:,None];dxx[...,2]+=Z2[:,None]
        dxq=np.stack([np.einsum('j,jn,jq->nq',weights,(1/J-J)[:,None]*ap,sn),
                      np.zeros((len(x),len(q))),
                      np.einsum('j,jn,jq->nq',weights,-J[:,None]*fp,sn)],axis=-1)
        dxq[...,1]+=r1[:,None]
        dqq=plane((1-M)*a,(1/J-J)[:,None]*a,-M*f);dqq[...,0]-=r[:,None]
        cross=np.cross(dx,dq);area=np.linalg.norm(cross,axis=-1)
        N=cross/np.maximum(area[:,:,None],1e-28)
        dot=lambda u,v:np.sum(u*v,axis=-1)
        E,F,G=dot(dx,dx),dot(dx,dq),dot(dq,dq)
        l,mm,n=dot(N,dxx),dot(N,dxq),dot(N,dqq)
        Hm=(G*l-2*F*mm+E*n)/(2*np.maximum(area**2,1e-28))
        Kg=(l*n-mm**2)/np.maximum(area**2,1e-28)
        C=max(float(np.max(np.abs(Hm)+np.sqrt(np.maximum(Hm*Hm-Kg,0.)))),
              abs(cPole)+abs(2*weights[0]*polefactor))
        D=2*max(float(np.max(np.linalg.norm(X,axis=-1))),H)
        return dict(D=D,C=C,CD=C*D,areaMin=float(np.min(area/(speed*r)[:,None]))),np.stack([E,F,G])
    base,D0=max(cPole,np.max(abs(curv)),np.max(Z1/(r*speed))),2*max(H,max(np.hypot(r,z)))
    gerr=np.max(abs(r1*ap+Z1*fp)/speed**2,axis=1)
    values=[]
    for eps in (.06,.15,.25):
        for direction in [(1.,0.),(0.,1.),(1.,1.),(1.,-1.)]:
            weights=eps*np.array(direction)
            minus,im=metric_price(-weights)
            plus,ip=metric_price(weights)
            err=[np.max(abs(ip[i]-im[i])/den) for i,den in enumerate([im[0],np.sqrt(im[0]*im[2]),im[2]])]
            # Opposite waist points at q=0. This is a lower witness, not max material.
            gap=abs(abs(1+sum(weights))-abs(1-sum(weights)))
            values.append(dict(eps=eps,direction=direction,minus=minus,plus=plus,
                               pairGram=list(map(float,err)),waistPairGap=gap,witness=gap/minus['D']))
    return dict(H=H,referenceD=D0,referenceC=base,referenceCD=base*D0,supportOverD=min(support)/D0,
                polarAmplitude=scale.tolist(),linearGram=gerr.tolist(),heightMismatch=float(z[-1]+H*(1-x[-1])-H),
                maxHeight=np.max(abs(f),axis=1).tolist(),maxRadial=np.max(abs(a),axis=1).tolist(),
                finite=values)


def main():
    cen=ivp(basic,0.,.995,RIM,ds=100,dense=True).sol
    pole,powers=regular()
    rows=[]
    for l,u in [(.32,.94),(.46,.96),(.58,.97),(.68,.98),(.78,.985)]:
        win=Window(l,u,cen,pole)
        cor=cen(u).reshape(2,2); pr=pole(u).reshape(2,2)
        # If ahat~(1-x)^((1-j)/2) and preg~(1-x)^((1+j)/2),
        # det(ahat,preg) in x equals -j times the irregular coefficient.
        irregular=-(cor[:,0]*pr[:,1]-cor[:,1]*pr[:,0])/J
        print('BASE_BUFFER '+json.dumps(dict(l=l,u=u,irregular=irregular.tolist(),
                      waistSlope=cor[:,1].tolist(),poleSlope=pr[:,1].tolist())),flush=True)
        for fixed in (-.9,0.,.9):
            for seed in ([0,0,0],[.35,-1.25,.55]):
                def at(k):return win.solve(np.r_[k,fixed])
                sol=least_squares(lambda k:at(k)[0],seed,jac=lambda k:at(k)[1],
                        bounds=(-4.5,4.5),gtol=2e-12,ftol=2e-12,xtol=2e-12,max_nfev=40)
                v=np.r_[sol.x,fixed];res,jac=at(v[:3])
                row=dict(l=l,u=u,fixed=fixed,seed=seed,coeff=v.tolist(),calls=sol.nfev,
                         phaseHeightResidual=res.tolist(),svals=np.linalg.svd(jac,compute_uv=False).tolist(),
                         irregular=irregular.tolist(),prices=[])
                if np.max(abs(res))<2e-6:
                    row['prices']=[audit(win,v,H) for H in (1.46,1.60)]
                rows.append(row)
                (OUT/'buffer.json').write_text(json.dumps(rows,allow_nan=False))
                print('TRUE_BUFFER '+json.dumps(dict(l=l,u=u,f=fixed,seed=seed,vec=v.tolist(),
                        calls=sol.nfev,res=res.tolist(),minimum=min(row['svals']),
                        priced=[dict(H=z['H'],CD=z['referenceCD'],sup=z['supportOverD'],
                             lin=z['linearGram'],height=z['maxHeight'],
                             minStrongCD=min((max(c['minus']['CD'],c['plus']['CD'])
                                     for c in z['finite'] if c['witness']>=.2),default=None))
                               for z in row['prices']])),flush=True)
    print('ALL_TRUE_BUFFERS '+str(len(rows)),flush=True)


if __name__=='__main__':main()

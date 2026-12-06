"""Floating optical maps for the saved smooth whole-sphere trial."""
import sys, json, numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from numpy.linalg import lstsq
from pathlib import Path

def periodic(x, f, targets, period, der=0):
    # x strictly increasing over one full circle, at an arbitrary lifted phase.
    xx=np.r_[x,x[0]+period]
    ff=np.r_[f,f[0]]
    return CubicSpline(xx,ff,bc_type="periodic")(np.mod(targets-x[0],period)+x[0],nu=der)

def inverse(theta,image,targets,period):
    return targets+periodic(image,theta-image,targets,period)

def field(z,alpha,n,m):
    freq=m*np.arange(1,n+1)
    z0=z[4]
    return (z0+z[5:5+n]@np.cos(np.outer(freq,alpha)),z[5+n:]@np.sin(np.outer(freq,alpha)))

def observe(file,ntheta=144,harm=32,m=2,oc=4.0):
    data=json.loads(Path(file).read_text())
    rows=np.asarray(data['rows']); n=data['n'];eps=data['eps']; roots=data['rt']; left,right=roots[0],roots[-1]
    if any(i>left and i<right-1 for i in roots):raise ValueError(f'multiple turning circles {roots}')
    right=roots[1]
    th=np.linspace(0,2*np.pi/m,ntheta,endpoint=False); period=2*np.pi/m
    T0,K,w,u=rows[:,:4].T; rho=np.sqrt((1-u)*(1+u))
    freq=m*np.arange(1,n+1)
    Aq=(1+eps*(rows[:,4,None]+rows[:,5:5+n]@np.cos(np.outer(freq,th))))*rho[:,None]
    Ap=eps*(rows[:,5+n:]@np.sin(np.outer(freq,th)))*rho[:,None]
    As=(Ap**2+K[:,None])/Aq
    # Components of X-O in the moving orthonormal meridian, angular, normal frame.
    co,si=np.cos(th),np.sin(th)
    d=eps*rows[0,5] if m==2 else 0
    aa=np.hypot(1,d)
    uz=rho[0]*(aa-d*np.cos(2*th)); vz=rho[0]*d*np.sin(2*th);ur=np.sqrt(1-uz**2)
    vbl=vz*uz/ur; vt=np.sqrt(1-vz**2-vbl**2)
    U=np.array([ur*co,ur*si,uz]).T; V=np.array([-vt*si-vbl*co,vt*co-vbl*si,vz]).T
    NN=np.cross(U,V); rel=np.array([w[0]*co,w[0]*si,w[0]*uz/2-oc]).T
    vec=np.array([(rel*U).sum(axis=1),(rel*V).sum(axis=1),(rel*NN).sum(axis=1)])
    SS=np.zeros((right-left+1,ntheta))
    def xd(x,ww,pp,ss):
        return np.array([ww+ss*x[2],pp*x[2],-ss*x[0]-pp*x[1]])
    for i in range(right+1):
        if i>=left: SS[i-left]=vec[2]
        if i==right:break
        dt=T0[i+1]-T0[i];wm=(w[i]+w[i+1])/2;pm=(Ap[i]+Ap[i+1])/2;sm=(As[i]+As[i+1])/2
        d0=xd(vec,w[i],Ap[i],As[i]);d1=xd(vec+dt/2*d0,wm,pm,sm)
        d2=xd(vec+dt/2*d1,wm,pm,sm);d3=xd(vec+dt*d2,w[i+1],Ap[i+1],As[i+1])
        vec=vec+dt/6*(d0+2*d1+2*d2+d3)
    plus=np.zeros((right-left+1,ntheta));plus[0]=th
    def speed(z,alpha,rootk):
        av,bv=field(z,alpha,n,m)
        return -(eps*bv+rootk/np.sqrt((1-z[3])*(1+z[3])))/(1+eps*av)
    tt=T0[left:right+1];good=np.r_[True,np.diff(tt)>1e-12]
    ip=PchipInterpolator(tt[good],rows[left:right+1][good],axis=0)
    for ii in range(left,right):
        i=ii-left
        a,b=rows[ii],rows[ii+1];dt=b[0]-a[0];p=plus[i]
        # Midpoint resolves nonlinear dependence of the physical field
        # inside each radial interval. The dense input resolves sqrt(-k).
        mid=ip((b[0]+a[0])/2) if "--pchip-stage" in sys.argv else (a+b)/2
        k0=np.sqrt(max(0,-a[1]));k1=np.sqrt(max(0,-b[1]));km=np.sqrt(max(0,-mid[1]))
        g0=speed(a,p,k0);g1=speed(mid,p+dt*g0/2,km);g2=speed(mid,p+dt*g1/2,km);g3=speed(b,p+dt*g2,k1)
        plus[i+1]=p+dt/6*(g0+2*g1+2*g2+g3)
    minus=th[None,:]-(plus-th[None,:])[:,(-np.arange(ntheta))%ntheta]
    ret=inverse(th,minus[-1],plus[-1],period)
    hf=m*np.arange(1,harm+1)
    P=np.sin(np.outer(ret,hf))-np.sin(np.outer(th,hf))
    coeff=lstsq(np.column_stack([P,-np.ones(ntheta)]),th-ret,rcond=None)[0]
    cc,omega=coeff[:-1],coeff[-1];T=-omega/2
    def left_h(a):
        return a+np.sin(np.outer(a,hf))@cc
    def right_h(a):
        return left_h(inverse(th,plus[-1],a,period))-T
    err=left_h(ret)-left_h(th)-omega
    dx=1+np.cos(np.outer(th,hf))@(hf*cc)
    print(json.dumps(dict(nmode=m,samples=ntheta,harm=harm,omega=omega/period,T=T,
        residual=float(np.max(abs(err))),minDerivative=float(np.min(dx)),maxDerivative=float(np.max(dx)),
        supportMin=float(np.min(abs(SS))),qmin=float(np.min(Aq[left:right])))),flush=True)
    return dict(th=th,period=period,T=T,T0=T0[left:right+1],K=K[left:right+1],
                w=w[left:right+1],u=u[left:right+1],Ap=Ap[left:right+1],Aq=Aq[left:right+1],SS=SS,plus=plus,minus=minus,
                left_h=left_h,right_h=right_h,omega=omega)



from scipy.integrate import trapezoid

def polar_series(r, a):
    # Four points plus the origin. An orthogonal fit on the scaled cell
    # avoids subtracting close values of the small characteristic speed.
    ix=np.flatnonzero((r>1e-10)&(r<.00006))
    if len(ix)<5:ix=np.flatnonzero(r>1e-10)[:5]
    ix=ix[:12]
    L=r[ix[-1]]
    n=min(len(ix)-1,4)
    P=np.polynomial.polynomial.polyfit(r[ix]/L,a[ix],n)
    return [P[i]/L**i for i in range(3)]

def half(a,side,F):
    tt=a['T0'];th=a['th'];period=a['period'];n=len(th);T=a['T']
    edge=(.75*T)**(2/3)
    ids=np.arange(len(tt)) if side==0 else np.arange(len(tt)-1,-1,-1)
    sign=1 if side==0 else -1
    zt=sign*(tt[ids]-tt[ids[0]])
    good=np.r_[True,np.diff(zt)>1e-12];ids=ids[good];s=zt[good];root=ids[0]
    k=a['K'][ids];q=a['Aq'][ids];p=a['Ap'][ids];w=a['w'][ids];sp=a['SS'][ids]
    # k/s is regular at each simple turning circle.
    kr=np.divide(k,s,out=np.zeros_like(k),where=s!=0)
    k0,k1,k2=polar_series(s,kr);kr[0]=k0
    enc=lambda v:PchipInterpolator(s,v,axis=0)
    kp=enc(kr);wp=enc(w);Sp=enc(sp);Qp=enc(q);Pp=enc(p)
    inH=(a['left_h'] if side==0 else a['right_h'])(th)
    mode=round(2*np.pi/period)
    fr=1j*mode*n*np.fft.fftfreq(n)
    def diff(x):return np.fft.ifft(np.fft.fft(x,axis=-1)*fr,axis=-1).real
    ap=1+diff(inH-th);c0=-sign*p[0]/q[0];d0=np.sqrt(-k0)/q[0]
    _,dq,_=polar_series(s,q);_,sw,_=polar_series(s,sp)
    d1=d0*(.5*k1/k0-dq/q[0]);A1=-c0*ap
    psi0=(2/3)*d0*ap;psi1=(2/5)*(d0*diff(A1)+d1*ap-c0*diff(psi0))
    lam=(1.5*psi0)**(2/3)
    l0=.25*np.log(-k0)-.5*np.log(w[0])-np.log(abs(sp[0]))-(1/6)*np.log(1.5*psi0)
    l1=(.25*k1/k0-.5*sign*a['u'][root]-sw/sp[0]-psi1/(6*psi0)+c0*diff(l0))/lam
    L1fun=CubicSpline(np.r_[inH,inH[0]+period],np.r_[l1,l1[0]],bc_type='periodic')
    l1out=L1fun((th-inH[0])%period+inH[0])
    H=inH-th
    b=np.zeros(n)
    ox=[];ol=[];ot=[];ov=[];level=[];osh=[]
    def rhs(z, A,B):
        t=z*z;c=-sign*Pp(t)/Qp(t);d=z*np.sqrt(max(0.,-kp(t)))/Qp(t)
        ap=1+diff(A);bp=diff(B)
        return 2*z*(-c*ap+d*bp),2*z*(-c*bp+d*ap)
    tprev=0
    for i in range(1,len(s)):
        # Follow both phases as a symmetric 2 by 2 system; no subtraction
        # of close inverse angular maps is used to find the root distance.
        z0=np.sqrt(s[i-1]);z1=np.sqrt(s[i]);cfl=n*mode*(np.max(abs(p[i]))+np.sqrt(abs(k[i])))/min(q[i])*(s[i]-s[i-1])
        count=max(1,int(np.ceil(cfl/1.6)))
        dz=(z1-z0)/count
        for j in range(count):
            z=z0+j*dz
            kA,kB=rhs(z,H,b);lA,lB=rhs(z+dz/2,H+dz*kA/2,b+dz*kB/2)
            mA,mB=rhs(z+dz/2,H+dz*lA/2,b+dz*lB/2);nA,nB=rhs(z+dz,H+dz*mA,b+dz*mB)
            H=H+dz/6*(kA+2*lA+2*mA+nA);b=b+dz/6*(kB+2*lB+2*mB+nB)
        t=s[i]
        ph=th+H;px=1+diff(H);bx=diff(b);co=-sign*p[i]/q[i];E=np.sqrt(max(0.,-k[i]))/q[i]
        if np.any(b<=0) or min(px)<=0:raise ValueError(('angular map',side,i,min(b),min(px)))
        x=(1.5*b)**(2/3);vs=-co*bx+E*px;ps=-co*px+E*bx;xx=bx/np.sqrt(x);xt=vs/np.sqrt(x)
        J=E*(px*px-bx*bx)/np.sqrt(x)
        Ls=.25*kp(t,1)/kp(t)-.5*wp(t,1)/w[i]-Sp(t,1)/sp[i]-(vs/b-1.5/t)/6
        Lt=-diff(sp[i])/sp[i]-bx/(6*b)
        lx=(Ls*px-Lt*ps)/J
        lp=(xt*Lt-xx*Ls)/J
        vv=2*np.sign(sp[i])*w[i]*q[i]*x/(abs(sp[i])*(px*px-bx*bx))
        def out(v):return periodic(ph,v,th,period)
        ox.append(out(x));ol.append(out(lx));ot.append(out(lp));ov.append(out(vv));osh.append(t)
        if min(x)>1.04*edge:break
    xx,ll,lt,vv=[np.asarray(v) for v in (ox,ol,ot,ov)]
    print(json.dumps(dict(side=side,rootLxiMin=float(min(l1)),rootLxiMax=float(max(l1)),rootQMin=float(min(q[0])),rootK1=float(k0),rows=len(xx))),flush=True)
    coll=[]
    for frac in F:
        lower=edge*frac
        batch=[]
        for j in range(n):
            x=xx[:,j]
            good=np.r_[True,np.diff(x)>1e-13]
            xxj=x[good];g=np.r_[lower,xxj[(xxj>lower)&(xxj<edge)],edge];y=np.sqrt(g)
            if not x[0]<lower<edge<xxj[-1]:raise ValueError((x[0],lower,edge,xxj[-1]))
            lx,lp,V=[np.interp(g,xxj,u[good,j]) for u in (ll,lt,vv)]
            f=(lx-l1out[j])/g
            # z=sqrt(x) quadrature regularizes the turning endpoint.
            # Extrapolate only the omitted interval by its first value;
            # the distinct lower fractions measure this unvalidated term.
            front=(l1out[j]-lx[-1])/np.sqrt(edge)
            d2=front-trapezoid(f,y)-f[0]*y[0]
            rx=-2*(trapezoid(lx**2,y)+l1out[j]**2*y[0])
            angle=2*trapezoid(g*lp**2,y)+2/3*y[0]**3*lp[0]**2
            pot=2*trapezoid(V,y)+2/3*V[0]*y[0]
            batch.append((d2,rx,angle,pot))
        terms=np.mean(batch,axis=0);coll.append(terms)
        print(json.dumps(dict(side=side,cutfrac=frac,extrapolatedTerms=terms.tolist(),sum=float(sum(terms)))),flush=True)
    return np.array(coll)
def run():
    path,ntheta,harm,mode,center=sys.argv[1:6]
    a=observe(path,int(ntheta),int(harm),int(mode),float(center));F=[float(x) for x in sys.argv[6:] if not x.startswith('--')]
    u=half(a,0,F);v=half(a,1,F)
    for f,b in zip(F,(np.sum(u+v,axis=1)/2-5/(18*a['T']))/(-np.pi*int(mode))):
        print(json.dumps(dict(cutfrac=f,betaExtrapolated=float(b))),flush=True)
if __name__=='__main__':run()

"""Complete material Gram derivatives after the true geodesic chart is matched to its physical product waist."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from forced_jacobi_disk import local
from registered_seat import Register,smooth


def cap_tape(W,fields,levels):
    arr=fields['geodesic_state'];radii=fields['r'];n=arr.shape[1];nv=W.count*3
    r0=.8e-4*512/768;u=fields['angle']
    initial_l=r0*np.linalg.norm(W.jets(r0,u)[0],axis=1)
    init=np.stack([u,u,initial_l,initial_l,np.ones(n)],axis=1)
    st=init
    old=local(W,r0,st)
    a=np.zeros((n,nv));b=a.copy();bp=a.copy()
    an=np.zeros((len(levels),n,nv));bn=an.copy();hn=an.copy();bpn=an.copy();ok=np.zeros((len(levels),n),bool)
    for r,new in zip(radii,arr):
        current=local(W,r,new)
        h=(new[:,2]-st[:,2])[:,None]
        aa=a+h*(old[0]+current[0])/2
        bb=((1-h*h*old[3]/4)*b+h*bp+h*h*(old[1]+current[1])/4)/(1+h*h*current[3]/4)
        bpp=bp+h*(old[1]+current[1]-old[3]*b-current[3]*bb)/2
        valid=(st[None,:,2] < levels) & (new[None,:,2]>=levels)
        ii,jj=np.nonzero(valid)
        if len(ii):
            f=((levels[ii,jj]-st[jj,2])/h[jj,0])[:,None]
            an[ii,jj]=(1-f)*a[jj]+f*aa[jj];bn[ii,jj]=(1-f)*b[jj]+f*bb[jj]
            bpn[ii,jj]=(1-f)*bp[jj]+f*bpp[jj];hn[ii,jj]=(1-f)*old[2][jj]+f*current[2][jj];ok[ii,jj]=True
        a,b,bp,st,old=aa,bb,bpp,new,current
    return an,bn,bpn,hn,ok,a,b,bp


def dtheta(v,axis=0):
    v=np.moveaxis(v,axis,0);n=len(v)
    k=np.arange(n//2+1).reshape((-1,)+(1,)*(v.ndim-1))
    return np.moveaxis(np.fft.irfft(1j*k*np.fft.rfft(v,axis=0),axis=0,n=n),0,axis)


def frames(R,reg,x,starts):
    J=np.array([R.W.target_j(t) if t<=R.W.target_length else R.R*R.j(reg.join-t)[0] if t<reg.join else R.R for t in x])[:,None]
    x=x[:,None];y=reg.L0-x;cl,clp=smooth(x,starts[0],reg.join);cu,cup=smooth(x,starts[1],reg.join)
    c=reg.co;s=reg.si;d=reg.L-y/c-x;e=reg.beta-reg.theta-reg.shift-y*s/(R.R*c)
    ell=x+cl*d;ex=1+clp*d+cl*(1/c-1);ew=cl*(reg.Lp-y*s*reg.sip/c**3)
    bx=cup*e+cu*s/(R.R*c);bw=reg.thetap+cu*(reg.beta_p-reg.thetap-y*reg.sip/(R.R*c**3))
    j=np.array([f(ell[:,i]) for i,f in enumerate(reg.functions)]).T*reg.thetap
    jp=np.array([f(ell[:,i],1) for i,f in enumerate(reg.functions)]).T*reg.thetap
    k=bx/bw;P=ex-ew*k;U=ew/(J*bw);V=-j*k;Q=j/(J*bw)
    G=np.stack([P**2+V**2,np.sqrt(2)*(P*U+V*Q),U**2+Q**2],axis=2)
    return G,(y,cl,clp,cu,cup,ell,ew,bw,j,jp,J,k,P,U,V,Q)


def derive(R,cap,ann,x,starts):
    reg=Register(R,cap,ann,32)
    G,z=frames(R,reg,x,starts);y,cl,clp,cu,cup,ell,ew,bw,j,jp,J,k,P,U,V,Q=z
    av,bv,bpv,hv,done,a,b,bp=cap_tape(R.W,cap,ell)
    ss=ann['states'];ls=ss[:,:,2];js=ss[:,:,3];jps=ss[:,:,4]
    h=js[0,:,None]*bp-jps[0,:,None]*b;b0=b/js[0,:,None]
    mi=cumulative_trapezoid(1/js**2,x=ls,axis=0,initial=0)
    for u in range(len(a)):
        ii=np.flatnonzero(~done[:,u])
        if not len(ii):continue
        e=ell[ii,u]
        if min(e)<ls[0,u]-1e-9 or max(e)>ls[-1,u]+1e-9:raise ValueError('query outside traced physical hemisphere')
        jv,jd,iv=[np.interp(e,ls[:,u],v[:,u])[:,None] for v in (js,jps,mi)]
        ratio=b0[u]+iv*h[u];av[ii,u]=a[u];bv[ii,u]=jv*ratio;bpv[ii,u]=jd*ratio+h[u]/jv
    end=b0+h*mi[-1,:,None];be=js[-1,:,None]*end;bpe=jps[-1,:,None]*end+h/js[-1,:,None]
    s=reg.si[:,None];c=reg.co[:,None];dL=-a+s/c*be;dbeta=be/(R.R*c);di=c*bpe
    ig=s*di/c**3;tg=di/c**3;add=lambda v:v[...,None]
    d=dL-add(y)*ig;e=dbeta-dbeta.mean(axis=0)-add(y)*tg/R.R
    de=add(cl)*d;dex=add(clp)*d+add(cl)*ig;dew=add(cl)*(dtheta(dL)-add(y)*dtheta(ig))
    dbx=add(cup)*e+add(cu)*tg/R.R;dbw=add(cu)*(dtheta(dbeta)-add(y)*dtheta(tg)/R.R)
    bomega=dtheta(bv,axis=1)-bpv*add(ew)
    dj=add(j)*hv+bomega+(av+de)*add(jp)
    dk=(dbx-add(k)*dbw)/add(bw);p=dex-add(k)*dew-add(ew)*dk
    u=(dew-add(ew/bw)*dbw)/add(J*bw);v=-add(k)*dj-add(j)*dk;q=(dj-add(j/bw)*dbw)/add(J*bw)
    dG=np.stack([2*(add(P)*p+add(V)*v),np.sqrt(2)*(add(U)*p+add(P)*u+add(Q)*v+add(V)*q),
                 2*(add(U)*u+add(Q)*q)],axis=2)
    if not np.isfinite(dG).all():raise ValueError('nonfinite registered tensor differential')
    return G,dG

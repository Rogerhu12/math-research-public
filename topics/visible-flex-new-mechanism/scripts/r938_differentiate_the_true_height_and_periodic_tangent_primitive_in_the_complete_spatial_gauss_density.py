"""Differentiate actual height and the Fourier angular primitive at fixed world azimuth on the restored density."""
import numpy as np

TAU=2*np.pi


def angular_weights(theta):
    th=np.asarray(theta)
    if min(np.diff(th))<=0 or th[-1]-th[0]>=TAU:raise ValueError("Expected ordered unique angles in one period")
    steps=np.diff(np.r_[th,th[0]+TAU])
    return (np.roll(steps,1)+steps)/(2*TAU)


def prepare(G,y,theta,kmax):
    """Return the unweighted coefficient rows once at each material radius."""
    y=np.asarray(y);theta=np.asarray(theta);p,t,K,c,cp,ph=G.radial(y)[1:]
    B,Bt,I=G.h.data(theta);Q=angular_weights(theta)
    j,d,h=G.profiles(y);modes=np.arange(1,kmax+1)
    return dict(theta=theta,p=p,t=t,ty=K*p*p,c=c,cp=cp,ph=ph,B=B,Bt=Bt,I=I,Q=Q,j=j,d=d,h=h,
                jm=j@G.map,dm=d@G.map,hm=h@G.map,modes=modes)


def station(G,D,i,linear=False):
    """All angular quadratures below integrate in the original material u via du=j dTheta."""
    th=D['theta'];p,t,ty,c,cp,ph=[D[k][i] for k in ('p','t','ty','c','cp','ph')]
    B,Bt,I,Q=[D[k] for k in ('B','Bt','I','Q')];J,Jy,H=[D[k][i] for k in ('j','d','h')]
    cc=G.coefficients_array
    hc=G.start+H@cc;jc=J@cc;dc=Jy@cc
    z=t+B@hc;q=Bt@hc;j=1+B@jc;v=cp+I@dc;phi=ph+I@(t*jc-hc);u=c+th+I@jc
    if min(j)<=0 or max(abs(z))>=1:raise ValueError("Outside regular Gauss chart")
    b=np.sqrt(1-z*z);a=b/j;d=q/(b*j);g=-v*a;h=ty*j/b-v*d
    co=np.cos(phi);sn=np.sin(phi)
    om=co*(d-g)-sn*(a+h)
    az=np.column_stack((-np.sin(th),np.cos(th),np.zeros(len(th))))
    n=np.column_stack((b*np.cos(th),b*np.sin(th),z));bz=np.cross(n,az)
    e=co[:,None]*az+sn[:,None]*bz;T=-sn[:,None]*az+co[:,None]*bz
    wt=Q*j;mu=wt@e;hm=p*(wt@T)
    k=D['modes']
    zf=np.exp(-1j*k[:,None]*u[None,:])
    f=zf@(wt[:,None]*om[:,None]*n)
    ca=f/(1j*k[:,None])
    phase=zf.T.conj();D0=2*(phase@ca).real
    # X_u/P=e-mean(e), X_y/P=T+I_u(omega*N); k=0 in the primitive is zero.
    U=e-mu;V=T+D0
    gram=np.stack((np.sum(U*U,axis=1)-1,np.sqrt(2)*np.sum(U*V,axis=1),np.sum(V*V,axis=1)-1),axis=1)
    res=dict(height=hm,period=TAU*p*mu,primitive=ca,gram=gram,mean_density=float(Q@j),u=u,
             longitude=th,omega=om,normal=n,tangent=e,radial=T)
    if not linear:return res
    def prod(base,angular):
        return np.einsum('r,ab->arb',base,angular).reshape(len(th),-1)
    Jr,Dr,Hr=[D[k][i] for k in ('jm','dm','hm')]
    dz=prod(Hr,B);dq=prod(Hr,Bt);dj=prod(Jr,B);dv=prod(Dr,I)
    du=prod(Jr,I);dph=prod(t*Jr-Hr,I)
    def mul(val,row):return val[:,None]*row
    da=-mul(z/(b*j),dz)-mul(a/j,dj)
    dd=mul(d*z/b**2,dz)+mul(1/(b*j),dq)-mul(d/j,dj)
    dg=-mul(v,da)-mul(a,dv)
    dh=mul(ty*j*z/b**3,dz)+mul(ty/b,dj)-mul(d,dv)-mul(v,dd)
    do=mul(co,dd-dg)-mul(sn,da+dh)-mul(sn*(d-g)+co*(a+h),dph)
    de=T[:,:,None]*dph[:,None,:]-n[:,:,None]*mul(sn/b,dz)[:,None,:]
    dT=-e[:,:,None]*dph[:,None,:]-n[:,:,None]*mul(co/b,dz)[:,None,:]
    dm=np.einsum('a,ad,an->dn',Q,e,dj)+np.einsum('a,adn->dn',wt,de)
    dht=p*(np.einsum('a,ad,an->dn',Q,T,dj)+np.einsum('a,adn->dn',wt,dT))
    amp=Q[:,None]*(mul(om,dj)+mul(j,do))
    angular=mul(wt*om,du);normal=mul(wt*om/b,dz)
    newf=np.stack([zf@(mul(n[:,l],amp)+mul(bz[:,l],normal))-
                   (1j*k)[:,None]*(zf@mul(n[:,l],angular)) for l in range(3)],axis=1)
    dc0=newf/(1j*k[:,None,None])
    dD=2*np.stack([(phase@dc0[:,l,:]+(phase@f[:,l])[:,None]*du).real for l in range(3)],axis=1)
    dU=de-dm[None,:,:];dV=dT+dD
    pair=lambda a,b:np.einsum('ad,adn->an',a,b)
    dgram=np.stack((2*pair(U,dU),np.sqrt(2)*(pair(V,dU)+pair(U,dV)),2*pair(V,dV)),axis=1)
    res.update(height_jac=dht,period_jac=TAU*p*dm,primitive_jac=dc0,gram_jac=dgram)
    return res

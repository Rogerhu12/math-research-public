"""Three native material moments and both true transverse and radial velocity variations."""
import numpy as np


WINDOWS = ((.054, .057, .590, .598), (.75715, .75745, .764, .766))
RETURN = (.769, .774)
FOOT, END = WINDOWS[0][0], RETURN[1]


def cuts():
    out = []
    for a, b, c, d in WINDOWS:
        for l, r, n in ((a,b,4),(b,c,12),(c,d,4)):
            out.extend(np.linspace(l,r,n+1))
    out.extend(np.linspace(*RETURN,9))
    return out


def gate(x,lo,hi):
    t = np.clip((x-lo)/(hi-lo),0.,1.)
    return t**3*(10.+t*(-15.+6.*t)), 30.*t**2*(1.-t)**2/(hi-lo)


def weights(s):
    width = np.diff(s)
    if len(s)<3 or np.any(width<=0.) or not np.isfinite(width).all():
        raise ValueError('R832 requires an entire increasing material period.')
    return .5*(np.r_[width,0.]+np.r_[0.,width])/(s[-1]-s[0])


def cov(s,jets,cross,radial):
    _,U,T=jets
    if not np.isfinite(jets).all() or not np.isfinite(cross).all() or not np.isfinite(radial).all():
        raise ValueError('Nonfinite original complete material ring.')
    w=weights(s);A=T[:,1:];tx=T[:,0]
    m=np.einsum('si,si->s',U,T)-cross
    C=A.T@(w[:,None]*A);k=A.T@(w*tx);h=A.T@(w*m)
    det=C[0,0]*C[1,1]-C[0,1]*C[1,0];z=det/(1.+np.trace(C))
    gc,dgc=gate(z,1.e-10,1.e-8)
    base=dict(C=C,k=k,h=h,det=det,pivot=z,gc=gc,dgc=dgc,m=m,
              weight=0.,v=np.zeros(3),delta=None,branch='transverse_guard')
    if gc==0.:return base
    n,gamma=np.linalg.solve(C,np.column_stack((-h,k))).T
    V=np.r_[0.,n];N=np.r_[1.,-gamma];H=U+V
    R=w@(np.einsum('si,si->s',H,H)-radial);B=(w@H)@N;D=N@N
    delta=B*B-D*R;gd,dgd=gate(delta,1.e-12,1.e-10)
    base.update(n=n,gamma=gamma,V=V,N=N,R=R,B=B,D=D,delta=delta,gd=gd,dgd=dgd,
                branch='radial_guard')
    if gd==0.:return base
    slope=np.sqrt(delta)
    a=(-R/(B+slope)) if B>=0. else (-B+slope)/D
    velocity=V+a*N
    weight=gc*gd
    base.update(a=a,slope=slope,unscaled_velocity=velocity,weight=weight,v=weight*velocity,
                branch='three_exact_moments' if weight==1. else 'true_smooth_transition')
    return base


def columns(s,jets,changes,base):
    _,U,T=jets;_,dU,dT=changes
    ncol=dT.shape[-1]
    if base['weight']==0.:return np.zeros((3,ncol))
    w=weights(s);A=T[:,1:];dA=dT[:,1:]
    m=base['m'];dm=np.einsum('sic,si->sc',dU,T)+np.einsum('sic,si->sc',dT,U)
    dC=np.einsum('s,sic,sj->ijc',w,dA,A)+np.einsum('s,si,sjc->ijc',w,A,dA)
    dk=np.einsum('s,sic,s->ic',w,dA,T[:,0])+np.einsum('s,si,sc->ic',w,A,dT[:,0])
    dh=np.einsum('s,sic,s->ic',w,dA,m)+np.einsum('s,si,sc->ic',w,A,dm)
    C=base['C'];n=base['n'];gamma=base['gamma']
    dn=np.linalg.solve(C,-dh-np.einsum('ijc,j->ic',dC,n))
    dgamma=np.linalg.solve(C,dk-np.einsum('ijc,j->ic',dC,gamma))
    dV=np.vstack((np.zeros((1,ncol)),dn));dN=np.vstack((np.zeros((1,ncol)),-dgamma))
    V,N,a=base['V'],base['N'],base['a']
    H=U+V;dH=dU+dV[None,:,:]
    dR=2.*np.einsum('s,si,sic->c',w,H,dH)
    dB=np.einsum('s,sic,i->c',w,dH,N)+(w@H)@dN
    dD=2.*N@dN
    ddelta=2.*base['B']*dB-base['D']*dR-base['R']*dD
    da=-np.einsum('s,si,sic->c',w,H+a*N,dH+a*dN[None,:,:])/base['slope']
    dv=dV+N[:,None]*da+a*dN
    ddet=C[1,1]*dC[0,0]+C[0,0]*dC[1,1]-C[0,1]*dC[1,0]-C[1,0]*dC[0,1]
    z=base['pivot'];dz=(ddet-z*(dC[0,0]+dC[1,1]))/(1.+np.trace(C))
    dg=base['gd']*base['dgc']*dz+base['gc']*base['dgd']*ddelta
    return base['weight']*dv+base['unscaled_velocity'][:,None]*dg


def native_moments(s,jets,cross,radial):
    _,u,t=jets;w=weights(s)
    m=np.einsum('si,si->s',u,t)-cross
    return dict(mixed_mean=w@m,transverse=t[:,1:].T@(w*m),
                radial_mean=w@(np.einsum('si,si->s',u,u)-radial),
                angular=np.einsum('si,si->s',t,t))


def primitive(nodes,values,window):
    """Velocity interpolation and exact panel integrals, with two open zero-velocity end bands."""
    a,b,c,d=WINDOWS[window]
    if nodes[0]!=a or nodes[-1]!=d or not np.all(np.diff(nodes)>0):
        raise ValueError('Both original window ends must be distinct native cuts.')
    wd=gate(nodes,a,b)[0]*(1.-gate(nodes,c,d)[0])
    shape=(-1,)+(1,)*(values.ndim-1)
    v=values*wd.reshape(shape)
    slope=np.zeros_like(v)
    slope[1:-1]=(v[2:]-v[:-2])/(nodes[2:]-nodes[:-2]).reshape(shape)
    widths=np.diff(nodes).reshape(shape)
    p=v[:-1];q=slope[:-1]*widths;r=3.*(v[1:]-v[:-1])-widths*(2.*slope[:-1]+slope[1:])
    t=2.*(v[:-1]-v[1:])+widths*(slope[:-1]+slope[1:])
    totals=widths*(p+q/2.+r/3.+t/4.)
    sums=np.concatenate((np.zeros_like(v[:1]),np.cumsum(totals,axis=0)))
    return dict(nodes=nodes,p=p,q=q,r=r,t=t,totals=sums,net=sums[-1])


def read(profile,ell):
    """Position, radial velocity and radial acceleration of the one physical primitive."""
    g=profile;knots=g['nodes'];i=np.clip(np.searchsorted(knots,ell,side='right')-1,0,len(knots)-2)
    width=knots[i+1]-knots[i]
    sh=(-1,)+(1,)*(g['net'].ndim)
    x=np.clip((ell-knots[i])/width,0.,1.).reshape(sh);w=width.reshape(sh)
    p,q,r,t=(g[k][i] for k in ('p','q','r','t'))
    pos=g['totals'][i]+w*x*(p+x*(q/2.+x*(r/3.+x*t/4.)))
    vel=p+x*(q+x*(r+x*t));acc=(q+x*(2.*r+3.*x*t))/w
    pos[ell<=knots[0]]=0.;pos[ell>=knots[-1]]=g['net']
    exterior=(ell<=knots[0])|(ell>=knots[-1]);vel[exterior]=0.;acc[exterior]=0.
    a,b=RETURN;u=np.clip((ell-a)/(b-a),0.,1.).reshape(sh)
    F=u**3*(10.+u*(-15.+6.*u));fp=30.*u**2*(1.-u)**2/(b-a)
    fpp=60.*u*(1.-u)*(1.-2.*u)/(b-a)**2
    for v,scalar in ((pos,F),(vel,fp),(acc,fpp)):
        v-=scalar*g['net'];v[ell>=b]=0.
    return pos,vel,acc

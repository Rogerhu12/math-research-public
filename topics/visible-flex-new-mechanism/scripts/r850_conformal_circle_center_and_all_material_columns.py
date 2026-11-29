"""Finite whole-circle disk center, exact derivative of every retained iteration."""
import numpy as np
from r821_true_material_closure_and_implicit_columns import ClosureUnavailable


def trapezoid(s):
    s=np.asarray(s,float);ds=np.diff(s)
    if len(s)<4 or np.any(ds<=0):raise ValueError('Strictly ordered complete material labels required.')
    return .5*(np.r_[0.,ds]+np.r_[ds,0.])


def arc_mass(t,P):
    """Largest mass in any closed angular interval of length .01 on the full circle."""
    order=np.argsort(np.angle(t));angles=np.angle(t)[order]
    extended=np.r_[angles,angles+2*np.pi];cs=np.r_[0.,np.cumsum(np.tile(P[order],2))]
    lo=np.arange(len(t));hi=np.searchsorted(extended,angles+.01,side='right')
    return float(np.max(cs[hi]-cs[lo]))


def transformed(t,a):
    return (t-a)/(1-np.conj(a)*t)


def energy(t,P,a):
    return P@np.log(abs(t-a)**2)-np.log1p(-abs(a)**2)


def solve(s,h,velocity,ref):
    v=np.asarray(velocity,float);h=np.asarray(h,float)
    if v.shape!=(len(s),3) or h.shape!=(len(s),) or ref not in (1,2):
        raise ValueError('A genuine full-ring source and two finite representations are required.')
    x=v[:,0];y=v[:,1]+1j*v[:,2];n=np.abs(y);gap=h-np.abs(x)
    if (not np.isfinite(v).all() or not np.isfinite(h).all() or min(np.min(gap),np.min(n))<=1.e-10):
        raise ClosureUnavailable('The actual axial or transverse speed margin is unavailable.')
    w=np.sqrt(gap*(h+np.abs(x)));t=y/n
    mass=trapezoid(s);P=mass*w;total=P.sum();P/=total
    concentrated=arc_mass(t,P)
    if concentrated>=.5-1.e-7:
        raise ClosureUnavailable('A complete .01-radian angular interval has unresolved half mass.')
    a=0j;trace=[]
    for it in range(18 if ref==1 else 25):
        U=transformed(t,a);m=P@U;M=P@(U**2);den=1-abs(M)**2
        if den<=1.e-12 or abs(a)>=1.-1.e-10:raise ClosureUnavailable('Unresolved actual disk chart.')
        if it<6:
            mode=0;v0=m/4;damping=1.;c=damping*v0
            proposals=np.empty(0)
        else:
            mode=1;v0=(m+M*np.conj(m))/den
            base=v0/np.sqrt(1+16*abs(v0)**2)
            J=energy(t,P,a);proposals=[]
            for bt in range(13):
                damping=2.**(-bt);c=damping*base
                ap=(a+c)/(1+np.conj(a)*c)
                trial=float(energy(t,P,ap));proposals.append(trial)
                if trial<=J-1.e-3*damping*np.real(np.conj(m)*base)+4e-15:break
            else:
                mode=0;v0=m/4;damping=1.;c=v0
        trace.append(dict(a=np.asarray(a),m=np.asarray(m),M=np.asarray(M),v0=np.asarray(v0),c=np.asarray(c),damping=damping,mode=mode,trial_energy=np.asarray(proposals)))
        a=(a+c)/(1+np.conj(a)*c)
    U=transformed(t,a);M=P@(U**2);res=P@U
    if not np.isfinite(a) or abs(a)>=1.-1.e-10 or abs(res)>3.e-8 or 1-abs(M)<=1.e-10:
        raise ClosureUnavailable('The actual full-circle iteration did not resolve the transverse center.')
    return dict(a=np.asarray(a),h=h,x=x,y=y,n=n,t=t,w=w,P=P,mass=mass,total=total,U=U,H=w*U-y,
                trace=trace,mean=np.asarray(res),angular_mass=concentrated,speed_margin=float(gap.min()),
                minimum_transverse=float(n.min()),center_singular_values=np.array([1-abs(M),1+abs(M)])/(1-abs(a)**2))


def columns(rec,dv):
    dv=np.asarray(dv,float);t,w,x,n,P=(rec[k] for k in ('t','w','x','n','P'))
    if dv.ndim!=3 or dv.shape[:2]!=(len(t),3):raise ValueError('All requested material directions are required.')
    dx=dv[:,0];dy=dv[:,1]+1j*dv[:,2]
    dt=(dy-t[:,None]*np.real(np.conj(t[:,None])*dy))/n[:,None]
    dw=-x[:,None]*dx/w[:,None]
    dp=rec['mass'][:,None]*dw/rec['total'];dp-=P[:,None]*dp.sum(axis=0)
    da=np.zeros(dv.shape[-1],complex)
    def differentiate(a,da):
        U=transformed(t,a)
        dU=((1-abs(a)**2)/(1-np.conj(a)*t)**2)[:,None]*dt
        dU+=(-da[None,:]+(U*t)[:,None]*np.conj(da)[None,:])/(1-np.conj(a)*t)[:,None]
        return U,dU
    for item in rec['trace']:
        a,m,M,v0,c,lam,mode=(item[k] for k in ('a','m','M','v0','c','damping','mode'))
        U,dU=differentiate(a,da)
        dm=P@dU+U@dp
        if mode==0:dc=dm/4
        else:
            dM=(2*P*U)@dU+(U*U)@dp
            vdot=(dm+dM*np.conj(m)+M*np.conj(dm)+2*v0*np.real(np.conj(M)*dM))/(1-abs(M)**2)
            sc=np.sqrt(1+16*abs(v0)**2)
            dc=lam*(vdot/sc-16*v0*np.real(np.conj(v0)*vdot)/sc**3)
        den=1+np.conj(a)*c
        da=(da+dc)/den-(a+c)*(np.conj(da)*c+np.conj(a)*dc)/den**2
    U,dU=differentiate(rec['a'],da)
    return dw*U[:,None]+w[:,None]*dU-dy,da

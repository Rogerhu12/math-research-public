"""Construct compact physical meridian corrections by solving all three spatial endpoint moments at once."""
import numpy as np
from scipy.interpolate import BSpline

import r939_fit_integrable_spatial_differentials_to_both_singular_value_bounds_of_the_true_middle_spindle_metric as fit

prev=fit.previous
tr=fit.tr


class Current:
    def __init__(self,cfg):
        self.settings=cfg['previous'];self.sector_settings=self.settings['sector_source']
        self.movie=prev.Movie(self.sector_settings);self.model=self.movie.base.model
        with np.load('sector/accepted-sector-field.npz') as z:self.local=z['controls']
        with np.load('polar/accepted-integrable-frame-field.npz') as z:self.c=z['controls']

    def read(self,t,s,u):
        j,H,p,n=self.movie.new_field(t,s,u)
        j=prev.Slice(t,s,u,j,H,p,n,self.sector_settings,True).changed(self.local)
        basis=fit.SpatialBasis(self.model,s,u,self.settings)
        return j+basis.jets(t,self.c),H,p,n


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-30)


def endpoint(P,U,H,radial_weights,gate,strength,mixed):
    # P and U have shape (radial station, material angle, Cartesian component).
    A=np.linalg.norm(P,axis=2);f=unit(U)
    gamma=gate[:,None]*strength
    target=(1-gamma)*A**2+gamma*H[:,:,0,0]
    if mixed:
        h=(1-gamma)*np.sum(P*U,axis=2)+gamma*H[:,:,0,1]
        b=f*(h/np.linalg.norm(U,axis=2))[:,:,None]
        a2=target-np.sum(b*b,axis=2)
        T=unit(P-f*np.sum(f*P,axis=2,keepdims=True))
    else:
        f=np.zeros_like(f);b=np.zeros_like(P);a2=target;T=unit(P)
    if np.min(a2)<=0:return None,dict(reason='invalid transverse speed',minimum=float(a2.min()))
    a=np.sqrt(a2);w=gate[:,None,None];c=np.zeros((P.shape[1],3))
    projector=np.eye(3)-f[:,:,:,None]*f[:,:,None,:]

    def data(c,hessian):
        wc=w*np.einsum('ruij,uj->rui',projector,c)
        raw=T+wc;den=np.linalg.norm(raw,axis=2);n=unit(raw)
        correction=b+a[:,:,None]*n-P
        correction[gate==0]=0.
        F=np.einsum('r,rui->ui',radial_weights,correction)
        if not hessian:return correction,F,den,None
        mat=projector-n[:,:,:,None]*n[:,:,None,:]
        M=np.einsum('r,ru,ruij->uij',radial_weights*gate,a/np.maximum(den,1e-30),mat)
        return correction,F,den,M

    for it in range(20):
        corr,F,den,M=data(c,True);err=np.linalg.norm(F,axis=1)
        if err.max()<2e-10:break
        ev,V=np.linalg.eigh(M)
        step=(V@((tr(V)@F[:,:,None])/np.maximum(ev[:,:,None],1e-10)))[:,:,0]
        active=err>=2e-10;accepted=~active.copy();new=c.copy()
        for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            test=c-scale*step
            _,r,d,_=data(test,False)
            take=(~accepted)&(np.linalg.norm(r,axis=1)<err)&(d.min(axis=0)>.08)
            new[take]=test[take];accepted[take]=True
            if np.all(accepted):break
        c=new
        if not np.any(accepted&active):break
    corr,F,den,M=data(c,True)
    rec=dict(iterations=it+1,residual=float(np.max(np.linalg.norm(F,axis=1))),
             min_den=float(den.min()),min_hessian=float(np.linalg.eigvalsh(M)[...,0].min()),
             max_parameter=float(np.max(np.linalg.norm(c,axis=1))),strength=strength)
    if rec['residual']>=2e-9 or rec['min_den']<=.08:return None,rec
    return corr,rec


def geometry_nodes(model,cfg):
    end=model.pole-.64*model.S
    limits=[-end,-5.82,-4.6,4.6,5.82,end]
    breaks=np.concatenate([np.linspace(a,b,n+1)[:-1] for a,b,n in zip(limits,limits[1:],cfg['radial_cells'])]+[[end]])
    knots=np.r_[[breaks[0]]*3,breaks,[breaks[-1]]*3]
    g=np.array([np.mean(knots[i+1:i+4]) for i in range(len(knots)-4)])
    mass=(knots[4:]-knots[:-4])/4
    x=np.clip((end-abs(g)-.055)/.34,0,1);w=x**3*(10+x*(-15+6*x))
    w[:2]=0;w[-2:]=0
    return knots,g,mass,w


def build(current,cfg,out,report,save):
    knots,ss,mass,w=geometry_nodes(current.model,cfg);na=cfg['angular']
    uu=2*np.pi*np.arange(na)/na
    s,u=np.meshgrid(ss,uu,indexing='ij');s=s.ravel();u=u.ravel()
    times=np.array(cfg['meridian_times']);all_controls=[];report['roots']=[]
    for t in times:
        j=[];h=[]
        for ids in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/650))):
            y,H,_,_=current.read(t,s[ids],u[ids]);j.append(y);h.append(H)
        y=np.concatenate(j,axis=1);H=np.concatenate(h).reshape(len(ss),na,2,2)
        P=y[1].reshape(len(ss),na,3);U=y[2].reshape(len(ss),na,3)
        np.savez_compressed(out/f'actual-radial-input-{len(all_controls):02d}.npz',t=t,s=ss,u=uu,
                            actual_jets=y.reshape(6,len(ss),na,3),target=H)
        modes=[];records=[]
        for mixed in (False,True):
            values=None;attempts=[]
            if t==.5:
                values=np.zeros_like(P);attempts.append(dict(anchor=True))
            else:
                for strength in cfg['continuation']:
                    values,rec=endpoint(P,U,H,mass,w,strength,mixed)
                    attempts.append(rec)
                    if values is not None:break
            if values is None:
                values=np.zeros_like(P);attempts.append(dict(unavailable=True))
            # The periodic cubic reproduces the endpoint corrections at the original angular nodes.
            k=np.arange(na//2+1)
            ahat=np.fft.rfft(values,axis=1)*(3/(2+np.cos(2*np.pi*k/na)))[None,:,None]
            dc=np.fft.irfft(ahat,n=na,axis=1)
            ctrl=np.concatenate((np.zeros((1,na,3)),np.cumsum(dc*mass[:,None,None],axis=0)),axis=0)
            closure=float(np.max(np.linalg.norm(ctrl[-1],axis=-1)))
            ctrl[:3]=0;ctrl[-3:]=0
            displacement=float(np.max(np.linalg.norm(ctrl,axis=2)))
            # The endpoint input can use only the available diameter margin.
            cap=cfg['minimum_trust']+(cfg['terminal_trust']-cfg['minimum_trust'])*t**2
            factor=min(1.,cap/max(displacement,1e-16))
            ctrl*=factor
            modes.append(ctrl);records.append(dict(mixed=mixed,attempts=attempts,
                true_weighted_endpoint_residual=closure,raw_control_bound=displacement,trust_scale=factor))
        all_controls.append(modes);report['roots'].append(dict(t=float(t),modes=records));save()
        np.savez_compressed(out/'meridian-position-controls.npz',knots=np.r_[knots[0],knots,knots[-1]],
              times=times[:len(all_controls)],controls=np.stack(all_controls))
    return np.r_[knots[0],knots,knots[-1]],times,np.stack(all_controls)


class Interpolator:
    def __init__(self,s,u,knots,na):
        xmin,xmax=knots[0],knots[-1];x=np.clip(s,xmin,xmax);n=len(knots)-5
        pos=np.clip(np.searchsorted(knots,x,side='right')-5,0,n-5)
        self.ir=pos[:,None]+np.arange(5)[None,:]
        basis=BSpline(knots,np.eye(n),4,extrapolate=False)
        self.r=[]
        for i in range(3):
            a=np.take_along_axis(basis.derivative(i)(x),self.ir,axis=1)
            a[(s<=xmin)|(s>=xmax)]=0;self.r.append(a)
        v=(u%(2*np.pi))*na/(2*np.pi);ia=np.floor(v).astype(int)[:,None]+np.arange(-1,3)[None,:]
        self.ia=ia%na;b=BSpline.basis_element(np.arange(5.),extrapolate=False)
        self.u=[np.nan_to_num(b.derivative(i)(v[:,None]-ia+2),nan=0.)*(na/(2*np.pi))**i for i in range(3)]

    def read(self,coef):
        c=coef[self.ir[:,:,None],self.ia[:,None,:]]
        return np.stack([np.einsum('qr,qa,qrai->qi',r,a,c)
                         for r,a in ((self.r[0],self.u[0]),(self.r[1],self.u[0]),(self.r[0],self.u[1]),
                                     (self.r[2],self.u[0]),(self.r[1],self.u[1]),(self.r[0],self.u[2]))])


def at_time(t,times,controls):
    j=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
    x=np.clip((t-times[j])/(times[j+1]-times[j]),0,1)
    q=x**3*(10+x*(-15+6*x))
    return (1-q)*controls[j]+q*controls[j+1]

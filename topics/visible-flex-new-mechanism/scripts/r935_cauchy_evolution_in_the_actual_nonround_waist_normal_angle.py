"""Shoot the full physical equator in its horizontal normal angle and form one common quintic generating potential."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

from r935_actual_broad_shoulder_and_shared_closed_material import WAIST
from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import ramp_numpy
from r935_registered_equatorial_Gauss_frame_on_both_parts_of_the_shoulder import Equator,directions,invert,Z


def spectrum(samples,modes):
    c=np.fft.rfft(samples,axis=-1)[...,:modes+1]/samples.shape[-1]
    c[...,1:]*=2
    return c


def slope(s,span):
    L=6/5;t=np.asarray(s)/L
    D=WAIST+span*t**3*(10+t*(-15+6*t))
    d=30*span*(t*(1-t))**2/L
    ds=60*span*t*(1-t)*(1-2*t)/L**2
    return D,d,ds


class WaistCauchy:
    def __init__(self,W,base,cfg):
        self.r=base;self.span=W.base.r1-WAIST
        c=cfg['cauchy'];stop=float(c['stop']);blend=float(c['blend'])
        if not 0<blend<stop<.6:raise ValueError('the waist Cauchy chart must stop before the slope maximum')
        k=max(c['modes'],int(max(base.j)));self.k=np.arange(k+1)
        n=2*k+1;p=2*np.pi*np.arange(n)/n
        nq=4*k+3;t=2*np.pi*np.arange(nq)/nq
        mat=np.exp(1j*self.k[:,None]*t);back=np.exp(1j*self.k[:,None]*p)
        wave=base.wave(p)[0]
        start=np.zeros((4,n));start[0]=wave
        def read(s,state,check=False):
            coeff=spectrum(state.reshape(4,n),k)
            A=(coeff@mat).real;Ap=((coeff*(1j*self.k))@mat).real
            Pder=1+Ap[0];v,delta=A[1:3];b2=1-v*v
            vv=Ap[1];D,d,ds=slope(s,self.span)
            sn=np.sin(delta);cs=np.cos(delta);den=b2*cs+vv*sn
            if (not np.isfinite(den+Pder+b2).all() or min(np.min(den),np.min(Pder),np.min(b2))<=c['chart_minimum']):
                raise ValueError('measured positive Cauchy chart lost on the overresolved angular grid')
            ps=(cs*vv-b2*sn+D*ds*sn*Pder**2)/(D*den)
            fields=np.stack((ps,ds*Pder,d*ps,ds*A[0]))
            if check:
                return [float(Pder.min()),float(b2.min()),float(den.min()),
                    float(np.max(abs(Ap[2]-d*Pder+v))),float(np.max(abs(Ap[3]+d-v)))]
            return (spectrum(fields,k)@back).real.ravel()
        ss=np.linspace(0.,stop,c['radial_knots'])
        sol=solve_ivp(read,(0.,stop),start.ravel(),t_eval=ss,method='DOP853',rtol=c['rtol'],atol=c['atol'],
                      max_step=stop/c['minimum_steps'])
        if not sol.success or len(sol.t)!=len(ss):raise ArithmeticError('equator Cauchy integration: '+sol.message)
        raw=sol.y.T.reshape(-1,4,n)
        ns=np.array([read(s,z,True) for s,z in zip(ss,raw,strict=True)])
        pd=np.array([read(s,z).reshape(4,n)[0] for s,z in zip(ss,raw,strict=True)])
        _,d,ds=slope(ss,self.span)
        wprimephi=base.wave(p)[2]
        a=30*self.span/(6/5)**3
        self.leading=spectrum(2*wprimephi/(15*WAIST*np.sqrt(a)),k)
        self.waist=spectrum(wave,k)
        hd=spectrum(raw[:,0],k);hh=spectrum(raw[:,3],k)
        hdd=np.zeros_like(hd);hdd[1:]=spectrum(pd[1:]/ds[1:,None],k)
        def axis(x):return x[:,None]
        residual=np.stack((hh-axis(d)*self.waist-axis(d**2.5)*self.leading,
                            hd-self.waist-2.5*axis(d**1.5)*self.leading,
                            hdd-3.75*axis(np.sqrt(d))*self.leading),axis=1)
        residual[0]=0.
        self.B=BPoly.from_derivatives(d,residual);self.cut=(float(slope(blend,self.span)[1]),float(d[-1]))
        self.hard_state=dict(modes=k,waist_registered_angles=n,comparison_angles=nq,actual_stop_s=stop,
                starting_cubic_registered_rate='a*w_phi/(3*W)',minimum_computed_chart=np.min(ns[:,:3],axis=0).tolist(),
                maxima_of_angular_spin_and_generating_integrability=np.max(ns[:,3:],axis=0).tolist(),
                rhs_calls=int(sol.nfev),radial_knots=len(ss),reduced_fourier_solution_is_continuously_certified=False)

    def coefficients(self,d,first):
        x=np.clip(d.ravel(),0.,self.cut[1]);u=x[:,None]
        h=self.B(x)+u*self.waist+u**2.5*self.leading
        hd=self.B(x,1)+self.waist+2.5*u**1.5*self.leading
        hdd=self.B(x,2)+3.75*np.sqrt(u)*self.leading
        b,b1,b2=ramp_numpy(d,*self.cut);w=np.where(first,1-b,0.);wy=np.where(first,-b1,0.);wyy=np.where(first,-b2,0.)
        return h*w,hd*w+h*wy,hdd*w+2*hd*wy+h*wyy

    def data(self):
        x=self.r;d=x.d;dy=x.dy
        p=np.broadcast_to(x.p,(len(x.y),len(x.p)));k=self.k
        h,hd,hdd=self.coefficients(d,x.first)
        def value(c,theta,order=0):return np.real(np.sum(c[:,None,:]*(1j*k)**order*np.exp(1j*theta[:,:,None]*k),axis=-1))
        def first(theta):return theta+value(hd,theta),1+value(hd,theta,1)
        bound=1-np.sum(abs(hd)*k,axis=1);vbound=abs(d.ravel())+np.sum(abs(h)*k,axis=1)
        active=np.any(abs(h)+abs(hd)+abs(hdd)>0,axis=1)
        for n in (128,512,2048):
            bad=(bound<=0)|(active&(vbound>=1))
            if not np.any(bad):break
            angles=2*np.pi*np.arange(n)/n
            e=np.exp(1j*k[:,None]*angles)
            Hl=1+((hd[bad]*(1j*k))@e).real
            Vl=d[bad]+((h[bad]*(1j*k))@e).real
            bound[bad]=np.maximum(bound[bad],Hl.min(axis=1)-(np.pi/n)*np.sum(abs(hd[bad])*k*k,axis=1))
            vbound[bad]=np.minimum(vbound[bad],abs(Vl).max(axis=1)+(np.pi/n)*np.sum(abs(h[bad])*k*k,axis=1))
        if bound.min()<=0 or np.any(active&(vbound>=1)):raise ValueError('solved collar lost the all-angle margin at a radial knot')
        theta,J,res=invert(p,np.sum(abs(hd),axis=1)[:,None],first)
        ht=value(h,theta);v=d+value(h,theta,1)
        ty=-value(hdd,theta)*dy/J;tp=1/J
        vpp=value(h,theta,2);vy=J*dy+vpp*ty;vp=vpp*tp
        flat=(~active[:,None])&(d<-.86)
        b=np.where(flat,x.b,np.sqrt(np.maximum(0.,1-v*v)));safe=np.where(flat,1.,b)
        if np.any((~flat)&(b<=0)):raise ValueError('interior Cauchy chart hit the pole')
        by=np.where(flat,x.by,-v*vy/safe);bp=np.where(flat,0.,-v*vp/safe)
        n,t=directions(theta);P0=v[...,None]*n+b[...,None]*Z
        delta=d*(p-theta)-ht;sn=np.sin(delta)[...,None];cs=np.cos(delta)[...,None]
        P=cs*P0+sn*t;T=-sn*P0+cs*t;N=-b[...,None]*n+v[...,None]*Z
        def deriv(dv,db,dt,de):
            dP=dv[...,None]*n+(v*dt)[...,None]*t+db[...,None]*Z
            dT=-dt[...,None]*n
            return cs*dP+sn*dT+de[...,None]*T,-sn*dP+cs*dT-de[...,None]*P
        Py,Ty=deriv(vy,by,ty,-v*ty);Pp,Tp=deriv(vp,bp,tp,d-v*tp)
        return (P,T,N,Py,Ty,Pp,Tp),dict(**self.hard_state,inverse_residual=res,
                minimum_all_angle_lift_at_knots=float(bound.min()))

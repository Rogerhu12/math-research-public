"""Closed-curve profiles and both global conormal choices for the two-coordinate fixed material."""
import numpy as np
from scipy.interpolate import CubicSpline

from r935_actual_broad_shoulder_and_shared_closed_material import A,B,CENTRAL,Z0,WAIST,step,step1
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import height
from r935_weak_gauss_measures_on_the_actual_two_coordinate_physical_shell import target

TAU=2*np.pi


def norm(x):
    return np.linalg.norm(x,axis=-1)


def dot(x,y):
    return np.sum(x*y,axis=-1)


def normalize(x):
    scale=norm(x)
    if np.any(scale<=1.e-12) or not np.isfinite(scale).all():
        raise ValueError('unresolved zero vector in a true physical ring')
    return x/scale[...,None]


def material_ring(F,chart,y,p):
    shape=y.shape
    jet=chart.components(y.ravel(),p.ravel()).reshape(*shape,6,2)
    S=jet[...,0,0];sy,py=jet[...,1,:].transpose(2,0,1)
    sp,pp=jet[...,2,:].transpose(2,0,1);spp,ppp=jet[...,5,:].transpose(2,0,1)
    t=np.clip((S-Z0)/F.dz,0.,1.)
    d=F.r1-WAIST;v=step1(t);vp=60*t*(1-t)*(1-2*t)/F.dz
    D=WAIST+d*step(t);Ds=d*v/F.dz;a=np.hypot(1.,CENTRAL*v/F.dz)
    ah=(CENTRAL/F.dz)**2*v*vp/a
    turn=(y>=A)&(y<B);flat=y>=B
    for is_turn,mask in ((True,turn),(False,flat)):
        if not mask.any():continue
        yy=y[mask];_,hy,hyy=height(F,yy)
        if is_turn:
            u=(B-yy)/(B-A);curve=F.turn(u);dv=-F.turn(u,1)/(B-A)
            ddv=F.turn(u,2)/(B-A)**2
            m=norm(dv);dm=dot(dv,ddv)/m
            D[mask]=curve[:,0];Ds[mask]=dv[:,0]/hy;a[mask]=m/hy
        else:
            radius,dy,ddy=F.flat(yy);m=-dy;dm=-ddy
            D[mask]=radius;Ds[mask]=dy/hy;a[mask]=m/hy
        # The radial perturbation vanishes identically here, so its angular derivative is zero.
        if np.any(sp[mask]!=0.) or np.any(spp[mask]!=0.):
            raise ValueError('radial angular traces reached a fixed exterior height')
        ah[mask]=(dm/hy-m*hyy/hy**2)/hy
    t0=a*sp;t1=D*pp
    z0=ah*sp*sp+a*spp;z1=Ds*sp*pp+D*ppp
    w=np.hypot(t0,t1)
    J=sy*pp-sp*py
    if np.min(w)<=0. or np.min(J)<=0. or np.min(pp)<=0.:
        raise ValueError('singular or reversed material velocity')
    con=Ds/a*pp+(t0*z1-t1*z0)/(w*w)
    tau=(a*sy*t0+D*py*t1)/w
    nu=a*D*J/w
    if not np.isfinite([w,con,tau,nu]).all():
        raise ValueError('nonfinite prescribed connection or tangent')
    # Covariant second radial derivative of the prescribed material map in the
    # orthonormal frame (partial_S/a,partial_P/D), then expressed along the conormal and tangent.
    syy,pyy=jet[...,3,:].transpose(2,0,1)
    G0=a*syy+ah*sy*sy-D*Ds/a*py*py
    G1=D*pyy+2*Ds*sy*py
    conn_e=(t1*G0-t0*G1)/w
    conn_t=(t0*G0+t1*G1)/w
    form,_=target(F,y.ravel(),S.ravel());K=form.reshape(shape)/(a*D)
    return w,con,tau,nu,conn_e,conn_t,K


def primitive(speed):
    # The represented positive density is periodic and piecewise linear between these nodes.
    h=TAU/speed.shape[1]
    if np.min(speed)<=0. or not np.isfinite(speed).all():
        raise ValueError('positive angular arc density required')
    return np.concatenate([np.zeros((len(speed),1)),np.cumsum(.5*h*(speed+np.roll(speed,-1,axis=1)),axis=1)],axis=1)


def inverse_arc(speed,target_speed):
    k=primitive(speed);rhs=primitive(target_speed)
    scale=rhs[:,-1]/k[:,-1]
    target=rhs[:,:-1]/scale[:,None];h=TAU/speed.shape[1]
    phases=np.empty_like(speed);measured_speed=np.empty_like(speed)
    for i,row in enumerate(k):
        idx=np.clip(np.searchsorted(row,target[i],side='right')-1,0,len(row)-2)
        a=speed[i,idx];b=speed[i,(idx+1)%speed.shape[1]]-a
        area=(target[i]-row[idx])/h
        root=np.sqrt(np.maximum(0.,a*a+2*b*area))
        z=2*area/(a+root)
        if np.min(z)<-1.e-12 or np.max(z)>1.+1.e-12:
            raise ArithmeticError('lift escaped its genuine arc cell')
        phases[i]=h*(idx+z);measured_speed[i]=a+b*z
    velocity=target_speed/(scale[:,None]*measured_speed)
    return phases,velocity,scale


class Profiles:
    def __init__(self,S,chart,rings,count):
        self.S=S;self.yy=np.asarray(rings,float)
        self.phase=np.arange(count)*TAU/count
        self.y,self.p=np.broadcast_arrays(self.yy[:,None],self.phase[None,:])
        self.w,self.omega,self.tau,self.nu,self.cy_e,self.cy_t,self.K=material_ring(S.base,chart,self.y,self.p)
        self.source=S.orbit(self.y,self.p,0.)['six']
        speed=norm(self.source[...,2,:])
        self.center=np.sum(self.source[...,0,:]*speed[...,None],axis=1)/speed.sum(axis=1)[:,None]
        self.radius=speed.mean(axis=1)
        raw=self.source[...,0,:]-self.center[:,None,:]
        self.a=normalize(np.sum(raw*np.cos(self.p)[...,None],axis=1))
        hh=np.sum(raw*np.sin(self.p)[...,None],axis=1)
        self.b=normalize(hh-dot(hh,self.a)[:,None]*self.a)

    def curve(self,p,six,blend):
        ca=np.cos(p)[...,None];sa=np.sin(p)[...,None];a=self.a[:,None,:];b=self.b[:,None,:]
        d=self.radius[:,None,None]*(ca*a+sa*b);e=self.radius[:,None,None]*(-sa*a+ca*b)
        x=(1.-blend)*six[...,0,:]+blend*(self.center[:,None,:]+d)
        xp=(1.-blend)*six[...,2,:]+blend*e
        xpp=(1.-blend)*six[...,5,:]-blend*d
        return x,xp,xpp

    def goals(self,blend):
        _,xp,_=self.curve(self.p,self.source,blend)
        th,tp,k=inverse_arc(norm(xp),self.w)
        remap=self.S.orbit(self.y,th,0.)['six']
        X,P,PP=self.curve(th,remap,blend)
        X=self.center[:,None,:]+k[:,None,None]*(X-self.center[:,None,:])
        T=normalize(P)
        Yp=k[:,None,None]*P*tp[...,None]
        Tp=(PP-dot(PP,T)[...,None]*T)*(tp/norm(P))[...,None]
        mag=norm(Tp);gap=mag-abs(self.omega)
        complete=(np.min(gap,axis=1)>1.e-8)&np.all(np.isfinite(gap),axis=1)
        # Every selected latitude gets one sign all the way round. There is
        # no conormal datum on a circle with an unresolved or impossible angle.
        ids=np.flatnonzero(complete)
        K=Tp[ids]/mag[ids,:,None];Q=np.cross(T[ids],K)
        cos=-self.omega[ids]/mag[ids]
        sin=np.sqrt((1.-cos)*(1.+cos))
        data=dict(profile=blend,rings=self.yy.tolist(),strict_complete=complete.tolist(),
              minimum_margin=gap.min(axis=1).tolist(),isotropic_radius_factor=k.tolist(),
              worst_angle=(self.phase[np.argmin(gap,axis=1)]).tolist(),
              finite_speed_error=np.max(abs(norm(Yp)-self.w),axis=1).tolist(),
              source_angle_at_worst=th[np.arange(len(th)),np.argmin(gap,axis=1)].tolist())
        return X,Yp,ids,K,Q,cos,sin,T,Tp,data

    def targets(self,result,sign):
        X,Yp,ids,K,Q,cos,sin,T,Tp,data=result
        # The sign is constant across all selected latitudes. Invalid ones
        # retain their position and circumference targets, without a radial-jet claim.
        e=cos[...,None]*K+sign*sin[...,None]*Q
        V=self.tau[ids,:,None]*T[ids]+self.nu[ids,:,None]*e
        if not len(ids):
            return None,dict(data,branch=int(sign),unresolved='no complete strict ring in this family')
        normal=np.cross(e,T[ids]);angles=np.r_[self.phase,TAU]
        Vp=CubicSpline(angles,np.concatenate([V,V[:,:1,:]],axis=1),axis=1,bc_type='periodic')(self.phase,1)
        # Radial derivatives of the angular tangent are local estimates of the incompatible
        # independent target. The fitted displacement has exactly one mixed derivative.
        Ypy=CubicSpline(self.yy,Yp,axis=0)(self.yy,1)
        mismatch=norm(Vp-Ypy[ids])
        # These finite y/yp/pp donors use the same ring and sign. At finite quadrature
        # Yp may differ slightly from w*T, and this is saved in finite_speed_error.
        second_p=CubicSpline(angles,np.concatenate([Yp,Yp[:,:1,:]],axis=1),axis=1,bc_type='periodic')(self.phase,1)
        N=self.w[ids]*dot(normal,Tp[ids]);M=dot(normal,Vp)
        L=(M*M+self.K[ids]*(self.nu[ids]*self.w[ids])**2)/N
        acc=self.cy_e[ids,:,None]*e+self.cy_t[ids,:,None]*T[ids]+L[...,None]*normal
        # Entries of II in the orthonormal (e,T) frame for the prescribed first form.
        w=self.w[ids];nu=self.nu[ids];u=self.tau[ids]
        bb=N/(w*w);ab=(M/w-u*bb)/nu;aa=(L-2*nu*u*ab-u*u*bb)/(nu*nu)
        mid=(aa+bb)/2.;delta=np.hypot((aa-bb)/2.,ab)
        kmax=np.maximum(abs(mid+delta),abs(mid-delta))
        record=dict(data,branch=int(sign),mixed_target_gap_at_each_strict_ring=mismatch.max(axis=1).tolist(),
                    minimum_abs_angular_II_per_strict_ring=np.min(abs(N),axis=1).tolist(),
                    peak_required_principal_curvature_per_strict_ring=kmax.max(axis=1).tolist(),
                    actual_interpolated_angular_II_gap_per_strict_ring=np.max(abs(dot(normal,second_p[ids])-N),axis=1).tolist(),
                    strict_ring_indices=ids.tolist(),mixed_target_rule='periodic cubic of radial goals versus radial interpolant of angular goals')
        return (X,Yp,V,Vp,Ypy,acc,second_p,ids,kmax),record

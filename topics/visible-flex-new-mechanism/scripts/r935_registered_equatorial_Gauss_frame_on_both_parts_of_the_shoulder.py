"""A spatial Gauss frame with the prescribed 800b equator, signed terminal meridian and two independent circle lifts."""
import numpy as np

from r935_actual_broad_shoulder_and_shared_closed_material import WAIST
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,clock
from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import ramp_numpy,vertical_speed
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters


Z=np.array([0.,0.,1.])


def directions(theta):
    z=np.zeros_like(theta);sn=np.sin(theta);cs=np.cos(theta)
    return np.stack((cs,sn,z),axis=-1),np.stack((-sn,cs,z),axis=-1)


def rotate(axis,angle,x):
    sn=np.sin(angle)[...,None];cs=np.cos(angle)[...,None]
    return cs*x+sn*np.cross(axis,x)+(1-cs)*np.sum(x*axis,axis=-1)[...,None]*axis


def invert(target,width,read):
    """Invert a degree-one perturbation on the original real lift."""
    lo=target-width-1.e-12;hi=target+width+1.e-12
    lf,_=read(lo);hf,_=read(hi)
    if (not np.isfinite(lf+hf).all() or np.any(lf>target) or np.any(hf<target)):
        raise ArithmeticError('two-sided angle brackets do not enclose the registered ray')
    x=target.copy()
    for _ in range(22):
        f,fp=read(x)
        if not np.isfinite(f+fp).all() or np.min(fp)<=0:raise ArithmeticError('lost positive angular orientation')
        e=f-target
        if np.max(abs(e))<4.e-14:break
        lo=np.where(e<0,x,lo);hi=np.where(e>0,x,hi)
        new=x-e/fp
        x=np.where((new>=lo)&(new<=hi),new,(lo+hi)/2)
    f,fp=read(x)
    if np.max(abs(f-target))>1.e-10:raise ArithmeticError('angle lift unresolved')
    return x,fp,float(np.max(abs(f-target)))


class Equator:
    def __init__(self,W,y,p):
        self.y=np.asarray(y);self.p=np.asarray(p)
        D,Dy,Dyy,m,my,z,zy=vertical_speed(W.base,y)
        self.D=D;self.m=m;self.my=my
        self.d=(Dy/m)[:,None];self.dy=((Dyy-Dy*my/m)/m)[:,None]
        self.b=(z/m)[:,None];self.by=((zy-z*my/m)/m)[:,None]
        self.maximum=(W.base.r1-WAIST)*(15/8)/(6/5)
        if not 0<self.maximum<1:raise ValueError('the 800b waist branch is not regular')
        early=y<=A;s,_,_=clock(y[early]);self.first=np.zeros((len(y),1),bool)
        self.first[early,0]=s<.6
        self.j,ac,bs=parameters(W.modes)
        self.wa=((1-self.j**2)*ac+W.port[1::2])/WAIST
        self.wb=((1-self.j**2)*bs+W.port[2::2])/WAIST
        self.anchor=float(W.port[0]-np.sum(self.wb/self.j))
        self.wave_bound=abs(self.anchor)+float(np.sum(np.hypot(self.wa,self.wb)/self.j))
        self.slope_bound=float(np.sum(np.hypot(self.wa,self.wb)))

    def wave(self,phi):
        f=np.full_like(phi,-self.anchor);fp=0*phi;fpp=0*phi
        for j,a,b in zip(self.j,self.wa,self.wb,strict=True):
            sn=np.sin(j*phi);cs=np.cos(j*phi)
            f+=(a*sn-b*cs)/j;fp+=a*cs+b*sn;fpp+=j*(-a*sn+b*cs)
        return f,fp,fpp

    def frames(self,controls,center_angle,*,with_partials=False):
        # The first two amplitudes multiply independent first harmonics of the generating potential.
        hx,hy,tilt,azimuth=controls
        d=self.d;dy=self.dy;peak=self.maximum;p=np.broadcast_to(self.p,(len(self.y),len(self.p)))
        # Open intervals at the slope maximum and at d=0 on the downward branch isolate the waist chart.
        cut,cut1,cut2=ramp_numpy(d,.17*peak,.82*peak)
        ell=np.where(self.first,d*(1-cut),0.);ell1=np.where(self.first,1-cut-d*cut1,0.)
        ell2=np.where(self.first,-2*cut1-d*cut2,0.)
        # Two smooth bumps supported away from the cuts, with a separate phase on the descending branch.
        idx=np.where(self.first,d/peak,-d);idx1=np.where(self.first,1/peak,-1.)
        raw=np.clip((idx-.04)/.69,0.,1.);t=raw;tp=idx1/.69
        g=256*(t*(1-t))**4
        gp=1024*(t*(1-t))**3*(1-2*t)*tp
        gpp=1024*(3*(t*(1-t))**2*(1-2*t)**2-2*(t*(1-t))**3)*tp**2
        def terms(phi):
            w,wp,wpp=self.wave(phi)
            f=hx*np.cos(phi)+hy*np.sin(phi);fp=-hx*np.sin(phi)+hy*np.cos(phi)
            return ell*w+g*f,ell1*w+gp*f,ell*wp+g*fp,ell2*w+gpp*f,ell1*wp+gp*fp,ell*wpp-g*f
        def first(phi):
            _,hd,_,_,hdp,_=terms(phi)
            return phi+hd,1+hdp
        amp=np.hypot(hx,hy);lower1=1-abs(ell1)*self.slope_bound-abs(gp)*amp
        vmax=abs(d)+abs(ell)*self.slope_bound+abs(g)*amp
        altered=(abs(ell)+abs(ell1)+abs(ell2)+g+abs(gp)+abs(gpp)>0)
        if np.min(lower1)<=0 or np.any(altered&(vmax>=1)):
            raise ValueError('first longitude or Gauss latitude loses an all-angle bound at a radial knot')
        phi,J1,e1=invert(p,abs(ell1)*self.wave_bound+abs(gp)*amp,first)
        h,hd,hp,hdd,hdp,hpp=terms(phi);v=d+hp
        phip=1/J1;phiy=-hdd*dy/J1
        vp=hpp*phip;vy=J1*dy+hpp*phiy
        # The rotation is constant where the two pieces merge. The terminal release finishes before v=-.85.
        rise=ramp_numpy(v,0.,.79*peak);fall=ramp_numpy(v,-.85,-.07)
        gamma,g1,g2=[tilt*np.where(self.first,f,g) for f,g in zip(rise,fall,strict=True)]
        bound=max(abs(tilt)*(35/16)/(.79*peak),abs(tilt)*(35/16)/.78)
        if bound>=1:raise ValueError('the tilted azimuth can cease to be a positive lift')
        axis=np.array([-np.sin(center_angle+azimuth),np.cos(center_angle+azimuth),0.])
        canonical=np.broadcast_to((~self.first)&(d<-.86)&(~altered),p.shape)
        if np.any(canonical&((v!=np.broadcast_to(d,p.shape))|(gamma!=0)|(g1!=0))):raise ArithmeticError('incompatible polar chart seam')
        b=np.sqrt(np.maximum(0.,1-v*v));b=np.where(canonical,self.b,b)
        if np.any((~canonical)&(b<=0)):raise ValueError('modified chart reached a pole')
        safe=np.where(canonical,1.,b)
        by=np.where(canonical,self.by,-v*vy/safe);bp=np.where(canonical,0.,-v*vp/safe)
        w=b*g1
        def second(psi):
            n,t=directions(psi)
            return psi+w*(n@axis),1+w*(t@axis)
        psi,J2,e2=invert(phi,abs(w),second)
        n,t=directions(psi);an=n@axis
        psiy=(phiy-(by*g1+b*g2*vy)*an)/J2;psip=(phip-(bp*g1+b*g2*vp)*an)/J2
        delta=d*(p-phi)-h+v*(phi-psi)
        cs=np.cos(delta)[...,None];sn=np.sin(delta)[...,None]
        P0=rotate(axis,gamma,v[...,None]*n+b[...,None]*Z);T0=rotate(axis,gamma,t)
        N=rotate(axis,gamma,-b[...,None]*n+v[...,None]*Z)
        P=cs*P0+sn*T0;T=-sn*P0+cs*T0
        def differentiate(dd,dp,dphi,dv,db,dpsi):
            dg=g1*dv
            de=dd*(p-phi)+d*(dp-dphi)-hd*dd-hp*dphi+dv*(phi-psi)+v*(dphi-dpsi)
            dP0=rotate(axis,gamma,dv[...,None]*n+(v*dpsi)[...,None]*t+db[...,None]*Z)+dg[...,None]*np.cross(axis,P0)
            dT0=rotate(axis,gamma,-dpsi[...,None]*n)+dg[...,None]*np.cross(axis,T0)
            return cs*dP0+sn*dT0+de[...,None]*T,-sn*dP0+cs*dT0-de[...,None]*P
        Py,Ty=differentiate(dy,0,phiy,vy,by,psiy)
        Pp,Tp=differentiate(0,1,phip,vp,bp,psip)
        discrepancy=Pp-d[...,None]*T-(self.D/self.m)[:,None,None]*Ty
        c=np.sum(discrepancy*N,axis=-1)
        result=(P,Py,Pp,T,c,N,dict(angular_lift_debits=[e1,e2],all_angle_minima_at_radial_knots=[
            float(np.min(lower1)),float(1-bound)],max_residual_tangent_projection=float(np.max(abs(discrepancy-c[...,None]*N)))))
        return (*result,Ty,Tp) if with_partials else result

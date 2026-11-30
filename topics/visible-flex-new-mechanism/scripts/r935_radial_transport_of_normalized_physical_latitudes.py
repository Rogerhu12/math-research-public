"""Transport a physical normalized latitude profile to another radius of the same prescribed metric."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import target
from r935_finite_latitude_poses_on_the_broad_shoulder import PIVOT

CLOCK,SHIFT=0,4


def center_jet(surface,t,origin,centered):
    if centered:return tuple(surface.tables['centroid'](t,nu=i) for i in range(3))
    O=np.broadcast_to(origin,(len(t),3))
    return O,np.zeros_like(O),np.zeros_like(O)


def source_profile(surface,t,theta,origin,centered=False):
    source=surface.orbit(t,theta,0.)['six'];r,rt,rtt=target(surface.base,t)
    O,Ot,Ott=center_jet(surface,t,origin,centered)
    if not np.isfinite(r).all() or np.any(r<=0.):raise ArithmeticError('nonpositive prescribed radius')
    X,Xt,Xp,Xtt,Xtp,Xpp=source.swapaxes(0,1)
    R=r[:,None];U=(X-O)/R;Ut=(Xt-Ot-rt[:,None]*U)/R;Up=Xp/R
    Utt=(Xtt-Ott-2*rt[:,None]*Ut-rtt[:,None]*U)/R
    Utp=(Xtp-rt[:,None]*Up)/R
    return np.stack((U,Ut,Up,Utt,Utp,Xpp/R),axis=1)


class RadiusTransport:
    def __init__(self,source,basis,coefficients,origin=PIVOT,centered=False):
        self.parent=source;self.base=source.base;self.book=source.book;self.basis=basis
        self.origin=np.array(origin,dtype=float);self.centered=bool(centered)
        if self.centered and not hasattr(source,'tables'):raise ValueError('missing shared moving-centroid two-jet')
        self.coefficients=np.array(coefficients,dtype=float)
        if self.origin.shape!=(3,) or self.coefficients.shape!=(basis.radial_count,5):
            raise ValueError('wrong fixed point or five-coefficient radial field')
        if not np.isfinite(self.coefficients).all() or not np.isfinite(self.origin).all():
            raise ValueError('nonfinite material transport data')
        raw=basis.radial.c@self.coefficients[:,CLOCK]
        p=basis.radial.k;t=basis.radial.t
        span=t[p+1:len(raw)+p]-t[1:len(raw)]
        if np.any(span<=0.):raise ValueError('invalid radial spline knots')
        self.lower=1+float(np.min(p*np.diff(raw)/span))
        if self.lower<=.16:raise ValueError('spatial transport has no certified positive radial speed')
        self._tag=['same target radius transport and finite Cartesian translation',source.tag(),basis.name,
                   self.origin.tolist(),self.centered,aid(self.coefficients)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        # This protocol supplies only a loose size bound. Physical qualification evaluates the new shell.
        return 12.+3*self.parent.added_displacement()+float(np.max(np.linalg.norm(self.coefficients[:,1:4],axis=1)))
    def state(self,y,p):
        b,by,byy=[self.basis.radial(y,nu=j) for j in range(3)]
        q,qy,qyy=[v@self.coefficients for v in (b,by,byy)]
        t=y+q[:,CLOCK];theta=p+q[:,SHIFT];ty=1+qy[:,CLOCK];py=qy[:,SHIFT]
        if not np.isfinite(t).all() or np.min(ty)<=0 or np.any(t<0) or np.any(t>1):
            raise ArithmeticError('actual transported latitude left the registered interval')
        U=source_profile(self.parent,t,theta,self.origin,self.centered)
        return (q,qy,qyy),(b,by,byy),(t,theta,ty,py),U,target(self.base,y)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            x=y.ravel()
            (q,qy,qyy),_,(t,theta,ty,py),V,(r,ry,ryy)=self.state(x,p.ravel()+beta)
            U,Ut,Up,Utt,Utp,Upp=V.swapaxes(0,1)
            O,Ot,Ott=center_jet(self.parent,t,self.origin,self.centered)
            m=lambda v:v[:,None]
            V1=m(ty)*Ut+m(py)*Up
            V2=m(ty**2)*Utt+m(2*ty*py)*Utp+m(py**2)*Upp+m(qyy[:,CLOCK])*Ut+m(qyy[:,SHIFT])*Up
            out=np.stack((O+q[:,1:4]+m(r)*U,
                qy[:,1:4]+m(ty)*Ot+m(ry)*U+m(r)*V1,m(r)*Up,
                qyy[:,1:4]+m(ty**2)*Ott+m(qyy[:,CLOCK])*Ot+m(ryy)*U+2*m(ry)*V1+m(r)*V2,
                m(ry)*Up+m(r)*(m(ty)*Utp+m(py)*Upp),m(r)*Upp),axis=1)
            # At both material rims the common position and complete two-jet are imposed by the shared source.
            ends=(x==0)|(x==1)|np.all((q==0.)&(qy==0.)&(qyy==0.),axis=1)
            if np.any(ends):out[ends]=self.parent.orbit(x[ends],(p.ravel()+beta)[ends],0.)['six']
            if not np.isfinite(out).all():raise ArithmeticError('nonfinite complete spatial transport')
            return dict(six=rotate(out,beta).reshape(*y.shape,6,3))
        return self.book.unit('whole spatial profiles rescaled to the same target radius',
                              [self.tag(),aid(y),aid(p),float(beta)],read)
    def columns(self,y,p):
        q,bs,maps,V,rf=self.state(y,p)
        _,by,_=bs;b=bs[0];t,_,ty,py=maps;r,ry,_=rf
        _,Ot,Ott=center_jet(self.parent,t,self.origin,self.centered)
        U,Ut,Up,Utt,Utp,Upp=V.swapaxes(0,1)
        H=np.zeros((len(y),3,3,len(self.coefficients),5))
        for kind,V0,Vt,Vp in ((CLOCK,Ut,Utt,Utp),(SHIFT,Up,Utp,Upp)):
            V1=r[:,None]*V0
            V2=ry[:,None]*V0+r[:,None]*(ty[:,None]*Vt+py[:,None]*Vp)
            if kind==CLOCK:V1=V1+Ot;V2=V2+ty[:,None]*Ott
            H[:,0,:,:,kind]=V1[:,:,None]*b[:,None,:]
            H[:,1,:,:,kind]=V1[:,:,None]*by[:,None,:]+V2[:,:,None]*b[:,None,:]
            H[:,2,:,:,kind]=(r[:,None]*Vp)[:,:,None]*b[:,None,:]
        for axis in range(3):
            H[:,0,axis,:,1+axis]=b;H[:,1,axis,:,1+axis]=by
        return H.reshape(len(y),3,3,-1)

def ordered_radius_seed(W,basis,y,rules):
    """Solve the finite ordered-radius matching problem, then fit its strictly increasing clock."""
    from r935_actual_broad_shoulder_and_shared_closed_material import A,B
    t=np.unique(np.r_[np.linspace(0,1,rules['ordered_nodes']),A,B,basis.breaks])
    D=target(W.base,t)[0];d=np.log(D);s=W.scale*W.tables['scale'](t)
    if W.settings.get('exact_flat'):s[t>=B]=0.
    f=d-s
    peak=int(np.searchsorted(t,A));dr=d[:peak+1];df=-d[peak:]
    monotone_roundoff=max(float(np.max(-np.diff(dr),initial=0.)),float(np.max(-np.diff(df),initial=0.)))
    if monotone_roundoff>1e-10:return None,dict(status='sampled target fails the unimodal seed test',debit=monotone_roundoff)
    def tolerance(v,left,right):
        down=np.maximum.accumulate(v)-v
        return max(float(abs(v[0]-left)),float(abs(v[-1]-right)),float(np.max(left-v)),
                   float(np.max(v-right)),float(.5*np.max(down)))
    def monotone(v,left,right,eps):
        low=np.maximum.accumulate(np.maximum(left,v-eps))
        high=np.minimum.accumulate(np.minimum(right,v+eps)[::-1])[::-1]
        a=.5*(low+high);a[0]=left;a[-1]=right;return a
    candidates=[]
    for j in range(1,len(t)-1):
        eps=max(tolerance(f[:j+1],d[0],d[peak]),tolerance(-f[j:],-d[peak],-d[-1]))
        candidates.append((eps,abs(t[j]-A),j))
    eps,_,j=min(candidates)
    a=monotone(f[:j+1],d[0],d[peak],eps);b=monotone(-f[j:],-d[peak],-d[-1],eps)
    k=np.r_[np.interp(a,np.maximum.accumulate(dr),t[:peak+1])[:-1],
            np.interp(b,np.maximum.accumulate(df),t[peak:])]
    k0=np.r_[A*t[:j]/t[j],A+(1.-A)*(t[j:]-t[j])/(1.-t[j])]
    k=(1.-rules['strict_mix'])*k+rules['strict_mix']*k0;k[0]=0.;k[-1]=1.
    if min(np.diff(k))<=0:return None,dict(status='unresolved ordered clock interpolation',source_peak=float(t[j]))
    preliminary=np.interp(y,k,t)-y
    co=np.linalg.lstsq(basis.radial(y),preliminary,rcond=1e-11)[0]
    return co,dict(status='finite ordered optimum at a sampled source peak',sampled_log_radius_tolerance=eps,
                   source_peak=float(t[j]),nodes=len(t),target_monotonicity_roundoff=monotone_roundoff)


def match_length_clock(W,basis,rules):
    """Fit the actual finite combined dilation and its first radial derivative on a common positive clock."""
    if not hasattr(W,'tables'):raise ValueError('radius matching needs the actual finite projection table')
    table=W.tables['scale'];cuts=np.unique(np.r_[basis.breaks,W.tables['knots']])
    x,w=np.polynomial.legendre.leggauss(rules['quadrature'])
    lo=cuts[:-1,None];hi=cuts[1:,None]
    y=((lo+hi)/2+(hi-lo)*x/2).ravel()
    mass=np.sqrt(((hi-lo)*w/2).ravel())
    S=basis.radial;R,R1,R2=[S(y,nu=i) for i in range(3)]
    # All true Bernstein derivative controls of h are checked at every accepted clock.
    k=S.k;rc=S.c;den=S.t[k+1:len(rc)+k]-S.t[1:len(rc)]
    derivative=k*np.diff(rc,axis=0)/den[:,None]
    D,D1,D2=target(W.base,y);dy=D1/D;dyy=D2/D-dy**2
    def evaluate(co):
        t=y+R@co;v=1+R1@co;clock_second=R2@co;d,dt,dtt=target(W.base,t)
        q=dt/d;qp=dtt/d-q*q
        l,l1,l2=[W.scale*table(t,nu=i) for i in range(3)]
        if W.settings.get('exact_flat'):
            from r935_actual_broad_shoulder_and_shared_closed_material import B
            hard=t>=B;l[hard]=l1[hard]=l2[hard]=0.
        c=l1-q;cp=l2-qp
        log=np.log(D/d)+l
        speed=dy+c*v
        log_scale_second=dyy+cp*v*v+c*clock_second
        rows=np.r_[mass*log,rules['speed_weight']*mass*speed,
                   rules['bend_weight']*mass*clock_second]
        J=np.vstack((mass[:,None]*c[:,None]*R,
            (rules['speed_weight']*mass)[:,None]*(cp[:,None]*v[:,None]*R+c[:,None]*R1),
            (rules['bend_weight']*mass)[:,None]*R2))
        return rows,J,dict(rms=float(np.linalg.norm(rows)),maximum_log_scale=float(max(abs(log))),
                maximum_log_scale_rate=float(max(abs(speed))),maximum_log_scale_acceleration=float(max(abs(log_scale_second))),
                actual_clock_floor=float(min(1+derivative@co)),cells=len(cuts)-1)
    out=[];z=np.zeros(basis.radial_count)
    seeds=[np.full_like(z,start) for start in rules['seeds']]
    ordered,ordered_info=ordered_radius_seed(W,basis,y,rules)
    if ordered is not None:seeds.append(ordered)
    for start in seeds:
        # A nonzero initial clock is clamped at both ends and is accepted only with whole-domain positive speed.
        co=start.copy()
        for _ in range(30):
            if np.min(1+derivative@co)>=rules['clock_floor'] and np.max(abs(co))<=rules['radius']:break
            co*=.5
        r,J,meta=evaluate(co);history=[meta]
        for it in range(rules['iterations']):
            normal=np.vstack((J,rules['ridge']*np.eye(J.shape[1])))
            step=np.linalg.lstsq(normal,np.r_[-r,np.zeros(J.shape[1])],rcond=1e-12)[0]
            accepted=False
            for fraction in (1.,.5,.25,.125,.0625,.03125,.015625):
                new=co+fraction*step
                if np.max(abs(new))>rules['radius'] or np.min(1+derivative@new)<rules['clock_floor']:continue
                rr,JJ,data=evaluate(new)
                if data['rms']<meta['rms']-rules['descent']:
                    co=new;r,J,meta=rr,JJ,data;history.append(data);accepted=True;break
            if not accepted:break
        out.append((meta['rms'],co,history))
    _,co,history=min(out,key=lambda a:a[0])
    q=np.zeros((basis.radial_count,5));q[:,CLOCK]=co
    return q,dict(zero_clock=evaluate(z)[2],selected_clock=history[-1],history=history,ordered_radius_seed=ordered_info)

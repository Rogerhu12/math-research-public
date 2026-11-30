"""One hard-end Cartesian field, one positive angular clock and one spatial scale on each buffered bridge."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r895_registered_shoulder_and_right_cone_world import angular,bridge,collocation
from r910_complete_short_cone_and_two_spatial_shoulders import radius_at
from r917_tilted_annulus_and_exact_three_connector_material import RM,RP,SCALE,HEIGHT,COS,SIN,RING_START
from r938_two_buffered_spaces_without_the_retired_R924_reference import E,L1,L2,EXTENSION,RING_END,DEN,CENTERS
from r938_cartesian_circumference_on_the_second_buffered_bridge import World as OriginalWorld,MID,SIX,clip
from r938_constant_positive_phase_witness_rows_and_complete_retests import ConstantCandidate
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import (
    columns,real_table,exact_positive_floor,solve_angle,N,NROOT,YGRID,PHI,ZERO,series,avg,basis,compose)
from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import dot

VERSION='R938-two-hard-Cartesian-Hermite-bridges-and-one-angle-clock-per-bridge-v1'


def smooth(x):
    u=clip(x);v=1-u
    return u**4*(1+v*(4+v*(10+20*v)))


def hard_profile(side,right):
    if side==0 and not right:
        return float(radius_at(Jet(np.array(float(EXTENSION+E)))).value),1.,False
    # The physical ring at RING_START is the inner edge and RP its outer edge.
    start,delta=(float(RM),-float(E)) if side==0 else (float(RP),float(E))
    scale=float(SCALE);goal=start+start**3/3+delta/scale;r=start
    for _ in range(7):r-=(r+r**3/3-goal)/(1+r*r)
    if abs(r+r**3/3-goal)>6.e-16:raise ArithmeticError('incorrect directed hard collar radius')
    return r,scale,True


def enneper_end(profile,p):
    r,scale,tilt=profile;dr=1/(scale*(1+r*r));drr=-2*r/(scale**2*(1+r*r)**3)
    s,c=p.sincos();s3,c3=(3*p).sincos();_,c2=(2*p).sincos()
    z=[(r*c-r**3*c3/3,r*s+r**3*s3/3,r*r*c2),
       (dr*(c-r*r*c3),dr*(s+r*r*s3),dr*2*r*c2),
       (drr*(c-r*r*c3)-dr*dr*2*r*c3,drr*(s+r*r*s3)+dr*dr*2*r*s3,
        drr*2*r*c2+2*dr*dr*c2)]
    if tilt:
        cs,sn=float(COS),float(SIN)
        return tuple((scale*(cs*x+sn*z0),scale*y,(float(HEIGHT) if i==0 else 0.)+scale*(-sn*x+cs*z0))
                     for i,(x,y,z0) in enumerate(z))
    return tuple(z)


def end_pair(world,arm,p,amplitude,da):
    left=enneper_end(hard_profile(arm,False),p)
    if arm==0:return left,enneper_end(hard_profile(arm,True),p)
    rec=world.physical_cone(amplitude);direction=Jet(coefficients={ZERO:0.,(0,0,1):float(da)})
    right,_=angular((rec['real'][:,:,0],rec['imag'][:,:,0]),p,direction)
    return left,right


def limits(arm):
    return (float(E),float(L1-E)) if arm==0 else (float(E),float(L2))


def cutoff_s(s,arm):
    l,r=limits(arm)
    # The spatial and angular gauges change on broad pieces of this single radial field.
    width=(.17,.12)[arm]
    return smooth((s-l)/width)*smooth((r-s)/width)


def base_field(world,arm,s,angle,amplitude,da=0.):
    l,r=limits(arm);left,right=end_pair(world,arm,angle,amplitude,da)
    return bridge(left,right,r-l,(s-l)/(r-l))


def variable_modes(s,theta,arm):
    l,r=limits(arm);u=(s-l)/(r-l);g=64*u**3*(1-u)**3
    sn,cs=theta.sincos();ss,cc=(2*theta).sincos()
    waves=(cs-1,sn,cc-1,ss)
    for j in range(3):
        rad=g*comb(2,j)*u**j*(1-u)**(2-j)
        for m,w in enumerate(waves):
            yield 12*j+3*m,rad*w
        yield 36+3*j,rad


def physical_raw(world,arm,s,theta,a,v,d,da):
    z=list(base_field(world,arm,s,PHI+theta,a,da))
    for offset,h in variable_modes(s,theta,arm):
        for k in range(3):
            q=v[offset+k];dq=d[offset+k]
            if q or dq:z[k]=z[k]+h*Jet(coefficients={ZERO:q,(0,0,1):dq})
    return z


def angular_partial(j):
    return Jet(coefficients={(a,0,k):v for (a,b,k),v in j.c.items() if b==1})


def radius(world,arm,s):
    vals=np.asarray(s.value,float).ravel()
    lim=(L1,L2)[arm];law=world.law.law.bridges[arm]
    out=[law.jet(min(lim,max(Q(0),Q.from_float(float(v))))) for v in vals]
    R,Rs,Rss=np.asarray([[(x.lo+x.hi)/(2*DEN) for x in row] for row in out]).T
    h=s-s.value
    return Jet(R[:,None])+Rs[:,None]*h+.5*Rss[:,None]*h*h



def bandwidth_floor(rho,base,root,w):
    n=len(w);angles=np.broadcast_to(2*np.pi*np.arange(256)/256,(n,256))
    from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import eval_coeff
    co=rho[ZERO];degree=co.shape[1]-1
    vals=eval_coeff(co,angles,basis(angles,degree),0)
    lower=vals.min(axis=1)-np.pi/256*(2*np.abs(co[:,1:])*np.arange(1,degree+1)).sum(axis=1)
    for i in np.flatnonzero(lower<=0):
        q=Q.from_float(float(w[i]))
        if q<0:raise ValueError('the fixed angular taper is negative')
        lo=Q.from_float(float(exact_positive_floor(root[ZERO][i],base[ZERO][i])))
        debt=abs(Q.from_float(float(co[i,0].real))-1)
        for k in range(1,degree+1):
            for part in ('real','imag'):
                debt+=2*abs(Q.from_float(float(getattr(co[i,k],part)))-q*Q.from_float(float(getattr(base[ZERO][i,k],part))))
        lower[i]=np.nextafter(float(1-q+q*lo-debt),-np.inf)
    if not np.all(np.isfinite(lower)) or min(lower)<=0:raise ValueError('positive angular clock is unresolved')
    return float(min(lower))


def gauge(world,arm,s,a,v,d,da):
    n=len(s.value);D=radius(world,arm,s);y=variable(YGRID[None,:],(0,1,0))
    P=[angular_partial(k)/D for k in physical_raw(world,arm,s,y,a,v,d,da)]
    eps=2.**-30
    root=series((dot(P,P)+eps**2).sqrt().sqrt(),n,NROOT)
    r=real_table(root,np.broadcast_to(YGRID,(n,N)))
    hat=(eps+r*r)/(eps+np.sqrt(1.+eps**2));mean=avg(hat,n)
    w=cutoff_s(s,arm);rho0=series(hat/mean,n,2*NROOT,1.)
    rho=series((1-w)+w*hat/mean,n,2*NROOT,1.)
    lower=bandwidth_floor(rho,rho0,root,np.asarray(w.value).ravel())
    dilation=(1-w)+w/mean
    if np.min(dilation.value)<=0:raise ArithmeticError('nonpositive spatial dilation')
    return rho,dilation,lower


def held(world,arm,s,phi):
    from r910_complete_short_cone_and_two_spatial_shoulders import enneper
    from r917_two_Enneper_fields_and_three_registered_shoulders import tilted_at
    if arm==1:return tilted_at(s+float(RING_END),phi)
    # Split first-bridge active rows before invoking this routine.
    if np.all(s.value<=float(E)):return enneper(radius_at(s+float(EXTENSION)),phi)
    if np.all(s.value>=float(L1-E)):return tilted_at(s+float(EXTENSION),phi)
    raise ValueError('ambiguous directed first hard collar')


def output_rows(z,sh,k):
    return np.stack([np.stack([np.broadcast_to(v.at(i,j,k),sh) for v in z],axis=-1) for i,j in SIX])


class World(OriginalWorld):
    @lru_cache(maxsize=8)
    def physical_cone(self,a):
        c=self.clock
        key=[self.joined.port_id,self.cells,self.count,float(a),str(c.left),str(c.right),str(c.d0),self.joined.zcut]
        return self.book.unit('R917_positive_log_cone_at_the_shared_outer_radius',key,
                     lambda:collocation(self.joined,c,a,self.cells,self.count))

    @lru_cache(maxsize=48)
    def bank(self,arm,tkey,a,vkey,dkey,da):
        t=np.frombuffer(tkey,'<f8');s=self.clock.at(variable(t[:,None],(1,0,0)))-float((EXTENSION,RING_END)[arm])
        return gauge(self,arm,s,a,np.frombuffer(vkey,'<f8'),np.frombuffer(dkey,'<f8'),da)

    def charts(self,arm,t,p,a,v,d,da):
        ss=self.clock.at(variable(t[:,None],(1,0,0)))-float((EXTENSION,RING_END)[arm])
        rr,scale,lower=self.bank(arm,columns(t),float(a),columns(v),columns(d),float(da))
        y,err=solve_angle(rr,p)
        e=basis(y,2*NROOT);th=Jet(y);mder=Jet(coefficients={(0,1,0):np.ones_like(y)})
        order=3 if da or np.any(d) else 2
        for _ in range(3):
            F=compose(rr,y,e,th,-1,order)
            r=Jet(coefficients={k:z for k,z in F.c.items() if k!=ZERO})-mder
            th-=r/compose(rr,y,e,th,0,order)
        z=physical_raw(self,arm,ss,th,a,v,d,da)
        anchor=physical_raw(self,arm,ss,Jet(0.),a,v,d,da)
        out=[o+scale*(h-o) for o,h in zip(anchor,z,strict=True)]
        sh=(len(t),len(p))
        return output_rows(out,sh,0),output_rows(out,sh,1),dict(inverse_residual=err,positive_density_lower=lower)

    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        t=np.asarray(t,float);p=np.asarray(p,float);values=np.asarray(values,float);direction=np.asarray(direction,float)
        s=self.clock.at(variable(t[:,None],(1,0,0)));actual=s.value[:,0]
        act=[(actual>=float(origin))&(actual<=float(origin+length)) for origin,length in ((EXTENSION,L1),(RING_END,L2))]
        other=~(act[0]|act[1]);sh=(6,len(t),len(p),3)
        body=np.empty(sh);col=np.empty(sh);info={};static={}
        if other.any():
            previous=super().material(t[other],p,a,shape,values,direction,da,certification)
            body[:,other]=previous['six'];col[:,other]=previous['column']
            static={k:v for k,v in previous.items() if k not in ('six','column','shoulder_records')}
            info.update(previous.get('shoulder_records',{}))
        for arm in (0,1):
            orig=float((EXTENSION,RING_END)[arm]);local=actual-orig;l,r=limits(arm)
            ix=np.flatnonzero(act[arm]&(local>l)&(local<r))
            spans=list(range(36)) if arm==0 else [shape.index(c) for c in MID]
            spans+=[shape.index(c) for c in (CENTERS[:9] if arm==0 else CENTERS[9:])]
            v=values[spans];d=direction[spans]
            if len(ix):
                b,dd,record=self.charts(arm,t[ix],p,a,v,d,da)
                body[:,ix]=b;col[:,ix]=dd;info['single_raw_clock_'+str(arm)]=record
            for region in ((local<=l),(local>=r)):
                iy=np.flatnonzero(act[arm]&region)
                if not len(iy):continue
                ar=self.clock.at(variable(t[iy,None],(1,0,0)))-orig;pp=variable(p[None,:],(0,1,0))
                if arm==1 and np.all(local[iy]>=r):
                    end=end_pair(self,arm,pp,a,da)[1];h=ar-r
                    z=[x+h*u+.5*h*h*b for x,u,b in zip(*end,strict=True)]
                else:z=held(self,arm,ar,pp)
                body[:,iy]=output_rows(z,(len(iy),len(p)),0);col[:,iy]=output_rows(z,(len(iy),len(p)),1)
        if not np.isfinite(body).all() or not np.isfinite(col).all():raise ValueError('nonfinite hard-end Cartesian field')
        return dict(static,six=body,column=col,shoulder_records=info)


class Candidate(ConstantCandidate):
    def __init__(self,*args):
        super().__init__(*args)
        prev=self.world;self.world=World.__new__(World);self.world.__dict__.update(vars(prev))
        self.port_id=[VERSION,self.port_id]

    def exact_known_pairs(self,q,insertion):
        return dict(family=VERSION,full_insertion=float(insertion)==1.,open_collars='two first and left second',
                    whole_continuous_qualification=False)

"""Direct hard ports and height graphs for the constant-height, changing-width polar family."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.special import comb
import r938_enclose_the_true_origin_radius_of_the_complete_protected_wide_shoulder as origin
import r939_carry_both_true_rim_defects_to_a_wider_collar_and_close_each_planar_normal_velocity_on_the_new_five_phase_polar_family as parent
import r939_extend_the_complete_continuously_moving_intrinsically_displaced_spindle_disks_into_one_common_flat_ruled_annulus_through_a_positive_curvature_taper as donor
g=parent.g
a=origin.mod.ap


def center_bounds(data,ring,N):
    """Enclose every initial inward rolling ball of the original 6fd6 field without integrating its frame."""
    base=origin.core;seed=base.initial(N,2048,8);mode=data['mode'].astype(int);tab=base.trig_grid(N,mode)
    times=[Q.from_float(float(v)) for v in data['t']]
    if not (times[ring]<Q(96576,1000000) and np.array_equal(data['waist_parameters'],[.31,.21,.15,.01])):raise ValueError('Different wide shoulder')
    iv=base.I(np.zeros(N));move=base.I(np.zeros(N));K=a(Q(2000,601));r=a(Q(3,10))
    for j in range(ring):
        c=origin.mod.time_coefficients(data,j);d=times[j+1]-times[j];dt=origin.vecup(a(d/2))
        for i in range(2):
            rate=origin.ft_abs(c,d,Q(i,2),Q(i+1,2),N,mode,tab)
            move=move+dt*iv+dt*dt*rate/2;iv=iv+dt*rate
    time=a(times[ring]);angle=K*time;cn=angle.cos();sn=angle.sin()
    lower_x=a(Q(1449,18698))*arb.pi();B=1/a(Q(21,100))-(1/a(Q(21,100))-a(Q(31,100)))*lower_x.cos()
    e=(1/a(Q(31,100))-a(Q(21,100)))*a(Q(3,20))**2*a(Q(73,449))/2
    raw_y=B+e+arb(float(move.h.max()))
    slab=raw_y+r*angle
    z=a(Q(1,100))+time+r*sn;worst=arb(0)
    for j in range(N):
        ge=arb(float(seed.l[0,j,0])).union(arb(float(seed.h[0,j,0])))
        gn=-arb(float(seed.l[0,j,2])).union(arb(float(seed.h[0,j,2])))
        if not gn>0:raise ArithmeticError('Lost positive waist support')
        lo=gn*cn-abs(ge)*sn
        h=(ge**2+gn**2+r**2-2*r*lo).sqrt()+arb(float(move.h[j]))
        worst=max(worst,((h**2+z**2).sqrt()+r).upper())
    return dict(true_hard_width=str(raw_y.upper()),inward_ball_halfwidth=str(slab.upper()),inward_ball_origin_radius=str(worst),
                cap_initial_width=str((a(Q(11,10))*a(Q(45,100))).upper()),times=ring,angular_boxes=N,
                fits_identity_width=bool(raw_y<a(Q(502,1000))),almost_width=bool(slab<a(Q(555,1000))),
                fits_initial_ball=bool(worst<a(Q(14985,10000))),max_horizontal_drift=str(arb(float(move.h.max())).upper()))


class Cap:
    def __init__(self,t,factor):
        w=parent.smooth(t);self.h=.45+.55*w;self.S=1.10;self.cut=.83
        self.cp=donor.source.Cap([self.S,1.30,self.cut,self.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],donor.Identity(),0.,0.,0.)
        self.phase=-np.pi/2+factor*t*np.pi/2
    @staticmethod
    def rot(X):return np.stack((-X[...,1],X[...,0],X[...,2]),axis=-1)
    def upper(self,s,u,L):
        d=L-s;Q=donor.cap_field(self.cp,d,u+self.phase);return self.rot(donor.invert_radial(Q))
    def cloud(self,n):
        u=2*np.pi*np.arange(n)/n;angles=np.linspace(self.cut/26,self.cut,26)
        th,phi=np.meshgrid(angles,u,indexing='ij');th=np.r_[0.,th.ravel()]
        phi=np.r_[0.,phi.ravel()]+self.phase;W,N=self.cp.samples(th,phi)
        return self.rot(W[0]),self.rot(N)


def squeeze(W,t,id_width):
    width=.554-id_width;limit=id_width+.605*parent.smooth(t)
    X,Y,Z=[g.Jet.array(W[...,j]) for j in range(3)]
    y=Y.a.copy();active=abs(y[0])>limit
    if active.any():
        sg=np.sign(y[0][active]);v=(g.Jet.array(y[:,active])*sg-limit)/width
        q=limit+width*v*(1+v.power(4)).power(-.25);y[:,active]=q.a*sg
    out=np.stack((X.a,y,Z.a),axis=-1)
    return parent.old.prev.join.radial_image(out,np.zeros(3),1.488+.40*parent.smooth(t),.0105)[0]


def basis(t,n):
    j=np.arange(n+1);return comb(n,j)*t[:,None]**j*(1-t[:,None])**(n-j)


class Section(parent.Whole):
    def __init__(self,lower,upper,L,opts,degree,mix):
        self.lower,self.upper,self.L,self.o=lower,upper,L,opts;self.n=degree;self.mix=mix
        u=2*np.pi*np.arange(opts['hard_angles'])/opts['hard_angles']
        self.ends=[g.Edge(u,lower(0*u,u)),g.Edge(u,upper(0*u+L,u,L))]
        self.coords=parent.old.prev.join.old.legs.Leg(*self.ends,L,opts)
    def raw(self,s,u):
        sh=s.shape;flat=s.ravel();uf=u.ravel();x=g.Jet(flat/self.L,1/self.L,0.);a0=g.Jet(uf,0.,1.)
        t,p,_=self.coords.material_chart(x,a0);n=self.n
        if np.any(t.a[0]<-1e-9) or np.any(t.a[0]>1+1e-9):raise ValueError('Registered radial chart outside its domain')
        e0,e1=self.ends;D=e1.z(p)-e0.z(p);R0=e0.logR(p).exp();R1=e1.logR(p).exp()
        d0=e0.logR_z(p);d1=e1.logR_z(p)
        l=R0+D*R0*d0/n;r=R1-D*R1*d1/n
        ll=2*l-R0+D*D*R0*(e0.logR_zz(p)+d0*d0)/(n*(n-1))
        rr=2*r-R1+D*D*R1*(e1.logR_zz(p)+d1*d1)/(n*(n-1))
        pts=[R0,l]
        for k in range(2,n-1):
            b=(k-2)/(n-4)
            mid=(1-b)*ll+b*rr
            # At fixed bearing interpolate the actual radii, with a bounded shared inward/outer bulge.
            pts.append(mid*(1+self.mix*16*b*b*(1-b)**2))
        pts.extend((r,R1));C=np.stack([z.a for z in pts],axis=2)
        b0=basis(t.a[0],n);b1=basis(t.a[0],n-1);b2=basis(t.a[0],n-2)
        def ev(B,A):return np.einsum('nk,jnk->jn',B,A)
        V=ev(b0,C);Vt=n*ev(b1,np.diff(C,axis=2));Vtt=n*(n-1)*ev(b2,np.diff(C,n=2,axis=2))
        Q=t.a
        if V[0].min()<.12:raise ArithmeticError('A section crossed the axis')
        def d(i,j,k):
            return V[k]+Vt[0]*Q[k]+Vt[i]*Q[j]+Vt[j]*Q[i]+Vtt[0]*Q[i]*Q[j]
        R=g.Jet(V[0],V[1]+Vt[0]*Q[1],V[2]+Vt[0]*Q[2],d(1,1,3),d(1,2,4),d(2,2,5))
        Z=e0.z(p)+t*D
        return np.stack(((R*p.cos()).a,(R*p.sin()).a,Z.a),axis=-1).reshape((6,)+sh+(3,))

"""Clamped Cartesian changes in the final frozen material coordinates of a complete R937 shell."""
from functools import lru_cache
import numpy as np
from numpy.polynomial import Chebyshev
from r885_complete_named_scientific_operands import sha,raw,aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate,diameter
from r935_closed_r937_core_and_two_true_wings import assembly,rim_jets
from r925_complete_marked_shell_and_both_ordered_phase_balls import ordered_ball_min
from r930_registered_cartesian_surface_and_full_orbit import metric,covariance
from r912_displaced_circular_meridian_and_folded_sheet import HARD

IDENT='whole-R937-final-material-local-polar-and-convex-Cartesian-shapes-v1'
AXES=tuple(tuple(float(k==i) for k in range(3)) for i in range(3))


def multiply(f,g):
    v,a,b=f;w,c,d=g
    return v*w,a*w+v*c,b*w+2*a*c+v*d


def even_gate(x,dx,dxx):
    inside=abs(x)<1.
    z=np.where(inside,x,0.)
    h=1-z*z
    d=-8*z*h**3;dd=-8*h**3+48*z*z*h**2
    return tuple(np.where(inside,v,0.) for v in (h**4,d*dx,dd*dx*dx+d*dxx))


@lru_cache(maxsize=256)
def polynomial(i):
    f=Chebyshev.basis(i)
    return f,f.deriv(1),f.deriv(2)


def scalars(label,t,p):
    t,p=np.broadcast_arrays(t,p)
    if label[0]=='global':
        _,i,k,vec=label
        if i<0:raise ValueError('negative radial degree')
        u=t*(1-t);w=1-2*t
        radial=(64*u**3,192*u*u*w,384*u*w*w-384*u*u)
        f,g,h=polynomial(i);s=2*t-1
        radial=multiply(radial,(f(s),2*g(s),4*h(s)))
        m=abs(k)
        if k<0:av=np.sin(m*p);ad=m*np.cos(m*p)
        else:av=np.cos(m*p);ad=-m*np.sin(m*p)
        angle=(av,ad,-m*m*av)
    else:
        _,t0,p0,sy,sp,kind,vec=label
        if not (sy>0 and sy<=min(t0,1-t0) and 0<sp<=np.pi):
            raise ValueError('patch touches a hard wing beyond its clamped boundary')
        d=t-t0;dp=p-p0;k=1./np.sin(sp/2)
        radial=even_gate(d/sy,1./sy,0.)
        sn=np.sin(dp/2);cs=np.cos(dp/2)
        angle=even_gate(sn*k,cs*k/2,-sn*k/4)
        s,c=np.sin(dp),np.cos(dp)
        if kind in ('y','ya'):radial=multiply(radial,(d,np.ones_like(t),np.zeros_like(t)))
        if kind=='yy':radial=multiply(radial,(d*d,2*d,2*np.ones_like(t)))
        if kind in ('a','ya'):angle=multiply(angle,(s,c,-s))
        if kind=='aa':angle=multiply(angle,(2*(1-c),2*s,2*c))
        if kind not in ('y','a','normal','yy','ya','aa'):raise ValueError('unknown point-jet correction')
    f,g,h=radial;v,a,b=angle
    return np.stack((f*v,g*v,f*a,h*v,g*a,f*b),axis=-1)


def bound(label):
    vec=np.asarray(label[-1],float)
    if vec.shape!=(3,) or not np.isfinite(vec).all():raise ValueError('invalid spatial direction')
    if label[0]=='global':factor=1.
    else:
        _,t,p,sy,sp,kind,_=label
        sine=min(1.,sp);factor={'normal':1.,'y':sy,'a':sine,'yy':sy**2,'ya':sy*sine,'aa':min(4.,sp**2)}[kind]
    return factor*float(np.linalg.norm(vec))


def column(label,t,p):
    return scalars(label,t,p)[...,None]*np.asarray(label[-1],float)


def globals_at(nr,na):
    return [('global',i,k,e) for i in range(nr+1) for k in range(-na,na+1) for e in AXES]


def perturb(labels,coeff,t,p):
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
    out=np.zeros(t.shape+(6,3))
    for label,v in zip(labels,coeff,strict=True):
        if v:out+=v*column(label,t,p)
    return out


class Shell:
    def __init__(self,base,labels,coeff):
        self.base=base;self.book=base.book;self.labels=tuple(labels);self.coeff=np.asarray(coeff,float)
        if len(self.labels)!=len(self.coeff) or not np.isfinite(self.coeff).all():
            raise ValueError('incomplete registered spatial state')
        self.desc=dict(identity=IDENT,base=base.desc,target=base.frozen.desc,labels=self.labels,coeff=self.coeff.tolist())
        self._tag=[IDENT,sha(raw(self.desc))]
    def tag(self):return self._tag
    def original(self,*args):return self.base.original(*args)
    def added_displacement(self):
        return sum(abs(v)*bound(label) for label,v in zip(self.labels,self.coeff,strict=True) if v)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            base=self.base.orbit(y,p,beta)
            z=base['six']+rotate(perturb(self.labels,self.coeff,y,p+beta),beta)
            if not np.isfinite(z).all():raise ArithmeticError('nonfinite Cartesian six-jet')
            return dict(six=z)
        return self.book.unit('physical_final_registered_Cartesian_six_at_true_phase',[self.tag(),aid(y),aid(p),float(beta)],read)


def point_mesh_distance(p,tri):
    a,b,c=tri[:,0],tri[:,1],tri[:,2];d=p-a;u=b-a;v=c-a
    def square(x):return np.einsum('ij,ij->i',x,x)
    def inner(x,y):return np.einsum('ij,ij->i',x,y)
    def edge(x,y):
        z=y-x;w=p-x;t=np.clip(inner(w,z)/np.maximum(square(z),np.finfo(float).tiny),0.,1.)
        return square(w-t[:,None]*z)
    nearest=np.minimum(np.minimum(edge(a,b),edge(b,c)),edge(c,a))
    n=np.cross(u,v);area=square(n);ok=area>0
    x=inner(np.cross(d,v),n);y=inner(np.cross(u,d),n)
    inside=ok&(x>=0.)&(y>=0.)&(x+y<=area)
    nearest[inside]=np.minimum(nearest[inside],inner(d,n)[inside]**2/area[inside])
    return float(np.sqrt(np.min(nearest)))


def snapshot(S,y,p,beta,order):
    n=max(4,order+3)
    def read():
        s=assembly(S,y,p,beta,n);z=assembly(S,y,p,0.,n)
        D=S.book.unit('registered_shell_complete_initial_mesh_diameter',[S.tag(),aid(y),aid(p),n],
                      lambda:diameter(z['V'][:,0]))
        d=1./65536+.07*float(np.sum(abs(S.base.q)))+abs(S.base.amplitude())+S.added_displacement()
        upper=2.919+2*d;tau=.03*upper
        pair,k=ordered_ball_min(s['V'],.03*D)
        safe_pair,safe_k=ordered_ball_min(s['V'],tau)
        g0=z['known'];g1=s['known']
        hard=[covariance(metric(g1[j]),metric(g0[j]))[0] for j in ('low','high')]
        held=None;exact_pl=None
        if beta==np.pi:
            source=z['known']['low'][0,0,0];tri=s['V'][:,0][s['faces']]
            delta=np.maximum(np.maximum(tri.min(axis=1)-source,source-tri.max(axis=1)),0.)
            held=float(np.min(np.linalg.norm(delta,axis=1)));exact_pl=point_mesh_distance(source,tri)
        seam=rim_jets(S,p,beta,s['core']['six'])
        bad=max([max(0.,k-1.),max(0.,.3*D-exact_pl) if exact_pl is not None else 0.,max(0.,.2*D-2*HARD),
                 *[max(0.,-w['squared_clearance']/(.03*D)**2) for w in pair],
                 *[float(np.max(abs(a))) for a in hard]])
        return dict(complete_six=s['V'],triangles=s['faces'],chi=s['chi'],diameter=D,
                    continuous_diameter_upper=upper,held_lower=.894-d,grip=2*HARD,radius=.03*D,sufficient_radius=tau,
                    correction_displacement=d,antipodal_PL_lower=held,antipodal_actual_PL_distance=exact_pl,both_ordered_balls=pair,
                    conservative_ball_witnesses=safe_pair,conservative_curvature_product=safe_k,
                    curvature_radius_product=k,welded_six_peak=float(np.max(abs(seam))),
                    hard_norm=[float(np.max(abs(v))) for v in hard],maximum_physical_violation=bad)
    return S.book.unit('whole_final_registered_shell_sampled_global_geometry',[S.tag(),aid(y),aid(p),beta,n],read)

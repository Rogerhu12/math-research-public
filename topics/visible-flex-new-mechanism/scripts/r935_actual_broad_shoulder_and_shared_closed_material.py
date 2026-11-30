"""A fixed radius-.90 return, a gentle complete circular turn and a drifting noncircular waist."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
from r859_material_two_jets_with_variations import lift,variable,positive_inverse
from r885_complete_named_scientific_operands import raw,sha,aid
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import mixed_support
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_area_on_the_shared_r937_open_wings import Input,LEFT,RIGHT,LENGTH,PORT_PARAMETERS
from r937_two_open_hard_collars_and_exact_material_coordinates import meridian,START,SPAN
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import planar_fold,profile_jet,ZTOP
from r912_displaced_circular_meridian_and_folded_sheet import smooth

ID='R935 prescribed broad positive-curvature shoulder and complete small flat returning end v1'
PORT=float(PORT_PARAMETERS[0])
WAIST=.825
CENTER=.55
A=.58
B=.85
R=.90
ELL=.32
RAMP=.125
CENTRAL=1.2
CV=ELL/(B-A)
V0=SPAN*LENGTH
Z0=.26+START+SPAN*LEFT
ELEFT=.025
ERIGHT=1/2048


def step(t):
    x=np.clip(t,0.,1.)
    return x**3*(10+x*(-15+6*x))


def step1(t):
    x=np.clip(t,0.,1.)
    return 30*x*x*(1-x)**2


def theta(x):
    u=np.minimum(x,1-x);v=np.minimum(u/RAMP,1.)
    # Integral of the speed at the start, then constant speed in the middle.
    p=RAMP*(2.5*v**4-3*v**5+v**6)+np.maximum(0.,u-RAMP)
    lo=(np.pi/2)*p/(1-RAMP)
    return np.where(x<=.5,lo,np.pi/2-lo)


@lru_cache(maxsize=4)
def turn_table(n):
    # The single C2 quintic spline interpolates position, tangent and acceleration;
    # both its coordinate derivatives and the finite metric refer to this table.
    x=np.unique(np.r_[np.linspace(0.,1.,n+1),RAMP,.5,1-RAMP])
    q,w=leggauss(16);mid=(x[:-1]+x[1:])/2;hw=np.diff(x)/2
    ang=theta(mid[:,None]+hw[:,None]*q)
    c=ELL*hw*(np.cos(ang)@w)
    r=R+np.r_[0.,np.cumsum(c)]
    # Symmetry makes the height loss on [0,x] equal the radial increment on [1-x,1].
    h=ZTOP-(r[-1]-r[::-1])
    th=theta(x);cs=np.cos(th);sn=np.sin(th)
    cs[0]=1.;sn[0]=0.;cs[-1]=0.;sn[-1]=1.
    d=(np.pi/2)*step(np.minimum(x,1-x)/RAMP)/(1-RAMP)
    rows=[(np.array([ri,zi]),ELL*np.array([ci,-si]),-ELL*di*np.array([si,ci]))
          for ri,zi,ci,si,di in zip(r,h,cs,sn,d,strict=True)]
    return BPoly.from_derivatives(x,rows),float(r[-1]),float(h[-1])


def endpoint():
    t=variable(START+SPAN*RIGHT,(1,0,0))
    r=meridian(t)[0]
    return float(r.value),float(-V0*r.at(1,0)),float(-V0**2*r.at(2,0))


def one_minus_window(z):
    t=np.clip(z,0.,1.)
    v=1-t**3*(10+t*(-15+6*t))
    dv=-30*t*t*(1-t)**2
    i=t-(2.5*t**4-3*t**5+t**6)
    it=.5*t*t-(2*t**5-2.5*t**6+6*t**7/7)
    return v,dv,i,it


class Material:
    def __init__(self,book,panels=96):
        self.book=book;self.frozen=self;self.base=self;self.q=np.zeros(0)
        self.input=Input(book,[],[]);self.turn,self.r1,self.z1=turn_table(panels)
        self.re,self.ve,self.vpe=endpoint()
        self.dz=self.z1-Z0
        mid=3*self.dz/A-V0-CV
        speeds=np.array([V0,V0,mid,mid,CV,CV])
        self.height=BPoly((Z0+np.r_[0.,np.cumsum(A*speeds/6)])[:,None],[0.,A])
        mn=(R-self.re-.5*(ELEFT*CV+ERIGHT*self.ve)+self.vpe*ERIGHT**2/7)/(1-B-(ELEFT+ERIGHT)/2)
        if min(mn,mid,self.ve,self.ve-ERIGHT*self.vpe,self.re-.80,.801-self.re)<=0:
            raise ValueError('nonpositive true height or radial clock')
        self.middle=mn
        self.desc=dict(identity=ID,waist_radius='33/40',waist_center='11/20',port=['1/80','1/400','1/640'],
             return_radius='9/10',turn_length='8/25',turn_speed_ramp='1/8',left_join='29/50',right_join='17/20',
             central_length_scale='6/5',left_flat_window='1/40',right_flat_window='1/2048',
             fixed_source_clock='R937 true data at both hard open pieces',finite_turn_panels=panels,
             angle='fixed arclength from true positive support normal angle; no mean-cross correction',
             numerical_form='one common quintic position table and its full derivatives')
        self._tag=[ID,sha(raw(self.desc))]
        self.cuts=np.unique(np.r_[0.,A,B,1.,B+ELEFT,1-ERIGHT,B-(B-A)*np.array([RAMP,.5,1-RAMP])])
    def tag(self):return self._tag
    def amplitude(self):return 0.
    def added_displacement(self):return 4.
    def original(self,*args):return self.input.original(*args)
    def flat(self,y):
        z=y-B;l=(1-y)/ERIGHT
        p,p1,il,_=one_minus_window(z/ELEFT)
        q,q1,ir,itr=one_minus_window(l)
        v=self.middle+(CV-self.middle)*p+(self.ve-self.middle-self.vpe*(1-y))*q
        vy=(CV-self.middle)*p1/ELEFT+self.vpe*q-(self.ve-self.middle-self.vpe*(1-y))*q1/ERIGHT
        r=R-self.middle*z-(CV-self.middle)*ELEFT*il
        r-=ERIGHT*((self.ve-self.middle)*(.5-ir)-self.vpe*ERIGHT*(1/7-itr))
        return r,-v,-vy
    def reference(self,y):
        y=np.asarray(y,float)
        if y.ndim!=1 or not np.isfinite(y).all() or np.any((y<0)|(y>1)):
            raise ValueError('radius sampling outside fixed core')
        def read():
            v=np.empty_like(y);r=v.copy()
            left=y<=A;turn=(y>A)&(y<B);end=y>=B
            x=y[left];t=(self.height(x)-Z0)/self.dz;gp=step1(t)*self.height(x,1)/self.dz
            r[left]=WAIST+(self.r1-WAIST)*step(t)
            v[left]=np.hypot(self.height(x,1),CENTRAL*gp)
            x=(B-y[turn])/(B-A)
            r[turn]=self.turn(x)[:,0];v[turn]=np.linalg.norm(self.turn(x,1),axis=1)/(B-A)
            r[end],dr,_=self.flat(y[end]);v[end]=-dr
            if min(v)<=0 or min(r)<=0:raise ArithmeticError('nonpositive frozen material')
            g=r*r;e=v*v;f=np.zeros_like(y)
            return dict(M=np.stack([e,f,f,g],axis=-1).reshape(-1,2,2),m=r*v,G=g,F=f,material_radius=r,
                        identity=ID,source_tag=self.tag())
        return self.book.unit('one broad shoulder target common to every time and all grids',[self.tag(),aid(y)],read)
    def _left(self,y,p,power):
        h=profile_jet(self.height(y),self.height(y,1),self.height(y,2))
        t=(h-Z0)/self.dz;g=smooth(t)
        r=WAIST+(self.r1-WAIST)*g
        rel=PORT*(1-g)/r
        a=variable(p,(0,1,0))
        def phase(v):
            s2,_=(2*v).sincos();s3,c3=(3*v).sincos()
            return v+rel*(-.75*s2-2/3*(s3+1-c3))
        def dp(v):
            _,c2=(2*v).sincos();s3,c3=(3*v).sincos()
            return 1+rel*(-1.5*c2-2*(s3+c3))
        def scalar(v):
            return v+rel.value*(-.75*np.sin(2*v)-2/3*(np.sin(3*v)+1-np.cos(3*v)))
        th,_=positive_inverse(a,p-.15,p+.15,phase,dp,scalar_primitive=scalar)
        ss,cc=th.sincos();hs,ht=mixed_support(th)
        h0=r+PORT*(1-g)*hs;h1=PORT*(1-g)*ht
        u=CENTER*(1-g**power)+h0*cc-h1*ss;v=h0*ss+h1*cc
        folded=planar_fold(u,v,h)
        arg=(h-.45)/.40
        win=smooth(arg.where(arg.value>=0.,0.).where(arg.value<=1.,1.))
        return (u+win*(folded[0]-u),v,h+win*(folded[2]-h))
    def orbit(self,y,p,beta):return self.orbit_with_drift(y,p,beta,1)
    def orbit_with_drift(self,y,p,beta,power):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            angle=p+beta;left=y<A;turn=(y>=A)&(y<B);flat=y>=B
            out=np.empty(y.shape+(6,3))
            if left.any():out[left]=six_arrays(self._left(y[left],angle[left],power),angle[left].shape)
            for mask,kind in ((turn,'turn'),(flat,'flat')):
                if not mask.any():continue
                x=y[mask];a=variable(angle[mask],(0,1,0));sn,cs=a.sincos()
                if kind=='turn':
                    v=(B-x)/(B-A);rh=self.turn(v);dy=-self.turn(v,1)/(B-A);ddy=self.turn(v,2)/(B-A)**2
                    r,h=[profile_jet(rh[:,i],dy[:,i],ddy[:,i]) for i in range(2)]
                else:
                    r=profile_jet(*self.flat(x));h=lift(ZTOP)
                out[mask]=six_arrays(planar_fold(r*cs,r*sn,h),x.shape)
            if not np.isfinite(out).all():raise ArithmeticError('nonfinite physical six')
            return dict(six=rotate(out,beta))
        return self.book.unit('broad shoulder shape and both end six jets',[self.tag(),int(power),aid(y),aid(p),float(beta)],read)

class Seed:
    def __init__(self,material,power):
        self.base=material;self.book=material.book;self.power=int(power)
        if self.power not in (1,2,4):raise ValueError('unknown center-translation schedule')
    def tag(self):return [self.base.tag(),'true center translation exponent',self.power]
    def original(self,*args):return self.base.original(*args)
    def added_displacement(self):return self.base.added_displacement()
    def orbit(self,y,p,beta):return self.base.orbit_with_drift(y,p,beta,self.power)

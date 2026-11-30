"""A flat, folded full return and a globally curvature-limited short reference in raw R937 labels."""
from fractions import Fraction as Q
from bisect import bisect_right
from math import comb
from functools import lru_cache
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval
from r937_directed_two_open_collars_and_frozen_target import meridian,window
from r935_directed_ninety_six_angular_speeds_and_reference_quadrature import radial_jet
from r935_raw_first_form_bounds_at_the_two_genuine_hard_rims import (
    enclose,A,L,W,D0,PORT,JUNCTION)
from r885_complete_named_scientific_operands import sha,raw,aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
import sys
if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

def ceil48(x):
    S=1<<48
    return Q(-((-x.numerator*S)//x.denominator),S)


def rectangles(a,b0,n,depth):
    try:return [enclose(a,b0,n)]
    except ArithmeticError:
        if depth==0:raise
        c=(a+b0)/2
        return rectangles(a,c,n,depth-1)+rectangles(c,b0,n,depth-1)


def smooth(t):
    u=np.clip(t,0.,1.)
    return u**4*(35.+u*(-84.+u*(70.-20.*u)))

ZERO=Q(0);ONE=Q(1);T=1-JUNCTION
YL=Q(9,20);YR=Q(3,5);V0=W*L;KMAX=Q(64)
ID='R935-raw-R937-pointwise-short-entire-folded-flat-return-and-bounded-Gauss-curvature-v1'
def pf(x,h,p=1):return (16*x*x*h*h/(x+h)**4)**p
def pd(x,h,p=1):return p*pf(x,h,p)*2*(h-x)/(x*(h+x)) if x else ZERO
def ip(x,h,p=1):
    t=x/(x+h)
    return h*16**p*sum(((-1)**j*comb(2*p-2,j)*t**(2*p+j+1)/(2*p+j+1) for j in range(2*p-1)))
def sq5(t):return 1 if t>=1 else 0 if t<=0 else t**3*(10+t*(-15+6*t))
def d5(t):return 0 if not 0<t<1 else 30*t*t*(1-t)**2
def s7(t):return 1 if t>=1 else 0 if t<=0 else t**4*(35+t*(-84+t*(70-20*t)))
def bc(t):return max(abs(t.lo),abs(t.hi))
def positive(x):return max(ZERO,x)
def ceilroot(x):return ceil48(interval(x).sqrt().hi)
def minb(a,b,h,p):return min(pf(a,h,p),pf(b,h,p))
def psum(rows,a,b):return sum((co*minb(a,b,h,p) for h,p,co in rows),ZERO)
def add_needed(rows,a,b,need,p):
    d=positive(need-psum(rows,a,b))
    if d:
        h=(a+b)/2;rows.append((h,p,ceil48(d/minb(a,b,h,p))))
def upvec(z):return Q(float(np.max(z)))
def serialize(rows):return [[str(h),int(p),str(d)] for h,p,d in rows]
def coords(z):return [[str(h),str(d)] for h,d in z]
def joinpoly(f,g):
    h=[Q(0)]*(len(f)+len(g)-1)
    for i,v in enumerate(f):
        for j,w in enumerate(g):h[i+j]+=v*w
    return h
def affine(p,a,b):
    out=[Q(0)]*len(p)
    for i,v in enumerate(p):
        for j in range(i+1):out[j]+=v*comb(i,j)*a**(i-j)*b**j
    return out
def pint(p,x):return sum((v*x**(i+1)/(i+1) for i,v in enumerate(p)),ZERO)
S7=[0,0,0,0,35,-84,70,-20]


def radial_cells(a,b):
    try:
        r,h,w=meridian(radial_jet(1-b,1-a))
        H=Q(47,40)+window((w-A)/A)*(h-Q(47,40))
        rr,pr,zr=r.d[0],-V0*r.d[1],-V0*H.d[1]
        if rr.lo<Q(7,10) or rr.hi>2 or (b-a>T/32768 and
                (rr.hi-rr.lo>Q(1,100) or pr.hi-pr.lo+zr.hi-zr.lo>(1+bc(pr)+bc(zr))/5)):
            raise ArithmeticError('subdivide meridian geometry')
        return [(a,b,rr,pr,zr)]
    except ArithmeticError:
        if b-a<Q(1,2**48):raise
        c=(a+b)/2;return radial_cells(a,c)+radial_cells(c,b)


def returning(k,cr):
    h0=T/65536;r,z,w=meridian(radial_jet(1-h0,1))
    p=-V0*r.d[1];rmin=Q(7,10)
    if not (p.lo>0 and r.d[0].lo>rmin and r.d[0].hi<2):raise ArithmeticError('hard rim meridian unresolved')
    C=39*L/A
    az=140*C**4*bc(z.d[0]-Q(47,40))+35*C**4*h0*bc(V0*z.d[1])
    K=(az**2*h0**3+2*PORT*p.hi*az+4*PORT**2*az**2*T**3/(2*rmin*k))/(2*p.lo)
    # pf(u,h0)>=u²/h0² for 0<=u<=h0.
    rows=[(h0,1,ceil48(K*h0**3))]
    cut=sorted(set([h0,T]+[T*Q(i,72) for i in range(1,72)]+
        [T/Q(2**i) for i in range(1,17)]+[A/(39*L),2*A/(39*L)]))
    for a,b in zip(cut[:-1],cut[1:],strict=True):
        for x,y,rr,pr,zr in radial_cells(a,b):
            if rr.lo<rmin or rr.hi>2:raise ArithmeticError('meridian radius interval outside the proved return bounds')
            sq=bc(pr)**2+bc(zr)**2+2*PORT*bc(pr)*bc(zr)+rr.hi**2*PORT**2*bc(zr)**2/(2*rmin*k*(x/T)**3)
            add_needed(rows,x,y,positive(ceilroot(sq)-pr.lo),3)
    # Make the speed strictly bigger than the bridge bound at the junction.
    # rho_u=rho_uu=0 at the original zero-depth trim joint.
    current=sum((c*pf(T,h,p) for h,p,c in rows),ZERO)
    if current<cr+Q(1,10):rows.append((T,3,ceil48(cr+Q(1,10)-current)))
    vj=sum((c*pf(T,h,p) for h,p,c in rows),ZERO)
    vy=-sum((c*pd(T,h,p) for h,p,c in rows),ZERO)
    rj=Q(37,40)+k+sum((c*ip(T,h,p) for h,p,c in rows),ZERO)
    return rows,rj,vj,vy


def right_polys(cr,vj,vy,rj):
    # No need to carry a slope of magnitude near one over the broad constant-radius strip.
    h=max(T/4,3/(KMAX*rj*cr));ys=JUNCTION-h
    if ys<YR:raise ArithmeticError('right intrinsic curvature ramp is not contained in its reserved interval')
    width=min(h/4,T/16,(vj-cr)/(1+abs(vy)))
    z=JUNCTION-width;gap=vj-cr
    if gap<=0 or width<=0:raise ArithmeticError('no positive endpoint speed margin')
    # All polynomials use the local coordinate 0<=t<=1 of their own piece.
    t=(z-ys)/h
    v=[cr]
    u=affine(S7,0,t);first=joinpoly(v,u)
    tail=joinpoly(S7,joinpoly([1-vy*width/(2*gap),vy*width/(2*gap)],
                              [1-vy*width/(2*gap),vy*width/(2*gap)]))
    vtail=[gap*q for q in tail];vtail[0]+=cr
    second=joinpoly(vtail,affine(S7,t,1-t))
    dmid=rj+(z-ys)*pint(first,ONE)+width*pint(second,ONE)
    pieces=([(YR,ys,[cr],[ZERO])] if ys>YR else [])+[(ys,z,v,first),(z,JUNCTION,vtail,second)]
    return z,pieces,dmid


def bridge_rect(a,b,n,sub):
    raw=np.concatenate([z for i in range(sub) for z in rectangles(a+(b-a)*i/sub,a+(b-a)*(i+1)/sub,n,12)])
    return (upvec(raw[:,0]),upvec(np.maximum(abs(raw[:,1]),abs(raw[:,2]))),upvec(raw[:,3]))


def hard_left(t,n):
    d,dy,dp=enclose(0,t,n,True);c=L/A
    by=140*c**4*d+35*c**4*t*dy;bp=35*c**4*dp
    return (2*V0+by*t**3)*by,D0*by+V0*bp*t+by*bp*t**4,(2*D0+bp*t**4)*bp


def derivative_bound(amp,a,b):
    # Direct rational enclosure for D'' and D'/y, including zero by continuity.
    s=ZERO
    for h,d in amp:
        if a>=h:continue
        l=a/h;r=min(ONE,b/h)
        s+=d*140*r*r*(1-l)**2*(3*max(abs(1-2*l),abs(1-2*r))+(1-l))/h**2
    return s


def make(cfg):
    n=cfg['angle_cells'];sub=cfg['radial_subcells'];first=A/(64*L)
    knots=set([first,A/L,YL,YR,JUNCTION])
    knots.update(first*2**i for i in range(30) if first*2**i<JUNCTION)
    knots.update(JUNCTION*i/Q(cfg['radial_segments']) for i in range(1,cfg['radial_segments']))
    from r912_displaced_circular_meridian_and_folded_sheet import DRIFT
    def from_t(t):return ((t-Q(1,25))/W-A)/L
    for a,b,*_ in DRIFT:
        for t in (a,b):knots.add(from_t(Q(1,25)+Q(19,25)*Q(t)))
    for t in (Q(12,100),Q(64,100)):knots.add(from_t(t))
    ts=sorted(v for v in knots if first<=v<=JUNCTION);records=[(a,b,*bridge_rect(a,b,n,sub)) for a,b in zip(ts[:-1],ts[1:],strict=True)]
    ce,cf,cg=hard_left(first,n)
    gmax=max([D0**2+cg*first**4]+[z[4] for z in records]);rg=ceilroot(gmax)
    # The return seam radius is at least rho(J)+k, for ANY selected nonnegative return speed increment.
    k=max(Q(1,200),rg+Q(1,40)-Q(37,40));dmin=Q(37,40)+k
    sup=max(e+f*f/(dmin**2-g) for a,b,e,f,g in records)
    cr=ceil48(max(ceilroot(sup)+Q(1,16),Q(3,1)/(KMAX*(JUNCTION-YR)*dmin)))
    rrows,rj,vj,vy=returning(k,cr);z,pol,dm=right_polys(cr,vj,vy,rj)
    dfirst=ceil48((cg+cf+1)*first**4/(2*D0))
    amp=[(first,dfirst)]
    for a,b,e,f,g in records:
        if a>=YL:break
        # Bound both diagonals and make room for a genuine mixed coefficient.
        ca=ceilroot(g)+Q(1,80)*s7(a/YL)
        r=D0+sum((q for _,q in amp),ZERO)
        if ca>r:amp.append((a,ceil48(ca-r)))
    extra=dm-D0-sum((q for _,q in amp),ZERO)
    if extra<=0:raise ArithmeticError('terminal radius does not cover the selected left angular range')
    amp.append((YL,extra))
    def radius(x):return D0+sum((q*s7(x/h) for h,q in amp),ZERO)
    # V²-v0² is a positive sum of pf(y,h), hence |V_y/V|<=1/y.
    loE=ceil48((ce*first+cf**2/(cf+1))*first**2)
    kk0=sum((560*q/h**4 for h,q in amp),ZERO)/(KMAX*D0)
    vm=[(first,1,max(loE,ceil48(kk0*first**2)))]
    for a,b,e,f,g in records:
        if a>=YR:break
        margin=radius(a)**2-g
        if margin<=0:raise ArithmeticError('short angular margin was not established')
        need=max(e+f*f/margin,derivative_bound(amp,a,b)/(KMAX*D0))
        add_needed(vm,a,b,positive(need-V0**2),1)
    return dict(identity=ID,port=['1/80','1/400','1/640'],curvature_bound=str(KMAX),compact_parameters=cfg,
        return_extra_radius=str(k),return_speed_terms=serialize(rrows),return_at_bridge=str(rj),
        junction_speed=str(vj),bridge_plateau=str(dm),right_start=str(YR),left_end=str(YL),
        right_polynomials=[[str(a),str(b),list(map(str,v)),list(map(str,g))] for a,b,v,g in pol],
        left_radius_steps=coords(amp),left_speed_squares=serialize(vm),bridge_speed=str(cr),
        hard_first_radius=str(first),knots=list(map(str,ts)),certificate_cells=len(records)*n*sub)


def npoly(p,t):return np.polynomial.polynomial.polyval(t,p)
def floatq(z):return float(Q(z))


class Curved:
    def __init__(self,book,desc):
        # The parent supplies only the original zero-control spatial object and the identity angular chart.
        from r935_area_on_the_shared_r937_open_wings import Input
        from r933_positive_fourier_density_and_both_marginals import Field
        from r933_two_positive_area_inverses_and_physical_pullback import Coordinates
        self.book=book;self.desc=desc;self.frozen=self;self._tag=[ID,sha(raw(desc))]
        self.input=Input(book,[],[]);self.q=np.zeros(0);unit=Field(np.array([0.,1.]),[np.ones((1,1),complex)])
        self.chart=Coordinates(unit,unit,lambda x,d:np.zeros_like(x),dict(nu_floor=1.,positive_n_floor=1.))
        self.rr=[(floatq(h),p,floatq(d)) for h,p,d in desc['return_speed_terms']]
        self.ll=[(floatq(h),p,floatq(d)) for h,p,d in desc['left_speed_squares']]
        self.amp=[(floatq(h),floatq(d)) for h,d in desc['left_radius_steps']]
        self.right=[(floatq(a),floatq(b),list(map(floatq,v)),list(map(floatq,g))) for a,b,v,g in desc['right_polynomials']]
        self.k=floatq(desc['return_extra_radius']);self.rj=floatq(desc['return_at_bridge']);self.cr=floatq(desc['bridge_speed'])
        self.dm=floatq(desc['bridge_plateau']);self.knots=np.array([float(JUNCTION),float(JUNCTION)])
        self.sample_knots=np.unique([0.,*[floatq(v) for v in desc['knots']],*[s for aa,bb,_,_ in self.right for s in (aa,bb)],1.])
    def tag(self):return self._tag
    def amplitude(self):return 0.
    def prepared(self):return self.chart
    def raw(self,y,p):return self.input.raw(y,p)
    def original(self,*a):return self.input.original(*a)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        return self.book.unit('raw short reference at registered phase',[self.tag(),aid(y),aid(p),float(beta)],
                lambda:dict(six=rotate(self.input.raw(y,p+beta),beta)))
    def reference(self,y):
        from r859_material_two_jets_with_variations import variable
        from r937_two_open_hard_collars_and_exact_material_coordinates import meridian as numeric_meridian
        y=np.asarray(y,float)
        if y.ndim!=1 or not np.isfinite(y).all() or np.any((y<0)|(y>1)):raise ValueError('invalid radial labels')
        def read():
            r=np.empty_like(y);v=np.empty_like(y);left=y<=float(YR);x=y[left]
            r[left]=float(D0)+sum(d*smooth(x/h) for h,d in self.amp)
            vl=np.sqrt(float(V0)**2+sum(d*pf(x,h,p) for h,p,d in self.ll))
            w=smooth((x-float(YL))/float(YR-YL))
            v[left]=(1-w)*vl+w*self.cr
            for a,b,vel,g in self.right:
                ix=(y>a)&(y<=b);x=(y[ix]-a)/(b-a);v[ix]=npoly(vel,x)
                vals=np.array([0.,*[z/(j+1) for j,z in enumerate(g)]])
                prev=sum((bb-aa)*sum(v0/(j+1) for j,v0 in enumerate(gg))
                         for aa,bb,_,gg in self.right if bb<=a)
                r[ix]=self.dm-prev-(b-a)*npoly(vals,x)
            tail=y>float(JUNCTION);x=1-y[tail];t=x/float(T)
            if len(x):
                u=variable(.04+.78*(float(A)+float(L)*y[tail]),(1,0,0));rho=numeric_meridian(u)[0]
                r[tail]=rho.value+self.k*t**3*(10+t*(-15+6*t))+sum(d*ip(x,h,p) for h,p,d in self.rr)
                v[tail]=-float(V0)*rho.at(1,0)+self.k*30*t*t*(1-t)**2/float(T)+sum(d*pf(x,h,p) for h,p,d in self.rr)
            if not np.isfinite(r).all() or not np.isfinite(v).all() or min(v)<=0 or min(r)<=0:
                raise ArithmeticError('invalid evaluated radius or speed')
            g=r*r;e=v*v;f=np.zeros_like(y)
            return dict(M=np.stack((e,f,f,g),axis=-1).reshape(-1,2,2),m=r*v,G=g,F=f,material_radius=r,
                        source_tag=self.tag(),identity=ID)
        return self.book.unit('one fixed bounded-curvature raw short rotational metric',[self.tag(),aid(y)],read)

"""The frozen central radius as a quintic of real arclength; retain both physical ports and the 18/25 turn."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np

from r885_complete_named_scientific_operands import aid,raw,sha
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material as Previous,A,B,CV,V0
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST,step,step1,PORT


HERMITE=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                  [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],float)


class SharedTurn:
    def __init__(self,source):
        self.u=np.asarray(source.x,float).copy()
        # One triple per seam. The exact model takes the recorded knot coordinates and inner jets
        # as dyadics, with the two exposed tangents defined by CV*(B-A) in the same radial clock.
        self.data=np.stack([source(self.u,i) for i in (0,1,2)],axis=1)
        self.data[0,1]=[CV*(B-A),0.];self.data[-1,1]=[0.,-CV*(B-A)]
        self.data[[0,-1],2]=0.
        self.coefficients_id=sha(raw([self.u.tolist(),self.data.tolist()]))
    def __call__(self,u,order=0):
        u=np.asarray(u,float)
        j=np.clip(np.searchsorted(self.u,u,side='right')-1,0,len(self.u)-2)
        h=self.u[j+1]-self.u[j];t=(u-self.u[j])/h
        A=np.concatenate([self.data[j],self.data[j+1]],axis=-2)
        c=np.polynomial.polynomial.polyder(HERMITE.T,m=order,axis=0)
        v=np.polynomial.polynomial.polyval(t,c).T*h[...,None]**(np.array([0,1,2,0,1,2])-order)
        return np.einsum('...i,...ij->...j',v,A)


ID='R935 shallow caps, 18/25 positional shoulder and 6/5 central arclength-radius law v1'
LENGTH=6/5


def clock(y):
    x=np.asarray(y,float)/A;v=V0;d=CV-v;b=LENGTH/A-(v+CV)/2
    s=A*(v*x+d*x**4*(2.5-3*x+x*x)+b*x**4*(35+x*(-84+x*(70-20*x))))
    m=v+d*step(x)+140*b*x**3*(1-x)**3
    my=(d*step1(x)+420*b*x*x*(1-x)**2*(1-2*x))/A
    return s,m,my


class Material(Previous):
    def __init__(self,book,panels=96):
        super().__init__(book,panels)
        old=self.tag();self.metric_turn=SharedTurn(self.turn)
        self.desc=dict(identity=ID,previous_physical_world=old,
            central_radius='R0+(R1-R0)*S5(s/(6/5)); s is integrated positive speed, independent of the old height',
            clock='v0+(v1-v0)*S5(y/A)+140*b*(y/A)^3*(1-y/A)^3, b=(6/5)/A-(v0+v1)/2',
            constants_hex=[float(v).hex() for v in (A,B,V0,CV,WAIST,self.r1,LENGTH)],
            exact_s_length='6/5',turn_shared_node_content=self.metric_turn.coefficients_id,
            turn_and_both_static_wings='one shared Hermite knot jet per positional-turn node, exact edge tangents CV*(B-A); both original static wings',
            panels=panels,angular_coordinate='same original registered radian at both full circles',reach_ratio='1/10')
        if LENGTH/A<=(V0+CV)/2:raise ValueError('new central clock lost its positive bump')
        self._tag=[ID,sha(raw(self.desc))]
    def radial_data(self,y):
        y=np.asarray(y,float);r=np.empty_like(y);ry=r.copy();ryy=r.copy();m=r.copy();my=r.copy()
        a=y<=A;b=(y>A)&(y<B);c=y>=B
        s,m[a],my[a]=clock(y[a]);w=s/LENGTH;d=self.r1-WAIST
        r[a]=WAIST+d*step(w);rs=d*step1(w)/LENGTH
        rss=d*60*w*(1-w)*(1-2*w)/(LENGTH*LENGTH)
        ry[a]=rs*m[a];ryy[a]=rss*m[a]**2+rs*my[a]
        u=(B-y[b])/(B-A);du=-1/(B-A)
        pos=self.metric_turn(u);first=du*self.metric_turn(u,1);second=du**2*self.metric_turn(u,2)
        r[b]=pos[:,0];ry[b]=first[:,0];ryy[b]=second[:,0]
        m[b]=np.linalg.norm(first,axis=1);my[b]=np.sum(first*second,axis=1)/m[b]
        r[c],ry[c],ryy[c]=self.flat(y[c]);m[c]=-ry[c];my[c]=-ryy[c]
        if np.any(m<=0) or np.any(r<=0):raise ArithmeticError('nonpositive frozen tensor')
        return r,ry,ryy,m,my
    def reference(self,y):
        y=np.asarray(y,float)
        if y.ndim!=1 or not np.isfinite(y).all() or np.any((y<0)|(y>1)):raise ValueError('invalid material radius')
        def read():
            r,_,_,m,_=self.radial_data(y)
            a=m*m;g=r*r;f=np.zeros_like(r)
            return dict(M=np.stack([a,f,f,g],axis=-1).reshape(-1,2,2),m=m*r,G=g,F=f,
                        material_radius=r,identity=ID,source_tag=self.tag())
        return self.book.unit('6/5 arclength central metric and the identical positional return',[
            self.tag(),aid(y)],read)


def exact_budget(F):
    # Fixed-radius claims on the central candidate and its hypothetical rotational model.
    # The smaller of the exact and evaluation lengths bounds both slope magnitudes from above.
    L=min(Q(6,5),Q.from_float(float(LENGTH)));r=Q.from_float(float(WAIST));h=Q.from_float(float(F.r1))
    C=Q(3);delta=max(h-r,Q.from_float(float(F.r1-WAIST)));e=Q.from_float(float(PORT))
    rows=[]
    for i in range(64):
        x,z=Q(i,64),Q(i+1,64)
        # Enclose the two monomials separately; all factors retain the correct signs on each cell.
        max1=30*z*z*(1-x)**2
        max2=60*z*(1-x)*max(abs(1-2*x),abs(1-2*z))
        ds=delta*max1/L;dss=delta*max2/L**2
        rows.append((1-ds*ds,C*C*(1-ds*ds)-dss*dss,dss/r))
    maxneg=max(a[2] for a in rows);waist_min=r-Q(11,2)*e
    checks=dict(positive_clock=Q.from_float(float(V0))>0 and Q.from_float(float(CV))>0 and
                L/Q.from_float(float(A))>(Q.from_float(float(V0))+Q.from_float(float(CV)))/2,
                regular_central_latitudes=min(a[0] for a in rows)>0,
                rotational_meridian_abs_curvature_lt_three=min(a[1] for a in rows)>0,
                rotational_parallel_abs_curvature_lt_three=C*r>1,
                earlier_necessary_waist_bound_has_margin=Q(37,125)*maxneg*waist_min<1)
    x=Q(1,4);fx=x**3*(10-15*x+6*x*x);fxx=60*x*(1-x)*(1-2*x)
    kmin=min((dd*fxx/(ll**2*(r+dd*fx)) for dd in (h-r,Q.from_float(float(F.r1-WAIST)))
              for ll in (Q(6,5),Q.from_float(float(LENGTH)))))
    n=1<<80;ratio=100/kmin;lo=isqrt((ratio.numerator*n*n)//ratio.denominator)
    upper=Q(lo+(lo*lo*ratio.denominator<ratio.numerator*n*n),n)
    result=dict(material=F.tag(),descriptor=F.desc,checks=checks,
             ten_over_rootK_upper=str(upper),central_negative_curvature_witness=str(kmin),witness='s/L=1/4',
             central_abs_K_upper=str(maxneg),old_waist_test_product_upper=str(Q(37,125)*maxneg*waist_min),
             smallest_rotational_inequality_slack=str(min(v[1] for v in rows)),
             scope='analytic intrinsic central tensor and rotational comparison, not a certificate for the marked spatial shell')
    return result


if __name__=='__main__':
    import json
    result=exact_budget(Material(None,96));print(json.dumps(result,sort_keys=True),flush=True)
    if not all(result['checks'].values()):raise SystemExit('central material budget unresolved')

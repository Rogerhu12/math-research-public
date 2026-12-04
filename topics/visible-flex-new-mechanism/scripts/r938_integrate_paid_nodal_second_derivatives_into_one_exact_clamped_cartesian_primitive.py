"""One exact C2 primitive from paid nodal second derivatives; never differentiate rounded position coefficients."""
import json,math,time,hashlib
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import (
    raw_profile,collapse,RetainedPosition)
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import GlobalForcingField
from r938_select_reciprocal_lapses_under_full_latitude_and_two_hard_end_mean_constraints import (
    qpoly,basis_polys,bern,add,scale,mul,deriv,sqrt_interval)
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import archive,norm

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def upward(value):
    x=float(value)
    if F(x)<value:x=math.nextafter(x,math.inf)
    return x

def write_json(out,name,data):
    path=Path(out)/name;raw=(json.dumps(data,allow_nan=False)+'\n').encode()
    path.write_bytes(raw)
    return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def metric_speed_bounds(g):
    """Exact polynomial bounds for v^2=q^2 j and v v_r=r(2q q_x j+q^2 j_x)."""
    knots=sorted(set(map(lambda x:F(float(x)),np.r_[g.qs.t,g.js.t])))
    vv=F(0);vr=F(0);qmin=None;jmin=None;rows=[]
    for left,right in zip(knots[:-1],knots[1:]):
        width=right-left;q=qpoly(g,left,right);qx=scale(deriv(q),1/width)
        j=[F(1)]
        for p,c in zip(basis_polys(g.js.t,left,right),g.jcontrol,strict=True):
            j=add(j,scale(p,F(float(c))))
        jx=scale(deriv(j),1/width)
        Q=min(bern(q));J=min(bern(j))
        qmin=Q if qmin is None else min(qmin,Q);jmin=J if jmin is None else min(jmin,J)
        sq=mul(mul(q,q),j)
        radial=add(scale(mul(mul(q,qx),j),2),mul(mul(q,q),jx))
        hi=max(bern(sq));slope=max(map(abs,bern(radial)))
        # r<=1 on the complete added annulus; no square-root rounding enters this slope.
        vv=max(vv,hi);vr=max(vr,slope)
        rows.append(dict(x=[str(left),str(right)],speed_squared_upper=str(hi),speed_times_radial_derivative_abs_upper=str(slope)))
    if qmin<=0 or jmin<=0:raise ValueError('The exact metric coefficients did not retain positivity')
    speed=sqrt_interval(vv)[1]
    return (speed,vv,vr),dict(q_lower=str(qmin),j_lower=str(jmin),speed_upper=str(speed),
        speed_squared_upper=str(vv),speed_times_radial_derivative_abs_upper=str(vr),cells=rows)

def physical_bounds(raw,metric):
    v,vv,vr=metric
    return [raw[0],v*raw[1],raw[2],vv*raw[3]+vr*raw[1],v*raw[4],raw[5]]

def endpoint_second(profile,cell,right,k,xyz,imaginary):
    ids=(3,4,5) if right else (0,1,2)
    take=lambda z:float(z.imag if imaginary else z.real)
    c=[F(take(profile.c[i,cell,k,xyz])) for i in ids]
    h=F(float(profile.x[cell+1]))-F(float(profile.x[cell]))
    return 20*(c[2]-2*c[1]+c[0])/(h*h)

class ConsistentPrimitive:
    """The NPZ nodal_second/r define the exact rational function; parts are rounded evaluation views."""
    def __init__(self,r,parts,nodal_second=None):
        self.x=np.asarray(r);self.parts=[BPoly(c,self.x) for c in parts]
        self.nodal_second=nodal_second;self.degree=parts[0].shape[-2]-1
    def __call__(self,r,nu=0):
        if nu not in (0,1,2):raise ValueError('Only the paid position two-jet is available')
        return self.parts[nu](r)
    @classmethod
    def load(cls,path):
        with np.load(path,allow_pickle=False) as f:
            return cls(f['r'],[f[k] for k in ('position_coefficients','first_coefficients','second_coefficients')],f['nodal_second'])

def primitive_from_paid(paid,g,out,label):
    started=time.perf_counter_ns();r=np.asarray(paid.x);rr=list(map(lambda x:F(float(x)),r))
    L=rr[-1]-rr[0];t=[(x-rr[0])/L for x in rr];ns=len(r)-1;nm=paid.c.shape[-2]
    if L<=0 or any(b<=a for a,b in zip(t[:-1],t[1:])):raise ValueError('Invalid paid radial partition')
    chosen=np.array([i-1 if r[i]-r[i-1]>=r[i+1]-r[i] else i for i in range(1,len(r)-1)],int)
    nodal=np.zeros((len(r),nm,3),complex);gap=0.;origends=0.
    for k in range(nm):
        for xyz in range(3):
            for imaginary in (False,True):
                mult=1j if imaginary else 1.
                for i,cell in enumerate(chosen,start=1):
                    value=endpoint_second(paid,int(cell),cell==i-1,k,xyz,imaginary)
                    nodal[i,k,xyz]+=mult*float(value)
                    other=endpoint_second(paid,i if cell==i-1 else i-1,cell!=i-1,k,xyz,imaginary)
                    gap=max(gap,float(abs(value-other)))
                origends=max(origends,float(abs(endpoint_second(paid,0,False,k,xyz,imaginary))),
                    float(abs(endpoint_second(paid,ns-1,True,k,xyz,imaginary))))
    # These new dyadic nodal inputs, not the former independently fitted position jets,
    # are the mathematical definition. Endpoint second values are explicitly zero.
    parts=[np.zeros((degree+1,ns,nm,3),complex) for degree in (5,4,3)]
    bounds=[[[F(0) for _ in range(nm)] for _ in range(ns)] for _ in range(3)]
    rounding=[[[F(0) for _ in range(nm)] for _ in range(ns)] for _ in range(3)]
    moments=[];end_checks=0;max_bits=0
    for k in range(nm):
        for xyz in range(3):
            for imaginary in (False,True):
                take=lambda z:float(z.imag if imaginary else z.real)
                vals=[L*L*F(take(z)) for z in nodal[:,k,xyz]]
                m0=F(0);m1=F(0)
                for i,(a,b) in enumerate(zip(t[:-1],t[1:])):
                    h=b-a;ga,gb=vals[i:i+2]
                    m0+=h*(ga+gb)/2
                    m1+=h*((a-F(1,2))*(ga+gb)/2+h*(ga/F(6)+gb/F(3)))
                c1=-6*m0+60*m1;c2=6*m0-180*m1;c3=120*m1
                value=F(0);velocity=F(0)
                for i,(a,b) in enumerate(zip(t[:-1],t[1:])):
                    h=b-a;ga,gb=vals[i:i+2];slope=(gb-ga)/h
                    za=ga+c1*a+c2*a*a+c3*a*a*a
                    zb=gb+c1*b+c2*b*b+c3*b*b*b
                    da=slope+c1+2*c2*a+3*c3*a*a
                    db=slope+c1+2*c2*b+3*c3*b*b
                    P=[za,za+h*da/3,zb-h*db/3,zb]
                    Q=[velocity]
                    for p in P:Q.append(Q[-1]+h*p/4)
                    R=[value]
                    for q in Q:R.append(R[-1]+h*q/5)
                    exact=[R,[q/L for q in Q],[p/(L*L) for p in P]]
                    for order,co in enumerate(exact):
                        view=[float(x) for x in co]
                        parts[order][:,i,k,xyz]+=(1j if imaginary else 1.)*np.asarray(view)
                        bounds[order][i][k]+=max(map(abs,co))
                        rounding[order][i][k]+=max(abs(F(z)-x) for z,x in zip(view,co))
                        max_bits=max(max_bits,max(max(abs(x.numerator).bit_length(),x.denominator.bit_length()) for x in co))
                    value=R[-1];velocity=Q[-1]
                if value!=0 or velocity!=0 or vals[0]!=0 or vals[-1]!=0:
                    raise ValueError('Exact two-moment primitive missed a true endpoint')
                end_checks+=1;moments.append(dict(k=k,xyz=xyz,imaginary=imaginary,
                    integral=str(m0),centered_first_moment=str(m1),terminal_value=str(value),terminal_first=str(velocity)))
    raw=[];rnd=[];span_raw=[]
    for i in range(ns):
        span_raw.append([sum((F(1 if k==0 else 2)*F(k**angular if angular else 1)*bounds[order][i][k]
            for k in range(nm)),F(0)) for order,angular in ORD])
    for order,angular in ORD:
        raw.append(max(sum((F(1 if k==0 else 2)*F(k**angular if angular else 1)*bounds[order][i][k]
            for k in range(nm)),F(0)) for i in range(ns)))
        rnd.append(max(sum((F(1 if k==0 else 2)*F(k**angular if angular else 1)*rounding[order][i][k]
            for k in range(nm)),F(0)) for i in range(ns)))
    metric,mread=metric_speed_bounds(g);physical=physical_bounds(raw,metric);pround=physical_bounds(rnd,metric)
    exact=dict(definition='r and nodal_second are exact binary rationals. Normalize t=(r-r0)/(1-r0), linearly interpolate G=(1-r0)^2*nodal_second, subtract 6t(1-t)m0+120(t-1/2)t(1-t)m1, then integrate twice from zero.',
        zero_end_second_assignment=True,exact_terminal_zero_components=end_checks,
        maximum_fraction_bit_length=max_bits,moments=moments,raw_six_bounds=list(map(str,raw)),
        physical_six_bounds=list(map(str,physical)),coefficient_rounding_raw_six=list(map(str,rnd)),
        coefficient_rounding_physical_six=list(map(str,pround)),metric=mread,
        scope='Exact full-interval bounds for this new displacement only. Complex-vector l1 bounds dominate Euclidean norm and all Fourier phases. Rounded coefficient views are evaluated separately at each derivative order; no rounded position coefficient is differentiated. Floating evaluation roundoff and the whole incoming surface require separate checks.')
    certificate=write_json(out,label+'-exact-definition.json',exact)
    obj=archive(out,label,r=r,nodal_second=nodal,position_coefficients=parts[0],
        first_coefficients=parts[1],second_coefficients=parts[2],
        exact_span_raw_six_upper=np.asarray([[upward(x) for x in row] for row in span_raw]),
        metadata=np.array(json.dumps(dict(definition=exact['definition'],certificate=certificate,zero_end_second_assignment=True))))
    profile=ConsistentPrimitive(r,parts,nodal)
    end=np.stack([profile(r[[0,-1]],nu=i) for i in range(3)])
    frac=np.array([.1127016653792583,.2113248654051871,.5,.7886751345948129,.8872983346207417])
    nodes=(r[:-1,None]+np.diff(r)[:,None]*frac).ravel()
    # This exposes the numerical danger of differentiating rounded R even though
    # the canonical rational primitive itself has the exact derivative parts[2].
    naive=profile.parts[0](nodes,nu=2);stable=profile(nodes,nu=2)
    old=paid(nodes,nu=2)
    read=dict(object=obj,certificate=certificate,elapsed_ns=time.perf_counter_ns()-started,
        spans=ns,modes=nm,minimum_span=float(np.min(np.diff(r))),
        wider_side_left=int(np.sum(chosen==np.arange(1,len(r)-1)-1)),
        maximum_old_endpoint_second_value_before_new_zero=origends,
        maximum_old_one_sided_second_jump=gap,
        numeric_endpoint_three_jet_max=float(np.max(abs(end))),
        maximum_round_position_differentiation_discrepancy=float(np.max(abs(naive-stable))),
        maximum_old_interior_second_coefficient=float(np.max(abs(old))),
        maximum_new_interior_second_coefficient=float(np.max(abs(stable))),
        exact_raw_six_upper=list(map(upward,raw)),exact_physical_six_upper=list(map(upward,physical)),
        coefficient_rounding_physical_six_upper=list(map(upward,pround)))
    return profile,read

class PrimitiveField(GlobalForcingField):
    def __init__(self,current,profile,cfg):
        self.current=current;self.posed=current.posed;self.profile=profile
        for name in ('g','sh','r0','pole','pole_normal','height','w','width'):setattr(self,name,getattr(current,name))
        self.n=1;self.traces=None;self.cfg=cfg;self.degree=profile.degree;self.breaks=profile.x
    def base(self,r,u):return self.current.base(r,u)
    def factors(self,r,u):return raw_profile(self.profile,self.g,r,u)[...,None]
    def jets(self,r,u,z):return self.base(r,u)+float(np.asarray(z)[0])*raw_profile(self.profile,self.g,r,u)

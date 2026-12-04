"""A variable rotational target on a fixed whole Cartesian annulus, with hard two-jets and explicit physical trust rows."""
import copy
from fractions import Fraction
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import Layout,positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import norm


class OuterClock:
    """Each coefficient vector defines one target; changing it is not fixed-metric refinement."""
    def __init__(self,base,breaks,bound,quadrature=48):
        self.base=base
        if float(base.bump)<0:raise ValueError('The proved base-density bound requires a nonnegative original bump')
        breaks=np.asarray(breaks,dtype=float)
        if len(breaks)<3 or np.any(breaks<=0) or np.any(breaks>=1) or np.any(np.diff(breaks)<=0):raise ValueError('Clock knots must be strictly ordered interior points')
        for key in ('a','b','cut','co','outer','bump'):setattr(self,key,getattr(base,key))
        knots=np.r_[[self.cut]*4,self.cut+(1-self.cut)*np.asarray(breaks),[1.]*4]
        self.sp=BSpline(knots,np.eye(len(knots)-4),3)
        self.n=self.sp.c.shape[1]-6;self.control=np.zeros(self.n);self.bound=bound
        self.radial_breaks=np.unique(np.r_[0.,np.sqrt(knots),1.])
        self.gauss=np.polynomial.legendre.leggauss(quadrature)
        F=Fraction.from_float;a,b,c=map(F,map(float,(self.a,self.b,self.cut)))
        power=[a+b*c,b*(1-c),Fraction(0),Fraction(0),Fraction(0),*map(F,map(float,self.co))]
        bern=[sum((power[i]*Fraction(comb(k,i),comb(7,i)) for i in range(k+1)),Fraction(0)) for k in range(8)]
        self.base_lower=min([a,*bern])
        if self.base_lower<=F(float(bound)):raise ValueError('The clock coefficient box does not prove a positive density')
    def basis(self,x,derivative=0):
        x=np.asarray(x);y=np.clip(x,self.cut,1.)
        z=self.sp(y,nu=derivative)[...,3:-3]
        return np.where(((x>self.cut)&(x<1.))[...,None],z,0.)
    def jet(self,x):
        old=self.base.jet(x)
        return tuple(v+self.basis(x,j)@self.control for j,v in enumerate(old))
    def geometry(self,r):
        r=np.asarray(r);x=r*r;q,d,dd=self.jet(x)
        return r/q,1-2*x*d/q,4*(q*(d+x*dd)-x*d*d)
    def arclength(self,r,order=48):
        # Split at every actual spline knot. Changing the clock changes its
        # physical arclength and curvature, even though the world map is fixed.
        r=np.atleast_1d(r);nodes,weights=self.gauss;value=np.zeros_like(r,dtype=float)
        for left,right in zip(self.radial_breaks[:-1],self.radial_breaks[1:]):
            a=np.minimum(r,left);b=np.minimum(r,right);mid=(a+b)/2;half=(b-a)/2
            y=mid[:,None]+half[:,None]*nodes
            value+=half*np.sum(weights/self.jet(y*y)[0],axis=-1)
        return value
    def domain(self):
        c=Fraction.from_float(float(np.max(abs(self.control),initial=0.)))
        lower=self.base_lower-c
        return dict(all_positive=bool(lower>0),finite_base_lower=str(self.base_lower),
            new_global_q_lower=str(lower),coefficient_bound=self.bound,
            actual_maximum_coefficient=float(np.max(abs(self.control),initial=0.)),
            exact_zero_two_jets_at_both_hard_ends=True)
    def finite_intrinsic_read(self,B,core_radius,chord):
        r=np.unique(np.clip(np.r_[np.linspace(0,1,1537),self.radial_breaks,
            self.radial_breaks-1e-7,self.radial_breaks+1e-7],0.,1.))
        K=self.geometry(r)[2];i=int(np.argmax(abs(K)))
        L=float(self.arclength([1.])[0]-self.arclength([core_radius])[0])
        return dict(maximum_sampled_absolute_K=float(abs(K[i])),radial_site=float(r[i]),
            curvature_budget=B,remaining_length=L,maximum_registered_boundary_chord=chord,
            new_chord_margin=L-chord,passes_sampled_intrinsic_budget=bool(abs(K[i])<B*B and L>chord))


class ClockedField:
    """All six jets belong to the same X at the same r,u; only physical s changes."""
    def __init__(self,position,clock):
        self.position=position;self.g=clock;self.sh=position.sh;self.height=position.height
        self.w=copy.copy(position.w);self.w.g=clock
        self.w.r=np.unique(np.r_[position.w.r,clock.radial_breaks])
        self.traces=None;self.polar=None;self.n=position.n;self.r0=position.r0
        self.width=position.width;self.core=position.core
    def change(self,r):
        r=np.asarray(r);q0,d0,_=self.position.g.jet(r*r);q,d,_=self.g.jet(r*r)
        a=q/q0;b=-2*r*a*(d-a*d0)
        return a,b
    def convert(self,X,r):
        a,b=self.change(r);a=a[:,None,None];b=b[:,None,None]
        Y=X.copy();Y[1]=a*X[1];Y[3]=a*a*X[3]+b*X[1];Y[4]=a*X[4]
        return Y
    def base(self,r,u):return self.convert(self.position.base(r,u),r)
    def factors(self,r,u):
        R,A=self.position.factors(r,u);a,b=self.change(r);a=a[:,None];b=b[:,None]
        return [R[0],a*R[1],a*a*R[2]+b*R[1]],A
    def apply(self,base,fac,z):return self.position.apply(base,fac,z)
    def jets(self,r,u,z):return self.convert(self.position.jets(r,u,z),r)


def choose_radial_clock(field,z,layouts,cfg,chord):
    """Exact finite-node minimax feasibility in q, followed by new intrinsic guards."""
    clock=field.g;old=clock.control.copy();rows=[];low=[];high=[];base=[]
    envelope=[];before=0.
    for layout in layouts:
        X,G,_=layout.values(z);q=clock.jet(layout.r**2)[0]
        lo=np.min(G['eig'],axis=(1,2))/(q*q);hi=np.max(G['eig'],axis=(1,2))/(q*q)
        rows.append(clock.basis(layout.r**2));low.extend(lo);high.extend(hi)
        base.extend(clock.base.jet(layout.r**2)[0])
        envelope.extend((hi-lo)/(hi+lo))
        before=max(before,float(np.max(abs(G['eig']-1))))
    A=np.vstack(rows);lo=np.asarray(low);hi=np.asarray(high);qbase=np.asarray(base)
    lower=max(0.,float(max(envelope)));upper=before+2e-12
    proposal=old.copy();programs=[]
    # With positive q, each fixed-error feasible set is a pair of linear
    # interval inequalities in the sparse clock coefficients.
    for j in range(cfg['clock_bisections']):
        eps=(lower+upper)/2
        qlo=np.sqrt(np.maximum(1-eps,0)/lo);qhi=np.sqrt((1+eps)/hi)
        ans=linprog(np.zeros(clock.n),A_ub=np.r_[A,-A],b_ub=np.r_[qhi-qbase,qbase-qlo],
            bounds=[(-clock.bound,clock.bound)]*clock.n,method='highs')
        programs.append(dict(error=eps,feasible=bool(ans.success),status=ans.message))
        if ans.success:upper=eps;proposal=ans.x.copy()
        else:lower=eps
    best=(before,old,0.,None);trials=[]
    for amount in cfg['clock_fractions']:
        clock.control=old+amount*(proposal-old)
        intrinsic=clock.finite_intrinsic_read(1/cfg['tube_radius'],field.r0,chord)
        val=qbase+A@clock.control
        error=float(max(np.max(abs(lo*val*val-1)),np.max(abs(hi*val*val-1))))
        dom=clock.domain();admit=bool(dom['all_positive'] and intrinsic['passes_sampled_intrinsic_budget'])
        trials.append(dict(amount=amount,error=error,domain=dom,intrinsic=intrinsic,admitted=admit))
        if admit and error<best[0]-1e-10:best=(error,clock.control.copy(),amount,intrinsic)
    clock.control=best[1]
    return dict(before=before,after=best[0],selected=best[2],control=clock.control.tolist(),
        sampled_irreducible_angular_anisotropy=float(max(envelope)),programs=programs,trials=trials,
        scope='Only the target radial density changes in this stage. The physical image, principal curvatures, oriented normal balls and Euclidean diameter at the same r,u are identical. Sampled new K and common meridian length are guards; old full-core ray certificates are not inherited.')


def physical_trust_rows(layout,cfg):
    ids=np.arange(layout.size);G=layout.gradients(ids);per=layout.f.n//3
    p=np.repeat(layout.p,layout.nu);factor=[np.ones_like(p),np.ones_like(p),1/p,
        np.ones_like(p),1/p,1/(p*p)]
    blocks=[];bounds=[]
    zero=sparse.csr_matrix((len(ids),per))
    for j in range(6):
        for dim in range(3):
            parts=[zero,zero,zero];parts[dim]=sparse.csr_matrix(G[j][dim]*factor[j][:,None])
            blocks.append(sparse.hstack(parts,format='csr'))
            bounds.append(np.full(len(ids),cfg['six_physical_trust'][j]))
    J=sparse.vstack(blocks,format='csr');v=np.concatenate(bounds)
    return sparse.vstack([J,-J],format='csr'),np.r_[v,v]


def direction(layouts,trust,z,cfg):
    reads=[x.assess(z,True) for x in layouts]
    v=np.concatenate([x[2][0] for x in reads]);J=np.vstack([x[2][1] for x in reads])
    scale=np.maximum(np.max(abs(J),axis=0),1.)
    T,tbound=physical_trust_rows(trust,cfg)
    T=T@sparse.diags(1/scale)
    mat=sparse.vstack([sparse.hstack([sparse.csr_matrix(J/scale),-np.ones((len(v),1))]),
        sparse.hstack([T,sparse.csr_matrix((T.shape[0],1))])],format='csr')
    bound=cfg['position_control_trust']*scale
    lp=linprog(np.r_[np.zeros(len(z)),1.],A_ub=mat,b_ub=np.r_[-v,tbound],
        bounds=list(zip(-bound,bound))+[(0.,None)],method='highs')
    record=dict(success=bool(lp.success),status=lp.message,active_geometric_rows=len(v),
        full_six_trust_rows=T.shape[0],physical_unknowns=len(z),before=max(x[0] for x in reads))
    if not lp.success:return None,record
    record['linear_epigraph']=float(lp.fun)
    return lp.x[:-1]/scale,record

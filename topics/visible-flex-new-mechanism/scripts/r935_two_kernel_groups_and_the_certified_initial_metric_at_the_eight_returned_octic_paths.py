"""Restore a complete fitted sphere, add a second separately normalized kernel group, and certify endpoint strain."""
from fractions import Fraction as Q
import numpy as np
from r935_reopen_the_two_actual_time_legs_in_the_sphere_control_directions_at_dated_extrema import Path as Parent
from r935_affine_reproduction_and_normalized_spherical_controls_for_the_returned_octic_paths import scalar_chart
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import End
from r935_independent_octic_endpoint_bounds_after_paired_open_reference_patches import tag
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,box,midpoint_sin_cos


def centers(b,side,count):
    phases=[r for r in b['whole']['phases'] if r['leg']==side]
    rows=[next(r for r in phases if r['load']==1)]
    for kind,reverse in (('eta',True),('curvature_ratio',True),('ball_gap',False)):
        rows+=sorted(phases,key=lambda r:r[kind],reverse=reverse)[:3]
    choices=[]
    for r in rows:
        choices.extend([r['worst_grams'][0]['label'],r['curvature_label'],*r['ball_pair'][1:]])
    choices+=list(np.eye(3))+list(-np.eye(3))
    # Distinct sample pairs also resolve angular derivatives at a previously isolated extreme.
    base=list(choices)
    for item in base:
        n=np.array(item);a=np.eye(3)[np.argmin(abs(n))];a-=n*(a@n);a/=np.linalg.norm(a)
        for t in (a,np.cross(n,a)):
            for sign in (-1,1):choices.append(n+.09*sign*t)
    sites={}
    for v in choices:
        n=np.asarray(v,float);n=n/(np.linalg.norm(n)*(1+2.**-38))
        sites.setdefault(tuple(np.round(n,12)),n)
        if len(sites)>=count:break
    if len(sites)<count:raise ValueError('not enough distinct new material centers')
    return np.array(list(sites.values()))


class Path(Parent):
    def __init__(self,b,cfg):
        super().__init__(dict(b,choice=b['source_choice']))
        self.extra=[centers(b,j,cfg['new_sites']) for j in (0,1)]
        self.extra_lam=cfg['new_lambda'];self.extra_degree=cfg['new_degree'];self.old_width=self.seed.shape[2]
        self.seed=np.concatenate((self.seed,np.zeros((*self.seed.shape[:2],len(self.extra[0]),3))),axis=2)
    def design(self,c):
        key=id(c)
        if key not in self.cache:
            s=c.patch_leg
            base=scalar_chart(c,self.axes[s],self.lam,self.degree)
            new=scalar_chart(c,self.extra[s],self.extra_lam,self.extra_degree)
            self.cache[key]=np.concatenate((base,new[:,:,3:]),axis=2)
        return self.cache[key]


class SumEnd(End):
    def __init__(self,w,path,side,coeff):
        n=path.old_width
        super().__init__(w,path.axes[side],path.lam,path.degree,coeff[:n])
        # End includes the identity reference. The second group's affine part must therefore be -I.
        extra=np.vstack((-np.eye(3),coeff[n:]))
        self.extra=End(w,path.extra[side],path.extra_lam,path.extra_degree,extra)
    def position(self,rad,trig):
        a=super().position(rad,trig);b=self.extra.position(rad,trig)
        return [box(k.a+h.a,k.b+h.b) for k,h in zip(a,b,strict=True)]


def contract(q,amount):
    new=q.copy();K=q.shape[1]-1
    for j in range(2,K+1):
        new[0,j]-=amount*j*(j-1)/(K*(K-1))*q[0,-1]
    if amount==1:new[0,-1]=0.
    return new


def rounded(v):
    d=1<<80
    return I(Q((v.a*d)//1,d),-Q(((-v.b)*d)//1,d))


def dot(a,b):return rounded(sum(t*u for t,u in zip(a,b,strict=True)))


def inv(v):
    if v.a<=0:raise ArithmeticError('positive reciprocal required')
    return rounded(I(1/v.b,1/v.a))


def group_derivative(sites,lam,degree,coeff,n,v):
    D=I(0);dD=I(0);N=[I(0) for _ in range(3)];dN=[I(0) for _ in N]
    for site,c in zip(sites,coeff,strict=True):
        site=list(map(F,site));h=1+F(lam)*dot(n,site);dh=F(lam)*dot(v,site)
        if h.a<=0:raise ArithmeticError('nonpositive kernel at the directed initial metric label')
        wt=rounded(I(h.a**degree,h.b**degree));dt=rounded(degree*I(h.a**(degree-1),h.b**(degree-1))*dh)
        D+=wt;dD+=dt
        for i,u in enumerate(c):
            if u:N[i]+=wt*F(u);dN[i]+=dt*F(u)
    rec=inv(D)
    return [rounded((a-b*rec*dD)*rec) for a,b in zip(dN,N)]


def initial_witness(w,path,q,phase):
    C=q[0,-1]
    base=C[:path.old_width];extra=C[path.old_width:];best=Q(0);row=None
    if not np.any(C):return dict(lower='0',exact_reference=True)
    a,b,d=[F(w.model[k]) for k in ('a','b','secondary_bias')]
    ax=list(map(F,w.axis))
    for obs in phase['worst_grams'][:3]:
        z,p=tag(obs['label']);co,si=midpoint_sin_cos(p,1,Q(0));z=I(z);S=1-z.sq()
        sz=S.sqrt();zz=z.sq();U=b+(1-b)*zz+a*zz*S+d*zz*S*(2*zz-1)
        R=U.sqrt();Rp=rounded(z*((1-b+a-d)+2*(-a+3*d)*zz-6*d*zz.sq())*inv(R))
        n=[sz*co,sz*si,z];theta=[z*co,z*si,-sz];phi=[-si,co,I(0)]
        for u,v in ((1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)):
            e=[rounded(u*t+v*k) for t,k in zip(theta,phi)]
            X=[rounded(ax[i]*(R*e[i]+n[i]*Rp*e[2])) for i in (0,1)]+[ax[2]*e[2]]
            dy=[rounded(X[i]+sum(F(base[j,i])*X[j] for j in range(3))) for i in range(3)]
            for sites,lam,degree,weights in ((path.axes[0],path.lam,path.degree,base[3:]),
                                              (path.extra[0],path.extra_lam,path.extra_degree,extra)):
                if not np.any(weights):continue
                h=group_derivative(sites,lam,degree,weights,n,e)
                dy=[rounded(t+k) for t,k in zip(dy,h)]
            ref=sum(t.sq() for t in X);change=sum(t.sq() for t in dy)-ref
            if ref.a<=0:raise ArithmeticError('degenerate directed reference tangent')
            lower=max(Q(0),change.a,-change.b)/ref.b
            if lower>best:
                best=lower;row=dict(z=str(z.a),turn=str(p),direction=[u,v],
                                    reference=[str(ref.a),str(ref.b)],change=[str(change.a),str(change.b)])
    return dict(lower=str(best),witness=row,exact_reference=False)

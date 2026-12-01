"""Evaluate real material six-jets and distance, Gram and curvature polynomials on a finite physical step."""
import numpy as np
from numpy.polynomial import Polynomial
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import hamilton,pure
from r940b_change_every_local_pose_rotation_and_translation_in_one_global_dual_quaternion_sphere import conjugate
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import prod,chain


class BodyLine:
    def __init__(self,bank,model,Y,W,F,t,c,v,old_cartesian):
        m=bank.pose_columns
        q,d,_=bank.packets(t,c[:m])
        b,e,_=bank.packets(t,c[:m]+v[:m])
        Q=(W@q,W@(b-q))
        dual=(W@d,W@(e-d))
        L=[hamilton(x,pure(Y))+2*y for x,y in zip(Q,dual,strict=True)]
        self.den=np.stack((prod(Q[0],Q[0]).sum(axis=2),2*prod(Q[0],Q[1]).sum(axis=2),prod(Q[1],Q[1]).sum(axis=2)))
        bare=[np.zeros_like(Y) for _ in range(4)]
        for i in range(2):
            for j in range(2):
                bare[i+j]+=hamilton(L[i],conjugate(Q[j]))[:,:,1:]
        coeff0=np.asarray(old_cartesian).reshape(model.count,3)+np.asarray(c[m:]).reshape(model.count,3)
        coeff1=np.asarray(v[m:]).reshape(model.count,3)
        cart=[model.apply(np.zeros_like(Y),F,t,z) for z in (coeff0,coeff1)]
        for i,debt in enumerate(self.den):
            for j,spatial in enumerate(cart):
                bare[i+j]+=prod(debt[:,:,None],spatial)
        self.num=np.stack(bare)

    def at(self,x):
        b=self.den[-1];a=self.num[-1]
        for u in self.den[-2::-1]:b=u+x*b
        for u in self.num[-2::-1]:a=u+x*a
        if np.any(b[:,0]<=0.):raise ArithmeticError('the sampled homogeneous denominator vanished')
        inv=chain(b,lambda u:1./u,lambda u:-1./u**2,lambda u:2./u**3)
        return prod(a,inv[:,:,None])

    def site(self,i):
        return NativeSite(self.num[:,i],self.den[:,i])


def inner(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),Polynomial([0.]))


def vec(a):
    return [Polynomial(c) for c in a.T]


def linear_combination(a,fa,b,fb):
    return [fa*x+fb*y for x,y in zip(a,b,strict=True)]


class NativeSite:
    def __init__(self,N,B):
        self.b=b=Polynomial(B[:,0]);basic=[Polynomial(c) for c in B.T]
        pos=vec(N[:,0]);self.n=pos
        t=[]
        for j in (1,2):
            t.append(linear_combination(vec(N[:,j]),b,pos,-basic[j]))
        self.t=t
        h=[]
        for (i,j),ij in zip(((1,1),(1,2),(2,2)),(3,4,5),strict=True):
            # T_i=b N_i-b_i N. The actual second derivative is (b d_j T_i-2 b_j T_i)/b^3.
            d=linear_combination(vec(N[:,ij]),b,vec(N[:,i]),basic[j])
            d=linear_combination(d,1.,vec(N[:,j]),-basic[i])
            d=linear_combination(d,1.,pos,-basic[ij])
            h.append(linear_combination(d,b,t[i-1],-2.*basic[j]))
        a,c=t
        self.w=[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]]
        self.g=(inner(a,a),inner(a,c),inner(c,c))
        self.det=inner(self.w,self.w)
        self.v=[inner(self.w,q) for q in h]

    def metric(self,h,eta):
        a,b,c=self.g;b4=self.b**4
        rows=[]
        for j,side in ((1.,1.-eta),(-1.,1.+eta)):
            u,v,w=(j*(p-side*s*b4) for p,s in zip((a,b,c),(h[0,0],h[0,1],h[1,1]),strict=True))
            rows.extend((u+w,u*w-v*v))
        return rows

    def curvature(self,tau):
        g,k,h=self.g;a,b,c=self.v
        # For a real symmetric 2x2 matrix, trace and determinant determine positive semidefiniteness.
        r=tau**2*self.b**2;s=self.det**2
        u=s*g-r*(h*a*a-2*k*a*b+g*b*b)
        v=s*k-r*(h*a*b-k*(a*c+b*b)+g*b*c)
        w=s*h-r*(h*b*b-2*k*b*c+g*c*c)
        return [self.det,u+w,u*w-v*v]

    def ball(self,partner,tau):
        d=linear_combination(partner.n,self.b,self.n,-partner.b)
        length=inner(d,d)
        return length*length*self.det-4*tau**2*(self.b*partner.b*inner(self.w,d))**2


def cuts_on_unit_step(rows):
    """Find floating proposals on both sides of possible constraint crossings. All chosen bodies are reread directly."""
    candidates={0.,1.}
    for poly in rows:
        c=np.asarray(poly.coef,float)
        if not np.isfinite(c).all() or not np.any(c):continue
        size=np.max(abs(c));p=Polynomial(c/size)
        # Chebyshev representation on the actual closed step, with floating companion eigenvalues.
        from numpy.polynomial import Chebyshev
        ch=p.convert(kind=Chebyshev,domain=[0.,1.])
        scale=np.max(abs(ch.coef))
        if not np.isfinite(scale) or scale==0.:continue
        ch=ch.trim(tol=8.e-14*scale)
        if ch.degree()<1:continue
        try:possible=ch.roots()
        except (ValueError,np.linalg.LinAlgError,FloatingPointError):continue
        for z in possible:
            if abs(z.imag)<=2.e-7 and 0.<z.real<1.:candidates.add(float(z.real))
    endpoints=np.asarray(sorted(candidates))
    trial=np.unique(np.r_[np.geomspace(.001,1.,14),endpoints,.5*(endpoints[:-1]+endpoints[1:])])
    def quality(x):
        worst=0.;debt=0.
        for p in rows:
            den=max(abs(p(0.)),abs(p(.5)),abs(p(1.)),1.e-100)
            v=max(0.,-float(p(x))/den)
            worst=max(worst,v);debt+=v
        return worst,debt,-float(x)
    ranked=sorted((float(x) for x in trial if x>0.),key=quality)
    return ranked[:4],dict(unit_interval_roots_and_ends=len(endpoints),tried_finite_steps=len(trial),
                            row_degrees=[p.degree() for p in rows],scientific_scope='floating fixed-label proposal cuts')

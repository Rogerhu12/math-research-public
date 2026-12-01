"""A true three-axis right inverse for both angular jets and six global differential coefficients."""
import numpy as np
from fractions import Fraction as Q
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import constants
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,prange
from r940b_two_material_rotation_axes_and_four_closed_Cartesian_differentials import axis_numerator
from r940b_two_material_axes_from_the_actual_projective_Jacobi_rotation_and_acceleration import (
    dot,normalize,second_velocity,transformed_initial_positions)


W0=np.array([1.,1.6,.8])
V0=np.array([.8,-.8,1.6])


def basis(w,v):
    u=normalize(w);z=normalize(np.cross(u,v))
    return np.stack((u,np.cross(z,u),z),axis=2)


def regular_three_axes(w,v,check=True):
    sq=lambda a:np.sum(a*a,axis=1)
    S=(sq(w)-3.)/2.
    P=(sq(v)-3.-2*S+S*S)/4.;T=np.sum(w*v,axis=1)
    denom=2.*(P+S+1.)
    if check and np.min(denom)<=1.e-10:raise ArithmeticError('vanishing triple Gram denominator')
    z=(T*T-1.+S*S-2.*P)/denom
    delta=(S-z)**2-4.*(P+z)
    if check and np.min(delta)<=1.e-10:raise ArithmeticError('the two real adjacent axis products meet')
    root=np.sqrt(delta);x=(S-z-root)/2.;y=(S-z+root)/2.
    g=1.-x*x
    if check and (np.min(g)<=1.e-10 or np.min(sq(np.cross(w,v)))<=1.e-10):
        raise ArithmeticError('the common physical orientation is singular')
    h=np.sqrt(g);o=x*0.
    a=np.stack((1.+o,o,o),axis=1)
    b=np.stack((x,h,o),axis=1)
    c=np.stack((z,(y-x*z)/h,T/h),axis=1)
    wc=a+b+c;vc=np.cross(a,b)+np.cross(a,c)+np.cross(b,c)
    R=basis(w,v)@basis(wc,vc).swapaxes(1,2)
    return np.stack([(R@val[:,:,None])[:,:,0] for val in (a,b,c)])


def extend_three_axes(w,v,width=.0001):
    # Use exactly the desired data while the field lies in a common neighborhood of
    # the explicit inverse. The smooth guard is part of the coframe proposal and its
    # differences from the supplied two bending jets are reported.
    dw=w-W0;dv=v-V0;r=dot(dw,dw)+dot(dv,dv)
    lo=(width/2.)**2;hi=width**2
    real=r.real
    weight=np.zeros_like(r)
    weight[real<=lo]=1.
    mid=(lo<real)&(real<hi)
    q=(hi-r[mid])/(hi-lo)
    weight[mid]=q**3*(10.-15.*q+6.*q*q)
    return W0+weight*dw,V0+weight*dv,weight[:,0]


def target_matrices(axes,T):
    n=len(T)
    m=np.broadcast_to(np.eye(3),(1,n,3,3)).copy();dm=np.zeros((1,n,2,3,3))
    for ax in axes:
        rhs,dr=axis_numerator(ax)
        out=np.zeros((len(m)+2,n,3,3));do=np.zeros((len(m)+2,n,2,3,3))
        for i in range(len(m)):
            for j in range(3):
                out[i+j]+=m[i]@rhs[j]
                do[i+j]+=dm[i]@rhs[j][:,None]+m[i,:,None]@dr[j]
        m=out;dm=do
    forms=np.einsum('knab,nib->knia',m,T)
    curl=np.einsum('knab,nb->kna',dm[:,:,0],T[:,1])-np.einsum('knab,nb->kna',dm[:,:,1],T[:,0])
    forms[2]-=3*T;forms[4]-=3*T;forms[6]-=T
    return forms,curl


class TripleFields:
    def __init__(self,chart,nmodes,alpha,guard=False):
        self.chart=chart;self.guard=bool(guard)
        self.weight=np.sqrt(np.maximum(chart.weights,0.));self.weight/=np.linalg.norm(self.weight)
        self.w=alpha*chart.rotation[:,:3].copy();self.w[:,0]+=W0
        self.v=alpha**2*second_velocity(chart,nmodes)+np.cross(W0,alpha*chart.rotation[:,:3])
        self.v[:,0]+=V0
        self.first,self.second=transformed_initial_positions(chart,nmodes,alpha,W0,V0,0.)
        self.axes,self.guard_weight=self.build()
        self.forms,self.curl=target_matrices(self.axes,chart.X[:,1:3])

    def at(self,w,v,check):
        if self.guard:w,v,h=extend_three_axes(w,v)
        else:h=np.ones(len(w))
        return regular_three_axes(w,v,check),h

    def build(self):
        a,h=self.at(self.w[:,0],self.v[:,0],True)
        jets=[a];eps=1.e-20
        for j in (1,2):
            b,_=self.at(self.w[:,0]+1j*eps*self.w[:,j],self.v[:,0]+1j*eps*self.v[:,j],False)
            jets.append(b.imag/eps)
        return np.stack(jets,axis=2),h

    def diagnostics(self):
        a,b,c=self.axes[:,:,0]
        w=a+b+c;v=np.cross(a,b)+np.cross(a,c)+np.cross(b,c)
        T=self.chart.X[:,1:3]
        u=np.cross(w[:,None],T)
        v2=np.cross(w[:,None],u)+np.cross(v[:,None],T)
        return dict(first_velocity_max=float(np.linalg.norm(u-self.first[:,1:3],axis=2).max()),
                    second_acceleration_max=float(np.linalg.norm(v2-self.second[:,1:3],axis=2).max()),
                    six_round_curl_max=np.linalg.norm(self.curl[1:],axis=2).max(axis=1),
                    angular_w_error=float(np.linalg.norm(self.w[:,0]-w,axis=1).max()),
                    angular_v_error=float(np.linalg.norm(self.v[:,0]-v,axis=1).max()),
                    guard_exact_sites=int(np.sum(self.guard_weight==1.)),sites=len(w),
                    global_guard_used=self.guard)

    def fit(self):
        B=np.concatenate((self.chart.P,self.chart.X),axis=2)
        W=self.chart.L*self.weight[:,None,None]
        A=(W@B[:,1:3]).reshape(2*len(B),-1)
        rhs=np.einsum('nij,lnja->nila',W,self.forms[1:]).reshape(len(A),18)
        co,_,rank,sv=np.linalg.lstsq(A,rhs,rcond=None)
        fitted=co.reshape(A.shape[1],6,3).transpose(1,0,2)
        return fitted,dict(rank=int(rank),columns=A.shape[1],spatial_weighted_residual=np.linalg.norm(A@co-rhs,axis=0),
                           singular_values=sv)

def angular_acceleration_bound(world,spin,intervals=24):
    """An upper bound for the actual least-squares angular acceleration of H88.

    Jacobi polynomials are expanded by the saved rational radial evaluator. The
    gradient of (n_x+i n_y)^k along any unit round tangent has norm <= k.
    No derivative of a measured curvature or third derivative of X is needed.
    """
    model=world.model;L=list(map(F,world.axis));b=F(model['b'])
    if not 0<b<=1:raise ValueError('this directed estimate uses the H88 quartic in the unit ball')
    alph,c=constants(model['projective_half_parameter']);a=abs(alph)
    radial=I(b).sqrt().a;rp=(1-b)/radial
    size=deriv=Q(0)
    for k,polynomials in world.fields[0].items():
        levels=(1,0) if k==0 else (k+1,k-1,k)
        for m,f in zip(levels,polynomials,strict=True):
            p=f.polynomial()
            dp=[j*p[j] for j in range(1,len(p))] or [0]
            def absolute(poly):
                bounds=[prange(poly,Q(2*j,intervals)-1,Q(2*j+2,intervals)-1) for j in range(intervals)]
                return max(max(abs(t.a),abs(t.b)) for t in bounds)
            val=absolute(p);size+=val;deriv+=absolute(dp)+m*val
    j=c/(1-a);jp=c*a/(1-a)**2
    # Differential of the true transported load-squared physical field.
    upper=(j*deriv+jp*size+deriv+a/(1-a)*((1+rp)*size+deriv)+a*a/(1-a)**2*size)/min(L)
    inv_old=1+1/radial+rp/radial
    inv_klein=j+jp+(1-a*a)/(1-a)**2
    inv=inv_old*inv_klein/min(L)
    # In a g-orthonormal frame |v| <= 2 max_i |D_i|, where D_i are both
    # material tangent accelerations after the w cross(w cross T_i) term.
    return 2*(2*upper*inv+spin*spin)


def safe_scale(spin,vmax):
    # A perturbation of less than 1e-4 in each world vector gives
    # |S-.6|<.00021, |P|<.00015, |T-.8|<.00042, |z|<.0004.
    # Thus delta>.35, |x|<.001 and the frame remains noncollinear.
    den=max(Q(1),3*spin+vmax)
    return float(Q(1,20000)/den)

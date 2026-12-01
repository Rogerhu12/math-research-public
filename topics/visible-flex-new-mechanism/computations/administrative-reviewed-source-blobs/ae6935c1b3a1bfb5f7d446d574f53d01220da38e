"""Physical two-jets, both conjugate legs and whole endpoint support of a projectively changed material."""
from fractions import Fraction as Q
import numpy as np
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material import charts as quartic_charts
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    Body as AbstractBody,F,basis,combine,trim,add,mul,prange,box,I)
from r935_the_two_parities_of_the_forced_projective_meridian import constants


def rotation_jet(model, axis, n, X, V):
    """Return the normalized first-mode rotation and its derivatives in the caller's sphere frame."""
    u=np.eye(3)[np.argmin(abs(n),axis=1)]
    u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
    one=z*0;one[:,0]=1
    S=one-jd(z,z);b=model['b'];U=one-(1-b)*S
    u0=U[:,0]
    ir=unary(U,u0**(-.5),-.5*u0**(-1.5),.75*u0**(-2.5))
    ratio=(1-b)*jd(z,jd(ir,ir))
    from numpy.polynomial.legendre import Legendre
    a=Legendre(model['A'])
    def at(p):return unary(z,p(z[:,0]),p.deriv()(z[:,0]),p.deriv(2)(z[:,0]))
    A,Ap=at(a),at(a.deriv())
    B=jd(S,Ap)-4*jd(z,A)
    co=(12*jd(z,A)-jd(S,Ap+8*jd(ratio,A)))/9
    p=x+1j*y;p2=jd(p,p);p3=jd(p,p2);p4=jd(p2,p2)
    xy=1j*jd(Ap-4*jd(ratio,A),p4)/3+1j*jd(B-3*co,p2.conj())/2
    W=[xy.real,xy.imag,(8/3)*jd(jd(A,ir),p3.imag)]
    t=[V[:,:,i]-jd(W[(i+1)%3],X[:,:,(i+2)%3])+jd(W[(i+2)%3],X[:,:,(i+1)%3])
       for i in range(3)]
    alpha,c=map(float,constants(model['projective_half_parameter']))
    wp=np.stack(((W[0]-alpha*t[1])/c,(W[1]+alpha*t[0])/c,W[2]),axis=-1)
    return wp*axis/np.prod(axis)


def angular_acceleration(chart,second):
    """Invert the two tangent cross-product equations and expose both signed remainders."""
    E=chart.L@chart.X[:,1:3]
    N=np.cross(E[:,0],E[:,1])
    W=chart.rotation[:,0,None,:]
    D=2*(chart.L@second[:,1:3])-np.cross(W,np.cross(W,E))
    dot=lambda a,b:np.sum(a*b,axis=1)
    v=(dot(D[:,1],N)[:,None]*E[:,0]-dot(D[:,0],N)[:,None]*E[:,1]
       +(dot(D[:,0],E[:,1])-dot(D[:,1],E[:,0]))[:,None]*N/2)
    return v,D-np.cross(v[:,None,:],E)


def charts(model, axis, modes, fields, grid):
    C,B,R=quartic_charts(model,np.ones(3),modes,fields,grid)
    alpha,c=map(float,constants(model['projective_half_parameter']))
    for chart in (C,B):
        X=chart.X.copy()
        xx,xy,z=X.transpose(2,0,1)
        one=z*0
        one[:,0]=1
        den=one-alpha*z
        a=den[:,0]
        inv=unary(den,1/a,-1/a**2,2/a**3)
        def transport(Y):
            x,y,h=Y.transpose(2,0,1)
            return np.stack((c*jd(inv,x),c*jd(inv,y),h-alpha*jd(inv,jd(xx,x)+jd(xy,y))),axis=-1)/axis
        chart.rotation=rotation_jet(model,axis,chart.labels,X,chart.V)
        chart.V=transport(chart.V)
        for j in range(len(fields)):
            ix=slice(len(modes)+3*j,len(modes)+3*j+3)
            chart.P[:,:,ix]=transport(chart.P[:,:,ix])
        chart.X=np.stack((c*jd(inv,xx),c*jd(inv,xy),jd(inv,z-alpha*one)),axis=-1)*axis
        T=chart.X[:,1:3]
        chart.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    return C,B,R


class Body(AbstractBody):
    def __init__(self,model,axis,modes,fields,power):
        self.alpha,self.c=constants(model['projective_half_parameter'])
        self.ax=list(map(F,axis))
        self.b=F(model['b'])
        L=basis(max(max(j for j,k,t in modes),len(model['A'])),'L')
        self.A=combine(map(F,model['A']),L)
        self.Ap=[i*self.A[i] for i in range(1,len(self.A))] or [0]
        q=[sum(F(t[j]) for t in power) for j in range(len(power[0]))]
        self.load=q[0]
        # Each key is a physical output, angle frequency, trig index, power of sqrt(1-z²),
        # and scalar multiplier 0 (free), 1 (j), or 2 (-k*rho).
        self.tab={}
        def term(d,k,trig,e,mult,poly,weight):
            if not weight:return
            key=(d,k,trig,e,mult)
            self.tab[key]=trim(add(self.tab.get(key,[0]),mul(poly,weight)))
        for i,(j,k,t) in enumerate(modes):
            for d in range(3):term(d,k,t,k,0,L[j],q[1+3*i+d])
        for i,field in enumerate(fields):
            begin=1+3*len(modes)+9*i
            for k,rs in field.items():
                ps=[f.polynomial() for f in rs]
                for d in range(3):
                    x,y,h=[q[begin+3*l+d]/self.ax[l] for l in range(3)]
                    term(d,k+1,0,k+1,1,ps[0],x)
                    term(d,k+1,1,k+1,1,ps[0],y)
                    term(d,k,0,k+1,2,ps[0],h)
                    if k:
                        term(d,k-1,0,k-1,1,ps[1],x)
                        term(d,k-1,1,k-1,1,ps[1],-y)
                        term(d,k,0,k-1,2,ps[1],h)
                    term(d,k,0,k,0,ps[-1],h)
        for d,sign in ((0,1),(1,-1)):
            a=self.load/self.ax[d]
            term(d,4,d,4,1,self.A,a/3)
            term(d,2,d,4,1,self.A,sign*2*a/3)
        term(2,3,0,4,2,self.A,self.load/self.ax[2])
        self.maxk=max([3]+[k for _,k,_,_,_ in self.tab])
        self.maxe=max([4]+[e for _,_,_,e,_ in self.tab])

    def radial(self,l,r):
        z=I(l,r)
        v=z.sq()
        S=1-v
        s=S.sqrt()
        R=(self.b+(1-self.b)*v).sqrt()
        ir=I(1/R.b,1/R.a)
        den=1-self.alpha*z
        ind=I(1/den.b,1/den.a)
        j=self.c*ind
        kr=-self.alpha*ind*s*R
        factors=(I(1),j,kr)
        sp=[I(1)]
        for _ in range(self.maxe):sp.append(sp[-1]*s)
        vals={}
        def addto(key,value):vals[key]=vals.get(key,I(0))+value
        for (d,k,t,e,kind),p in self.tab.items():
            addto((d,k,t),factors[kind]*sp[e]*prange(p,l,r))
        for d in range(2):addto((d,1,d),j*s*R*self.ax[d])
        addto((2,0,0),self.ax[2]*(z-self.alpha)*ind)
        A=prange(self.A,l,r);Ap=prange(self.Ap,l,r)
        Rp=(1-self.b)*z*ir
        C=(12*z*R*A-S*(R*Ap+8*Rp*A))*Q(1,9)
        addto((2,3,0),C*sp[3]*(self.load/self.ax[2]))
        return [(d,k,t,box(x.a,x.b)) for (d,k,t),x in vals.items()]


def middle(model,axis,old):
    # Recover the certified original round-body radius from the archived affine transfer.
    old_axis=list(map(F,old['axis']))
    base=Q(old['middle']['affine_whole_reach_lower'])*max(old_axis)/min(old_axis)**2
    alpha,_=constants(model['projective_half_parameter'])
    alpha=abs(alpha)
    ell=(1+2*alpha)/(1-alpha)
    projective=base*(1-alpha)/((1+alpha)*ell**3)
    ax=list(map(F,axis))
    rad=projective*min(ax)**2/max(ax)
    diam=2*max(ax)
    leg=basis(len(model['A']),'L')
    A=combine(map(F,model['A']),leg)
    amin=min(prange(A,Q(i,32),Q(i+1,32)).a for i in range(-32,32))
    sigma=(1/ax[0]**2+1/ax[1]**2)/2
    return dict(original_round_lower=str(base),projective_alpha=str(alpha),projective_diameter=2,
                after_projective_lower=str(projective),middle_diameter_upper=str(diam),
                middle_reach_lower=str(rad),middle_relative_lower=str(rad/diam),
                exact_binary_A_lower=str(amin),
                first_moment_positive=bool(amin>0 and 9*sigma>(1+alpha)/(1-alpha)*(1-2*F(model['b']))))

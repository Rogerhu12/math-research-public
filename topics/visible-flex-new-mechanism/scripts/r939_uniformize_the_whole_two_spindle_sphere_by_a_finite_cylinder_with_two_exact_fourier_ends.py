"""An exact-tail finite chart of a closed material sphere, anchored at both genuine poles."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import brentq

import r939_continue_both_exact_nonround_polar_disks_through_every_moving_latitude_of_a_closed_spatial_sphere as world

b=world.b
TAU=2*np.pi


class Cylinder:
    def __init__(self):
        self.S=b.A/b.el.CAP_RAD
        self.s0=b.CUT;self.s1=b.CUT+self.S*b.el.profiles.EPS
        self.x0=self.s0/b.A
        self.t0=(b.POLE-self.s1)/self.S
        self.inner=solve_ivp(lambda s,x:1/b.shape(np.array([s]))[1],
                             (self.s0,self.s1),[self.x0],dense_output=True,rtol=2e-13,atol=2e-14)
        if not self.inner.success:raise RuntimeError(self.inner.message)
        self.x1=float(self.inner.y[0,-1])
        self.end=float(self.forward(np.array([b.POLE-.60*self.S]))[0])

    def forward(self,s):
        s=np.asarray(s);z=abs(s);x=z/b.A
        sel=(z>self.s0)&(z<self.s1)
        if sel.any():x[sel]=self.inner.sol(z[sel])[0]
        sel=z>=self.s1
        if sel.any():
            theta=(b.POLE-z[sel])/self.S
            x[sel]=self.x1+np.log(np.tan(self.t0/2)/np.tan(theta/2))
        return np.sign(s)*x

    def inverse(self,x):
        x=np.asarray(x);a=abs(x);s=b.A*a
        sel=(a>self.x0)&(a<self.x1)
        for i in np.flatnonzero(sel):s.flat[i]=brentq(lambda v:self.inner.sol(v)[0]-a.flat[i],self.s0,self.s1)
        sel=a>=self.x1
        theta=2*np.arctan(np.tan(self.t0/2)*np.exp(self.x1-a[sel]))
        s[sel]=b.POLE-self.S*theta
        return np.sign(x)*s


class Functions:
    def __init__(self,cut,n,degree,scalar=False):
        self.cut=cut;self.degree=degree;self.scalar=scalar
        self.edges=np.linspace(-cut,cut,n+1)
        knots=np.r_[[-cut]*3,self.edges,[cut]*3]
        count=len(knots)-4
        self.spline=BSpline(knots,np.eye(count),3,extrapolate=False)
        self.blocks=[]
        if n<5:raise ValueError('Use at least five radial pieces for two independent ends')
        step=2*cut/n
        for k in range(degree+1):
            if scalar:
                mat=np.eye(count)
            else:
                # The first three open-uniform cubic controls enforce the exact end derivatives k and k^2.
                # Reflection of the same row gives derivatives -k and k^2 at the right boundary.
                end=np.array([1.,1+k*step/3,1+k*step+(k*step)**2/3])
                left=np.zeros(count);left[:3]=end
                right=np.zeros(count);right[-3:]=end[::-1]
                interior=np.eye(count)[:,3:-3]
                mat=np.column_stack([left,interior,right]) if k else np.column_stack([interior,right])
            self.blocks.append(mat)
        self.size=sum(B.shape[1]*(1 if k==0 else 2) for k,B in enumerate(self.blocks))

    def radial(self,x,k,diff):
        x=np.asarray(x);xc=np.clip(x,-self.cut,self.cut);B=self.blocks[k]
        out=self.spline(xc,diff)@B
        for sign in [-1,1]:
            tail=sign*x>self.cut
            if not np.any(tail):continue
            dist=sign*x[tail]-self.cut
            if not self.scalar:
                bt=self.spline(sign*self.cut)@B
                out[tail]=(-sign*k)**diff*np.exp(-k*dist)[:,None]*bt
            else:
                # All three powers have the right polar parity and join the single scalar field to C2.
                ex=k+np.arange(0,5,2)
                ev=np.stack([self.spline(sign*self.cut,j)@B for j in range(3)])
                powers=np.stack([(-sign*ex)**j for j in range(3)])
                coef=np.linalg.solve(powers,ev)
                out[tail]=(np.exp(-dist[:,None]*ex)*(-sign*ex)**diff)@coef
        return out

    def matrix(self,x,u,dx=0,du=0):
        x,u=np.broadcast_arrays(x,u);shape=x.shape;xf=x.ravel();uf=u.ravel()
        xs,ix=np.unique(xf,return_inverse=True)
        out=[]
        for k in range(self.degree+1):
            B=self.radial(xs,k,dx)[ix]
            for kind in ([0] if k==0 else [0,1]):
                a=k*uf+du*np.pi/2
                ang=(np.cos(a) if kind==0 else np.sin(a))*k**du
                out.append(B*ang[:,None])
        return np.hstack(out).reshape(shape+(self.size,))

    def boundary_energy(self):
        M=np.zeros((self.size,self.size));i=0
        for k,B in enumerate(self.blocks):
            edge=self.spline(np.array([-self.cut,self.cut]))@B
            for kind in ([0] if k==0 else [0,1]):
                j=i+B.shape[1]
                M[i:j,i:j]=np.pi*k*edge.T@edge
                i=j
        return M


class Quadrature:
    def __init__(self,cylinder,spaces,p,angle_nodes,radial_order):
        self.cylinder=cylinder;self.spaces=spaces
        edges=world.center.edges(p)
        edges=edges[(edges>-b.POLE+.59*cylinder.S)&(edges<b.POLE-.59*cylinder.S)]
        extra=np.r_[b.POLE-cylinder.S*np.array([.71,.76,1.56]),-b.POLE+cylinder.S*np.array([.71,.76,1.56]),
                    -.85*b.CUT,.85*b.CUT]
        edges=np.unique(np.r_[spaces.edges,cylinder.forward(edges),cylinder.forward(extra)])
        edges=edges[(edges>=-cylinder.end)&(edges<=cylinder.end)]
        x,w=np.polynomial.legendre.leggauss(radial_order);mid=.5*(edges[1:]+edges[:-1]);d=.5*np.diff(edges)
        self.x=(mid[:,None]+d[:,None]*x).ravel();self.w=(d[:,None]*w).ravel()
        self.s=cylinder.inverse(self.x);self.a=TAU*np.arange(angle_nodes)/angle_nodes
        X,U=np.broadcast_arrays(self.x[:,None],self.a[None,:])
        self.dx=spaces.matrix(X,U,1,0).reshape(-1,spaces.size)
        self.du=spaces.matrix(X,U,0,1).reshape(-1,spaces.size)
        self.weights=np.repeat(self.w,len(self.a))*TAU/len(self.a)
        self.edge_energy=spaces.boundary_energy()

    def solve(self,z,t,p,cap_factors):
        raw=world.change(z,t,self.s,self.a,p,cap_factors)
        J=raw[0];radius=raw[-1][:,None,None]
        C=np.stack([radius*J[1],J[2]],axis=-1)
        I=(C.swapaxes(-1,-2)@C).reshape(-1,2,2)
        A=np.sqrt(np.linalg.det(I))[:,None,None]*np.linalg.inv(I)
        B0=(A[:,0,0,None]*self.dx+A[:,0,1,None]*self.du)
        B1=(A[:,1,0,None]*self.dx+A[:,1,1,None]*self.du)
        M=self.dx.T@(self.weights[:,None]*B0)+self.du.T@(self.weights[:,None]*B1)+self.edge_energy
        RHS=-(self.dx.T@(self.weights[:,None]*(A[:,0,:]-[1.,0.]))+
              self.du.T@(self.weights[:,None]*(A[:,1,:]-[0.,1.])))
        c=cho_solve(cho_factor((M+M.T)/2,check_finite=False),RHS,check_finite=False)
        res=np.linalg.norm(M@c-RHS,axis=0)
        return Chart(self.spaces,c),res


    def response(self,chart,z,t,p,cap_factors,perturbed,ds):
        """Galerkin derivative for physical metric variations on the same strip, including both cap tails."""
        radius=b.shape(self.s)[1][:,None,None]
        def metric(control,cap):
            J=world.change(control,t,self.s,self.a,p,cap)[0]
            G=np.stack([radius*J[1],J[2]],axis=-1)
            return (G.swapaxes(-1,-2)@G).reshape(-1,2,2)
        I=metric(z,cap_factors);root=np.sqrt(np.linalg.det(I))
        inv=np.linalg.inv(I);A=root[:,None,None]*inv
        X=A[:,0,0,None]*self.dx+A[:,0,1,None]*self.du
        Y=A[:,1,0,None]*self.dx+A[:,1,1,None]*self.du
        M=self.dx.T@(self.weights[:,None]*X)+self.du.T@(self.weights[:,None]*Y)+self.edge_energy
        coordinates=np.stack([self.dx@chart.coeff+[1.,0.],self.du@chart.coeff+[0.,1.]],axis=1)
        def rhs(control,cap):
            dI=(metric(control,cap)-I)/ds
            trace=np.einsum('nij,nji->n',inv,dI)
            dA=.5*trace[:,None,None]*A-root[:,None,None]*(inv@dI@inv)
            source=(dA@coordinates)*self.weights[:,None,None]
            return -self.dx.T@source[:,0]-self.du.T@source[:,1]
        loads=np.stack([rhs(control,cap) for control,cap in perturbed],axis=-1)
        th=cho_solve(cho_factor((M+M.T)/2,check_finite=False),loads.reshape(self.spaces.size,-1),check_finite=False)
        return th.reshape(loads.shape)


class Chart:
    def __init__(self,spaces,coeff):
        self.basis=spaces;self.coeff=coeff;self.constant=np.zeros(2)

    def get(self,x,u,order=1):
        x,u=np.broadcast_arrays(x,u)
        V=self.basis.matrix(x,u)@self.coeff+self.constant
        P=np.stack([x,u],axis=-1)+V
        if not order:return P
        J=np.stack([self.basis.matrix(x,u,1,0)@self.coeff,
                    self.basis.matrix(x,u,0,1)@self.coeff],axis=-1)+np.eye(2)
        if order==1:return P,J
        h=np.stack([self.basis.matrix(x,u,i,j)@self.coeff for i,j in [(2,0),(1,1),(0,2)]],axis=-1)
        return P,J,h

    def inverse(self,T,A):
        T,A=np.broadcast_arrays(T,A);x=T.copy();u=A.copy()
        for _ in range(8):
            p,J=self.get(x,u);e=p-np.stack([T,A],axis=-1)
            step=np.linalg.solve(J,e[...,None])[...,0]
            x-=step[...,0];u-=step[...,1]
            if np.max(abs(step))<2e-11:break
        err=np.max(abs(self.get(x,u,0)-np.stack([T,A],axis=-1)))
        if err>2e-7:raise ValueError(('inverse pole chart',err))
        return x,u,float(err)


def forward_metric(chart,I,x,u):
    p,J=chart.get(x,u)
    inv=np.linalg.inv(J);H=inv.swapaxes(-1,-2)@I@inv
    return p,H,np.linalg.det(J)


def inverse_jet(J,h):
    """Inverse two-jet at a matching point. h[...,component,:] holds xx,xu,uu."""
    inv=np.linalg.inv(J)
    H=np.empty(h.shape[:-1]+(2,2));H[...,0,0]=h[...,0];H[...,0,1]=h[...,1];H[...,1,0]=h[...,1];H[...,1,1]=h[...,2]
    second=-np.einsum('...ic,...cjk,...ja,...kb->...iab',inv,H,inv,inv,optimize=True)
    return inv,second

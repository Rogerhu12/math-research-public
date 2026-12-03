"""An affine physical donor and bounded perspective controls on the original material labels."""
from fractions import Fraction

import numpy as np
from scipy import sparse

import r938_bound_a_free_Cartesian_control_net_between_two_actual_closed_surface_collars as net

cart=net.cart
dot=cart.dot


def scalar_product(f,J):
    X,T,U,A,B,C=J
    h,ht,hu,htt,htu,huu=f[...,None]
    return np.stack((h*X,ht*X+h*T,hu*X+h*U,htt*X+2*ht*T+h*A,
                     htu*X+ht*U+hu*T+h*B,huu*X+2*hu*U+h*C))


def scalar_pullback(P,G):
    X,T,U,A,B,C=P
    g=np.moveaxis(G,1,0)
    return np.stack((sum(dot(p,h) for p,h in zip(P,g,strict=True)),
        dot(X,g[1])+2*dot(T,g[3])+dot(U,g[4]),
        dot(X,g[2])+dot(T,g[4])+2*dot(U,g[5]),
        dot(X,g[3]),dot(X,g[4]),dot(X,g[5])),axis=1)


class Donor:
    def __init__(self,model,parent):
        self.net=model
        self.C=model.lattice(parent)
        self.shape=self.C.shape[:2]
        self.ns=self.C.shape[0]*self.C.shape[1]
        self.nb=model.n
        self.n=self.nb+self.ns

    def coefficients(self,y):
        return self.net.lattice(y[:self.nb]),y[self.nb:].reshape(self.shape)

    def scalar(self,a,t,th):
        w=self.net
        radial=[w.radial(t,k)@a for k in range(3)]
        angular=[w.angular(th,2,k) for k in range(3)]
        return np.stack([np.sum(radial[i][:,None,:]*angular[j],axis=-1) for i,j in cart.ORDERS])

    def maps(self,y,groups,base):
        m=self.net;a=y[self.nb:].reshape(self.shape);maps=[]
        for g,z in zip(groups,base,strict=True):
            J=z.copy();use=g.free
            if use.any():
                t=g.t[use];th=g.th[use]
                J[:,use]+=m.evaluate(y[:self.nb],t,th)
                J[:,use]+=scalar_product(self.scalar(a,t,th),g.P[:,use])
            maps.append(J)
        return maps

    def project(self,y):
        b,a=self.coefficients(y)
        a=np.clip(a,0.,1.)
        room=np.maximum(0.,(1.-a)*self.net.R-8e-13)
        length=np.linalg.norm(b,axis=-1)
        scale=np.minimum(1.,room/np.maximum(length,1e-290))
        return np.r_[self.net.join_controls(b*scale[...,None]),a.ravel()],int(np.sum(scale<1))

    def certificate(self,y):
        B,A=self.coefficients(y);R=Fraction.from_float(self.net.R);least=None
        for a,b in zip(A.ravel(),B.reshape(-1,3),strict=True):
            f=Fraction.from_float(float(a))
            if not 0<=f<=1:raise ValueError('Donor weight outside [0,1]')
            gap=((1-f)*R)**2-sum(Fraction.from_float(float(v))**2 for v in b)
            if gap<0:raise ValueError('Control perspective ball exceeded')
            least=gap if least is None else min(gap,least)
        return dict(least_squared_margin=str(least),min_weight=float(A.min()),max_weight=float(A.max()),
                    nonzero_weights=int(np.sum(A>0)),fully_transported=int(np.sum(A==1)))

    def start(self,parent):
        return np.r_[parent,np.zeros(self.ns)]

    def embedded(self,parent,weights):
        b=self.net.lattice(parent)*(1-weights[...,None])
        return self.project(np.r_[self.net.join_controls(b),weights.ravel()])[0]

    def increment(self,dx):
        # The LP's alpha column is the direction P-C_ij at each support. Controls
        # on disk are absolute (b,a), not the centered increment coordinates (d,a).
        da=dx[self.nb:].reshape(self.shape)
        return np.r_[dx[:self.nb]-self.net.join_controls(da[...,None]*self.C),da.ravel()]


class Rows:
    def __init__(self,donor,t,u,P):
        self.model=donor;self.P=P
        self.D=[[sparse.csr_matrix(y) for y in block] for block in donor.net.design(t,u)]
        # Scalar weights obey the two even mirrors, as does the z component.
        self.A=self.D[2]
        self.ids=[np.arange(donor.ns).reshape(donor.shape)[:,active].ravel() for active in donor.net.active]

    def jac(self,grad,idx):
        parts=[]
        for axis,D in enumerate(self.D):
            block=sum(D[q][idx].multiply(grad[:,q,axis,None]) for q in range(6)).tocsr()
            parts.append(block)
        s=scalar_pullback(self.P[:,idx],grad)
        scalar=sum(self.A[q][idx].multiply(s[:,q,None]) for q in range(6)).tocsr()
        # Project the physical vector variation -C_ij da into the same scalar index.
        for axis,block in enumerate(parts):
            co=block.tocoo()
            ids=self.ids[axis][co.col]
            val=co.data*self.model.C.reshape(-1,3)[ids,axis]
            scalar-=sparse.coo_matrix((val,(co.row,ids)),shape=scalar.shape).tocsr()
        return sparse.hstack([*parts,scalar],format='csr')

    def action(self,dx):
        y=self.model.increment(dx);b=self.model.net.split(y[:self.model.nb]);a=y[self.model.nb:]
        F=np.stack([self.A[q]@a for q in range(6)])
        pos=np.stack([np.stack([D[q]@c.ravel() for q in range(6)]) for D,c in zip(self.D,b,strict=True)],axis=-1)
        return pos+scalar_product(F,self.P)

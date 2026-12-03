"""Physical collar changes and Cartesian tangent variations on a donor surface with one smooth clock."""
from fractions import Fraction
from math import comb

import numpy as np
from numpy.polynomial import Polynomial
from scipy import sparse

import r938_mix_a_true_spatial_donor_into_a_convex_cartesian_control_net as core

net,cart=core.net,core.cart


class BareNet(net.ControlNet):
    def weights(self,t):
        z=np.zeros_like(np.asarray(t),float)
        return (z,z,z),(z,z,z),(np.ones_like(z),z,z)


class Collar:
    """Convex angular mixtures of several complete end windows, differentiable at both ends."""
    def __init__(self,m,opt):
        self.m=m;self.bare=BareNet.__new__(BareNet);self.bare.__dict__.update(m.__dict__)
        self.degree=opt['collar_angular_degree']
        y=Polynomial([0.,1.]);one=Polynomial([1.,-1.])
        self.basis=[comb(self.degree,j)*y**j*one**(self.degree-j) for j in range(self.degree+1)]
        self.widths=[np.asarray(opt['left_widths']),np.asarray(opt['right_widths'])]
        self.old=(m.lw,m.rw)
        if any(np.min(w)<=0 or np.any(w==v) for w,v in zip(self.widths,self.old,strict=True)):
            raise ValueError('Duplicate base or nonpositive collar width')
        self.extents=[max(np.max(w),v) for w,v in zip(self.widths,self.old,strict=True)]
        if sum(self.extents)>=m.b-m.a:raise ValueError('Overlap between hard-end donors')
        self.counts=[len(w)*len(self.basis) for w in self.widths]
        self.n=sum(self.counts)

    def admissible(self,mu):
        rows=np.split(mu,[self.counts[0]])
        for row,ww in zip(rows,self.widths,strict=True):
            for v in row.reshape(len(self.basis),len(ww)):
                f=[Fraction.from_float(float(x)) for x in v]
                if min(f)<0 or sum(f)>1:return False
        return True

    def simplexes(self):
        M=sparse.lil_matrix((2*len(self.basis),self.n))
        row=0;off=0
        for ww in self.widths:
            for _ in self.basis:
                M[row,off:off+len(ww)]=1.
                row+=1;off+=len(ww)
        return M.tocsr()

    def radial(self,t,side,width):
        if side==0:return net.cutoff(t,self.m.a,self.m.a+width,True)
        return net.cutoff(t,self.m.b-width,self.m.b)

    def factors(self,t,u,side):
        y=np.sin(u)**2;dy=np.sin(2*u);ddy=2*np.cos(2*u)
        angles=[(P(y),P.deriv()(y)*dy,P.deriv(2)(y)*dy**2+P.deriv()(y)*ddy) for P in self.basis]
        r0=self.radial(t,side,self.old[side])
        offsets=[tuple(a-b for a,b in zip(self.radial(t,side,w),r0,strict=True)) for w in self.widths[side]]
        return angles,offsets,r0

    def weight_fields(self,t,u,mu):
        t=np.broadcast_to(t,u.shape)
        ret=[]
        for side,w in enumerate(np.split(mu,[self.counts[0]])):
            a,d,r0=self.factors(t,u,side)
            H=np.stack([r0[i].copy() if j==0 else np.zeros_like(u) for i,j in cart.ORDERS])
            co=w.reshape(len(a),len(d))
            for k,ak in enumerate(a):
                for l,dl in enumerate(d):
                    if co[k,l]!=0:
                        for n,(i,j) in enumerate(cart.ORDERS):
                            H[n]+=co[k,l]*ak[j]*dl[i]
            ret.append(H)
        return ret

    def parents(self,g,disk,time):
        disc=np.zeros_like(g.P)
        sel=g.t>self.m.b-self.extents[1]
        if sel.any():disc[:,sel]=np.stack(disk.eval(g.t[sel],g.th[sel],time,1.))
        return disc

    def free_position(self,donor,y,g):
        choice=(g.t>=self.m.a)&(g.t<=self.m.b)
        out=np.zeros_like(g.P)
        if choice.any():
            t=g.t[choice];u=g.th[choice];b=y[:donor.nb];a=y[donor.nb:].reshape(donor.shape)
            field=self.bare.evaluate(b,t,u)
            w=core.Donor(self.bare,b).scalar(a,t,u)
            out[:,choice]=field+core.scalar_product(w,g.P[:,choice])
        return out

    def maps(self,donor,y,mu,groups,disks):
        if not self.admissible(mu):raise ValueError('Collar mixture outside its exact simplex')
        result=[]
        for g,D in zip(groups,disks,strict=True):
            Q=self.free_position(donor,y,g)
            L,R=self.weight_fields(g.t[:,None],g.th,mu)
            result.append(Q+core.scalar_product(L,g.P-Q)+core.scalar_product(R,D-Q))
        return result


def applied_to_shape(W,G):
    """Adjoint of the six-jet product F*deltaQ, with G on selected (site, derivative, XYZ)."""
    f,t,u,a,b,c=[x[:,None] for x in W]
    X,T,U,A,B,C=np.moveaxis(G,1,0)
    return np.stack((f*X+t*T+u*U+a*A+b*B+c*C,
        f*T+2*t*A+u*B, f*U+t*B+2*u*C, f*A,f*B,f*C),axis=1)


class JointRows:
    def __init__(self,gates,donor,y,mu,t,u,P,D,Q):
        self.gates,self.t,self.u=gates,t,u
        self.donor=donor
        baredonor=core.Donor(gates.bare,gates.bare.join_controls(donor.C))
        self.cart=core.Rows(baredonor,t,u,P)
        L,R=gates.weight_fields(t,u,mu)
        self.F=-L-R;self.F[0]+=1.
        self.donors=(P-Q,D-Q)
        self.fact=[gates.factors(t,u,side)[:2] for side in (0,1)]

    def world(self,grad,ids):
        world=self.cart.jac(applied_to_shape(self.F[:,ids],grad),ids)
        blocks=[]
        for donor,(a,d) in zip(self.donors,self.fact,strict=True):
            preload=core.scalar_pullback(donor[:,ids],grad)
            block=[]
            for ak in a:
                for dl in d:
                    block.append(sum(preload[:,k]*ak[j][ids]*dl[i][ids]
                                     for k,(i,j) in enumerate(cart.ORDERS)))
            blocks.append(sparse.csr_matrix(np.column_stack(block)))
        return sparse.hstack((world,*blocks),format='csr')


def kinetic_ray(J,clock,c,t,u,ids,v,rows):
    """Derivative of a true metric Rayleigh value at fixed underlying physical samples."""
    theta=clock.jet(c,t[ids],u[ids])
    vt=v[:,0];va=(v[:,1]-theta[1]*vt)/theta[2]
    w=vt[:,None]*J[1,ids]+va[:,None]*J[2,ids]
    grad=np.zeros((len(ids),6,3))
    grad[:,1]=2*vt[:,None]*w;grad[:,2]=2*va[:,None]*w
    mult=-2*np.einsum('ia,ia->i',w,J[2,ids])/theta[2]
    bt=clock.basis(t[ids],u[ids],(1,0));bu=clock.basis(t[ids],u[ids],(0,1))
    angle=sparse.csr_matrix(mult[:,None]*(vt[:,None]*bt+va[:,None]*bu))
    return sparse.hstack((rows.world(grad,ids),angle),format='csr')

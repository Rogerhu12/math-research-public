"""Primal potentials and divergence-free dual streams on the cached five-lobe material grids."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve,eigh
from scipy.optimize import linprog

def azimuth(u,m,nu=0):
    j=np.arange(1,m+1)
    arg=u[:,None]*j+nu*np.pi/2
    return np.column_stack([np.ones(len(u)) if nu==0 else np.zeros(len(u)),
                            j**nu*np.cos(arg),j**nu*np.sin(arg)])

def radial_weights(model,x,order):
    gauss,weights=np.polynomial.legendre.leggauss(order)
    w=np.zeros(len(x))
    for i in range(1,6):
        bounds=np.unique([0.,model.delta[i],model.near[i],3*model.near[i],model.hr[i],model.tail[i],
                          .12*model.W[i],.28*model.W[i],.50*model.W[i],.79*model.W[i],model.W[i]])
        a=model.X[i-1]+bounds[:-1,None];h=np.diff(bounds)[:,None]
        nodes=(a+h*(1+gauss)/2).ravel()
        indices=np.searchsorted(x,nodes)
        indices=np.clip(indices,0,len(x)-1)
        left=np.maximum(indices-1,0)
        indices=np.where(abs(x[left]-nodes)<abs(x[indices]-nodes),left,indices)
        if abs(x[indices]-nodes).max()>3e-14:raise ArithmeticError('quadrature layout changed')
        np.add.at(w,indices,(h*weights/2).ravel())
    if abs(w.sum()-model.X[-1])>2e-13:raise ArithmeticError('missing material quadrature mass')
    return w

def split_rule(x,breaks,original):
    # True stored surface samples only. Positive weights integrate each piece's
    # polynomial Green pairing exactly, including radial basis products of degree five.
    result=np.zeros_like(x)
    for lo,hi in zip(breaks[:-1],breaks[1:]):
        ids=np.flatnonzero((x>=lo-4e-15)&(x<=hi+4e-15))
        z=np.clip((x[ids]-lo)/(hi-lo),0,1)
        if z[0]>3e-13 or z[-1]<1-3e-13:raise ArithmeticError('missing exact radial interval ends')
        raw=original[ids]/(hi-lo)
        trapezoid=np.empty_like(z);dz=np.diff(z)
        trapezoid[0]=dz[0]/2;trapezoid[-1]=dz[-1]/2;trapezoid[1:-1]=(dz[:-1]+dz[1:])/2
        prior=.65*raw+.35*trapezoid;prior=np.maximum(prior,2.e-15);prior/=prior.sum()
        E=np.polynomial.legendre.legvander(2*z-1,5).T;want=np.zeros(6);want[0]=1
        # Optimize relative correction to a positive quadrature already concentrated on the true cells.
        n=len(ids);eye=np.eye(n);cons=np.r_[eye,-eye];a=np.column_stack([cons,-np.r_[prior,prior]])
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=a,b_ub=np.r_[prior,-prior],
                    A_eq=np.column_stack([E,np.zeros(6)]),b_eq=want,bounds=[(0.,None)]*(n+1),method='highs',
                    options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
        if not sol.success:return None
        weights=sol.x[:-1]
        if np.max(abs(E@weights-want))>2e-9:return None
        result[ids]+=(hi-lo)*weights
    return result

class Space:
    def __init__(self,m,x,u,order,angular=6,trace=3):
        self.x=x;self.u=u;self.shape=(len(x),len(u));self.angular=angular
        base=radial_weights(m,x,order)
        for br in [np.unique(np.r_[m.X,m.X[:-1]+.28*m.W[1:]]),m.X]:
            positive=split_rule(x,br,base)
            if positive is not None:break
        if positive is None:raise ArithmeticError('no positive Green-exact material quadrature')
        self.weight=np.repeat(positive,len(u))*2*np.pi/len(u)
        self.active=self.weight>0;self.w=self.weight[self.active]
        xx,uu=np.meshgrid(x,u,indexing='ij')
        knot=np.r_[[0.]*3,br,[br[-1]]*3];self.knots=knot;nr=len(knot)-4
        rb=BSpline(knot,np.eye(nr),3)
        xx=xx.ravel()[self.active];uu=uu.ravel()[self.active]
        def cross(l,r):return (l[:,:,None]*r[:,None,:]).reshape(len(l),-1)
        self.dx=cross(rb(xx,1),azimuth(uu,angular))
        self.du=cross(rb(xx),azimuth(uu,angular,1))
        na=2*angular+1;self.nb=na*nr;self.boundary=np.r_[np.arange(na),self.nb-na+np.arange(na)]
        self.inside=np.arange(na,self.nb-na)
        # A constant trace on the inner edge plus both sine/cosine families at both ends.
        self.trace=np.zeros((2*na,1+4*trace))
        self.trace[0,0]=1.
        select=np.r_[1:1+trace,1+angular:1+angular+trace]
        self.trace[select,1+np.arange(2*trace)]=1.
        self.trace[na+select,1+2*trace+np.arange(2*trace)]=1.
        self.pair=np.zeros((self.nb+1,self.trace.shape[1]))
        z=2*np.pi*np.arange(4*na+1)/(4*na+1);f=azimuth(z,angular)
        fp=azimuth(z,angular,1);dw=2*np.pi/len(z)
        for start,sgn,tab in [(0,-1.,self.trace[:na]),(self.nb-na,1.,self.trace[na:])]:
            tv=f@tab
            self.pair[start:start+na]=sgn*dw*fp.T@tv
            self.pair[-1]+=sgn*dw*tv.sum(axis=0)

    def solve(self,y):
        P=y[self.active,1:3];G=P@P.swapaxes(1,2)
        R=np.linalg.inv(G);volume=np.sqrt(np.linalg.det(G));A=volume[:,None,None]*R
        # Assemble the SPD primal Galerkin form for a continuous tensor-product trial space.
        xx=self.dx;uu=self.du;w=self.w
        K=xx.T@((w*A[:,0,0])[:,None]*xx+(w*A[:,0,1])[:,None]*uu)
        K+=uu.T@((w*A[:,0,1])[:,None]*xx+(w*A[:,1,1])[:,None]*uu)
        K=(K+K.T)/2
        c=np.zeros((self.nb,self.trace.shape[1]));c[self.boundary]=self.trace
        ii=self.inside
        c[ii]=cho_solve(cho_factor(K[np.ix_(ii,ii)]),-K[np.ix_(ii,self.boundary)]@self.trace)
        upper=c.T@K@c
        # J=(psi_u+period,-psi_x). In two dimensions det A=1, so streams use the same K.
        coupling=uu.T@(w*A[:,1,1])+xx.T@(w*A[:,0,1])
        Z=np.empty((self.nb+1,self.nb+1));Z[:-1,:-1]=K;Z[:-1,-1]=Z[-1,:-1]=coupling
        Z[-1,-1]=(w*A[:,1,1]).sum()
        # One fixed stream coefficient kills exactly the additive constant.
        s=np.zeros_like(self.pair);s[1:]=cho_solve(cho_factor(Z[1:,1:]),self.pair[1:])
        lower=self.pair.T@s
        h=np.stack([xx@c,uu@c],axis=1)
        flux=np.stack([uu@s[:-1]+s[-1],-xx@s[:-1]],axis=1)
        equiv=np.linalg.solve(A,flux)
        return dict(U=(upper+upper.T)/2,L=(lower+lower.T)/2,h=h,stream=equiv,P=P,R=R,volume=volume,
                    coefficients=c,stream_coefficients=s,ordering=float(eigh(upper-lower,eigvals_only=True)[0]))

    def stress(self,field,v,kind,jet_basis):
        # Shape derivative of the optimized primal bound or dual supremum along one boundary load.
        # Both take + h^T delta(A) h, with h=A^{-1}J on the dual branch.
        h=field[kind]@v;R=field['R'];P=field['P'];grad=(R@h[:,:,None])[:,:,0]
        norm=(grad*h).sum(1)
        M=(.5*norm[:,None,None]*R-grad[:,:,None]*grad[:,None,:])*(self.w*field['volume'])[:,None,None]
        force=2*M@P
        return sum(jet_basis[1+i,self.active].T@force[:,i] for i in range(2))

def branch(A,B):
    e,v=eigh(A,B)
    return float(e[-1]),v[:,-1]

def analytic_test():
    # Flat unit cylinder, circumference 2pi: constant difference potential and constant-period flux coincide.
    from types import SimpleNamespace
    model=SimpleNamespace(X=np.arange(6,dtype=float),W=np.r_[0.,np.ones(5)],delta=np.r_[0.,np.full(5,.001)],
                          near=np.r_[0.,np.full(5,.003)],hr=np.r_[0.,np.full(5,.009)],tail=np.r_[0.,np.full(5,.02)])
    from stable import stations
    x=stations(model,3);u=np.linspace(0,2*np.pi,53,endpoint=False);xx,uu=np.meshgrid(x,u,indexing='ij')
    y=np.zeros((xx.size,6,3));y[:,1,2]=1.;y[:,2,0]=-np.sin(uu.ravel());y[:,2,1]=np.cos(uu.ravel())
    space=Space(model,x,u,3);d=space.solve(y)
    for key in ['U','L']:
        if abs(d[key][0,0]-2*np.pi/5)>2e-10:raise ArithmeticError((key,d[key][0,0]))
    if d['ordering']< -1e-9:raise ArithmeticError('flat primal-dual order')
    return [float(d[k][0,0]) for k in ['U','L']]

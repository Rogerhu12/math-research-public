"""Physical area, its derivative and finite off-mirror proposals on an actual outer support."""
import numpy as np
from scipy.optimize import linprog,brentq
from scipy import sparse
from numpy.polynomial.legendre import leggauss
import r939_transport_the_registered_lengths_of_every_true_meridian_then_move_five_physical_supports_both_material_coordinates_and_the_same_initial_induced_metric as model

old=model.old;PER=2*np.pi

class Quadrature:
    """The true rim-to-plane portions use the original physical donors at the same angles."""
    def __init__(self,w,angles,order,shift):
        self.w=w;p=w.p
        u=PER*(np.arange(angles)+shift)/angles;g,v=leggauss(order)
        a,b,_=old.compare.paths.hard_area(p,u,((g+1)/2,v/2));self.hard=float(a+b)
        z,f=old.joint.edges(w,order)
        extra=np.r_[p.lo+np.array([2*w.inner.d,2*w.inner.d+w.inner.fade]),p.hi-np.array([2*w.inner.d,2*w.inner.d+w.inner.fade])]
        # Integrate exactly between adjoining physical-height spline breaks, including donor stopping and mixing points.
        breaks=np.unique(np.clip(np.r_[w.raw_breaks,w.z,p.lo,p.hi,p.lo+(p.hi-p.lo)*w.inner.knots,extra,
            p.lo+w.width*np.array([0,.18,.4,.72,1]),p.hi-w.width*np.array([0,.18,.4,.72,1]),
            p.lo+np.array([w.inner.d,1.5*w.inner.d,2*w.inner.d]),p.hi-np.array([w.inner.d,1.5*w.inner.d,2*w.inner.d])],p.lo,p.hi))
        z=(breaks[:-1,None]+np.diff(breaks)[:,None]*(1+g)/2).ravel()
        f=(np.diff(breaks)[:,None]*v/2).ravel()
        self.z,self.u=[a.ravel() for a in np.meshgrid(z,u,indexing='ij')]
        self.weight=np.repeat(f*PER/angles,angles)
        self.raw=np.empty((6,len(self.z)));self.grad=np.zeros(w.co.size)
        self.grad_by_parts=np.zeros(w.co.size)
        for ix in self.blocks():
            H=w.support(self.z[ix],self.u[ix]);self.raw[:,ix]=H
            h,p,k,hp,b,rho=H;area=np.hypot(1.,p);wt=self.weight[ix];V=w.operators(self.z[ix],self.u[ix])
            self.grad+=np.einsum('n,nk->k',wt*rho*p/area,V[1])+np.einsum('n,nk->k',wt*area,V[5])
            self.grad_by_parts+=np.einsum('n,nk->k',wt*(1/area+(b*b-rho*k)/area**3),V[0])
        self.start=self.hard+self.weight@(self.raw[5]*np.hypot(1.,self.raw[1]))
    def blocks(self):
        for k in range(0,len(self.z),1300):yield slice(k,min(k+1300,len(self.z)))
    def response(self,d):
        D=np.empty((2,len(self.z)))
        for ix in self.blocks():
            V=self.w.operators(self.z[ix],self.u[ix]);D[:,ix]=np.stack((V[1]@d,V[5]@d))
        return AreaCurve(self,D)

class AreaCurve:
    def __init__(self,rule,D):
        self.g=rule;self.dp,self.dr=D
    def state(self,t):
        p=self.g.raw[1]+t*self.dp;r=self.g.raw[5]+t*self.dr;a=np.hypot(1,p);wt=self.g.weight
        A=self.g.hard+wt@(a*r)
        return A,wt@(a*self.dr+r*p/a*self.dp),wt@(2*self.dr*p/a*self.dp+r*self.dp**2/a**3)
    def root(self,target,stop):
        a=self.state(0)[0]-target;b=self.state(stop)[0]-target
        if a==0:return 0.
        if b==0:return stop
        if a*b>0:raise ArithmeticError('Outside the actual bracketed area interval')
        return brentq(lambda t:self.state(t)[0]-target,0.,stop,xtol=5e-14,rtol=2e-15)
    def derivative_sign(self,stop):
        # Finite quadrature rule. A nonzero result certifies monotonicity of this quadrature functional only.
        wt=self.g.weight;positive=np.maximum(self.g.raw[5],self.g.raw[5]+stop*self.dr)
        second=wt@(np.maximum(0,positive)*self.dp**2+2*abs(self.dr*self.dp));a=self.state(0)[1]
        return dict(initial=a,second_bound=second,endpoint_lower=abs(a)-stop*second)

class Direction:
    def __init__(self,w,area,op):
        self.w=w;p=w.p;self.op=op
        r=np.unique(np.r_[np.linspace(0,1,op['work_radial']),w.inner.knots,[.004,.009,.023,.068,.914,.981,.995]])
        angles=np.linspace(0,np.pi/2,op['work_angles'])
        Z,U=np.meshgrid(p.lo+(p.hi-p.lo)*r,angles,indexing='ij');z=Z.ravel();u=U.ravel()
        H=w.support(z,u);h,pz,k,hp,b,rho=H
        V=w.operators(z,u);nv=w.co.size;a=np.hypot(1.,pz)
        self.area=area
        cols=[];upper=[]
        def row(M,h):cols.append(sparse.csr_matrix(M));upper.append(np.broadcast_to(h,(len(M),)))
        wall=np.sqrt(op['radius'](w.p.t)**2-z*z)
        row(V[0],np.maximum(wall-h,0.)+op['wall_leeway'])
        row(-V[0],np.maximum(h-.12,0.))
        row(-V[5],np.maximum(rho-op['minimum_rho'],0.))
        dp=op['maximum_slope_change'];row(V[1],dp);row(-V[1],dp)
        J00=1/(a*rho);t=-b/a
        S=np.zeros((len(z),2,2));S[:,0,0]=J00;S[:,0,1]=S[:,1,0]=J00*t;S[:,1,1]=J00*t*t-k/a**3
        ev,Q=np.linalg.eigh(S);bound=np.maximum(op['maximum_bend'],abs(ev).max(axis=1)+op['bend_leeway'])
        for eig in (0,1):
            e=Q[:,:,eig]
            for theta in op['ray_offsets']:
                ct=np.cos(theta)*e[:,0]-np.sin(theta)*e[:,1];st=np.sin(theta)*e[:,0]+np.cos(theta)*e[:,1]
                xi=st/a;eta=(ct-b*xi)/rho
                dG=2*(ct[:,None]*(eta[:,None]*V[5]+xi[:,None]*V[4])+(pz*xi*xi)[:,None]*V[1])+(pz/a**2)[:,None]*V[1]
                cur=(rho*eta**2-k*xi**2)/a
                D=(eta**2/a)[:,None]*V[5]-(xi**2/a)[:,None]*V[2]
                for sign in (-1.,1.):
                    for side in (-1.,1.):
                        row(sign*D-bound[:,None]*dG+(side*bound*a*dp/8)[:,None]*V[1],bound-sign*cur)
        self.M=sparse.vstack(cols,format='csr');self.ub=np.concatenate(upper)
        self.box=[(-op['coefficient'],op['coefficient'])]*nv
    def solve(self,sgn):
        sol=linprog(-sgn*self.area.grad,A_ub=self.M,b_ub=self.ub,bounds=self.box,method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        return sol.x,dict(predicted=sgn*-sol.fun,coefficient=np.max(abs(sol.x)),linear_rows=self.M.shape[0],
                          max_row_violation=(self.M@sol.x-self.ub).max())

def geometry(w,opt,layouts):
    rows=[model.geometry_rows(w,dict(opt,bend_grid=layout),False) for layout in layouts]
    return dict(peak=max(g['peak'] for g in rows),rho=min(g['rho'] for g in rows),radius=max(g['diameter'] for g in rows)/2)

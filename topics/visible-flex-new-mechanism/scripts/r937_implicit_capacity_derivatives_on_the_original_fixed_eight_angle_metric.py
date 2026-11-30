"""Capacity-coordinate residual and its implicit Cartesian shape derivative for the fixed R937 metric."""
import numpy as np
from scipy import sparse
from scipy.interpolate import PchipInterpolator
from scipy.sparse.linalg import splu
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT,mesh


def cells(nrad,nang,offset=0.,extra=()):
    # Each last angular cell has an unwrapped geometric edge and periodic nodal indices.
    candidates=sorted(set(list(map(float,mesh()))+[float(x) for x in extra if LEFT<x<RIGHT]+list(np.linspace(float(LEFT),float(RIGHT),nrad+1))))
    keep=[float(LEFT)]
    for t in candidates:
        if t-keep[-1]>1e-12 and float(RIGHT)-t>1e-12:keep.append(t)
    ts=np.array(keep+[float(RIGHT)])
    ps=(np.arange(nang)+offset)*2*np.pi/nang
    ids=[];points=[]
    for i,(a,b) in enumerate(zip(ts[:-1],ts[1:],strict=True)):
        for j,p in enumerate(ps):
            q=p+2*np.pi/nang;l=i*nang+j;r=i*nang+(j+1)%nang
            for tri,where in (([l,l+nang,r+nang],[[a,p],[b,p],[b,q]]),
                              ([l,r+nang,r],[[a,p],[b,q],[a,q]])) if (i+j)%2==0 else (
                                  ([l,l+nang,r],[[a,p],[b,p],[a,q]]),
                                  ([l+nang,r+nang,r],[[b,p],[b,q],[a,q]])):
                ids.append(tri);points.append(where)
    triangles=np.asarray(ids);corners=np.asarray(points);jac=corners[:,1:]-corners[:,:1]
    area=np.linalg.det(jac)/2
    if np.min(area)<=0:raise ArithmeticError('invalid material mesh')
    dh=np.linalg.inv(jac).swapaxes(1,2)
    grad=np.concatenate((-dh.sum(axis=1,keepdims=True),dh),axis=1)
    return ts,ps,triangles,corners.mean(axis=1),grad,area


class Material:
    def __init__(self):
        # The target is the same original eight-angle integral for every spatial trial.
        edges=list(map(float,mesh()))
        t=np.unique(np.concatenate([np.linspace(a,b,25) for a,b in zip(edges[:-1],edges[1:],strict=True)]))
        g,w=np.polynomial.legendre.leggauss(12);z=(t[:-1,None]+np.diff(t)[:,None]*(1+g)/2).ravel()
        c,m,D=target(z,np.zeros(3));inc=(m/D).reshape(-1,len(w))@w*np.diff(t)/2
        if np.any(inc<=0):raise ValueError('fixed target conformal length lost positivity')
        x=np.r_[0.,np.cumsum(inc)];self.B=x[-1];self.twist=float(np.sum(c.reshape(-1,len(w))@w*np.diff(t)/2))
        _,_,D=target(t,np.zeros(3))
        self.log_D=PchipInterpolator(x,np.log(D),extrapolate=False)
        self.d_log_D=self.log_D.derivative()


def assemble(ids,l,n):
    row=np.broadcast_to(ids[:,:,None],l.shape);col=np.broadcast_to(ids[:,None,:],l.shape)
    return sparse.coo_matrix((l.ravel(),(row.ravel(),col.ravel())),shape=(n,n)).tocsc()


def scatter(ids,local,n):
    out=np.zeros((n,)+local.shape[2:])
    for i in range(3):np.add.at(out,ids[:,i],local[:,i])
    return out


class Capacity:
    def __init__(self,grid,Y0,material):
        self.mat=material;ts,ps,ids,coords,G,area=grid
        self.ids=ids;self.coords=coords;self.G=G;self.w=area;self.n=len(ts)*len(ps)
        self.Y=Y0;self.T=Y0[:,1:3];g=self.T@self.T.swapaxes(1,2)
        self.hi=np.linalg.inv(g);self.rho=np.linalg.norm(np.cross(self.T[:,0],self.T[:,1]),axis=1)
        if np.any(self.rho<=0) or not np.isfinite(self.hi).all():raise ArithmeticError('invalid actual shape metric')
        self.A=self.rho[:,None,None]*self.hi
        K=assemble(ids,(G@self.A@G.swapaxes(1,2))*area[:,None,None],self.n)
        self.free=np.arange(len(ps),self.n-len(ps));self.chi=np.r_[np.zeros(self.n-len(ps)),np.ones(len(ps))]
        self.factor=splu(K[self.free][:,self.free])
        self.chi[self.free]=self.factor.solve(-(K@self.chi)[self.free])
        self.chi_bounds=[float(self.chi.min()),float(self.chi.max())]
        self.chart_range=(self.chi_bounds[0]>=-1e-8 and self.chi_bounds[1]<=1+1e-8)
        self.grad=np.einsum('nia,ni->na',G,self.chi[ids]);self.z=np.einsum('nab,nb->na',self.hi,self.grad)
        self.V=np.einsum('na,na->n',self.grad,self.z)
        if self.V.min()<=0:raise ArithmeticError('finite harmonic chart contains a critical centroid')
        self.cap=float(np.sum(area*self.rho*self.V));self.B=2*np.pi/self.cap
        self.x=material.B*self.chi[ids].mean(axis=1)
        # Extend the tabulated profile only to keep diagnostics available on meshes
        # whose discrete Dirichlet solution overshoots. Such a mesh cannot qualify.
        bounded=np.clip(self.x,0.,material.B)
        self.dprofile_at_x=material.d_log_D(bounded)
        self.res=-np.log(self.B)-.5*np.log(self.V)-material.log_D(bounded)-self.dprofile_at_x*(self.x-bounded)
        if not np.isfinite(self.res).all():raise ArithmeticError('nonfinite conformal-profile residual')
        flux=self.B*np.einsum('nab,nb->na',self.A,self.grad)
        self.omega=np.column_stack((-flux[:,1],flux[:,0]))
        self.hard_angles=self.conjugate(ps,ts)

    def conjugate(self,ps,ts):
        target=self.omega-np.array([0.,1.]);G=self.G;ids=self.ids;w=self.w
        L=assemble(ids,(G@G.swapaxes(1,2))*w[:,None,None],self.n)
        rhs=scatter(ids,np.einsum('nia,na,n->ni',G,target,w),self.n)
        self.conjugate_solver=splu(L[1:,1:])
        self.nangle=len(ps)
        v=np.r_[0.,self.conjugate_solver.solve(rhs[1:])]
        y=v.reshape(len(ts),len(ps));delta=y[-1]-self.mat.twist
        winding=round(float(delta.mean()/(2*np.pi)));delta-=winding*2*np.pi
        self.trace=np.r_[y[0],delta]
        grad=np.einsum('nia,ni->na',G,v[ids])
        return dict(inlet_angular_trace_max=float(np.max(abs(y[0]))),outlet_angular_trace_max=float(np.max(abs(delta))),
             twist_winding=winding,conjugate_differential_rms=float(np.sqrt(np.average(((grad-target)**2).sum(axis=1),weights=w))))

    def summary(self):
        i=int(np.argmax(abs(self.res)))
        return dict(capacity=self.cap,source_conformal_width=self.B,target_width=self.mat.B,
                    log_modulus_error=float(np.log(self.B/self.mat.B)),profile_peak=float(abs(self.res[i])),
                    peak_raw=self.coords[i].tolist(),profile_rms=float(np.sqrt(np.average(self.res**2,weights=self.w*self.rho))),
                    angular_boundary=self.hard_angles,nodal_range=self.chi_bounds,range_ok=self.chart_range,
                    continuous=False)

    def variation(self,dT):
        # dT is (tri,2,3,ncolumns); the same Dirichlet stiffness factorization
        # prices every signed physical column, with homogeneous boundary variation.
        X=self.T;dg=np.einsum('nai,nbik->nabk',X,dT)
        dg=dg+dg.swapaxes(1,2)
        tr=.5*np.einsum('nab,nabk->nk',self.hi,dg)
        gz=np.einsum('nabk,nb->nak',dg,self.z)
        dflux=self.rho[:,None,None]*(self.z[:,:,None]*tr[:,None,:]-np.einsum('nab,nbk->nak',self.hi,gz))
        rhs=scatter(self.ids,np.einsum('nia,nak,n->nik',self.G,dflux,self.w),self.n)
        dx=np.zeros((self.n,dT.shape[-1]));dx[self.free]=self.factor.solve(-rhs[self.free])
        du=np.einsum('nia,nik->nak',self.G,dx[self.ids])
        dV=2*np.einsum('na,nak->nk',self.z,du)-np.einsum('na,nak->nk',self.z,gz)
        dcap=np.einsum('n,na,nak->k',self.w,self.grad,dflux)
        dB_over_B=-dcap/self.cap
        dprofile=-dB_over_B[None,:]-.5*dV/self.V[:,None]
        dprofile-=self.mat.B*self.dprofile_at_x[:,None]*dx[self.ids].mean(axis=1)
        physical_flux=dflux+np.einsum('nab,nbk->nak',self.A,du)
        omega=self.B*np.stack((-physical_flux[:,1,:],physical_flux[:,0,:]),axis=1)
        omega+=self.omega[:,:,None]*dB_over_B[None,None,:]
        rhs_angle=scatter(self.ids,np.einsum('nia,nak,n->nik',self.G,omega,self.w),self.n)
        v=np.zeros_like(dx);v[1:]=self.conjugate_solver.solve(rhs_angle[1:])
        dtrace=np.vstack((v[:self.nangle],v[-self.nangle:]))
        return dB_over_B,dprofile,dtrace

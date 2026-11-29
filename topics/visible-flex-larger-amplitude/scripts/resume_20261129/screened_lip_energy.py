"""Complete marked two-rim screened energy and its exact finite Cartesian forward/transpose maps."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from harmonic_lip_coordinates import Basis,TAU

def energy_matrix(g,f,a):
    return np.einsum("ndb,nde,nec->bc",g,a,f,optimize=True)

def mass_matrix(u,v,w):
    return u.T@(w[:,None]*v)

def sym(a):
    return (a+a.T)/2

def integrated(a,w):
    return a*w.reshape((-1,)+(1,)*(a.ndim-1))

def traces(x,q,k,screened):
    cols=[];grad=[];labels=[]
    for side in (0,1):
        t=x if side else 1-x;dt=1 if side else -1
        for mode in range(k+1):
            if mode==0 and side==1 and not screened:continue
            terms=[(np.ones_like(q),np.zeros_like(q),"mean")] if not mode else [
                    (np.cos(mode*q),-mode*np.sin(mode*q),"cos"),
                    (np.sin(mode*q),mode*np.cos(mode*q),"sin")]
            for f,df,kind in terms:
                cols.append(t*f);grad.append(np.stack((dt*f,t*df),axis=-1))
                labels.append([side,mode,kind])
    return np.stack(cols,axis=-1),np.stack(grad,axis=-1),labels

def trapezoidal(x,q):
    if (len(x)<2 or len(q)<3 or np.any(np.diff(x)<=0) or np.any(np.diff(q)<=0)
              or x[0]!=0. or x[-1]!=1.):raise ValueError("training energy needs both radial endpoints and ordered distinct circle nodes")
    wx=np.r_[np.diff(x)[0],x[2:]-x[:-2],np.diff(x)[-1]]/2
    wq=(np.roll(q,-1)-np.roll(q,1))/2
    wq[[0,-1]]+=TAU/2
    if np.any(wq<=0):raise ArithmeticError("angular quadrature lost positivity")
    return wx,wq

class Grid:
    def __init__(self,x,q,wx,wq,radial_modes,angular_modes,trace_modes,screens,dual=False):
        self.x,self.q=np.meshgrid(x,q,indexing="ij")
        self.qline=np.asarray(q);self.qweight=np.asarray(wq);self.shape=self.x.shape
        self.w=(wx[:,None]*wq[None,:]).ravel()
        xx=self.x.ravel();angle=self.q.ravel()
        h=Basis(radial_modes,angular_modes,"harmonic")
        self.H=h.matrix(xx,angle)
        self.D=np.stack((h.matrix(xx,angle,1),h.matrix(xx,angle,0,1)),axis=1)
        self.traces={s:traces(xx,angle,trace_modes,s!=0.) for s in screens}
        self.mu=tuple(screens);self.flat={}
        # The normalizer belongs to a fixed unit Euclidean coordinate cylinder.
        # It carries no derivative from the current or initial physical shape.
        n=len(xx);flat=np.broadcast_to(np.eye(2),(n,2,2))
        for s in self.mu:
            u,d,_,_=self.primal(flat,np.ones(n),s)
            self.flat[s]=np.linalg.inv(np.linalg.cholesky(
                      sym(energy_matrix(d,d,integrated(flat,self.w))+s*mass_matrix(u,u,self.w))))
            if s==0:
                um=np.column_stack((u@self.flat[s].T,np.ones(n)))
                self.flat_mass=np.linalg.inv(np.linalg.cholesky(sym(mass_matrix(um,um,self.w))))
        zero_labels=self.traces[0.][2]
        positive=next((s for s in self.mu if s>0),None)
        self.mass_loads={}
        if positive is not None:
            full_labels=self.traces[positive][2]
            indices=[full_labels.index(label) for label in zero_labels]
            embed=np.eye(len(full_labels))[:,indices]
            common=np.array([float(label[1]==0) for label in full_labels])
            loads=np.column_stack((embed@self.flat[0.].T,common))@self.flat_mass.T
            for s in self.mu:
                if s:self.mass_loads[s]=np.linalg.solve(self.flat[s].T,loads)
        self.dual=dual
        if dual:
            from screened_lip_flux_bounds import Flux
            self.flux=Flux(self,radial_modes,angular_modes,trace_modes)

    def primal(self,A,vol,s):
        ext,de,labels=self.traces[s];wA=integrated(A,self.w);mass=self.w*vol
        H,D=self.H,self.D
        K=energy_matrix(D,D,wA);r=energy_matrix(D,de,wA)
        if s:
            K+=s*mass_matrix(H,H,mass);r+=s*mass_matrix(H,ext,mass)
        cf=cho_factor(sym(K),check_finite=False)
        c=cho_solve(cf,-r,check_finite=False)
        return ext+H@c, de+np.einsum("ndi,ij->ndj",D,c,optimize=True),labels,cf

class State:
    def __init__(self,grid,jet,radial_factor=1.):
        self.grid=grid;self.radial_factor=radial_factor
        self.jshape=jet.shape
        self.Z=jet[...,1:3,:].reshape(-1,2,3).copy();self.Z[:,0]*=radial_factor
        g=self.Z@self.Z.transpose(0,2,1);area2=np.linalg.det(g)
        if not np.all(np.isfinite(area2)) or np.any(area2<=1.e-15):
            raise ArithmeticError("the actual screened physical metric loses positive area")
        self.vol=np.sqrt(area2);self.inv=np.linalg.inv(g);self.A=self.vol[:,None,None]*self.inv
        self.area=float(grid.w@self.vol)
        self.packets=[];parts=[]
        for s in grid.mu:
            u,d,labels,stiff=grid.primal(self.A,self.vol,s)
            W=grid.flat[s];u=u@W.T;d=np.einsum("ndi,ji->ndj",d,W,optimize=True)
            energy=sym(energy_matrix(d,d,integrated(self.A,grid.w))+s*mass_matrix(u,u,grid.w*self.vol))
            self.packets.append((s,u,d,energy));parts.append(energy.ravel())
            if s==0:
                self.zero_factor=stiff
                n=len(u);m=grid.flat_mass
                self.h0=np.column_stack((u,np.ones(n)))@m.T
                self.dh0=np.concatenate((d,np.zeros((n,2,1))),axis=-1)@m.T
                self.mass_response=sym(mass_matrix(self.h0,self.h0,grid.w*self.vol))
                c=cho_solve(stiff,grid.H.T@integrated(self.h0,grid.w*self.vol),check_finite=False)
                self.dpoisson=np.einsum("ndi,ij->ndj",grid.D,c,optimize=True)
        parts.append(self.mass_response.ravel())
        parts.append(np.array([self.area/TAU]));self.response=np.concatenate(parts)

    def forward(self,j):
        dZ=j[...,1:3,:].reshape(-1,2,3).copy();dZ[:,0]*=self.radial_factor
        dg=dZ@self.Z.transpose(0,2,1);dg=dg+dg.transpose(0,2,1)
        tr=.5*np.einsum("nij,nji->n",self.inv,dg)
        dA=integrated(self.A,tr)-self.A@dg@self.inv
        da=self.vol*tr;grid=self.grid
        D=integrated(dA,grid.w);m=grid.w*da;parts=[]
        for s,u,d,_ in self.packets:
            parts.append(sym(energy_matrix(d,d,D)+s*mass_matrix(u,u,m)).ravel())
        cross=energy_matrix(self.dh0,self.dpoisson,D)
        dmass=mass_matrix(self.h0,self.h0,m)-cross-cross.T
        parts.append(sym(dmass).ravel())
        parts.append(np.array([np.sum(m)/TAU]))
        return np.concatenate(parts)

    def transpose(self,y):
        off=0;grid=self.grid;P=np.zeros_like(self.A);m=np.full(len(self.vol),y[-1]/TAU)
        for s,u,d,E in self.packets:
            Y=sym(y[off:off+E.size].reshape(E.shape));off+=E.size
            P+=np.einsum("ndi,ij,nej->nde",d,Y,d,optimize=True)
            if s:m+=s*np.sum((u@Y)*u,axis=1)
        Y=sym(y[off:off+self.mass_response.size].reshape(self.mass_response.shape))
        other=np.einsum("ndi,ij,nej->nde",self.dh0,Y,self.dpoisson,optimize=True)
        P-=other+other.transpose(0,2,1)
        m+=np.sum((self.h0@Y)*self.h0,axis=1)
        tr=np.einsum("nij,nij->n",P,self.A)+m*self.vol
        N=integrated(self.inv,.5*tr)-integrated(self.inv@P@self.inv,self.vol)
        force=integrated(2*N@self.Z,grid.w);force[:,0]*=self.radial_factor
        ans=np.zeros(self.jshape);ans[...,1:3,:]=force.reshape(self.jshape[:-2]+(2,3))
        return ans

    def lower(self):
        if not self.grid.dual:raise ValueError("dual spaces were not requested on this grid")
        return {s:self.grid.flux.lower(self.A,self.vol,s) for s in self.grid.mu}

class MarkedProductLoads:
    def __init__(self,grid,registration,side,angular_degree,radial_degree):
        p=registration.p0;S=registration.S;self.rho=p["P"]/TAU
        self.k=angular_degree;self.m=radial_degree;self.grid=grid
        n=np.arange(self.k+self.m+1)[None,:]
        f=[];df=[]
        for boundary in (0,1):
            raw=boundary if side==0 else 1-boundary
            q=grid.qline;x=np.full(len(q),float(raw))
            a=q+S.A.matrix(x,q)@p["angle"]
            da=1+S.A.matrix(x,q,0,1)@p["angle"]
            # Normalize the amplitude of the higher rim to one. Its true
            # unnormalized mass moment has the separately reported log factor.
            v=np.exp((raw-1)*n/self.rho+1j*a[:,None]*n)
            f.append(v);df.append(1j*n*da[:,None]*v)
        t=grid.x[...,None]
        self.extension=((1-t)*f[0]+t*f[1]).reshape(len(grid.w),-1)
        gradx=np.broadcast_to(f[1]-f[0],grid.shape+(n.size,))
        gradq=(1-t)*df[0]+t*df[1]
        self.gradient=np.stack((gradx,gradq),axis=-2).reshape(len(grid.w),2,-1)

    def measured(self,state):
        G=self.grid
        rhs=-energy_matrix(G.D,self.gradient,integrated(state.A,G.w))
        c=cho_solve(state.zero_factor,rhs.real,check_finite=False)+1j*cho_solve(state.zero_factor,rhs.imag,check_finite=False)
        vals=self.extension+G.H@c
        mass=vals.conj().T@integrated(vals,G.w*state.vol)/TAU
        return np.array([[mass[j+k,j] for j in range(self.m+1)] for k in range(self.k+1)])

    def compare(self,current,baseline):
        change=current-baseline
        peak=np.unravel_index(np.argmax(abs(change)),change.shape)
        k,m=map(int,peak)
        return dict(angular_degree=self.k,radial_moment_degree=self.m,initial_finite_modulus=self.rho,
            maximum_unit_normalized_moment_change=float(abs(change[peak])),angular_and_radial_indices=[k,m],
            worst_unscaled_moment_log_multiplier=(2*m+k)/self.rho,
            maximum_real_and_imaginary_parts=[float(np.max(abs(change.real))),float(np.max(abs(change.imag)))],
            scope="The actual initial finite canonical trace angles, including their intrinsic marked relative twist, set both boundary values for every phase. The measured functions solve the full physical unscreened Galerkin problem. A continuum R890 reconstruction would also require exact markings, modulus and regularity bounds.")

"""Periodic Q1 trial fields integrated on the actual continuous annular metric.
The physical object is never replaced by planar triangles. Numerical quadrature
values are diagnostics unless separately enclosed by directed integral bounds.
"""
import numpy as np
from scipy.sparse import coo_matrix,diags,csr_matrix
from scipy.sparse.linalg import splu

TAU=2*np.pi

class ContinuousAnnulusQ1:
    def __init__(self,q,u,W,modes=4,retained=None):
        self.q=np.asarray(q);self.u=np.asarray(u);self.nr=len(q);self.nu=len(u);self.nn=self.nr*self.nu
        if q[0]!=0 or q[-1]!=1 or np.any(np.diff(q)<=0):raise ValueError('Both actual rims are required')
        du=TAU/self.nu
        if np.max(abs(np.diff(u)-du))>1e-10:raise ValueError('The angle nodes must be one regular period')
        t=np.array([.5-1/(2*np.sqrt(3)),.5+1/(2*np.sqrt(3))])
        self.qg=(q[:-1,None]+np.diff(q)[:,None]*t).ravel()
        self.ug=(u[:,None]+du*t).ravel()
        ix,iu=np.meshgrid(np.repeat(np.arange(self.nr-1),2),np.repeat(np.arange(self.nu),2),indexing='ij')
        x,y=np.meshgrid(np.tile(t,self.nr-1),np.tile(t,self.nu),indexing='ij')
        width=np.repeat(np.diff(q),2)[:,None]+np.zeros((1,2*self.nu))
        nx=ix.ravel();ny=iu.ravel();x=x.ravel();y=y.ravel();width=width.ravel()
        nodes=np.column_stack((nx*self.nu+ny,(nx+1)*self.nu+ny,
            nx*self.nu+(ny+1)%self.nu,(nx+1)*self.nu+(ny+1)%self.nu))
        values=np.column_stack(((1-x)*(1-y),x*(1-y),(1-x)*y,x*y))
        dx=np.column_stack((-(1-y),1-y,-y,y))/width[:,None]
        dy=np.column_stack((-(1-x),-x,1-x,x))/du
        self.n=len(nx);self.weights=width*du/4
        rows=np.repeat(np.arange(self.n),4)
        self.B=coo_matrix((values.ravel(),(rows,nodes.ravel())),shape=(self.n,self.nn)).tocsr()
        self.G=[coo_matrix((v.ravel(),(rows,nodes.ravel())),shape=(self.n,self.nn)).tocsr() for v in (dx,dy)]
        W=np.asarray(W).reshape(6,self.n,3);self.W=W
        self.P=W[1:3].transpose(1,0,2);self.I=self.P@self.P.transpose(0,2,1)
        det=np.linalg.det(self.I)
        if det.min()<=0 or not np.all(np.isfinite(det)):raise ArithmeticError('The actual continuous chart is singular')
        self.inv=np.linalg.inv(self.I);self.area=np.sqrt(det);self.mass=self.weights*self.area
        self.A=self.area[:,None,None]*self.inv
        Q,U=self.G;w=self.weights;A=self.A
        if retained is None:
            K=Q.T@(diags(w*A[:,0,0])@Q+diags(w*A[:,0,1])@U)
            K+=U.T@(diags(w*A[:,1,0])@Q+diags(w*A[:,1,1])@U)
            self.K=((K+K.T)*.5).tocsc()
        else:
            if not (np.array_equal(q,retained['q']) and np.array_equal(u,retained['u'])
                and np.array_equal(W,retained['six_world_jets'].reshape(W.shape))):
                raise ArithmeticError('Retained trial fields belong to a different actual continuous world')
            self.K=csr_matrix((retained['stiffness_data'],retained['stiffness_indices'],
                retained['stiffness_indptr']),shape=tuple(retained['stiffness_shape'])).tocsc()
        self.ii=np.arange(self.nu,(self.nr-1)*self.nu);self.ff=np.arange(1,self.nn)
        self.dirichlet=splu(self.K[self.ii][:,self.ii].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0,
            options={'SymmetricMode':True})
        self.free=splu(self.K[self.ff][:,self.ff].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0,
            options={'SymmetricMode':True})
        self.modes=modes
        if retained is None:self.solve()
        else:self.restore_trials(retained)

    def restore_trials(self,z):
        labels=[dict(frequency=0,side='upper',kind='constant_difference')]
        for k in range(1,self.modes+1):
            for side in ('lower','upper'):
                for kind in ('cos','sin'):labels.append(dict(frequency=k,side=side,kind=kind))
        self.labels=labels;self.primal_coeff=z['primal_coefficients'].copy()
        if self.primal_coeff.shape!=(self.nn,len(labels)):raise ArithmeticError('Retained trace dimension mismatch')
        self.dual_coeff=z['dual_coefficients'].copy();self.dual_period=z['dual_periods'].copy()
        self.angle_coeff=z['angle_coefficients'].copy()
        self.primal_grad=self.gradient(self.primal_coeff);self.dual_grad=self.gradient(self.dual_coeff)
        self.dual_grad[:,1]+=self.dual_period
        self.angle_grad=z['angle_gradient'].copy();self.capacity_trial=z['capacity_trial'].copy()
        self.angle=z['angle_trial'].copy();self.upper=z['upper'].copy();self.lower=z['lower'].copy()
        self.capacity=float(self.upper[0,0])
        self.angle_energy=float(np.sum(self.weights*np.einsum('ni,nij,nj->n',self.angle_grad,self.A,self.angle_grad)))
        self.restored_paid_trial_fields=True

    def gradient(self,coeff):
        return np.stack([G@coeff for G in self.G],axis=1)

    def solve(self):
        labels=[dict(frequency=0,side='upper',kind='constant_difference')]
        boundary=[]
        f=np.zeros((self.nr,self.nu));f[-1]=1;boundary.append(f.ravel())
        for k in range(1,self.modes+1):
            for side,index in [('lower',0),('upper',-1)]:
                for kind,v in [('cos',np.cos(k*self.u)),('sin',np.sin(k*self.u))]:
                    f=np.zeros((self.nr,self.nu));f[index]=v;boundary.append(f.ravel())
                    labels.append(dict(frequency=k,side=side,kind=kind))
        F=np.column_stack(boundary);rhs=-(self.K@F)[self.ii]
        F[self.ii]=self.dirichlet.solve(rhs);self.primal_coeff=F;self.labels=labels
        self.primal_grad=self.gradient(F);self.upper=(F.T@(self.K@F))
        self.upper=(self.upper+self.upper.T)/2
        A=self.A;w=self.weights;Q,U=self.G
        load=Q.T@(w*A[:,0,1])+U.T@(w*A[:,1,1])
        p=self.free.solve(np.asarray(load[self.ff]));beta=np.zeros(self.nn);beta[self.ff]=-p
        self.angle_coeff=beta;self.angle_grad=self.gradient(beta);self.angle_grad[:,1]+=1
        self.angle_energy=float(np.sum(w*np.einsum('ni,nij,nj->n',self.angle_grad,A,self.angle_grad)))
        if self.angle_energy<=0:raise ArithmeticError('Nonpositive winding trial energy')
        E=np.zeros_like(F);end=F.reshape(self.nr,self.nu,-1)
        for index,sign in [(0,-1.),(-1,1.)]:
            v=end[index]
            E.reshape(self.nr,self.nu,-1)[index]=sign*.5*(np.roll(v,1,axis=0)-np.roll(v,-1,axis=0))
        period=TAU/self.nu*np.sum(end[-1]-end[0],axis=0)
        Z=self.free.solve(E[self.ff]);tail=period-np.asarray(load[self.ff])@Z
        alpha=tail/self.angle_energy
        dual=np.zeros_like(F);dual[self.ff]=Z-p[:,None]*alpha
        self.dual_coeff=dual;self.dual_period=alpha
        self.dual_grad=self.gradient(dual);self.dual_grad[:,1]+=alpha
        self.lower=E[self.ff].T@Z+np.outer(tail,tail)/self.angle_energy
        self.lower=(self.lower+self.lower.T)/2
        self.capacity=float(self.upper[0,0]);self.capacity_trial=self.B@F[:,0]
        uu=np.tile(self.ug,len(self.qg))
        self.angle=uu+self.B@beta

    def tests(self,harmonics=(1,2,3,4,5,6)):
        cap=self.capacity_trial;f=np.clip(cap,0.,1.)
        P=np.column_stack((np.ones_like(f),np.cos(np.pi*f),np.sin(np.pi*f)))
        Pf=np.column_stack((np.zeros_like(f),-np.pi*np.sin(np.pi*f),np.pi*np.cos(np.pi*f)))
        Pf*=((cap>0)&(cap<1))[:,None]
        H=[];Hf=[];Ha=[]
        for m in harmonics:
            v=np.column_stack((np.cos(m*self.angle),np.sin(m*self.angle)))
            dv=np.column_stack((-m*v[:,1],m*v[:,0]))
            H.append((P[:,:,None]*v[:,None,:]).reshape(self.n,-1))
            Hf.append((Pf[:,:,None]*v[:,None,:]).reshape(self.n,-1))
            Ha.append((P[:,:,None]*dv[:,None,:]).reshape(self.n,-1))
        return np.column_stack(H),np.column_stack(Hf),np.column_stack(Ha)

    def mixed_read(self,eps=1e-6,harmonics=(1,2,3,4,5,6)):
        H,unused,unused2=self.tests(harmonics);means=self.mass@H/self.mass.sum()
        mag=np.linalg.norm(means.reshape(len(harmonics),3,2),axis=2)
        U=self.capacity;Ea=self.angle_energy;L=float(self.lower[0,0])
        k=np.sqrt((1+eps)/(1-eps));tmin=TAU/(k*U);tmax=TAU*k/L
        dr=max(0.,U-L);da=max(0.,Ea-TAU**2/U)
        br=.5*(k-1+np.sqrt(k*tmax*dr/TAU))
        ba=np.sqrt(1+tmax*tmax)*((2*k+1)*(k-1)+np.sqrt(k*da/(TAU*tmin)))
        bound=np.array([(eps+np.array([0,np.pi,np.pi])*br+min(2.,m*ba))/(1-eps) for m in harmonics])
        return dict(harmonics=list(harmonics),upper_capacity=U,lower_capacity=L,angle_energy=Ea,
            normalized_energy_product=U*Ea/TAU**2-1,
            conditional_modulus=[tmin,tmax],radial_trace_bound=float(br),angular_trace_bound=float(ba),
            mixed_amplitudes=mag.tolist(),finite_limits=bound.tolist(),
            largest_amplitude=float(mag.max()),largest_excess=float((mag-bound).max()),
            real_vector=means.tolist())

    def orthogonal_trace_read(self):
        U=self.upper;L=self.lower;D=U-L;rows=[]
        for i,a in enumerate(self.labels):
            for j,b in enumerate(self.labels[:i]):
                if a['frequency']==b['frequency']:continue
                di=max(0.,D[i,i]);dj=max(0.,D[j,j])
                numerator=abs(U[i,j]+L[i,j])-np.sqrt(di*dj)
                lower=max(0.,numerator/(2*np.sqrt(U[i,i]*U[j,j])))
                rows.append(dict(i=i,j=j,a=a,b=b,numerical_epsilon_lower=float(lower),
                    upper_correlation=float(U[i,j]/np.sqrt(U[i,i]*U[j,j])),
                    lower_upper_off_diagonal=[float(L[i,j]),float(U[i,j])]))
        rows.sort(key=lambda a:a['numerical_epsilon_lower'],reverse=True)
        return dict(trace_count=len(self.labels),maximum_numerical_epsilon_lower=rows[0]['numerical_epsilon_lower'],
            leading_distinct_frequency_pairs=rows[:12],upper_minus_lower_eigenvalues=np.linalg.eigvalsh(D).tolist(),
            trace_convention='periodic piecewise linear Fourier interpolants; different frequency classes have disjoint exact Fourier support',
            no_directed_continuum_integral_bound_claimed=True)

    def energy_stress(self,a,b):
        ai=np.einsum('nij,nj->ni',self.inv,a);bi=np.einsum('nij,nj->ni',self.inv,b)
        av=np.einsum('ni,nic->nc',ai,self.P);bv=np.einsum('ni,nic->nc',bi,self.P)
        frame=self.inv@self.P
        value=np.sum(ai*b,axis=1)[:,None,None]*frame-ai[:,:,None]*bv[:,None,:]-bi[:,:,None]*av[:,None,:]
        return self.mass[:,None,None]*value

    def boundary_stress(self,kind,i,j):
        if kind=='upper':return self.energy_stress(self.primal_grad[:,:,i],self.primal_grad[:,:,j])
        if kind=='lower':return -self.energy_stress(self.dual_grad[:,:,i],self.dual_grad[:,:,j])
        raise ValueError('Expected upper or lower energy')

    def mixed_linear(self,harmonics=(1,2,3,4,5,6)):
        H,Hf,Ha=self.tests(harmonics);area=self.mass.sum();means=self.mass@H/area
        zf=np.zeros((self.nn,H.shape[1]));za=np.zeros_like(zf)
        zf[self.ii]=self.dirichlet.solve(np.asarray(self.B[:,self.ii].T@(self.mass[:,None]*Hf)))
        za[self.ff]=self.free.solve(np.asarray(self.B[:,self.ff].T@(self.mass[:,None]*Ha)))
        gf=self.gradient(zf);ga=self.gradient(za);frame=self.inv@self.P
        values=[];rows=[]
        for j in range(0,len(means),2):
            mag=float(np.linalg.norm(means[j:j+2]));rot=means[j:j+2]/max(mag,1e-15);stress=np.zeros_like(frame)
            for offset,r in enumerate(rot):
                k=j+offset
                stress+=r*((H[:,k]-means[k])[:,None,None]*frame*self.mass[:,None,None]
                    -self.energy_stress(self.primal_grad[:,:,0],gf[:,:,k])
                    -self.energy_stress(self.angle_grad,ga[:,:,k]))/area
            values.append(mag);rows.append(stress)
        return np.asarray(values),np.stack(rows)

    def record(self,eps=1e-6):
        J=np.stack((self.primal_grad[:,:,0],self.angle_grad),axis=1)
        det=np.linalg.det(J)
        lower_identity=float(self.lower[0,0]*self.angle_energy/TAU**2-1)
        return dict(nodes=self.nn,quadrature_points=self.n,stiffness_nonzeros=self.K.nnz,
            physical_annulus_area=float(self.mass.sum()),mixed=self.mixed_read(eps),
            boundary_energy=self.orthogonal_trace_read(),minimum_trial_jacobian=float(det.min()),
            nonpositive_trial_jacobians=int((det<=0).sum()),angular_dual_identity=lower_identity,
            true_continuous_metric_at_every_quadrature_point=True,
            no_piecewise_flat_physical_surface_substituted=True)

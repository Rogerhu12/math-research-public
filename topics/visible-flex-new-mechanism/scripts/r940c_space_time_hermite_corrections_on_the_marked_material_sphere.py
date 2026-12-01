"""C2 Cartesian corrections specified by spatial two-jets on the marked material sphere and periodic time."""
import numpy as np
from scipy.linalg import eigh
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import times,chain
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def tangent_frame(n):
    axis=np.eye(3)[int(np.argmin(abs(n)))]
    u=np.cross(n,axis);u/=np.linalg.norm(u)
    return np.stack((u,np.cross(n,u)))


def columns(S,centre,width):
    s,e=centre
    a=S@s;v=S@e[0]/width;w=S@e[1]/width
    b=(a.copy());b[:,0]-=1.
    k=chain(b/width**2,np.exp,np.exp,np.exp)
    return np.stack((k,times(k,v),times(k,w),times(k,times(v,v)-a),
                     times(k,times(v,w)),times(k,times(w,w)-a)),axis=-1)


def native_to_normal(S,centre,width):
    # Rows map the native (value, t, p, tt, tp, pp) jet to the scaled normal-coordinate jet.
    e=centre[1];T=S[1:3];H=S[3:];M=T@e.T
    A=np.linalg.inv(M);gamma=np.linalg.solve(T@T.T,T@H.T).T
    m=np.zeros((6,6));m[0,0]=1.;m[1:3,1:3]=width*A
    for r,(i,j) in enumerate(((0,0),(0,1),(1,1)),start=3):
        u,v=A[i],A[j]
        hh=width**2*np.array([u[0]*v[0],u[0]*v[1]+u[1]*v[0],u[1]*v[1]])
        m[r,3:]=hh;m[r,1:3]=-hh@gamma
    return m


class PeriodicHermite:
    @measured('R940C_genuine_positive_space_time_kernel_all_active_covariant_two_jets')
    def __init__(self,sites,phases,width,clock,fixed_initial=False):
        self.width=float(width);self.clock=float(clock);self.phases=np.asarray(phases);self.fixed_initial=bool(fixed_initial)
        self.centres=[(x[0],tangent_frame(x[0])) for x in sites]
        self.transform=np.stack([native_to_normal(S,c,self.width) for S,c in zip(sites,self.centres,strict=True)])
        n=len(sites);matrix=np.zeros((n,6,n,6))
        for j,c in enumerate(self.centres):
            clock_w=self.clock_weight(self.phases,j)
            matrix[:,:,j]=np.einsum('nij,njk->nik',self.transform,columns(sites,c,self.width))*clock_w[:,None,None]
        A=matrix.reshape(n*6,n*6)
        self.asymmetry=float(abs(A-A.T).max());self.matrix=(A+A.T)/2
        self.eigen,self.evec=eigh(self.matrix,check_finite=True)
        if self.asymmetry>1.e-7*max(1.,abs(A).max()):
            raise ArithmeticError('covariant source and target jets disagree on the marked kernel')
        if self.eigen[0]<-2.e-9*max(1.,self.eigen[-1]):
            raise ArithmeticError('the finite Hermite Gram lost positive semidefiniteness')

    def clock_weight(self,beta,j):
        beta=np.asarray(beta);a=self.phases[j]
        value=np.exp((np.cos(beta-a)-1.)/self.clock**2)
        if not self.fixed_initial:return value
        projected=value-np.exp((np.cos(beta)-1.)/self.clock**2)*np.exp((np.cos(a)-1.)/self.clock**2)
        return np.where(np.remainder(beta,2*np.pi)==0.,0.,projected)

    @measured('R940C_joint_three_coordinate_minimum_norm_interpolation_in_actual_time_and_round_space')
    def fit(self,desired,budget):
        b=np.einsum('nij,njk->nik',self.transform,desired).reshape(-1,3)
        if self.fixed_initial and np.any(desired[np.remainder(self.phases,2*np.pi)==0.]):
            raise ValueError('a fixed initial body received inconsistent physical jet requests')
        floor=max(2.e-10,2.e-9*self.eigen[-1]);w=np.maximum(self.eigen,floor)
        coef=self.evec@((self.evec.T@b)/w[:,None])
        norm2=float(np.sum(coef*(self.matrix@coef)))
        scale=min(1.,budget/max(np.sqrt(max(0.,norm2)),1.e-12))
        coef*=scale
        result=dict(exactly_fixed_initial_body=self.fixed_initial,spatial_width=self.width,periodic_time_width=self.clock,nominal_RKHS_norm_budget=budget,
            applied_scale=scale,norm_squared=float(scale**2*norm2),collocation_eigen_range=[float(self.eigen[0]),float(self.eigen[-1])],
            spectral_floor=floor,asymmetry=self.asymmetry,scaled_jet_residual=float(abs(self.matrix@coef-b*scale).max()),
            unscaled_request_residual=float(abs(self.matrix@coef-b).max()),exact_continuous_rolling_verified=False)
        return coef.reshape(len(self.centres),6,3),result

    @measured('R940C_position_only_evaluation_of_the_same_spacetime_kernel_at_the_initial_pooled_diameter_labels')
    def position(self,points,beta,coef):
        centres=np.stack([v[0] for v in self.centres])
        frames=np.stack([v[1] for v in self.centres])
        clock=np.array([self.clock_weight(beta,j) for j in range(len(centres))])
        co=coef*clock[:,None,None]
        live=np.flatnonzero(np.any(co,axis=(1,2)));out=np.zeros_like(points)
        if not len(live):return out
        centres=centres[live];frames=frames[live];co=co[live]
        both=np.any(co[:,1:]);block=max(64,min(8192,520000//len(live)))
        for start in range(0,len(points),block):
            p=points[start:start+block];a=p@centres.T;k=np.exp((a-1.)/self.width**2)
            response=k@co[:,0]
            if both:
                v=p@frames[:,0].T/self.width;w=p@frames[:,1].T/self.width
                for j,f in enumerate((v,w,v*v-a,v*w,w*w-a),start=1):
                    if np.any(co[:,j]):response+=(k*f)@co[:,j]
            out[start:start+len(p)]=response
        return out

    def several(self,S,beta,coef):
        # Sharing each actual source two-jet across all coefficient directions changes only the contraction order.
        m=len(coef);out=np.zeros((*S.shape,m))
        for j,centre in enumerate(self.centres):
            w=self.clock_weight(beta,j)
            if w and np.any(coef[:,j]):
                out+=w*np.einsum('nsb,mbc->nscm',columns(S,centre,self.width),coef[:,j],optimize=True)
        return out

    def value(self,S,beta,coef):
        out=np.zeros_like(S)
        for j,(c,z) in enumerate(zip(self.centres,coef,strict=True)):
            t=self.clock_weight(beta,j)
            if np.any(z):out+=t*(columns(S,c,self.width)@z)
        return out


class StrongReturn:
    def __init__(self,old,mer,anchor,q):
        from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import Strong
        self.prev=old
        for k in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,k,getattr(old,k))
        self.model=Strong(old,mer,anchor) if q is not None else None
        self.q=None if q is None else self.model.parts(q)
    def shift(self,idx,j):return self.prev.shift(idx,j)
    def target(self,idx,j,new):return self.prev.target(idx,j,new)
    def current(self,idx,j):
        if self.q is None:return self.prev.current(idx,j)
        return self.model.value(self.q,idx,j,False)


class Correction:
    def __init__(self,old,mer):
        self.old=old
        for k in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,k,getattr(old,k))
        self.sphere=chart(mer,self.names,self.material)
        self.kernel=None;self.coef=None;self.cache={};self.delta_cache={}
        self.cache_limit=max(2,min(32,(260*1024**2)//max(1,self.n*6*3*8)))
        self.parent_table=None;self.correction_table=None;self.kernel_comparisons=[]
        self.parent_phases={};self.correction_phases={}
    @staticmethod
    def _table(count,n):
        from tempfile import TemporaryFile
        # Only the open file object owns this disposable run-local data. No external cache identity is assumed.
        f=TemporaryFile();z=np.memmap(f,dtype=np.float64,mode='w+',shape=(count,n,6,3))
        return f,z
    @staticmethod
    def _close(table):
        if table is not None:
            f,z=table
            del z
            f.close()
    def prepare_parent(self,steps):
        jj=tuple(range(0,self.angles,self.angles//steps))
        if set(jj)==set(self.parent_phases):return
        self._close(self.parent_table);self.parent_table=self._table(len(jj),self.n)
        self.parent_phases={}
        full=np.arange(self.n)
        for i,j in enumerate(jj):
            Y=self.base(full,j)
            self.parent_table[1][i]=Y
            self.parent_phases[j]=i
        self.cache.clear()
    @measured('R940C_separable_periodic_time_and_true_sphere_Hermite_six_for_all_requested_real_phases')
    def prepare_correction(self,steps):
        if self.kernel is None:return
        if getattr(self.kernel,'finite_composition',False):return
        if hasattr(self.kernel,'physical_delta'):
            if self.coef[1]:
                if not hasattr(self,'repair_grid'):
                    self.repair_grid=object.__new__(Correction)
                    aux=self.repair_grid
                    aux.angles=self.angles;aux.n=self.n;aux.sphere=self.sphere
                    aux.kernel=aux.coef=None;aux.parent_table=aux.correction_table=None
                    aux.parent_phases={};aux.correction_phases={}
                    aux.cache={};aux.delta_cache={};aux.kernel_comparisons=[]
                aux=self.repair_grid
                if aux.kernel is not self.kernel.repair or aux.coef is not self.kernel.recovery:
                    aux.set(self.kernel.repair,self.kernel.recovery)
                aux.prepare_correction(steps)
            return
        jj=tuple(range(0,self.angles,self.angles//steps))
        if set(jj)==set(self.correction_phases):return
        self._close(self.correction_table);self.correction_table=self._table(len(jj),self.n)
        self.correction_phases={j:i for i,j in enumerate(jj)}
        beta=2*np.pi*np.asarray(jj)/self.angles
        live=[i for i,z in enumerate(self.coef) if np.any(z)]
        if not live:
            self.correction_table[1][:]=0.;return
        W=np.column_stack([self.kernel.clock_weight(beta,i) for i in live])
        for a in range(0,self.n,1024):
            b=min(self.n,a+1024)
            S=self.sphere[a:b]
            def response(i):
                if not np.any(self.coef[i,1:]):
                    arg=S@self.kernel.centres[i][0];arg[:,0]-=1.
                    k=chain(arg/self.kernel.width**2,np.exp,np.exp,np.exp)
                    return k[:,:,None]*self.coef[i,0][None,None,:]
                return columns(S,self.kernel.centres[i],self.kernel.width)@self.coef[i]
            v=np.stack([response(i) for i in live])
            self.correction_table[1][:,a:b]=(W@v.reshape(len(live),-1)).reshape(len(jj),b-a,6,3)
        sites=np.unique(np.array([0,self.n//2,self.n-1],int))
        error=0.
        for j in (jj[0],jj[len(jj)//2],jj[-1]):
            direct=self.kernel.value(self.sphere[sites],2*np.pi*j/self.angles,self.coef)
            stored=self.correction_table[1][self.correction_phases[j],sites]
            relative=np.max(abs(stored-direct)/(1.+abs(direct)))
            if not np.isfinite(relative) or relative>4.e-10:raise ArithmeticError('batched periodic kernel does not reproduce the original spatial two-jet')
            error=max(error,float(relative))
        self.kernel_comparisons.append(dict(label_indices=sites,phase_indices=[jj[0],jj[len(jj)//2],jj[-1]],relative_error=error))
    def discard_tables(self):
        if hasattr(self,'repair_grid'):
            self.repair_grid.discard_tables()
            del self.repair_grid
        self._close(self.correction_table);self._close(self.parent_table)
        self.parent_table=self.correction_table=None
        self.parent_phases={};self.correction_phases={};self.cache.clear();self.delta_cache.clear()
    def shift(self,idx,j):return self.old.shift(idx,j)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def parts(self,q):return float(q[0])
    def set(self,kernel,coef):
        self.kernel=kernel;self.coef=coef;self.delta_cache.clear()
        self._close(self.correction_table);self.correction_table=None;self.correction_phases={}
    def base(self,idx,j):
        if j in self.parent_phases:
            table=self.parent_table[1][self.parent_phases[j]]
            if len(idx)==self.n and np.array_equal(idx,np.arange(self.n)):return table
            return table[idx]
        # Reuse only exactly the same full parent field at the same material and phase.
        if len(idx)==self.n and np.array_equal(idx,np.arange(self.n)):
            if j not in self.cache:
                if len(self.cache)>=self.cache_limit:self.cache.pop(next(iter(self.cache)))
                self.cache[j]=self.old.current(idx,j)
            return self.cache[j]
        return self.old.current(idx,j)
    def delta_at(self,kernel,coef,idx,j,parent=None):
        if hasattr(kernel,'physical_delta'):return kernel.physical_delta(self,idx,j,coef,parent)
        return kernel.value(self.sphere[self.shift(idx,j)],2*np.pi*j/self.angles,coef)

    def value(self,gain,idx,j,new):
        y=self.base(idx,j)
        if gain==0. or (self.kernel.fixed_initial and j%self.angles==0):return y
        if hasattr(self.kernel,'physical_delta'):
            return y+gain*self.kernel.physical_delta(self,idx,j,self.coef,y)
        ids=self.shift(idx,j);beta=2*np.pi*j/self.angles
        if j in self.correction_phases:
            z=self.correction_table[1][self.correction_phases[j],ids]
            return y+gain*z
        full=len(idx)==self.n and np.array_equal(idx,np.arange(self.n))
        if full and j in self.delta_cache:z=self.delta_cache[j]
        else:
            z=self.kernel.value(self.sphere[ids],beta,self.coef)
            if full:
                if len(self.delta_cache)>=self.cache_limit:self.delta_cache.pop(next(iter(self.delta_cache)))
                self.delta_cache[j]=z
        return y+gain*z

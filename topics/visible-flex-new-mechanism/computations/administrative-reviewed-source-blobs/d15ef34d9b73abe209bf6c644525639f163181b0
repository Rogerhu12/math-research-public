"""Couple the simple time-pole Gram residues of an integrated physical position on a fixed material sphere."""
import numpy as np
from r940b_two_reflected_material_sheets_and_finite_updates_of_transverse_time_profiles import mixed_lower_bound
from r940b_unrestricted_endpoint_cross_covariance_and_both_rigid_parities_in_the_spatial_cost_ellipsoid import Quadratic
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit_null(normal):
    n=np.asarray(normal,float);n=n/np.linalg.norm(n)
    e=np.eye(3)[np.argmin(abs(n))];e-=n*(e@n);e/=np.linalg.norm(e)
    return (e+1j*np.cross(n,e))/np.sqrt(2.)


def best_line(coeff):
    """Uniform mean on [-1,1] of a polynomial vector tensor times its Hermitian transpose."""
    k=np.arange(len(coeff));power=k[:,None]+k[None,:]
    moments=np.where(power%2==0,1./(1+power),0.)
    M=coeff.T@moments@coeff.conj()
    A=M.real;v=M.imag[[2,0,1],[1,2,0]]
    # Shift to a positive objective matrix. Every ball maximizer then lies on the unit sphere.
    B=(np.linalg.eigvalsh(A)[-1]+1.)*np.eye(3)-A
    _,points=Quadratic(B,v,0.).maximize(1.)
    e=unit_null(points[0]);full=float(np.trace(A));caught=float(np.vdot(e,M@e).real)
    return e,dict(total=full,projected=caught,fitted_direction_real=e.real,fitted_direction_imag=e.imag)


def spinor(e):
    left=(e[0]-1j*e[1])/2.;right=-(e[0]+1j*e[1])/2.
    if abs(left)>=abs(right):
        a=np.sqrt(left);b=e[2]/(2*a)
    else:
        b=np.sqrt(right);a=e[2]/(2*b)
    return np.array((a,b))


def null_data(full,kind):
    J,degrees,_=full.shape
    power=np.arange(degrees)
    E=np.zeros((J,degrees,3),complex);info=[]
    for j,q in enumerate(full):
        e,r=best_line(q);info.append(r)
        if kind=='constant':
            E[j,0]=e
            continue
        if degrees!=3:raise ValueError('the quadratic spinor profile requires three powers')
        xs=np.array((-1.,0.,1.));samples=[]
        for x in xs:
            target=(x**power)@q
            k,_=best_line(target[None,:])
            phase=np.vdot(k,target)
            if abs(phase)>0.:k*=phase/abs(phase)
            w=spinor(k)
            if samples and np.vdot(samples[-1],w).real<0.:w=-w
            samples.append(w)
        ab=np.linalg.lstsq(np.column_stack((np.ones(3),xs)),np.array(samples),rcond=None)[0]
        a=ab[:,0];b=ab[:,1]
        E[j,:,0]=np.convolve(a,a)-np.convolve(b,b)
        E[j,:,1]=1j*(np.convolve(a,a)+np.convolve(b,b))
        E[j,:,2]=2*np.convolve(a,b)
    return E,info


def coefficient_frame(E,kind,active):
    """Map independent real scalar coefficients into complex material vector polynomials."""
    J,n,_=E.shape
    V=[];ids=[]
    for j in active:
        for k in range(n if kind=='constant' else 1):
            for phase in (1.,1j):
                row=np.zeros_like(E);row[j,k:]=phase*E[j,:n-k];V.append(row);ids.append(j)
    if not V:raise ValueError('no active material pole')
    return np.stack(V,axis=-1),np.array(ids)


def pack(q):
    J,n=q.shape[:2]
    return np.stack((q.real,q.imag),axis=2).reshape(2*J*n,*q.shape[2:])


class Residues:
    def __init__(self,shared,X,S,metric,weights):
        self.shared=shared;self.X=X
        self.rho=shared.poles.field(S)
        source=np.asarray(metric,float)
        self.L=np.linalg.cholesky(source)
        self.T=np.linalg.solve(self.L,X[:,1:3])
        self.dr=np.linalg.solve(self.L,self.rho[:,1:3])
        self.u=self.rho[:,0];self.J=self.u.shape[1]
        self.normdr=np.linalg.norm(self.dr,axis=1)
        self.base=self.T@self.T.swapaxes(1,2)-np.eye(2)
        self.w=np.asarray(weights,float).reshape(-1)
        if len(X)!=len(self.w) or np.any(self.w<=0.) or not np.isfinite(self.w).all():
            raise ValueError('one finite positive weight for each original material point')
        self.w=np.sqrt(self.w/self.w.sum())
        xi=(self.u-shared.poles.mid)/shared.poles.width
        self.v=xi[:,:,None]**np.arange(1+shared.poles.degree)

    def regular(self,fields,j):
        # fields n-by-J-by-3-by-k; all columns share the same native material differentials.
        u=self.u
        regular=2*fields.imag/u[:,:,None,None]
        regular=regular+fields.conj()/(1j*(u[:,j,None]+u))[:,:,None,None]
        other=np.arange(self.J)!=j
        regular[:,other]+=fields[:,other]/(1j*(u[:,j,None]-u[:,other]))[:,:,None,None]
        return np.einsum('nij,njck->nick',self.dr,regular,optimize=True)

    def linear(self,frame,E,active):
        fields=self.shared.D*np.einsum('njd,jdck->njck',self.v,frame,optimize=True)
        e=np.einsum('njd,jdc->njc',self.v,E,optimize=True)
        rhs=[];rows=[]
        for j in active:
            # The inactive scalar gain or a stationary material covector makes the
            # actual residue vanish. Multiplying the equation by |d rho| retains that zero.
            scale=self.w*self.normdr[:,j]/self.u[:,j]
            b=np.einsum('nc,nic->ni',e[:,j],self.T)*scale[:,None]
            a=np.einsum('nc,nick->nik',e[:,j],self.regular(fields,j))*scale[:,None,None]
            rhs.extend((b.real.ravel(),b.imag.ravel()))
            rows.extend((a.real.reshape(-1,a.shape[-1]),a.imag.reshape(-1,a.shape[-1])))
        return np.concatenate(rows),np.concatenate(rhs)

    def check(self,co,times):
        fields=self.shared.D*np.einsum('njd,jdc->njc',self.v,co,optimize=True)
        bound=np.max(abs(np.linalg.eigvalsh(self.base)),axis=1)
        simple=[];double=[]
        for j in range(self.J):
            l=fields[:,j];regular=self.T+self.regular(fields[:,:,:,None],j)[:,:,:,0]
            b=np.einsum('nc,nic->ni',l,regular)
            double.append(np.einsum('nc,nc->n',l,l))
            dr=self.dr[:,:,j];simple.append(dr[:,:,None]*b[:,None,:]+b[:,:,None]*dr[:,None,:])
            bound+=4*self.normdr[:,j]*np.linalg.norm(b,axis=1)/self.u[:,j]
            bound+=4*abs(double[-1])*(self.normdr[:,j]/self.u[:,j])**2
        identity=0.;observed=0.;p=self.shared.poles
        for s in times:
            six=self.X+self.shared.D*(p.at_parameter(self.rho,float(s))@pack(co))
            tan=np.linalg.solve(self.L,six[:,1:3])
            gram=tan@tan.swapaxes(1,2)-np.eye(2)
            pred=self.base.copy()
            for j in range(self.J):
                u=self.u[:,j];K=s/(u*(u+1j*s))
                change=K*(K+2j/u)
                d=self.dr[:,:,j]
                pred+=2*(K[:,None,None]*simple[j]+(change*double[j])[:,None,None]*d[:,:,None]*d[:,None,:]).real
            identity=max(identity,float(np.max(abs(pred-gram))))
            observed=max(observed,float(np.max(abs(np.linalg.eigvalsh(gram)))))
        return dict(mixed_residue_interval=mixed_lower_bound(self,fields),sampled_fixed_metric_start=float(np.max(abs(np.linalg.eigvalsh(self.base)))),
                sampled_material_all_real_parameter_algebraic_majorant_float=float(bound.max()),
                majorant_point=int(np.argmax(bound)),true_six_sampled_metric=observed,
                direct_gram_partial_fraction_identity_error=identity,
                largest_floating_double_residue=float(np.max(abs(np.asarray(double)))),
                continuous_material_or_outward_bound=False)


def fit_regular_lines(r,reference,active,scalar_degrees):
    """For each layer remove its own residue and solve its weighted simple-pole equation in both unknown factors."""
    full=r.shared.D*np.einsum('njd,jdc->njc',r.v,reference,optimize=True)
    E=np.zeros_like(reference);report=[]
    for j in active:
        other=full.copy();other[:,j]=0.
        C=r.T+r.regular(other[:,:,:,None],j)[:,:,:,0]
        w=r.w*r.normdr[:,j]/r.u[:,j]
        C=(w[:,None,None]*C).reshape(-1,3)
        covector=r.dr[:,:,j]/(2*r.u[:,j,None])
        V=(w[:,None,None]*covector[:,:,None]*r.v[:,j,None,:scalar_degrees]).reshape(-1,scalar_degrees)
        U,s,Vt=np.linalg.svd(V,full_matrices=False)
        rank=int(np.sum(s>np.finfo(float).eps*max(V.shape)*s[0])) if len(s) and s[0]>0. else 0
        resid=C-U[:,:rank]@(U[:,:rank].T@C)
        M=resid.conj().T@resid
        A=M.real;v=M.imag[[2,0,1],[1,2,0]]
        B=A+(1.+max(0.,-np.linalg.eigvalsh(A)[0]))*np.eye(3)
        _,directions=Quadratic(B,-v,0.).maximize(1.)
        e=unit_null(directions[0]);E[j,0]=e
        a=(1j*(Vt[:rank].T@((U[:,:rank].T@(C@e))/s[:rank]))).conj() if rank else np.zeros(scalar_degrees,complex)
        check=C@e+1j*V@a.conj()
        report.append(dict(layer=int(j),range_rank=rank,singular_values=s,
                           largest_discarded=float(s[rank]) if rank<len(s) else 0.,
                           profiled_weighted_rms=float(np.linalg.norm(check)),
                           layer_equation_with_other_profiles=float(np.linalg.norm(C@e)),
                           eliminated_physical_amplitude_real=a.real,eliminated_physical_amplitude_imag=a.imag))
    return E,report


@measured('R940B1_complete_null_profile_positions_from_coupled_simple_time_residues_and_two_moving_endpoint_targets')
def candidates(shared,X,S,metric,targets,spatial_weights=None):
    """X is the actual time-independent start six; targets contain (physical t, full target positions, weight)."""
    w=np.ones(len(X)) if spatial_weights is None else np.asarray(spatial_weights,float)
    r=Residues(shared,X,S,metric,w);J=r.J;d=1+shared.poles.degree
    designs=[];wanted=[]
    for t,y,importance in targets:
        if not importance>0.:raise ValueError('positive keyframe weight required')
        K=shared.poles.at_time(r.rho,t)[:,0]
        s=r.w*np.sqrt(importance)
        designs.append(K*s[:,None])
        # All profile coefficients below are dimensionless. Actual vector profiles are D times these coefficients.
        wanted.append((np.asarray(y)-X[:,0])*(s/shared.D)[:,None])
    design=np.concatenate(designs);y=np.concatenate(wanted)
    ridge=1.e-7*np.linalg.norm(design,ord=2)
    raw=np.linalg.lstsq(np.vstack((design,ridge*np.eye(design.shape[1]))),
                 np.vstack((y,np.zeros((design.shape[1],3)))),rcond=None)[0].reshape(J,d,2,3)
    full=raw[:,:,0]+1j*raw[:,:,1]
    D=shared.D;rules={};offers=[];allj=np.arange(J)
    for kind in ('constant','affine_spinor'):
        E,desc=null_data(full,kind);rules[kind]=desc
        captured=np.array([row['projected'] for row in desc])
        # The full set and the strongest half solve different active residue systems.
        for active in (allj,np.sort(np.argsort(-captured)[:max(1,(J+1)//2)])):
            frame,_=coefficient_frame(E,kind,active)
            M=pack(frame);position=np.einsum('nk,kca->nca',design,M).reshape(-1,M.shape[-1])
            rows,b=r.linear(frame,E,active)
            posnorm=max(np.linalg.norm(position,ord='fro'),1.e-15)
            regnorm=max(np.linalg.norm(rows,ord='fro'),1.e-15)
            for penalty in (.03,.3,3.,30.):
                weight=penalty*posnorm/regnorm
                A=np.vstack((position,weight*rows,ridge*M.reshape(-1,M.shape[-1])))
                rhs=np.r_[y.ravel(),-weight*b,np.zeros(M.shape[0]*3)]
                z=np.linalg.lstsq(A,rhs,rcond=None)[0]
                coeff=np.einsum('jdck,k->jdc',frame,z)
                co=np.zeros((shared.count,3));co[shared.original.count:]=pack(coeff)
                tag=kind+'_active_'+'_'.join(map(str,active))+'_weight_'+str(penalty)
                report=r.check(coeff,(0.,.21,.73,shared.poles.rate))
                report.update(active_poles=active.tolist(),penalty=penalty,
                    weighted_position_rms_over_D=float(np.linalg.norm(position@z-y.ravel())),
                    weighted_simple_equations=float(np.linalg.norm(rows@z+b)),
                    actual_physical_profile_norm=float(D*np.linalg.norm(coeff)))
                offers.append((tag,co,report))
    chosen=min(offers,key=lambda x:x[2]['weighted_position_rms_over_D']+.15*x[2]['true_six_sampled_metric'])
    prior=chosen[1][shared.original.count:].reshape(J,d,2,3)
    prior=prior[:,:,0]+1j*prior[:,:,1]
    for sweep in range(2):
        E,model=fit_regular_lines(r,prior,allj,d);rules['regular_layer_'+str(sweep)]=model
        frame,_=coefficient_frame(E,'constant',allj)
        M=pack(frame);pos=np.einsum('nk,kca->nca',design,M).reshape(-1,M.shape[-1])
        rows,b=r.linear(frame,E,allj);penalty=np.linalg.norm(pos,ord='fro')/max(1.e-15,np.linalg.norm(rows,ord='fro'))
        updated=[]
        for weight in (.1,1.,10.):
            ratio=weight*penalty
            rhs=np.r_[y.ravel(),-ratio*b,np.zeros(M.shape[0]*3)]
            z=np.linalg.lstsq(np.vstack((pos,ratio*rows,ridge*M.reshape(-1,M.shape[-1]))),rhs,rcond=None)[0]
            coeff=np.einsum('jdck,k->jdc',frame,z);co=np.zeros((shared.count,3))
            co[shared.original.count:]=pack(coeff)
            report=r.check(coeff,(0.,.21,.73,shared.poles.rate))
            report.update(weighted_position_rms_over_D=float(np.linalg.norm(pos@z-y.ravel())),
                          weighted_simple_equations=float(np.linalg.norm(rows@z+b)),weight=weight,sweep=sweep)
            offers.append(('projected_regular_layers_'+str(sweep)+'_'+str(weight),co,report))
            updated.append((report['weighted_position_rms_over_D']+.15*report['true_six_sampled_metric'],coeff))
        prior=min(updated,key=lambda o:o[0])[1]
    return offers,rules

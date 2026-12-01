"""Optimize the true change of the complete-label weighted variance in a positive spatial cost at fixed cross covariance."""
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq
from scipy.special import logsumexp
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def centered(A,w):
    return A-np.einsum('n,n...->...',w,A)[None]


def squared_parities(x,y,w):
    C=x.T@(w[:,None]*y)
    u,s,vt=np.linalg.svd(C)
    trace=float(w@np.sum(x*x+y*y,axis=1))
    sign=1 if np.linalg.det(u@vt)>=0. else -1
    scores=[]
    for parity in (-1,1):
        Q=u@np.diag([1.,1.,float(sign*parity)])@vt
        # Square the residual directly; subtraction of the nuclear norm loses the near-aligned component.
        scores.append(float(w@np.sum((x@Q-y)**2,axis=1)))
    return np.asarray(scores),C


class Packet:
    @measured('R940B1_cost_orthogonal_full_endpoint_covariance_kernel_and_all_weighted_spatial_variance_directions')
    def __init__(self,x,D,w,H):
        w=np.asarray(w,float)
        if np.any(w<=0.) or not np.isfinite(w).all() or not w.sum()>0:raise ValueError('positive finite label weights required')
        self.w=w/w.sum();self.x=centered(x,self.w);self.D=centered(D,self.w)
        self.H=(H+H.T)/2
        if self.D.shape[:2]!=self.x.shape or self.D.shape[2]!=len(H):raise ValueError('endpoint field shape mismatch')
        self.R=cholesky(self.H,lower=False)
        C=np.einsum('n,ni,njk->ijk',self.w,self.x,self.D).reshape(9,-1)
        white=solve_triangular(self.R.T,C.T,lower=True).T
        cov_U,sing,Vt=np.linalg.svd(white,full_matrices=True)
        tol=(sing[0] if len(sing) else 0.)*max(white.shape)*np.finfo(float).eps
        rank=int(np.sum(sing>tol));self.rank=rank;self.margin=tol;self.sing=sing
        self.P=solve_triangular(self.R,Vt[:rank].T,lower=False)
        self.cov_U=cov_U[:,:rank];self.cov_sigma=sing[:rank]
        self.L=solve_triangular(self.R,Vt[rank:].T,lower=False)
        M=np.einsum('n,nij,jk->nik',np.sqrt(self.w),self.D,self.L).reshape(3*len(w),self.L.shape[1])
        self.U,self.s,self.Vt=np.linalg.svd(M,full_matrices=False)
        self.mu=self.s**2;self.C=C

    def transfer(self,delta):
        want=np.asarray(delta,float).reshape(-1)
        # Project an arbitrary requested change into the represented covariance range.
        p=(self.cov_U.T@want)/self.cov_sigma
        q=self.P@p;actual=self.C@q
        return q,dict(desired_covariance_change=want,actual_covariance_change=actual,
                      transfer_range_residual=float(np.linalg.norm(actual-want)),
                      minimum_transfer_cost=float(p@p),true_transfer_cost=float(np.linalg.norm(self.R@q)**2))

    @measured('R940B1_whole_O3_minimum_cost_material_variance_change_and_recomputed_both_parity_residuals')
    def proposals(self,y,length):
        y=centered(y,self.w);base,C0=squared_parities(self.x,y,self.w)
        wanted=length*length-min(base)
        info=dict(minimum_requested_length=float(length),initial_weighted_squared_by_parity=base,
                  eliminated_covariance_rank=self.rank,numerical_rank_threshold=self.margin,covariance_singular_values=self.sing,
                  working_kernel_dimension=self.L.shape[1],largest_whitened_response=float(self.s[0]) if len(self.s) else 0.)
        if wanted<=0:
            return [('already_attained',np.zeros(len(self.H)))],info
        if not len(self.mu) or self.mu[0]==0.:
            return [],dict(**info,status='no represented positive weighted variance direction')
        weighted=(np.sqrt(self.w)[:,None]*y).ravel()
        b=self.s*(self.U.T@weighted);mu=self.mu;top=mu[0];gap=top-mu
        active=b!=0.;leading=(gap==0)
        hard=False;solutions=[]
        if not np.any(b[leading]):
            z=np.zeros(len(mu));z[~leading]=b[~leading]/gap[~leading]
            value=float(2.*(b@z)+mu@(z*z))
            if value<=wanted:
                hard=True
                off=float(np.sqrt(max(0.,(wanted-value)/top)))
                i=int(np.flatnonzero(leading)[0])
                for sign in ((1.,-1.) if off else (1.,)):
                    e=z.copy();e[i]=sign*off;solutions.append(('top_eigenspace_'+str(sign),e))
        if not hard:
            vb=b[active];vm=mu[active];vg=gap[active]
            if not len(vb):raise ArithmeticError('empty secular forcing outside the top-eigenspace case')
            def eq(logdelta):
                logden=np.logaddexp(np.log(np.maximum(vg,np.finfo(float).tiny)),logdelta)
                # A true zero spectral gap must stay zero before addition of delta.
                logden=np.where(vg==0.,logdelta,logden)
                first=np.log(2.)+2.*np.log(abs(vb))-logden
                second=np.log(vm)+2.*np.log(abs(vb))-2.*logden
                return float(logsumexp(np.logaddexp(first,second))-np.log(wanted))
            high=float(np.log(max(1.,top,np.linalg.norm(vb))))
            while eq(high)>0.:high+=10.
            low=high-32.
            while eq(low)<0. and low>-740.:low-=32.
            if eq(low)<0.:return [],dict(**info,status='positive secular gap below the represented scale')
            root=brentq(eq,low,high,xtol=2.e-13,rtol=2.e-14)
            off=np.exp(root)
            if not off>0.:return [],dict(**info,status='secular root underflow')
            v=np.zeros(len(mu));v[active]=vb/(vg+off)
            solutions=[('secular',v)]
        results=[];reports=[]
        for name,v in solutions:
            q=self.L@(self.Vt.T@v)
            change=np.einsum('nij,j->ni',self.D,q)
            actual,C1=squared_parities(self.x,y+change,self.w)
            drift=float(np.max(abs(C1-C0)));cost=float(np.linalg.norm(self.R@q)**2)
            reports.append(dict(name=name,both_actual_weighted_squared=actual,true_physical_quadratic_cost=cost,
                cross_covariance_drift=drift,actual_minus_requested_squared=float(min(actual)-length**2),
                two_variance_increment_difference=float(np.ptp(actual-base))))
            if np.isfinite(q).all() and np.isfinite(actual).all():results.append((name,q))
        return results,dict(**info,status='finite_solutions_measured',solutions=reports)

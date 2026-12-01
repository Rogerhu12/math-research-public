"""All covariance directions of a real weighted two-end material packet, integrated with an unrestricted spatial cost."""
import numpy as np
from scipy.linalg import cholesky,solve_triangular
from scipy.optimize import brentq
from r940b_minimum_spatial_cost_for_labelled_motion_at_constant_endpoint_cross_covariance import centered,squared_parities
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def factor(C,epsilon):
    u,s,_=np.linalg.svd(C,full_matrices=False)
    return (u*(s+epsilon))@u.T


class Quadratic:
    def __init__(self,A,b,constant):
        self.e,self.V=np.linalg.eigh((A+A.T)/2)
        self.b=self.V.T@b
        self.l=float(constant)
        top=max(0.,float(self.e[-1]))
        self.gap=top-self.e
        self.top=top

    def maximize(self,radius):
        e,b,gap,top=self.e,self.b,self.gap,self.top
        if radius==0.:return self.l,[np.zeros_like(b)]
        lead=gap==0.
        if not np.any(b[lead]):
            z=np.divide(b,gap,out=np.zeros_like(b),where=gap>0.)
            if np.linalg.norm(z)<=radius:
                if top>0.:
                    h=np.sqrt(max(0.,radius**2-z@z));i=int(np.flatnonzero(lead)[0])
                    vs=[]
                    for sign in (-1.,1.):
                        q=z.copy();q[i]=sign*h;vs.append(q)
                else:vs=[z]
                q=vs[0];return float(self.l+2*b@q+e@(q*q)),[self.V@v for v in vs]
        active=b!=0.
        if not np.any(active):return self.l,[np.zeros_like(b)]
        g=gap[active];bb=b[active]
        # Use log(delta), including the exact multiplicity of the top eigenvalue. The secular norm
        # is evaluated with hypot-like rescaling to keep a tiny component of b along the top axis.
        logb=np.log(abs(bb));logg=np.full_like(g,-np.inf);np.log(g,out=logg,where=g>0.)
        def norm_res(logdelta):
            v=logb-np.logaddexp(logg,logdelta);m=float(v.max())
            return m+.5*np.log(np.exp(2*(v-m)).sum())-np.log(radius)
        a=float(np.min(logb)-np.log(radius)-6.) if np.any(g==0.) else -740.
        bnd=float(np.max(logb)-np.log(radius)+np.log(max(2,len(bb)))+4.)
        while norm_res(a)<0. and a>-1450.:a-=32.
        while norm_res(bnd)>0.:bnd+=32.
        if norm_res(a)<0.:raise ArithmeticError('quadratic norm root below represented scale')
        ld=brentq(norm_res,a,bnd,xtol=1.e-12,rtol=4.e-15)
        z=np.zeros_like(b);z[active]=np.sign(bb)*np.exp(logb-np.logaddexp(logg,ld))
        return float(self.l+2*b@z+e@(z*z)),[self.V@z]


class FullPacket:
    def __init__(self,x,y,J,w,R,D):
        self.w=w=np.asarray(w,float)/np.sum(w);self.x=x=centered(x,w);self.y=y=centered(y,w)
        J=centered(J,w);self.J=J;self.R=R;self.D=D
        self.A=solve_triangular(R.T,J.reshape(-1,J.shape[2]).T,lower=True).T.reshape(J.shape)
        self.dC=np.einsum('i,ij,ilk->jlk',w,x,self.A)
        self.C=x.T@(w[:,None]*y)
        U=(np.sqrt(w)[:,None,None]*self.A).reshape(-1,J.shape[2])
        self.G=U.T@U;self.g=np.einsum('i,ij,ijk->k',w,y,self.A)
        self.mass=float(w@np.sum(x*x+y*y,axis=1))

    def bound(self,P):
        n=self.J.shape[-1]
        L=cholesky(P,lower=True)
        E=solve_triangular(L,self.dC.reshape(3,-1),lower=True).reshape(9,n)
        c=solve_triangular(L,self.C,lower=True).ravel()
        return Quadratic(self.G-E.T@E,self.g-E.T@c,self.mass-np.trace(P)-c@c)

    def propose(self,P,ratio,rmax):
        q=self.bound(P);wanted=(ratio*self.D)**2
        if q.l>=wanted:return [],dict(status='weighted bound already attained',q0=q.l)
        value,points=q.maximize(rmax);r=rmax
        if value>wanted:
            r=brentq(lambda s:q.maximize(float(s))[0]-wanted,0.,rmax,xtol=1.e-10)
            value,points=q.maximize(r)
        sol=[];report=[]
        for uv in points:
            coeff=solve_triangular(self.R,uv,lower=False)
            dy=self.J@coeff;actual,C=squared_parities(self.x,self.y+dy,self.w)
            gram=self.C+self.dC@uv
            U,s,_=np.linalg.svd(C,full_matrices=False);Q=(U*s)@U.T
            defect=P-Q;loss=float(np.trace(defect@np.linalg.solve(P,defect)))
            report.append(dict(physical_energy=float((self.R@coeff)@(self.R@coeff)),radius=r,
                requested=ratio,quadratic_lower=value,both_actual_weighted_squared=actual,
                covariance_change=float(np.linalg.norm(C-self.C)),native_covariance_discrepancy=float(np.linalg.norm(gram-C)),
                trace_defect_identity_discrepancy=float(abs(min(actual)-value-loss))))
            sol.append(coeff)
        return sol,dict(status='finite extremizers',solutions=report)


@measured('R940B1_free_all_nine_covariance_entries_in_the_actual_physical_cost_ellipsoid_and_measure_both_rigid_parities')
def proposals(H,q,x,y,other,k,groups,D):
    n=k.shape[1]
    R=cholesky((H+H.T)/2,lower=False)
    J=(k[:,None,:,None]*np.eye(3)[None,:,None,:]).reshape(len(x),3,3*n)
    reg=registration(x,y,18);w=np.zeros(len(x))
    for component in reg['components']:
        w[np.asarray(component['indices'],int)]+=.5*np.asarray(component['weights'])
    active=np.flatnonzero(w>0.);idx=np.unique(np.concatenate(groups))
    menus=[('whole',np.arange(len(x)),np.ones(len(x))),('two_caps',idx,np.ones(len(idx)))]
    if len(active):menus.append(('both_parities',active,w[active]))
    result=[('unrestricted',q)];report=[];repair=float(np.linalg.norm(R@q))
    # Radius is measured in the regularized physical cost defined on these exact first and second jets.
    rmax=max(.018,min(.85,2.5*repair+.065));epsilon=2.e-5*D**2
    for name,ids,w in menus:
        w=np.asarray(w,float);w/=w.sum()
        for cname,advance in [('parent',0.*q),('metric',q)]:
            target=y[ids]+J[ids]@advance
            pack=FullPacket(x[ids],target,J[ids],w,R,D)
            cw=pack.x.T@(w[:,None]*centered(other[ids],w))
            current=pack.C;Ps=[('current',factor(current,epsilon)),('wide',factor(cw,epsilon))]
            for pn,P in Ps:
                for ratio in ((.112,.302) if pn=='current' else (.302,)):
                    rows,log=pack.propose(P,ratio,rmax)
                    report.append(dict(group=name,ids=ids,weights=w,seed=cname,upper=pn,P=P,epsilon=epsilon,
                        requested_ratio=ratio,physical_cost_radius=rmax,solve=log))
                    for j,step in enumerate(rows):
                        if np.any(step):result.append((f'{name}_{cname}_{pn}_{ratio:g}_{j}',advance+step))
    return result,report


@measured('R940B1_simultaneous_fit_of_two_actual_wide_keyframes_to_the_integrable_material_poles_and_free_Cartesian_positions')
def fit_two_positions(H,repair,samples,groups,D):
    # A global pose is fitted to the target separately for each right hand side only.
    # Every trial still uses one analytically defined spatial field throughout time.
    count=H.shape[0]//3;M=np.zeros((count,count));rhs=np.zeros((count,3));history=[]
    for t,stable,other,K in samples:
        if not (stable.shape==other.shape==(len(K),3)):raise ValueError('mismatched original material keyframes')
        w=np.full(len(stable),.5/len(stable))
        for ids in groups:w[ids]+=.5/(len(groups)*len(ids))
        w/=w.sum()
        xs=w@stable;ys=w@other
        a=stable-xs;b=other-ys
        u,sv,vt=np.linalg.svd((w[:,None]*a).T@b)
        sign=np.ones(3);sign[-1]=np.sign(np.linalg.det(u@vt))
        R=(u*sign)@vt
        target=b@R.T-a
        M+=K.T@(w[:,None]*K)/D**2;rhs+=K.T@(w[:,None]*target)/D**2
        history.append(dict(time=float(t),target_rotation=R,other_center=ys,selected_center=xs,
            actual_target_rms_over_D=float(np.sqrt(w@np.sum(target*target,axis=1))/D),cross_singular=sv))
    J=np.kron(M,np.eye(3));r=rhs.ravel();offers=[]
    for penalty in (.06,.48):
        # Use exactly the positive full physical cost from the simultaneously measured trajectory.
        A=(J+J.T)/2+penalty*H
        L=cholesky(A,lower=True)
        for fraction in (.40,1.):
            rhs0=fraction*r+penalty*(H@repair)
            v=solve_triangular(L.T,solve_triangular(L,rhs0,lower=True),lower=False)
            offers.append((f'two_keyframes_{penalty:g}_{fraction:g}',v))
    return offers,history

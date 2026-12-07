"""Finite-step two-sided focal reserves for actual affine physical six-jets.

The normal is updated exactly.  Covariant second increments subtract the
CURRENT connection.  All displayed bounds concern genuine finite field
increments; a nonlinear cap/waist parameter JVP is not such an increment.
"""
import numpy as np

def dot(a,b):return np.einsum("...i,...i->...",a,b)

def matrix(s):
    s=np.asarray(s)
    out=np.empty(s.shape[:-1]+(2,2),dtype=s.dtype)
    out[...,0,0]=s[...,0];out[...,0,1]=out[...,1,0]=s[...,1];out[...,1,1]=s[...,2]
    return out

def slots(a):return np.stack([a[...,0,0],a[...,0,1],a[...,1,1]],axis=-1)

def triplet(a):
    return np.stack([.5*(a[...,0,0]+a[...,1,1]),
                     .5*(a[...,0,0]-a[...,1,1]),a[...,0,1]],axis=-1)

def transform_six(F,L):
    F=np.asarray(F);L=np.asarray(L)
    a,b,c,d=L[:,0,0,None],L[:,0,1,None],L[:,1,0,None],L[:,1,1,None]
    out=np.empty_like(F)
    out[:,0]=F[:,0]
    out[:,1]=a*F[:,1]+b*F[:,2];out[:,2]=c*F[:,1]+d*F[:,2]
    out[:,3]=a*a*F[:,3]+2*a*b*F[:,4]+b*b*F[:,5]
    out[:,4]=a*c*F[:,3]+(a*d+b*c)*F[:,4]+b*d*F[:,5]
    out[:,5]=c*c*F[:,3]+2*c*d*F[:,4]+d*d*F[:,5]
    return out

class FiniteFocalReserve:
    def __init__(self,F,radius,maximum_radius,tangent_norm_bound=.15,gamma=2.,gamma_radius=2.):
        self.F=np.asarray(F,float);self.n=len(self.F)
        if self.F.shape!=(self.n,6,3):raise ValueError("Six true spatial jets are required")
        self.r=np.broadcast_to(np.asarray(radius,float),(self.n,)).copy()
        self.rmax=np.broadcast_to(np.asarray(maximum_radius,float),(self.n,)).copy()
        self.a0=float(tangent_norm_bound)
        if not (0<self.a0<1) or np.any(self.r<=0) or np.any(self.rmax<self.r):
            raise ValueError("Incorrect finite-step radius or tangent bound")
        self.G=np.einsum("nic,njc->nij",self.F[:,1:3],self.F[:,1:3])
        ev,V=np.linalg.eigh(self.G)
        if np.any(ev<=0):raise ArithmeticError("The current actual material chart collapsed")
        self.L=np.einsum("nik,nk,njk->nij",V,1/np.sqrt(ev),V)
        self.Linv=np.linalg.inv(self.L)
        self.W=transform_six(self.F,self.L);self.T=self.W[:,1:3]
        normal=np.cross(self.T[:,0],self.T[:,1]);self.normal=normal/np.linalg.norm(normal,axis=1)[:,None]
        self.connection=np.einsum("nsc,nkc->nsk",self.W[:,3:],self.T)
        self.B=matrix(np.einsum("nsc,nc->ns",self.W[:,3:],self.normal))
        self.k=np.max(abs(np.linalg.eigvalsh(self.B)),axis=1)
        self.base=np.stack([np.eye(2)[None]+self.r[:,None,None]*self.B,
                            np.eye(2)[None]-self.r[:,None,None]*self.B],axis=1)
        self.set_majorizers(gamma,gamma_radius)
    def set_majorizers(self,gamma,gamma_radius):
        self.gamma=np.broadcast_to(np.asarray(gamma,float),(self.n,)).copy()
        self.gamma_radius=np.broadcast_to(np.asarray(gamma_radius,float),(self.n,)).copy()
        if np.any(self.gamma<=0) or np.any(self.gamma_radius<=0):
            raise ValueError("Both quadratic majorizers must be strictly positive")
        self.wb=self.rmax*(self.k+self.gamma)/(2*(1-self.a0)**2)
        self.wd=self.rmax/(2*self.gamma)+1/(2*self.gamma_radius)
        self.wr=self.gamma_radius/2
    def linear_fields(self,delta_F,delta_radius):
        """A,b,D,dr are all LINEAR in the actual field increment."""
        dW=transform_six(np.asarray(delta_F,float),self.L)
        E=dW[:,1:3]
        A=np.einsum("nic,njc->nij",self.T,E)
        b=np.einsum("nic,nc->ni",E,self.normal)
        D=dW[:,3:]-np.einsum("nsk,nkc->nsc",self.connection,E)
        dr=np.broadcast_to(np.asarray(delta_radius,float),(self.n,))
        second=matrix(np.einsum("nsc,nc->ns",D,self.normal))
        gram=A+A.swapaxes(1,2)
        Bvar=self.r[:,None,None]*second+dr[:,None,None]*self.B
        pencil=np.stack([gram+Bvar,gram-Bvar],axis=1)
        # Frobenius D includes both mixed slots. This is a single true
        # three-vector-valued symmetric covariant tensor, not nine unrelated
        # independently bounded second spatial derivatives.
        weighted_D=D*np.sqrt(np.array([1.,2.,1.]))[None,:,None]
        coordinates=np.concatenate([np.sqrt(self.wb)[:,None]*b,
            np.sqrt(self.wd)[:,None]*weighted_D.reshape(self.n,9),
            (np.sqrt(self.wr)*dr)[:,None]],axis=1)
        return dict(A=A,b=b,D=D,dr=dr,linear_pencil_increment=pencil,
                    convex_quadratic_coordinates=coordinates)
    def choose_majorizers_from_direction(self,delta_F,delta_radius):
        """Choosing positive weights changes only conservatism, not validity."""
        v=self.linear_fields(delta_F,delta_radius)
        s=np.linalg.norm(v["b"],axis=1)/(1-self.a0)
        dd=np.sqrt(np.sum(v["D"]**2*np.array([1.,2.,1.])[None,:,None],axis=(1,2)))
        g=np.clip(dd/np.maximum(s,1e-10),.02,1e5)
        gr=np.clip(dd/np.maximum(abs(v["dr"]),1e-10),.02,1e5)
        self.set_majorizers(g,gr)
        return dict(gamma_range=[float(g.min()),float(g.max())],
                    gamma_radius_range=[float(gr.min()),float(gr.max())])
    def actual_step_report(self,delta_F,delta_radius):
        """Compare the exact new normal/curvature with the proved reserve."""
        v=self.linear_fields(delta_F,delta_radius)
        A,b,D,dr=v["A"],v["b"],v["D"],v["dr"]
        eta=np.sum(v["convex_quadratic_coordinates"]**2,axis=1)
        linear=self.base+v["linear_pencil_increment"]
        inner=linear-eta[:,None,None,None]*np.eye(2)[None,None]
        W=transform_six(self.F+np.asarray(delta_F,float),self.L)
        T=W[:,1:3];G=np.einsum("nic,njc->nij",T,T)
        N=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(N,axis=1)
        if np.any(area<=0):raise ArithmeticError("The finite physical increment collapsed the actual differential")
        N/=area[:,None]
        B=matrix(np.einsum("nsc,nc->ns",W[:,3:],N));r=self.r+dr
        actual=np.stack([G+r[:,None,None]*B,G-r[:,None,None]*B],axis=1)
        vnormal=np.linalg.solve((np.eye(2)[None]+A).swapaxes(1,2),b[...,None])[...,0]
        length=np.sqrt(1+np.sum(vnormal*vnormal,axis=1))
        formula_normal=(self.normal-np.einsum("ni,nic->nc",vnormal,self.T))/length[:,None]
        formula_B=self.B/length[:,None,None]+matrix(np.einsum("nsc,nc->ns",D,formula_normal))
        a_frob=np.linalg.norm(A.reshape(self.n,-1),axis=1)
        gates=(a_frob<=self.a0)&(r>0)&(r<=self.rmax)
        gap=np.linalg.eigvalsh(actual-inner)[...,0]
        emin=np.linalg.eigvalsh(inner)[...,0]
        actual_min=np.linalg.eigvalsh(actual)[...,0]
        certified=(gates[:,None])&(emin>=0)
        return dict(stations=self.n,normal_formula_error=float(np.max(abs(N-formula_normal))),
            second_form_formula_error=float(np.max(abs(B-formula_B))),
            minimum_proved_matrix_difference=float(np.min(gap[gates],initial=np.inf)),
            minimum_inner_focal_eigenvalue=float(emin.min()),
            minimum_actual_focal_eigenvalue=float(actual_min.min()),
            maximum_tangent_frobenius=float(a_frob.max()),maximum_reserve=float(eta.max()),
            trust_or_radius_failures=int(np.sum(~gates)),
            inner_pass_but_actual_fail=int(np.sum(certified&(actual_min< -2e-12))),
            exact_physical_field_difference_used=True,whole_surface_reach_not_certified=True)

def audit_finite_focal_algebra(seed=202612072224,cases=127):
    """An independent synthetic jet calculation, including nonorthogonal charts."""
    rng=np.random.default_rng(seed);n=int(cases)
    F=np.zeros((n,6,3))
    for i in range(n):
        Q,_=np.linalg.qr(rng.normal(size=(3,3)))
        if np.linalg.det(Q)<0:Q[:,2]*=-1
        J=np.array([[1.2,.24],[-.17,.71]])+.04*rng.normal(size=(2,2))
        F[i,1:3]=J@Q[:,:2].T
        B=np.array([[.3,.09],[.09,-.27]])+.025*rng.normal(size=(2,2));B=(B+B.T)/2
        Braw=J@B@J.T
        conn=3*rng.normal(size=(3,2))
        F[i,3:]=conn@F[i,1:3]+slots(Braw)[:,None]*Q[:,2]
    model=FiniteFocalReserve(F,.91,1.05,tangent_norm_bound=.2,gamma=2.,gamma_radius=3.)
    dW=np.zeros_like(F)
    AA=.035*rng.normal(size=(n,2,2));bb=.035*rng.normal(size=(n,2))
    AA*=np.minimum(1.,.14/np.maximum(np.linalg.norm(AA.reshape(n,-1),axis=1),1e-30))[:,None,None]
    dW[:,1:3]=np.einsum("nji,njc->nic",AA,model.T)+bb[:,:,None]*model.normal[:,None]
    DD=.055*rng.normal(size=(n,3,3))
    dW[:,3:]=np.einsum("nsk,nkc->nsc",model.connection,dW[:,1:3])+DD
    delta=transform_six(dW,model.Linv);dr=.008*rng.normal(size=n)
    first=model.actual_step_report(delta,dr)
    weights=model.choose_majorizers_from_direction(delta,dr)
    second=model.actual_step_report(delta,dr)
    for row in (first,second):
        if row["trust_or_radius_failures"] or row["normal_formula_error"]>2e-12 or row["second_form_formula_error"]>2e-11:
            raise ArithmeticError(("The exact finite jet/normal identity failed",row))
        if row["minimum_proved_matrix_difference"]< -2e-11 or row["inner_pass_but_actual_fail"]:
            raise ArithmeticError(("The convex focal remainder failed",row))
    return dict(seed=seed,nonorthogonal_true_jet_cases=n,fixed_weights=first,
                adapted_positive_weights=weights,adapted_report=second,
                old_physical_cones_or_harmonic_solves_repeated=False)

"""Positive local integration of V_yy=y^2 P for the actual compact Darboux equation.
P is a local B-spline, and all integration weights are nonnegative.
"""
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial import chebyshev as ch
from scipy.interpolate import BSpline
from scipy.linalg import lu_factor,lu_solve
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu,lsmr
from r940_supply_the_integrated_waist_radial_chart_with_a_free_metric_beta_and_six_true_profile_and_physical_weight_derivatives import ControlledIntegralProblem
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile
import r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist as original
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position
from r940_use_a_local_clamped_radial_spline_chart_for_the_actual_compact_Darboux_equation import radial_height_columns

class PositiveIntegralBasis:
    def __init__(self,N,degree):
        self.N=N;self.degree=degree;nb=N-1
        interior=nb-degree-1
        if interior<2:raise ValueError("insufficient local integral dimension")
        inner=.5*(1-np.cos(np.pi*np.arange(1,interior+1)/(interior+1)))
        self.knots=np.r_[np.zeros(degree+1),inner,np.ones(degree+1)]
        self.breaks=np.r_[0.,inner,1.]
        self.cardinal=BSpline(self.knots,np.eye(nb),degree,axis=0,extrapolate=False)
        nodes,weights=leggauss((degree+5)//2);self.nodes=(nodes+1)/2;self.weights=weights/2
        a=self.breaks[:-1];b=self.breaks[1:];h=b-a
        q=a[:,None]+h[:,None]*self.nodes
        vals=self.cardinal(q)*q[:,:,None]**2
        incD=np.einsum("iqj,q,i->ij",vals,self.weights,h,optimize=True)
        incV=np.einsum("iqj,q,iq,i->ij",vals,self.weights,b[:,None]-q,h,optimize=True)
        self.prefixD=np.vstack((np.zeros(nb),np.cumsum(incD,axis=0)))
        self.prefixV=np.zeros_like(self.prefixD)
        for i in range(len(h)):
            self.prefixV[i+1]=self.prefixV[i]+h[i]*self.prefixD[i]+incV[i]
        self.greville=np.array([self.knots[i+1:i+degree+1].sum()/degree for i in range(nb)])
    def evaluate(self,y):
        y=np.asarray(y,dtype=float)
        if np.any((y<0)|(y>1)):raise ValueError("radial query outside the literal cap")
        i=np.clip(np.searchsorted(self.breaks,y,side="right")-1,0,len(self.breaks)-2)
        a=self.breaks[i];h=y-a;q=a[:,None]+h[:,None]*self.nodes
        vals=self.cardinal(q)*q[:,:,None]**2
        incD=np.einsum("iqj,q,i->ij",vals,self.weights,h,optimize=True)
        incV=np.einsum("iqj,q,iq,i->ij",vals,self.weights,y[:,None]-q,h,optimize=True)
        B=np.c_[np.ones(len(y)),self.prefixV[i]+h[:,None]*self.prefixD[i]+incV]
        D=np.c_[np.zeros(len(y)),self.prefixD[i]+incD]
        D2=np.c_[np.zeros(len(y)),y[:,None]**2*self.cardinal(y)]
        return B,D,D2

@lru_cache(maxsize=6)
def basis_object(N,degree=7):return PositiveIntegralBasis(N,degree)

class PositiveIntegralProblem(ControlledIntegralProblem):
    def __init__(self,base,K,N,controls,amplitude,y=None,degree=7):
        self.controlled=ControlledProfile(base,controls);self.amplitude=float(amplitude);self.degree=int(degree)
        original.FiniteProblem.__init__(self,self.controlled,K,N,y)
        self.radial=basis_object(N,self.degree);self.B,self.D,self.D2=self.radial.evaluate(self.y)
        self.pole=self.radial.evaluate(np.array([1.]))[0][0]
    def current_held(self,y):
        return type(self)(self.controlled.base,self.K,self.N,self.controlled.controls,self.amplitude,y,self.degree)
    def standard_state(self,z):
        raise TypeError("positive local integral coefficients are not global Chebyshev coefficients")
    def newton(self,start,q,tol,maxiter):
        if q!=1.:raise ValueError("direct physical height only")
        z=np.array(start,copy=True);history=[]
        for iteration in range(maxiter):
            raw=self.residual(z);v=self.physical_rows(z);norm=float(np.linalg.norm(v))
            row=dict(iteration=iteration,raw_scaled_peak=float(abs(raw).max()),
                retained_physical_weighted_peak=float(abs(v).max()),weighted_rms=norm/np.sqrt(len(v)),
                pole_amplitude_error=float(raw[-1]),beta=float(z[-1]))
            history.append(row)
            if row["retained_physical_weighted_peak"]<tol:return z,True,history
            J=self.physical_jacobian(z);rs=np.maximum(abs(J).max(axis=1),1e-280);A=J/rs[:,None]
            cs=np.maximum(abs(A).max(axis=0),1e-280);scaled=A/cs[None,:]
            proposals=[]
            try:
                factor=lu_factor(scaled);u=lu_solve(factor,-v/rs)
                for _ in range(2):u+=lu_solve(factor,-v/rs-scaled@u)
                step=u/cs
                proposals.append(("complete-balanced-LU",step))
                error=float(np.linalg.norm(J@step+v)/max(norm,1e-280));size=float(abs(step).max())
                row["balanced_linear_relative_error"]=error if np.isfinite(error) else str(error)
                row["balanced_step_max"]=size if np.isfinite(size) else str(size)
            except Exception as error:row["LU_failure"]=str(error)
            accepted=False;attempts=[]
            def backtrack(step,method):
                for power in range(23):
                    alpha=2.**-power;candidate=z+alpha*step
                    if not np.all(np.isfinite(candidate)) or abs(candidate[-1])>=60:continue
                    with np.errstate(over="ignore",invalid="ignore",divide="ignore"):
                        vv=self.physical_rows(candidate)
                    if np.all(np.isfinite(vv)) and np.linalg.norm(vv)<norm*(1-1e-5*alpha):
                        return candidate,dict(method=method,accepted_fraction=alpha)
                return None,dict(method=method,failure="all complete physical backtracks rejected")
            for method,step in proposals:
                candidate,info=backtrack(step,method);attempts.append(info)
                if candidate is not None:z=candidate;accepted=True;break
            if not accepted:
                columns=np.sqrt(np.sum(J*J,axis=0));floor=max(float(columns.max())*1e-10,1e-280)
                scale=1/np.maximum(columns,floor);operator=csc_matrix(J*scale[None,:])
                for damping in (1e-8,1e-6,1e-4):
                    solved=lsmr(operator,-v,damp=damping,atol=1e-12,btol=1e-12,conlim=1e14,maxiter=1400)
                    step=scale*solved[0];candidate,info=backtrack(step,"physical-LSMR")
                    info.update(damping=damping,iterations=int(solved[2]),stop=int(solved[1]),
                        complete_linear_relative_error=float(np.linalg.norm(J@step+v)/max(norm,1e-280)))
                    attempts.append(info)
                    if candidate is not None:z=candidate;accepted=True;break
            row["linear_trials"]=attempts
            if not accepted:
                row["failure"]="no full-equation descent from either the exact or filtered linear solve"
                return z,False,history
        return z,False,history

class PositiveIntegralPosition(Position):
    exact_waist_derivatives=True
    def __init__(self,profile,z,K,N,degree=7):
        self.parameters=z[:-1].reshape(K+1,N);self.N=N;self.degree=degree
        self.radial=basis_object(N,degree);self.last_key=None;self.last_values=None
        dummy=np.zeros(K+2);dummy[-1]=z[-1]
        super().__init__(profile,dummy,K,1)
    def radial_values(self,y):
        y=np.asarray(y);key=y.tobytes()
        if key!=self.last_key:
            self.last_values=[self.parameters@B.T for B in self.radial.evaluate(y)];self.last_key=key
        return self.last_values

def transfer_native(oldworld,P):
    radial=P.radial;g=radial.greville;old=oldworld.parameters;oldK=len(old)-1
    if P.K<oldK:raise ValueError("cannot silently discard angular modes")
    target=ch.chebval((2*g-1).astype(np.longdouble),old[:,1:].astype(np.longdouble).T).astype(float)
    interpolation=splu(csc_matrix(radial.cardinal(g)),permc_spec="NATURAL")
    co=np.zeros((P.K+1,P.N));co[:oldK+1,0]=old[:,0]
    for k in range(oldK+1):co[k,1:]=interpolation.solve(target[k])
    before_pole=float(co[1]@P.pole)
    correction=12*(P.amplitude-before_pole);co[1,1:]+=correction
    n=4*P.N+67;y=.5*(1-np.cos(np.pi*(np.arange(n)+.719)/n))
    Bs=radial.evaluate(y);after=[co@B.T for B in Bs];before=oldworld.radial_values(y)
    m=oldworld.mass(y);s=(1-y)*(1+y)*(1+y*y);ms=oldworld.profile.at(y)["Ms"]+oldworld.beta*(1-2*s)
    records=[];delta=[]
    for k in range(oldK+1):
        a=radial_height_columns(y,k,*[v[k,:,None] for v in before],m,ms)
        b=radial_height_columns(y,k,*[v[k,:,None] for v in after],m,ms)
        records.append(dict(mode=k,physical_height_two_jet_components=[float(abs(x-z).max()) for x,z in zip(a,b)],
            new_local_P_peak=float(abs(co[k,1:]).max())))
    for i in range(3):
        oldp=np.zeros_like(after[i]);oldp[:oldK+1]=before[i]
        delta.append(np.max(abs(after[i]-oldp),axis=1).tolist())
    ycheck=np.r_[0.,y,1.];W,Wy,Wyy=radial.evaluate(ycheck)
    identities=[float(abs(W[:,1:].sum(1)-ycheck**4/12).max()),
       float(abs(Wy[:,1:].sum(1)-ycheck**3/3).max()),float(abs(Wyy[:,1:].sum(1)-ycheck**2).max())]
    if max(identities)>2e-13 or min(float(W[:,1:].min()),float(Wy[:,1:].min()),float(Wyy[:,1:].min()))<-1e-15:
        raise ArithmeticError(("positive exact-degree integration gate",identities))
    return co,dict(per_mode=records,held_rows=n,held_raw_V_Vy_Vyy_difference_by_mode=delta,
        pole_amplitude_before=before_pole,constant_P_amplitude_correction=correction,
        positive_weight_sum_identities=identities,quadrature_order=len(radial.nodes),
        scope="new local representation of the saved native polynomial; all complete geometry gates must be repeated")

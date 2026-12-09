"""Local clamped radial spline coordinates for the same stable compact Darboux equation.
This is a new numerical representation, not a new metric or a claimed solution.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csc_matrix,vstack
from scipy.sparse.linalg import splu,lsmr
from r940_supply_the_integrated_waist_radial_chart_with_a_free_metric_beta_and_six_true_profile_and_physical_weight_derivatives import ControlledIntegralProblem
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile
import r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist as original
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import real_height_jets
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position

def knots(N,degree=7):
    raw=N+3;inside=raw-degree-1
    if inside<2:raise ValueError("too few local radial parameters")
    t=.5*(1-np.cos(np.pi*np.arange(1,inside+1)/(inside+1)))
    return np.r_[np.zeros(degree+1),t,np.ones(degree+1)]

def spline_basis(y,N,degree=7):
    y=np.asarray(y);t=knots(N,degree);raw=N+3
    cardinal=BSpline(t,np.eye(raw),degree,axis=0,extrapolate=False)
    result=[]
    for derivative in range(3):
        full=cardinal(y,nu=derivative)
        B=np.c_[full[:,:4].sum(axis=1),full[:,4:]]
        # In the first interval use the partition identity without subtracting large
        # endpoint derivative terms. It is the identical polynomial basis.
        first=y<=t[degree+1]
        B[first,0]=(1. if derivative==0 else 0.)-B[first,1:].sum(axis=1)
        result.append(B)
    return tuple(result)

class ControlledSplineProblem(ControlledIntegralProblem):
    def __init__(self,base,K,N,controls,amplitude,y=None,degree=7):
        self.controlled=ControlledProfile(base,controls);self.amplitude=float(amplitude);self.degree=int(degree)
        original.FiniteProblem.__init__(self,self.controlled,K,N,y)
        self.B,self.D,self.D2=spline_basis(self.y,N,self.degree)
        self.pole=np.zeros(N);self.pole[-1]=1.
    def current_held(self,y):
        return type(self)(self.controlled.base,self.K,self.N,self.controlled.controls,self.amplitude,y,self.degree)
    def standard_state(self,z):
        raise TypeError("local spline coefficients are not global Chebyshev coefficients; use independent_geometry")
    def newton(self,start,q,tol,maxiter):
        if q!=1.:raise ValueError("direct physical height requires q=1")
        z=np.array(start,copy=True);history=[]
        for iteration in range(maxiter):
            raw=self.residual(z);v=self.physical_rows(z)
            row=dict(iteration=iteration,raw_scaled_peak=float(np.max(abs(raw))),
                retained_physical_weighted_peak=float(np.max(abs(v))),weighted_rms=float(np.linalg.norm(v)/np.sqrt(len(v))),
                pole_amplitude_error=float(raw[-1]),beta=float(z[-1]))
            history.append(row)
            if row["retained_physical_weighted_peak"]<tol:return z,True,history
            J=self.physical_jacobian(z)
            rs=np.maximum(abs(J).max(axis=1),1e-280);A=J/rs[:,None]
            cs=np.maximum(abs(A).max(axis=0),1e-280);scaled=csc_matrix(A/cs[None,:])
            row["Jacobian_nonzero_fraction"]=float(scaled.nnz/(len(z)*len(z)))
            try:
                step=splu(scaled,permc_spec="COLAMD").solve(-v/rs)/cs
            except Exception as error:
                row["linear_failure"]=str(error);return z,False,history
            for power in range(23):
                alpha=2.**-power;candidate=z+alpha*step
                if abs(candidate[-1])>=60:continue
                vv=self.physical_rows(candidate)
                if np.all(np.isfinite(vv)) and np.linalg.norm(vv)<np.linalg.norm(v)*(1-1e-5*alpha):
                    z=candidate;row["accepted_fraction"]=alpha;break
            else:
                row["failure"]="no complete local-spline physical Newton backtrack";return z,False,history
        return z,False,history

class SplinePosition(Position):
    exact_waist_derivatives=True
    def __init__(self,profile,z,K,N,degree=7):
        self.parameters=z[:-1].reshape(K+1,N);self.N=N;self.degree=degree
        dummy=np.zeros(K+2);dummy[-1]=z[-1]
        super().__init__(profile,dummy,K,1)
    def radial_values(self,y):
        return [self.parameters@B.T for B in spline_basis(np.asarray(y),self.N,self.degree)]

def radial_height_columns(y,k,V,D,D2,m,ms):
    s=(1-y)*(1+y)*(1+y*y);r=np.sqrt(s);ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3
    hy=2*m;hyy=-8*m*y**3*ms;e=ry*ry+hy*hy;ep=2*ry*ryy+2*hy*hyy
    p=y**7*s**k;l=7/y-4*k*y**3/s
    ll=42/y**2-68*k*y*y/s+16*k*(k-1)*y**6/s**2
    u=p[:,None]*V;uy=p[:,None]*(D+l[:,None]*V)
    uyy=p[:,None]*(D2+2*l[:,None]*D+ll[:,None]*V)
    angular=2*k
    return (u,uy/np.sqrt(e)[:,None],angular*u/r[:,None],
       (uyy-ep[:,None]/(2*e[:,None])*uy)/e[:,None],
       angular*(uy-(ry/r)[:,None]*u)/np.sqrt(e*s)[:,None],
       (-angular*angular*u+(r*ry/e)[:,None]*uy)/s[:,None])

def fit_actual_height(oldworld,problem):
    N=problem.N;K=problem.K;n=3*N+49
    y=.5*(1-np.cos(np.pi*(np.arange(n)+.413)/n))
    B,D,D2=spline_basis(y,N,problem.degree)
    old=oldworld.radial_values(y);oldK=len(old[0])-1
    if K<oldK:raise ValueError("transfer cannot silently discard actual angular modes")
    waist=oldworld.radial_values(np.array([0.]))[0][:,0]
    pole=oldworld.radial_values(np.array([1.]))[0][:,0]
    m=oldworld.mass(y);s=(1-y)*(1+y)*(1+y*y)
    ms=oldworld.profile.at(y)["Ms"]+oldworld.beta*(1-2*s)
    parameters=np.zeros((K+1,N));records=[]
    physical_weights=(1.,.3,.3,.05,.05,.05)
    for k in range(K+1):
        if k>oldK:
            records.append(dict(mode=k,new_mode_zero=True));continue
        target=radial_height_columns(y,k,*[t[k,:,None] for t in old],m,ms)
        columns=radial_height_columns(y,k,B,D,D2,m,ms)
        matrix=np.vstack([w*A for w,A in zip(physical_weights,columns)])
        rhs=np.concatenate([w*a[:,0] for w,a in zip(physical_weights,target)])
        a=float(waist[k]);b=float(pole[k]);rhs=rhs-matrix[:,0]*a-matrix[:,-1]*b
        A=csc_matrix(matrix[:,1:-1]);scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-280)
        solved=lsmr(A.multiply(1/scale),rhs,atol=2e-13,btol=2e-13,maxiter=6*N)
        parameters[k,0]=a;parameters[k,-1]=b;parameters[k,1:-1]=solved[0]/scale
        difference=np.stack([A@parameters[k]-v[:,0] for A,v in zip(columns,target)])
        records.append(dict(mode=k,solver_stop=int(solved[1]),iterations=int(solved[2]),
           physical_height_two_jet_components=np.max(abs(difference),axis=1).tolist()))
    # This held grid was not used by the weighted transfer solve.
    held=.5*(1-np.cos(np.pi*(np.arange(4*N+67)+.719)/(4*N+67)))
    BB=spline_basis(held,N,problem.degree);before=oldworld.radial_values(held)
    after=[parameters@b.T for b in BB];delta=[]
    for i in range(3):
        oldp=np.zeros_like(after[i]);oldp[:oldK+1]=before[i]
        delta.append(np.max(abs(after[i]-oldp),axis=1).tolist())
    return parameters,dict(fit_rows=n,per_mode=records,
        held_rows=len(held),held_raw_V_Vy_Vyy_difference_by_mode=delta,
        endpoint_rule="old literal waist values and pole values retained in the transfer; the nonlinear solve then keeps only its declared pole amplitude",
        scope="a numerical height two-jet transfer, not a claim of small Cartesian two-jet or of an isometry")

def independent_geometry(problem,state,q=1.):
    y=(1-np.cos(np.pi*(np.arange(2*problem.N+13)+.37)/(2*problem.N+13)))/2
    audit=problem.current_held(y)
    residual,omitted=audit.residual(state,q,all_channels=True)
    jet=real_height_jets(audit,state,max(128,16*(problem.K+1)))
    m,Ms=audit.material(state[-1]); s=audit.s; r=np.sqrt(s)
    ry=-2*y**3/r; ryy=-6*y*y/r-4*y**6/r**3
    hy=2*m; hyy=-8*m*y**3*Ms
    ey=ry*ry+hy*hy; eyp=2*ry*ryy+2*hy*hyy
    uy=jet["uy"]; ut=jet["ut"]
    z_y=hy[:,None]+q*uy; z_yy=hyy[:,None]+q*jet["uyy"]
    z_t=q*ut; z_tt=q*jet["utt"]; z_yt=q*jet["uyt"]
    Pyy=ry[:,None]**2-2*q*hy[:,None]*uy-q*q*uy*uy
    Ptt=s[:,None]-q*q*ut*ut
    Pyt=-z_y*q*ut
    projected_det=Pyy*Ptt-Pyt*Pyt
    ratio=projected_det/(ry[:,None]**2*s[:,None])
    minidx=np.unravel_index(np.argmin(ratio),ratio.shape)
    value={"independent_retained_scaled_peak":float(np.max(np.abs(residual))),
      "independent_retained_scaled_rms":float(np.sqrt(np.mean(residual*residual))),
      "unretained_scaled_peak":float(np.max(np.abs(omitted))) if omitted.size else 0.,
      "unretained_scaled_by_mode":np.max(np.abs(omitted),axis=1).tolist(),
      "minimum_projected_area_squared_over_reference":float(ratio[minidx]),
      "minimum_projection_location":[float(y[minidx[0]]),float(jet["theta"][minidx[1]])],
      "sample_diameter_or_reach_claim":False}
    if np.all(projected_det>0) and np.all(Ptt>0):
        nu=np.sqrt(projected_det/(ey[:,None]*s[:,None]))
        Hyy=z_yy-eyp[:,None]/(2*ey[:,None])*z_y
        Hyt=z_yt-ry[:,None]/r[:,None]*z_t
        Htt=z_tt+(r*ry/ey)[:,None]*z_y
        S11=Hyy/(ey[:,None]*nu)
        S12=Hyt/(np.sqrt(ey*s)[:,None]*nu)
        S22=Htt/(s[:,None]*nu)
        mid=(S11+S22)/2
        rad=np.hypot((S11-S22)/2,S12)
        peak=np.maximum(np.abs(mid+rad),np.abs(mid-rad))
        idx=np.unravel_index(np.argmax(peak),peak.shape)
        value["height_hessian_sample_principal_curvature_max"]=float(peak[idx])
        value["curvature_location_y_theta"]=[float(y[idx[0]]),float(jet["theta"][idx[1]])]
        value["positive_horizontal_metric"]=True
        reference_K=(m*m*(y**6*(1+2*s*Ms)+1.5*s*y*y)/
                      (y**6+m*m*s)**2)
        gauss=S11*S22-S12*S12-reference_K[:,None]
        gi=np.unravel_index(np.argmax(np.abs(gauss)),gauss.shape)
        value["physical_Gauss_absolute_defect_max"]=float(np.abs(gauss[gi]))
        value["physical_Gauss_defect_location"]=[float(y[gi[0]]),float(jet["theta"][gi[1]])]
        value["physical_Gauss_relative_to_1_and_reference_max"]=float(
             np.max(np.abs(gauss)/np.maximum(1,np.abs(reference_K))[:,None]))
    else:
        value["positive_horizontal_metric"]=False
    return value



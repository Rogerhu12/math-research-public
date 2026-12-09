"""A native three-waist-derivative radial chart for a six-control Profile, a free beta and a prescribed physical pole amplitude."""
import numpy as np
from scipy.linalg import solve
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as fixed
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile,controls_basis

class ControlledIntegralProblem(fixed.Problem):
    def __init__(self,base,K,N,controls,amplitude,y=None):
        self.controlled=ControlledProfile(base,controls)
        self.amplitude=float(amplitude)
        super().__init__(self.controlled,K,N,y)
    def set_controls(self,c):
        self.controlled.controls=np.array(c,copy=True)
        z=self.controlled.at(self.y);self.base_m=z["m"];self.base_Ms=z["Ms"]
    def pole_amplitude(self,z):
        return self.pole@z[self.N:2*self.N]
    def residual(self,z,q=1.,all_channels=False):
        if q!=1.:raise ValueError("these are physical unscaled height coefficients")
        v=super().residual(z,1.,all_channels)
        if not all_channels:v[-1]=self.pole_amplitude(z)-self.amplitude
        return v
    def physical_weights(self,z,all_modes=False):
        y=self.y;s=self.s;m,_=self.material(z[-1]);den=y**6+m*m*s
        n=(2*self.K if all_modes else self.K)+1
        W=m*y**3/(4*den)*s[None,:]**np.arange(n)[:,None]
        return W if all_modes else np.r_[W.ravel(),1.]
    def physical_rows(self,z,all_modes=False):
        if all_modes:return self.physical_weights(z,True)*np.vstack(self.residual(z,1.,True))
        return self.physical_weights(z)*self.residual(z)
    def physical_jacobian(self,z):
        raw=self.residual(z);w=self.physical_weights(z)
        j=self.jacobian(z,1.)*w[:,None]
        y=self.y;s=self.s;m,_=self.material(z[-1]);den=y**6+m*m*s
        dlogw=s*(1-s)*(1-2*m*m*s/den)
        j[:-1,-1]+=raw[:-1]*w[:-1]*np.tile(dlogw,self.K+1)
        return j
    def parameter_derivatives(self,z,physical=False,all_modes=False):
        c=self.controlled.controls.copy();columns=[]
        try:
            for i in range(len(c)):
                trial=c.astype(complex);trial[i]+=1.e-25j;self.set_controls(trial)
                if physical:v=self.physical_rows(z,all_modes)
                elif all_modes:v=np.vstack(self.residual(z,1.,True))
                else:v=self.residual(z)
                columns.append(np.imag(v)/1.e-25)
        finally:self.set_controls(c)
        return np.stack(columns,axis=-1)
    def current_held(self,y):
        return type(self)(self.controlled.base,self.K,self.N,self.controlled.controls,self.amplitude,y)
    def standard_state(self,z):
        a=fixed.standard(z[:-1].reshape(self.K+1,self.N))
        return fixed.original.FiniteProblem(self.controlled,self.K,a.shape[1]),np.r_[a.ravel(),z[-1]]
    def newton(self,start,q,tol,maxiter):
        if q!=1.:raise ValueError("physical height requires q=1")
        z=np.array(start,copy=True);history=[]
        for k in range(maxiter):
            raw=self.residual(z);v=self.physical_rows(z);peak=float(max(abs(v)))
            row=dict(iteration=k,raw_scaled_peak=float(max(abs(raw))),retained_physical_weighted_peak=peak,
                     weighted_rms=float(np.linalg.norm(v)/np.sqrt(len(v))),pole_amplitude_error=float(raw[-1]),beta=float(z[-1]))
            history.append(row)
            if peak<tol:return z,True,history
            j=self.physical_jacobian(z)
            rs=np.maximum(abs(j).max(axis=1),1.e-280);A=j/rs[:,None];cs=np.maximum(abs(A).max(axis=0),1.e-280)
            try:step=solve(A/cs[None,:],-v/rs)/cs
            except Exception as err:row['failure']=str(err);return z,False,history
            for l in range(23):
                a=2.**-l;candidate=z+a*step
                if abs(candidate[-1])>=60:continue
                vv=self.physical_rows(candidate)
                if np.isfinite(vv).all() and np.linalg.norm(vv)<np.linalg.norm(v)*(1-1e-5*a):
                    row["accepted_fraction"]=a;z=candidate;break
            else:row["failure"]="all complete physically weighted trials rejected";return z,False,history
        return z,False,history

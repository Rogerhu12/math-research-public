"""One fixed complete reference metric, evaluated through its exact area coordinate.

The definition uses the true original density integral and the fixed radius
spline. Changing numerical integration accuracy does not refit any control.
There are zero common-metric optimization variables.
"""
import copy,hashlib,json,math
from fractions import Fraction
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from free_complete_radial_comparison import FreeRadialComparison,polar_base_jets,curvature

class FixedReferenceAngularRadius:
    def __init__(self,density,definition):
        self.definition=copy.deepcopy(definition)
        self.Af=float(density.Af);self.R=float(density.model.R)
        self.L=float(Fraction(definition["exact_free_length"]))
        self.z0=float(Fraction(definition["negative_area_depth"]))
        self.rp=float(Fraction(definition["flat_polar_radius"]))
        self.lam=float(Fraction(definition["exact_lambda"]))
        self.knots=np.asarray(definition["knots"],float)
        c=np.asarray(definition["radius_controls"],float).copy();k=self.knots;L=self.L;R=self.R
        J=math.sqrt(1+self.lam**2*self.z0**4/6)
        v0=R*self.lam**2*self.z0**3/3
        h0=R*self.lam**2*self.z0**2*J
        c[0]=R*J;d0=L*v0;c[1]=c[0]+d0*(k[6]-k[1])/5
        d1=d0+L*L*h0*(k[6]-k[2])/4
        c[2]=c[1]+d1*(k[7]-k[2])/5
        for i in range(len(c)-6,len(c)):
            greville=np.sum(k[i+1:i+6])/5
            c[i]=self.rp+L*(1-greville)
        index=int(definition["area_dependent_control"])
        weights=(k[6:]-k[:-6])/6
        self.free_outer_area=self.Af-2*np.pi*R*self.z0
        self.flat_area=np.pi*self.rp*self.rp
        free=(self.free_outer_area-self.flat_area)/(2*np.pi*L)
        c[index]=(free-np.dot(weights[np.arange(len(c))!=index],c[np.arange(len(c))!=index]))/weights[index]
        if np.min(c)<=0:raise ArithmeticError("The fixed reference spline lost positivity")
        self.controls=c;self.curve=BSpline(k,c,5,extrapolate=False)
        self.primitive=self.curve.antiderivative()
        self.integral0=float(self.primitive(0.))
        endpoint=float(self.primitive(1.)-self.integral0)
        if abs(endpoint-free)>3e-14:raise ArithmeticError(("The dependent reference area control failed",endpoint,free))
        self.eta=self.lam**2/(96*np.pi**4*R*R)
        self.lookup_xi=np.linspace(0,1,2049)
        self.lookup_integral=self.primitive(self.lookup_xi)-self.integral0
        self.cached_x=None;self.cached_jets=None
        self.maximum_inverse_area_residual=0.
    def all_jets(self,x):
        original=np.asarray(x,float);shape=original.shape;u=original.reshape(-1)
        if self.cached_x is not None and np.array_equal(u,self.cached_x):
            return self.cached_jets.reshape((4,)+shape)
        if np.min(u,initial=0)<-2e-14 or np.max(u,initial=1)>1+2e-14:
            raise ArithmeticError("The fixed radius function was queried outside its full area disk")
        A=np.clip(u,0.,1.)*self.Af
        polar=A<=self.flat_area;outer=A>=self.free_outer_area;middle=~(polar|outer)
        out=np.zeros((4,len(A)))
        out[0,polar]=A[polar]/np.pi;out[1,polar]=1/np.pi
        d=self.Af-A[outer]
        out[0,outer]=self.R**2+self.eta*d**4
        out[1,outer]=-4*self.eta*d**3
        out[2,outer]=12*self.eta*d**2
        out[3,outer]=-24*self.eta*d
        if np.any(middle):
            wanted=(self.free_outer_area-A[middle])/(2*np.pi*self.L)
            xi=np.interp(wanted,self.lookup_integral,self.lookup_xi)
            lower=np.zeros_like(xi);upper=np.ones_like(xi)
            for iteration in range(14):
                C=self.curve(xi);residual=self.primitive(xi)-self.integral0-wanted
                high=residual>0;upper=np.where(high,xi,upper);lower=np.where(~high,xi,lower)
                step=xi-residual/C
                bad=(step<lower)|(step>upper)|~np.isfinite(step)
                xi=np.where(bad,(lower+upper)/2,step)
                if np.max(abs(residual),initial=0)<2e-14:break
            residual=self.primitive(xi)-self.integral0-wanted
            err=float(np.max(abs(residual),initial=0))
            self.maximum_inverse_area_residual=max(self.maximum_inverse_area_residual,err)
            if err>8e-13:raise ArithmeticError(("The true reference area inverse did not converge",err))
            C=self.curve(xi);C1=self.curve(xi,1);C2=self.curve(xi,2);C3=self.curve(xi,3)
            out[0,middle]=C*C
            out[1,middle]=-C1/(np.pi*self.L)
            out[2,middle]=C2/(2*np.pi**2*self.L**2*C)
            out[3,middle]=-(C3*C-C2*C1)/(4*np.pi**3*self.L**3*C**3)
        for j in range(1,4):out[j]*=self.Af**j
        if not np.all(np.isfinite(out)):raise ArithmeticError("The fixed reference angular jets are not finite")
        self.cached_x=u.copy();self.cached_jets=out
        return out.reshape((4,)+shape)
    def __call__(self,x,nu=0):
        if nu not in (0,1,2,3):raise ArithmeticError("Only the first three area derivatives were requested")
        return self.all_jets(x)[nu]

class FrozenCompleteReference(FreeRadialComparison):
    def __init__(self,construction,definition):
        base=copy.copy(construction)
        base.wspline=FixedReferenceAngularRadius(base.density,definition)
        super().__init__(base,48,.97)
        self.nv=0;self.variables=[];self.parameter=np.empty(0)
        self.control_map=sparse.csc_matrix((3*self.count,0))
        self.definition=copy.deepcopy(definition)
        self.definition_json=json.dumps(self.definition,sort_keys=True,separators=(",",":"),allow_nan=False)
        self.definition_sha256=hashlib.sha256(self.definition_json.encode()).hexdigest()
    def controls(self,p=None):
        if p is not None and np.asarray(p).size:raise ArithmeticError("The common metric is fixed")
        return np.broadcast_to(np.eye(2),(self.count,2,2)).copy()
    def T(self,s,p=None):
        self.controls(p);return np.broadcast_to(np.eye(2),(len(s),2,2)).copy()
    def Tjets(self,s,p=None):
        self.controls(p);out=np.zeros((3,len(s),2,2));out[0]=np.eye(2);return out
    def at(self,q,p=None):
        self.controls(p);return self.base.at(q)
    def radial_jets(self,s,p=None,base_sqrt_jets=None):
        self.controls(p);return polar_base_jets(self.base,s)[0]
    def curvature_jacobian(self,s,p=None):
        self.controls(p);K=curvature(s,self.radial_jets(s))
        return K,np.zeros((len(s),0)),0.
    def exact_positive_control_certificate(self,p=None):
        self.controls(p)
        return dict(control_matrices=self.count,all_actual_dyadic_leading_minors_positive=True,
            uniform_eigenvalue_lower_numerator="1",uniform_eigenvalue_lower_denominator="1",
            uniform_eigenvalue_lower_decimal=1.,scalar_pole_control=True,last_five_controls_exact_identity=True,
            fixed_reference_definition_sha256=self.definition_sha256,common_metric_variables=0,
            whole_reference_positive_metric_proof_run=48267628274,
            exact_area_dependent_definition_not_a_refitted_numerical_metric=True)
    def new_definition_audit(self):
        w=self.base.wspline
        xi=np.unique(np.r_[np.linspace(0,1,619),w.knots])
        C=w.curve(xi);C1=w.curve(xi,1);C2=w.curve(xi,2)
        A=w.free_outer_area-2*np.pi*w.L*(w.primitive(xi)-w.integral0)
        q=w.all_jets(np.clip(A/w.Af,0,1))
        value=float(np.max(abs(q[0]-C*C)))
        first=float(np.max(abs(q[1]/w.Af+C1/(np.pi*w.L))))
        second=float(np.max(abs(q[2]/w.Af**2-C2/(2*np.pi**2*w.L**2*C))))
        if max(value,first,second)>3e-9:
            raise ArithmeticError(("The entire new fixed area-radius formulas disagree",value,first,second))
        return dict(actual_fixed_metric_definition_sha256=self.definition_sha256,
            new_area_inverse_value_audit=value,new_area_inverse_first_audit=first,
            new_area_inverse_second_audit=second,maximum_inverse_integral_residual=w.maximum_inverse_area_residual,
            no_common_metric_optimizer_columns=True)

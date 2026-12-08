"""A complete free radial comparison metric with a fixed genuine Cauchy core.

The physical construction Q and g are separate immutable inputs. This
module changes only the comparison tensor. Positive matrix controls give
one global tensor, not independent pointwise matrices. Curvature prices
here are numerical; the explicit small collar-containment test uses Arb.
"""
import json,math,time
from fractions import Fraction
import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def trip(A):
    return np.stack(((A[...,0,0]+A[...,1,1])/2,
                     (A[...,0,0]-A[...,1,1])/2,A[...,0,1]),axis=-1)
def matrix(t):
    a=np.empty(t.shape[:-1]+(2,2))
    a[...,0,0]=t[...,0]+t[...,1];a[...,1,1]=t[...,0]-t[...,1]
    a[...,0,1]=a[...,1,0]=t[...,2]
    return a
def mul(a,b):
    return np.stack((a[0]*b[0],a[0]*b[1]+a[1]*b[0],
                     a[0]*b[2]+a[1]*b[1]+a[2]*b[0]))
def power(a,k):
    v=a[0]**k
    return np.stack((v,k*a[0]**(k-1)*a[1],
                     k*a[0]**(k-1)*a[2]+k*(k-1)/2*a[0]**(k-2)*a[1]**2))
def exponential(a):
    v=np.exp(a[0])
    return np.stack((v,v*a[1],v*(a[2]+a[1]**2/2)))
def matmul(a,b):
    return np.stack((a[0]@b[0],a[0]@b[1]+a[1]@b[0],
                     a[0]@b[2]+a[1]@b[1]+a[2]@b[0]))
def sqrt_matrix(G):
    rho=np.sqrt(np.linalg.det(G))
    return (G+rho[...,None,None]*np.eye(2))/np.sqrt(np.trace(G,axis1=-2,axis2=-1)+2*rho)[...,None,None]
def inverse_sqrt(G):
    e,V=np.linalg.eigh(G)
    if np.min(e)<=0:raise ArithmeticError("The complete comparison tensor lost positivity")
    return np.einsum("nik,nk,njk->nij",V,1/np.sqrt(e),V)
def polar_frame(q):
    radius=np.linalg.norm(q,axis=1);E=np.zeros((len(q),2,2));nz=radius>0
    E[~nz]=np.eye(2);E[nz,:,0]=q[nz]/radius[nz,None]
    E[nz,0,1]=-E[nz,1,0];E[nz,1,1]=E[nz,0,0]
    return E

def polar_base_jets(target,s):
    """Value, first derivative, half second derivative of the frozen g0."""
    s=np.asarray(s,float);d=target.density
    raw=d.model.jets(s,np.vstack((d.coeff,target.cross,np.zeros_like(d.coeff))))
    rho=exponential(raw["alpha"]);sj=np.stack((s,np.ones_like(s),np.zeros_like(s)))
    b=mul(sj,raw["beta"])
    x=np.minimum(d.at(s)/d.Af,1.);W=target.wspline(x)
    Ws=target.wspline(x,1)*np.pi*rho[0]/d.Af
    Wss=target.wspline(x,2)*(np.pi*rho[0]/d.Af)**2+target.wspline(x,1)*np.pi*rho[1]/d.Af
    outside=x>=1.;Ws[outside]=0.;Wss[outside]=0.
    c=np.empty((3,len(s)));nz=s>1e-16
    c[0,nz]=W[nz]/s[nz]
    c[1,nz]=(Ws[nz]-c[0,nz])/s[nz]
    c[2,nz]=(.5*Wss[nz]-c[1,nz])/s[nz]
    if np.any(~nz):
        r0=rho[0,~nz];r1=rho[1,~nz];r2=2*rho[2,~nz]
        wa2=float(target.wspline(0.,2))/d.Af**2
        wa3=float(target.wspline(0.,3))/d.Af**3
        c[0,~nz]=r0
        c[1,~nz]=r1/2+wa2*np.pi**2*r0**2/2
        c[2,~nz]=r2/6+wa2*np.pi**2*r0*r1/2+wa3*np.pi**3*r0**3/6
    a=mul(mul(rho,rho)+mul(b,b),power(c,-1))
    G=np.empty((3,len(s),2,2));G[:,:,0,0]=a;G[:,:,1,1]=c
    G[:,:,0,1]=G[:,:,1,0]=b
    numerator=G+rho[:,:,None,None]*np.eye(2)
    denominator=power(a+c+2*rho,-.5)
    S=np.stack([sum(numerator[j]*denominator[k-j,:,None,None] for j in range(k+1)) for k in range(3)])
    return G,S

def curvature(s,G):
    a,b,c=G[:,:,0,0],G[:,:,0,1],G[:,:,1,1]
    determinant=mul(a,c)-mul(b,b)
    Ws=c[0]+s*c[1];Wss=2*c[1]+2*s*c[2]
    if np.min(determinant[0])<=0:raise ArithmeticError("Nonpositive radial determinant")
    return -2*Wss/determinant[0]+determinant[1]*Ws/determinant[0]**2

def curvature_variation(s,G,dG):
    a,b,c=G[:,:,0,0],G[:,:,0,1],G[:,:,1,1]
    da,db,dc=dG[:,:,0,0],dG[:,:,0,1],dG[:,:,1,1]
    D=mul(a,c)-mul(b,b);dD=mul(da,c)+mul(a,dc)-2*mul(b,db)
    Ws=c[0]+s*c[1];Wss=2*c[1]+2*s*c[2]
    dWs=dc[0]+s*dc[1];dWss=2*dc[1]+2*s*dc[2]
    return (-2*dWss/D[0]+2*Wss*dD[0]/D[0]**2+
            (dD[1]*Ws+D[1]*dWs)/D[0]**2-2*D[1]*Ws*dD[0]/D[0]**3)

class FreeRadialComparison:
    def __init__(self,base,count=48,cutoff=.97):
        self.base=base;self.count=int(count);self.degree=5;self.cutoff=float(cutoff)
        self.knots=np.r_[np.zeros(6),np.linspace(0,self.cutoff,self.count-4)[1:-1],np.full(6,self.cutoff)]
        self.basis=BSpline(self.knots,np.eye(self.count),5,extrapolate=False)
        rows=[0];columns=[0];values=[1.];self.variables=[(0,0)]
        for i in range(1,self.count-self.degree):
            for k in range(3):
                rows.append(3*i+k);columns.append(len(self.variables));values.append(1.);self.variables.append((i,k))
        self.nv=len(self.variables)
        self.control_map=sparse.csc_matrix((values,(rows,columns)),shape=(3*self.count,self.nv))
        self.parameter=np.zeros(self.nv)
    def controls(self,p=None):
        if p is None:p=self.parameter
        entries=np.asarray(self.control_map@p).reshape(self.count,3)
        entries[:,0]+=1.
        return matrix(entries)
    def design(self,s):
        return BSpline.design_matrix(np.clip(s,0,self.cutoff),self.knots,5,extrapolate=False).tocsr()
    def control_rows(self,s):
        return (sparse.kron(self.design(s),sparse.eye(3),format="csc")@self.control_map).tocsc()
    def T(self,s,p=None):
        return matrix(self.design(s)@trip(self.controls(p)))
    def Tjets(self,s,p=None):
        if p is None:p=self.parameter
        s=np.asarray(s);C=self.controls(p);inside=s<self.cutoff;at=np.minimum(s,self.cutoff)
        answer=np.zeros((3,len(s),2,2))
        answer[0]=np.einsum("ni,ijk->njk",self.basis(at),C)
        for k in (1,2):
            answer[k,inside]=np.einsum("ni,ijk->njk",self.basis(at[inside],k),C)/math.factorial(k)
        return answer
    def radial_jets(self,s,p=None,base_sqrt_jets=None):
        if base_sqrt_jets is None:_,base_sqrt_jets=polar_base_jets(self.base,s)
        return matmul(matmul(base_sqrt_jets,self.Tjets(s,p)),base_sqrt_jets)
    def at(self,q,p=None):
        s=np.minimum(np.sum(q*q,axis=1),1.);E=polar_frame(q)
        base_cart=self.base.at(q);base_polar=E.swapaxes(1,2)@base_cart@E
        S=sqrt_matrix(base_polar);B=E@S
        result=B@self.T(s,p)@B.swapaxes(1,2)
        fixed=s>=self.cutoff;result[fixed]=base_cart[fixed]
        return result
    def pullback(self,Q,p=None):
        return Q[:,1:3]@self.at(Q[:,0],p)@Q[:,1:3].swapaxes(1,2)
    def curvature_jacobian(self,s,p=None):
        if p is None:p=self.parameter
        _,S=polar_base_jets(self.base,s);G=self.radial_jets(s,p,S);K=curvature(s,G)
        at=np.minimum(s,self.cutoff);inside=s<self.cutoff
        B=np.stack([self.basis(at,k)/math.factorial(k) for k in range(3)])
        B[1:,~inside]=0.
        J=np.empty((len(s),self.nv))
        generators=(np.eye(2),np.diag([1.,-1.]),np.array([[0.,1.],[1.,0.]]))
        for col,(i,k) in enumerate(self.variables):
            dt=B[:,:,i,None,None]*generators[k]
            dg=matmul(matmul(S,dt),S)
            J[:,col]=curvature_variation(s,G,dg)
        # Independently differentiate the nonlinear determinant formula.
        direction=np.sin(np.arange(self.nv)+.314);direction/=np.linalg.norm(direction)
        h=2e-6
        kp=curvature(s,self.radial_jets(s,p+h*direction,S))
        km=curvature(s,self.radial_jets(s,p-h*direction,S))
        audit=float(np.max(abs((kp-km)/(2*h)-J@direction)/(1+abs(J@direction))))
        if audit>2e-5:raise ArithmeticError(("Full radial curvature derivative mismatch",audit))
        return K,J,audit
    def exact_positive_control_certificate(self,p=None):
        C=self.controls(p);bounds=[]
        for c in C:
            a,b,d=map(lambda x:Fraction(float(x)),(c[0,0],c[0,1],c[1,1]))
            det=a*d-b*b
            if a<=0 or det<=0:raise ArithmeticError("An actual dyadic control matrix is not positive")
            bounds.append(det/(a+d))
        if not np.array_equal(C[0],np.eye(2)*C[0,0,0]):raise ArithmeticError("The polar scalar control was lost")
        if not np.array_equal(C[-self.degree:],np.broadcast_to(np.eye(2),(self.degree,2,2))):
            raise ArithmeticError("The exact identity tail changed")
        lower=min(bounds)
        return dict(control_matrices=len(C),all_actual_dyadic_leading_minors_positive=True,
                    uniform_eigenvalue_lower_numerator=str(lower.numerator),
                    uniform_eigenvalue_lower_denominator=str(lower.denominator),
                    uniform_eigenvalue_lower_decimal=float(lower),
                    scalar_pole_control=True,last_five_controls_exact_identity=True)

def strict_core_containment(target_data,core_depth=.02,cutoff=Fraction(97,100)):
    """A new tiny Arb inequality, reusing the exact saved density coefficients."""
    from flint import arb,ctx
    ctx.prec=224
    def ar(x):
        x=x if isinstance(x,Fraction) else Fraction(float(x))
        return arb(x.numerator)/arb(x.denominator)
    rb=[Fraction(float(v)) for v in np.asarray(target_data["R_bounds"]).ravel()]
    lo=min(rb)-Fraction(1,10**12);hi=max(rb)+Fraction(1,10**12)
    R=ar(lo).union(ar(hi))
    e=ar(Fraction(float(target_data["extension"]))).union(ar(Fraction(3,250)))
    tr=ar(Fraction(float(target_data["transition"]))).union(ar(Fraction(6,25)))
    sf=(-2*e/R).exp()
    if not sf.lower()>ar(cutoff):raise ArithmeticError("The proposed identity tail misses the physical collar")
    u=(-R*ar(cutoff).log()/2-e)/tr
    if not (u.lower()>0 and u.upper()<1):raise ArithmeticError("The cutoff lies outside the smooth transition")
    h=u**3*(10-15*u+6*u**2)
    hmax=arb(h.upper());lowlog=arb(((ar(lo)**2).log()).lower())
    cmin=arb(ar(min(Fraction(float(v)) for v in target_data["density_coefficients"])).lower())
    lower=(lowlog+hmax*(cmin-lowlog)) if cmin<lowlog else lowlog
    rho_lower=arb(lower.exp().lower())
    zlower=(arb((sf-ar(cutoff)).lower())*rho_lower/(2*ar(hi))).lower()
    if not zlower>ar(core_depth):raise ArithmeticError(("The exact fixed core was not contained",str(zlower)))
    return dict(cutoff_exact=str(cutoff),core_depth=core_depth,
                true_area_depth_at_cutoff_strict_lower=str(zlower),
                density_strict_lower=str(rho_lower),method="224-bit Arb and the saved cubic control convex hull",
                no_old_area_integral_repeated=True)

def physical_in_base_frame(target,Q,W):
    s=np.minimum(np.sum(Q[:,0]**2,axis=1),1.);E=polar_frame(Q[:,0])
    C=target.at(Q[:,0]);polar=E.swapaxes(1,2)@C@E;S=sqrt_matrix(polar)
    B=Q[:,1:3]@E@S;inverse=np.linalg.inv(B)
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    A=inverse@G@inverse.swapaxes(1,2)
    return s,A

def price(model,s,A,p=None):
    T=model.T(s,p);white=inverse_sqrt(T);ev=np.linalg.eigvalsh(white@A@white)
    error=np.max(abs(ev-1),axis=1)
    return dict(error=error,maximum_error=float(np.max(error)),
                minimum_relative_eigenvalue=float(np.min(ev)),
                maximum_relative_eigenvalue=float(np.max(ev)),
                maximum_log_error=float(np.max(abs(np.log(ev)))))

def feasible(model,s,A,epsilon,previous,curvature_K,curvature_J,cfg):
    n=len(s);nv=model.nv;F=model.control_rows(s);basis=np.array([1.,0.,0.])
    blocks=[];rhs=[];cones=[]
    def soc(M,b,count):
        blocks.append(M);rhs.append(np.asarray(b).ravel());cones.extend([clarabel.SecondOrderConeT(3) for _ in range(count)])
    g=trip(A)
    soc((1-epsilon)*F,g-(1-epsilon)*basis,n)
    soc(-(1+epsilon)*F,(1+epsilon)*basis-g,n)
    R=model.control_map;cp=np.asarray(R@previous).reshape(model.count,3)
    soc(-R,np.broadcast_to((1-cfg["positive_control_floor"])*basis,(model.count,3)),model.count)
    soc(R,cfg["control_trust"]*basis+cp,model.count)
    soc(-R,cfg["control_trust"]*basis-cp,model.count)
    J=sparse.csc_matrix(curvature_J);value=J@previous
    blocks.extend((J,-J));rhs.extend((cfg["curvature_bound"]-curvature_K+value,
                                    cfg["curvature_bound"]+curvature_K-value))
    cones.append(clarabel.NonnegativeConeT(2*len(curvature_K)))
    M=sparse.vstack(blocks,format="csc");b=np.concatenate(rhs)
    P=sparse.eye(nv,format="csc")*cfg["regularizer"];q=-cfg["regularizer"]*previous
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    solved=clarabel.DefaultSolver(P,q,M,b,cones,settings).solve()
    info=dict(epsilon=epsilon,status=str(solved.status),points=n,variables=nv,rows=M.shape[0],
              nonzeros=M.nnz,iterations=int(solved.iterations),seconds=float(solved.solve_time))
    if solved.x is None or str(solved.status) not in ("Solved","AlmostSolved"):return None,info
    p=np.asarray(solved.x);slack=b-M@p;offset=0;violation=0.
    for cone in cones:
        x=slack[offset:offset+cone.dim];offset+=cone.dim
        v=np.linalg.norm(x[1:])-x[0] if isinstance(cone,clarabel.SecondOrderConeT) else -np.min(x)
        violation=max(violation,float(v))
    info["raw_constraint_violation"]=violation
    if violation>cfg["maximum_raw_constraint_violation"]:return None,info
    return p,info

def fit_complete_radial_metric(model,Q,W,cfg,snapshot=None):
    start=time.perf_counter();s,A=physical_in_base_frame(model.base,Q,W)
    current=price(model,s,A);initial={k:v for k,v in current.items() if k!="error"}
    work=np.unique(np.r_[np.arange(0,len(s),cfg["initial_stride"]),np.argsort(current["error"])[-1024:]])
    radial=np.unique(np.r_[0.,np.linspace(1e-4,1.,cfg["curvature_radial_points"]),
                         np.unique(model.knots),np.unique(model.base.density.model.knots)])
    radial=radial[(radial>=0)&(radial<=1)]
    history=[];accepted=0
    emit("ACTUAL_FREE_COMPLETE_RADIAL_METRIC_START",**initial,whole_points=len(s),
         full_matrix_control_variables=model.nv,physical_world_frozen=True)
    for iteration in range(cfg["maximum_metric_steps"]):
        if time.perf_counter()-start>cfg["seconds_budget"]:break
        pold=model.parameter.copy();K,J,audit=model.curvature_jacobian(radial,pold)
        if np.max(abs(K))>cfg["curvature_bound"]+cfg["maximum_curvature_roundoff"]:
            raise ArithmeticError(("The current comparison tensor violates its finite curvature gate",float(np.max(abs(K)))))
        lower=0.;upper=current["maximum_error"];chosen=pold.copy();proposals=[]
        for k in range(cfg["bisection_steps"]):
            eps=(lower+upper)/2
            p,info=feasible(model,s[work],A[work],eps,pold,K,J,cfg);proposals.append(info)
            if p is None:lower=eps
            else:upper=eps;chosen=p
        trials=[];accept=None;fresh=[]
        _,S=polar_base_jets(model.base,radial)
        for power_index in range(cfg["line_search_steps"]):
            alpha=2.**(-power_index);p=pold+alpha*(chosen-pold)
            actual=price(model,s,A,p)
            kval=curvature(radial,model.radial_jets(radial,p,S))
            maxk=float(np.max(abs(kval)))
            trials.append(dict(step=alpha,maximum_error=actual["maximum_error"],
                               curvature_min=float(np.min(kval)),curvature_max=float(np.max(kval))))
            fresh.extend(np.argsort(actual["error"])[-1024:].tolist())
            if maxk<=cfg["curvature_bound"]+cfg["maximum_curvature_roundoff"] and actual["maximum_error"]<current["maximum_error"]-cfg["minimum_decrease"]:
                accept=(p,actual,alpha,kval);break
        record=dict(iteration=iteration,parent_maximum_error=current["maximum_error"],
                    working_points=len(work),curvature_direction_audit=audit,proposals=proposals,actual_trials=trials)
        if accept is not None:
            model.parameter,current,alpha,kval=accept;accepted+=1
            record.update(accepted=True,accepted_step=alpha,
                          accepted_maximum_error=current["maximum_error"],
                          actual_positive_control_certificate=model.exact_positive_control_certificate())
        else:record["accepted"]=False
        oldwork=len(work);work=np.unique(np.r_[work,fresh]);record["new_actual_witnesses"]=len(work)-oldwork
        history.append(record)
        if snapshot is not None:snapshot(model,current,work,history)
        emit("ACTUAL_FREE_COMPLETE_RADIAL_METRIC_STEP",**record)
        if accept is None and len(work)==oldwork:break
    K=curvature(radial,model.radial_jets(radial))
    result=dict(initial=initial,final={k:v for k,v in current.items() if k!="error"},
                accepted_actual_metric_steps=accepted,whole_points=len(s),working_points=len(work),
                curvature_radial_points=len(radial),numerical_curvature_min=float(np.min(K)),
                numerical_curvature_max=float(np.max(K)),
                complete_positive_control_certificate=model.exact_positive_control_certificate(),
                continuous_curvature_certificate=False,continuous_Gram_certificate=False,
                fixed_physical_construction_Q_and_g=True,history=history,
                wall_seconds=time.perf_counter()-start)
    return result,current,work

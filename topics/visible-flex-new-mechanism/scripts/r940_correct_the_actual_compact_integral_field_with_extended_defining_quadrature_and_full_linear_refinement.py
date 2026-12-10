"""Accurate defining integrals and full-equation mixed-precision correction of the actual compact cap."""
import hashlib
import json
import sys
import time
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss
from scipy.linalg import lu_factor,lu_solve,lstsq
import r940_supply_the_integrated_waist_radial_chart_with_a_free_metric_beta_and_six_true_profile_and_physical_weight_derivatives as chart
from r940_use_a_local_clamped_radial_spline_chart_for_the_actual_compact_Darboux_equation import independent_geometry
from r940_compute_the_complete_second_response_of_the_free_cylindrical_waist import Profile
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import Position
from r940_close_the_actual_developed_frozen_waist_by_a_half_turn_and_match_both_cartesian_radial_jets_to_its_cylinder import HalfTurn
original=chart.fixed.original
LD=np.longdouble
CD=np.clongdouble


def py(x):
    if isinstance(x,np.floating):return float(x)
    if isinstance(x,np.integer):return int(x)
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError(type(x).__name__)


def emit(kind,record):
    print(kind+" "+json.dumps(record,default=py,allow_nan=False),flush=True)


@lru_cache(maxsize=6)
def wide_gauss(n):
    x=leggauss(n)[0].astype(LD)
    for iteration in range(12):
        p=np.ones(n,dtype=LD);v=x.copy()
        for k in range(1,n):
            p,v=v,((2*k+1)*x*v-k*p)/(k+1)
        derivative=n*(x*v-p)/(x*x-1)
        dx=v/derivative;x-=dx
        if abs(dx).max()<8*np.finfo(LD).eps:break
    p=np.ones(n,dtype=LD);v=x.copy()
    for k in range(1,n):p,v=v,((2*k+1)*x*v-k*p)/(k+1)
    derivative=n*(x*v-p)/(x*x-1)
    w=2/((1-x*x)*derivative*derivative)
    if abs(w.sum()-2)>LD("1e-28") or np.any(w<=0):raise ArithmeticError("extended Gauss weights")
    return (x+1)/2,w/2


def basis(y,N):
    y=np.asarray(y,dtype=LD)
    u,w=wide_gauss((N+4)//2)
    B=np.zeros((len(y),N),dtype=LD);D=np.zeros_like(B);D2=np.zeros_like(B);B[:,0]=1
    for group in np.array_split(np.arange(len(y)),max(1,(len(y)+15)//16)):
        yy=y[group];v=ch.chebvander(2*yy[:,None]*u[None,:]-1,N-2)
        B[group,1:]=yy[:,None]**4*np.einsum("rqk,q->rk",v,w*(1-u)*u*u,optimize=True)
        D[group,1:]=yy[:,None]**3*np.einsum("rqk,q->rk",v,w*u*u,optimize=True)
        D2[group,1:]=yy[:,None]**2*ch.chebvander(2*yy-1,N-2)
    return B,D,D2


class ExtendedProblem(chart.ControlledIntegralProblem):
    def __init__(self,base,K,N,controls,amplitude,y=None):
        if np.finfo(LD).nmant<112:raise ArithmeticError("this source requires at least 113-bit real arithmetic")
        super().__init__(base,K,N,controls,float(amplitude),None if y is None else np.asarray(y,float))
        self.y=self.y.astype(LD)
        self.s=(1-self.y)*(1+self.y)*(1+self.y*self.y)
        self.base_m=self.base_m.astype(LD);self.base_Ms=self.base_Ms.astype(LD)
        self.B,self.D,self.D2=basis(self.y,N)
        self.pole=basis(np.array([1],dtype=LD),N)[0][0]
        self.amplitude=LD(str(amplitude))

    def set_controls(self,c):
        self.controlled.controls=np.array(c,copy=True)
        values=self.controlled.at(np.asarray(self.y,float))
        dtype=CD if np.iscomplexobj(c) else LD
        self.base_m=np.asarray(values["m"],dtype=dtype)
        self.base_Ms=np.asarray(values["Ms"],dtype=dtype)

    def jacobian(self,state,q=1.):
        if len(self.y)!=self.N:raise ValueError("square native grid required")
        V,Vy,Vyy=self.values(state);m,Ms=self.material(state[-1])
        L0,L1,L2=self.linear_coefficients(Ms)
        fields=original.coefficient_fields(self.y,V[:,:,None],Vy[:,:,None],Vyy[:,:,None])
        size=self.nunknown
        result=np.zeros((size+1,size+1),dtype=LD)
        for mode in range(self.K+1):
            for begin in range(0,self.N,64):
                end=min(self.N,begin+64);width=end-begin
                v=np.zeros((self.K+1,self.N,width),dtype=LD)
                v1=np.zeros_like(v);v2=np.zeros_like(v)
                v[mode]=self.B[:,begin:end];v1[mode]=self.D[:,begin:end];v2[mode]=self.D2[:,begin:end]
                other=original.coefficient_fields(self.y,v,v1,v2)
                product=original.nonlinear_bilinear(self.y,m,Ms,fields,other)
                product+=original.nonlinear_bilinear(self.y,m,Ms,other,fields)
                block=(-product[:self.K+1]).reshape(size,width)
                block[mode*self.N:(mode+1)*self.N]+=(
                    L0[mode,:,None]*self.B[:,begin:end]+L1[mode,:,None]*self.D[:,begin:end]+L2[mode,:,None]*self.D2[:,begin:end])
                result[:-1,mode*self.N+begin:mode*self.N+end]=block
        step=LD("1e-28");shifted=np.asarray(state,dtype=CD);shifted[-1]+=CD(1j)*step
        result[:,-1]=self.residual(shifted).imag/step
        result[-1,self.N:2*self.N]=self.pole
        return result


def standard(parameters):
    result=np.zeros((len(parameters),parameters.shape[1]+3),dtype=LD)
    y2=np.array([".375",".5",".125"],dtype=LD)
    for i,row in enumerate(parameters):
        p=ch.chebmul(row[1:],y2);v=ch.chebint(p,m=2,lbnd=-1,scl=LD(".5"));v[0]+=row[0]
        result[i,:len(v)]=v
    return result


class ExtendedPosition(Position):
    exact_waist_derivatives=True
    def __init__(self,profile,z,K,N):
        self.parameters=np.asarray(z[:-1],dtype=LD).reshape(K+1,N);self.N=N
        co=standard(self.parameters)
        self.literal_coefficients=(co,2*ch.chebder(co,axis=1),4*ch.chebder(co,m=2,axis=1))
        self.last_key=None;self.last_values=None
        dummy=np.zeros(K+2);dummy[-1]=float(z[-1])
        super().__init__(profile,dummy,K,1)

    def radial_values(self,y):
        y=np.asarray(y);key=(y.shape,y.tobytes())
        if key!=self.last_key:
            unique,inverse=np.unique(y,return_inverse=True);wide=unique.astype(LD)
            values=[ch.chebval(2*wide-1,c.T) for c in self.literal_coefficients]
            near=wide<LD(".12")
            if near.any():
                for v,B in zip(values,basis(wide[near],self.N)):v[:,near]=self.parameters@B.T
            self.last_values=[np.asarray(v[:,inverse],float) for v in values];self.last_key=key
        return self.last_values


def norm(v):
    return np.sqrt(np.sum(v*v,dtype=LD))


def mixed_steps(J,v):
    rs=np.maximum(abs(J).max(axis=1),LD("1e-280"))
    A=J/rs[:,None];cs=np.maximum(abs(A).max(axis=0),LD("1e-280"));A/=cs[None,:]
    rhs=-v/rs;report=[];proposals=[]
    try:
        factor=lu_factor(np.asarray(A,float),check_finite=True)
        u=lu_solve(factor,np.asarray(rhs,float)).astype(LD)
        best=None
        for iteration in range(9):
            physical=norm(J@(u/cs)+v)/max(norm(v),LD("1e-280"))
            scaled=norm(rhs-A@u)/max(norm(rhs),LD("1e-280"))
            row={"iteration":iteration,"physical_relative":float(physical),"balanced_relative":float(scaled)}
            report.append(row)
            if np.isfinite(physical) and (best is None or physical<best[0]):best=(physical,u.copy())
            if physical<LD("1e-12"):break
            correction=lu_solve(factor,np.asarray(rhs-A@u,float)).astype(LD)
            if not np.isfinite(correction).all():break
            u+=correction
            if iteration>=2 and physical>max(LD(1),best[0])*100:break
        if best is not None:proposals.append(("extended-residual-refined-LU",best[1]/cs))
    except Exception as error:report.append({"failure":str(error)})
    return proposals,report


def save(out,name,P,z,extra=None):
    path=out/(name+".npz")
    decimal=np.array([np.format_float_scientific(x,precision=36,unique=False,trim="k") for x in z])
    np.savez_compressed(path,state_decimal=decimal,integral_parameters_decimal=decimal[:-1].reshape(P.K+1,P.N),
        rounded_state_for_diagnostic=np.asarray(z,float),controls=P.controlled.controls,K=P.K,N=P.N,
        amplitude=str(P.amplitude),mantissa_bits=np.finfo(LD).nmant+1,
        representation="canonical decimal integrated-Chebyshev P coefficients; V=a+integral_0^y (y-t)t^2 P(t)dt")
    return {"file":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"state":extra}


def correct(P,z,tol,iterations,out,label):
    z=np.asarray(z,dtype=LD).copy();history=[]
    for iteration in range(iterations):
        v=P.physical_rows(z);raw=P.residual(z);nv=norm(v);peak=abs(v).max()
        item={"iteration":iteration,"physical_peak":float(peak),"weighted_rms":float(nv/np.sqrt(len(v))),
              "raw_peak":float(abs(raw).max()),"pole_error":str(raw[-1]),"beta":str(z[-1])}
        history.append(item);emit("EXTENDED_CORRECTOR",dict(label=label,**item))
        if peak<tol:return z,True,history
        J=P.physical_jacobian(z)
        proposals,linear=mixed_steps(J,v);item["linear"]=linear;accepted=False
        def trial(step,method):
            for power in range(23):
                alpha=LD(2)**(-power);candidate=z+alpha*step
                if not np.isfinite(candidate).all() or abs(candidate[-1])>60:continue
                with np.errstate(over="ignore",invalid="ignore",divide="ignore"):
                    vv=P.physical_rows(candidate)
                if np.isfinite(vv).all() and norm(vv)<nv*(1-LD("1e-5")*alpha):
                    return candidate,{"method":method,"fraction":float(alpha),"physical_peak":float(abs(vv).max())}
            return None,{"method":method,"rejected":True}
        attempts=[]
        for method,step in proposals:
            q,detail=trial(step,method);attempts.append(detail)
            if q is not None:z=q;accepted=True;break
        if not accepted:
            # A complete physical least-squares problem, with all retained rows.
            # Rank truncation affects the proposal only; the nonlinear acceptance
            # always recomputes every defining equation in extended precision.
            columns=np.sqrt(np.sum(J*J,axis=0))
            scale=1/np.maximum(columns,LD("1e-240"))
            Q=np.asarray(J*scale[None,:],float);rhs=np.asarray(-v,float)
            for cutoff in (1e-13,1e-11):
                u,_,rank,_=lstsq(Q,rhs,cond=cutoff,lapack_driver="gelsy",check_finite=True)
                step=scale*u.astype(LD);q,detail=trial(step,"complete-physical-pivoted-QR")
                detail.update(rank=int(rank),cutoff=cutoff,linear_relative=float(norm(J@step+v)/max(nv,LD("1e-280"))))
                attempts.append(detail)
                if q is not None:z=q;accepted=True;break
        item["attempts"]=attempts
        item["actual_state"]=save(out,label+"-iteration-"+str(iteration),P,z)
        (out/(label+"-progress.json")).write_text(json.dumps(history,default=py,indent=2)+"\n")
        if not accepted:return z,False,history
    v=P.physical_rows(z)
    return z,bool(abs(v).max()<tol),history


def actual_geometry(P,z,fine=False):
    full=independent_geometry(P,z)
    if not full["positive_horizontal_metric"]:return {"Gauss":full,"closed":None}
    pos=ExtendedPosition(P.controlled,z,P.K,P.N)
    modes=4*P.K+20;samples=4*modes+64
    closed=HalfTurn(P.controlled,np.asarray(z,float),P.K,P.N,modes=modes,samples=samples,position=pos)
    nr=(4 if fine else 3)*P.N+(57 if fine else 29)
    nt=16*P.K+(248 if fine else 184)
    y=(1-np.cos(np.pi*(np.arange(nr)+.451)/nr))/2
    info,values=closed.evaluate(np.r_[0.,y,1.],nt,8,centered=True)
    info["sample_radius_about_origin"]=float(np.linalg.norm(values["xyz"],axis=-1).max())
    info["sample_double_cap_pole_distance"]=float(2*values["xyz"][-1,0,2])
    return {"Gauss":full,"closed":info,"literal_height_precision_bits":np.finfo(LD).nmant+1}


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=Path(cfg["restored_state"])
    if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg["restored_state_sha256"]:raise ArithmeticError("wrong actual parent")
    a=np.load(f);K,N=int(a["K"]),int(a["N"]);controls=a["controls"].copy();amp=float(a["amplitude"])
    if "integral_parameters" not in a or not np.array_equal(a["integral_parameters"].ravel(),a["state"][:-1]):
        raise ArithmeticError("the source is not the saved native integral field")
    z=a["state"].astype(LD);base=Profile();P=ExtendedProblem(base,K,N,controls,amp)
    sample=np.array([0.,.00001,.037,.311,.691,1.],dtype=LD);B,D,D2=basis(sample,N)
    basis_errors=[float(abs(B[:,1]-sample**4/12).max()),float(abs(D[:,1]-sample**3/3).max()),float(abs(D2[:,1]-sample**2).max())]
    if max(basis_errors)>1e-27:raise ArithmeticError(("defining integral identity",basis_errors))
    old=chart.ControlledIntegralProblem(base,K,N,controls,amp)
    initial={"mantissa_bits":np.finfo(LD).nmant+1,"eps":str(np.finfo(LD).eps),"basis_constant_identity":basis_errors,
             "old_double_physical_peak":float(abs(old.physical_rows(np.asarray(z,float))).max()),
             "extended_physical_peak":float(abs(P.physical_rows(z)).max()),
             "raw_peak":float(abs(P.residual(z)).max()),"actual_parent":cfg["restored_state_sha256"]}
    emit("EXTENDED_INPUT",initial)
    save(out,"native-integral-exact-start",P,z,initial)
    J=P.physical_jacobian(z);scale=np.maximum(abs(J).max(axis=0),LD("1e-240"))
    direction=np.sin(np.arange(len(z),dtype=LD)*LD(".371"))/scale
    target=J@direction;direction/=norm(target);target=J@direction
    h=LD("1e-28")/max(LD(1),abs(direction).max())
    exact=P.physical_rows(z.astype(CD)+CD(1j)*h*direction).imag/h
    initial["full_directional_error"]=float(norm(exact-target))
    if initial["full_directional_error"]>1e-20:raise ArithmeticError(("full extended derivative",initial))
    del J
    emit("EXTENDED_INITIAL",initial)
    began=time.monotonic();accepted=[];failed=[]
    for index,target_amplitude in enumerate([amp]+cfg["target_amplitudes"]):
        previous=z.copy();previous_amp=P.amplitude;P.amplitude=LD(str(target_amplitude))
        label="amplitude-"+str(index)+"-K"+str(P.K)
        actual,ok,history=correct(P,previous,LD(str(cfg["construction_tolerance"])),cfg["corrector_steps"],out,label)
        geometry=actual_geometry(P,actual)
        good=ok and geometry["closed"] is not None
        good=good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
        good=good and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        item={"target":target_amplitude,"corrector_closed":ok,"final_physical_peak":float(abs(P.physical_rows(actual)).max()),
              "geometry":geometry,"accepted":bool(good),"history":history,
              "state":save(out,label+"-actual-final",P,actual)}
        emit("EXTENDED_TARGET", {k:v for k,v in item.items() if k!="history"})
        (out/(label+"-result.json")).write_text(json.dumps(item,default=py,indent=2)+"\n")
        if not good:
            failed.append(item);P.amplitude=previous_amp;break
        z=actual;accepted.append(item)
    final=save(out,"actual-final-extended-integral",P,z)
    result={"input":initial,"accepted_targets":[a["target"] for a in accepted],"failed_targets":[a["target"] for a in failed],
            "final_state":final,"elapsed":time.monotonic()-began,
            "scope":"construction with accurate defining integrals and a free beta; no fixed-g time family"}
    (out/"complete-extended-integral-continuation.json").write_text(json.dumps(result,default=py,indent=2)+"\n")
    emit("EXTENDED_FINAL",result)


if __name__=="__main__":main()

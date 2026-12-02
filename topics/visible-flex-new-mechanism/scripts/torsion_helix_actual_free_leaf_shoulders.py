"""Fit a single protected shoulder graph and its true periodic material leaves from returned position jets."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

from torsion_helix_entropic_graft_shoulders import Frames

CLOUD = "2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732"
LOCAL = "036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff"
GRAFT = "8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8"
REGULAR = "4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce"
PHASE = Q(2351055684150053,2251799813685248)
WIDTH = Q(3,50)
INNER = Q(3,200)
FIELDS = ("x","Xs","Xu","Xss","Xsu","Xuu")


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dot(a,b):
    return np.sum(a*b,axis=-1)


def primitive(x,ds):
    panel=.5*ds*(x+np.roll(x,-1,axis=0))
    return np.concatenate((np.zeros_like(panel[:1]),np.cumsum(panel[:-1],axis=0)),axis=0),np.sum(panel,axis=0)


def rectangle(path):
    with np.load(path,allow_pickle=False) as raw:
        s,u=raw["s"],raw["u"]
        ss,uu=np.unique(s),np.unique(u)
        if len(ss)*len(uu)!=len(s):raise ValueError("Position jets do not form an addressed material rectangle")
        idx=np.lexsort((u,s))
        if not np.array_equal(s[idx],np.repeat(ss,len(uu))) or not np.array_equal(u[idx],np.tile(uu,len(ss))):
            raise ValueError("Duplicated or missing material label")
        Y={name:raw[name][idx].reshape(len(ss),len(uu),3) for name in FIELDS}
        original=raw["kmax"][idx].reshape(len(ss),len(uu))
    return ss,uu,Y,original


def actual_fields(Y,ds):
    S,U=Y["Xs"],Y["Xu"]
    normal=np.cross(U,S);D=np.linalg.norm(normal,axis=-1)
    if np.min(D)<=1.e-6:raise FloatingPointError("The sampled physical metric became singular")
    normal=normal/D[...,None]
    E,F,G=dot(S,S),dot(S,U),dot(U,U)
    L,M,N=(dot(normal,Y[name]) for name in ("Xss","Xsu","Xuu"))
    mean=(G*L+E*N-2*F*M)/(2*D**2)
    gauss=(L*N-M*M)/D**2
    peak=np.abs(mean)+np.sqrt(np.maximum(0.,mean*mean-gauss))
    Et=2*dot(S,Y["Xsu"])
    Ft=dot(Y["Xsu"],U)+dot(S,Y["Xuu"])
    Gt=2*dot(U,Y["Xuu"])
    Dt=(Et*G+E*Gt-2*F*Ft)/(2*D)
    q=E/D
    qt=(Et-q*Dt)/D
    j,A=primitive(q,ds);jt,At=primitive(qt,ds)
    p=j/A
    # A C = F/D - A p_t. This avoids a division by a small period.
    f=F/D
    ac=f-jt+p*At
    logQ=np.log(E/D**2)
    return dict(area=D,normal=normal,kmax=peak,q=q,qt=qt,A=A,At=At,p=p,
                logQ=logQ,ac=ac,f=f,j=j,jt=jt)


def flat_modes(ss,uu,period,side,maxmode):
    width=float(WIDTH-INNER);t=(side*uu-float(INNER))/width
    ok=(t>0.)&(t<1.)
    e=np.zeros_like(t);g=np.zeros_like(t);k=np.zeros_like(t)
    u=t[ok];den=u*(1-u);k1=1-2*u
    e[ok]=np.exp(4-1/den)
    g[ok]=k1/den**2
    k[ok]=-2/den**2-2*k1*k1/den**3
    modes=[];columns={n:[] for n in ("v","s","u","ss","su","uu")}
    for m in range(maxmode+1):
        omega=2*np.pi*m/period
        for trig in (("c",) if m==0 else ("c","s")):
            h=np.cos(omega*ss) if trig=="c" else np.sin(omega*ss)
            hs=-omega*np.sin(omega*ss) if trig=="c" else omega*np.cos(omega*ss)
            for j in range(3):
                b=2*t-1
                p=b**j
                pt=2*j*b**(j-1) if j else np.zeros_like(t)
                ptt=4*j*(j-1)*b**(j-2) if j>=2 else np.zeros_like(t)
                v=e*p
                du=side/width*e*(g*p+pt)
                duu=e*((g*g+k)*p+2*g*pt+ptt)/width**2
                values=(h[:,None]*v,hs[:,None]*v,h[:,None]*du,
                        -omega**2*h[:,None]*v,hs[:,None]*du,h[:,None]*duu)
                for field,value in zip(columns,values,strict=True):
                    columns[field].append(value)
                modes.append((m,trig,j))
    return modes,{k:np.stack(v,axis=-1) for k,v in columns.items()}


class Shoulder:
    def __init__(self,ss,uu,Y,frames,side,maxmode,diam):
        self.ss,self.uu,self.base=ss,uu,Y;self.side=side;self.ds=frames.L/len(ss);self.diam=diam
        if not np.allclose(np.diff(ss),self.ds,rtol=1e-10,atol=1e-13):
            raise ValueError("Received phases are not a uniform closed grid")
        self.modes,self.B=flat_modes(ss,uu,frames.L,side,maxmode)
        self.frames=[tuple(frames.spl(ss,k)[:,coord,None,:] for k in range(3)) for coord in (2,1)]
        self.unknowns=2*len(self.modes)
        self.norms=np.array([16+2*m[2] for m in self.modes])
        self.free=(np.abs(uu)>float(INNER)+1e-12)&(np.abs(uu)<float(WIDTH)-1e-12)

    def coefficients(self,x):
        v,psi=x.reshape(2,-1)
        def bounded(a):
            return a/(1+np.sum(np.sqrt(a*a+1.e-14)))
        return .033*bounded(v),.72*float(WIDTH-INNER)*bounded(psi)/self.norms

    def guard(self,x):
        a,b=self.coefficients(x)
        av=sum(abs(Q(float(w))) for w in a)
        bv=sum(int(n)*abs(Q(float(w))) for n,w in zip(self.norms,b,strict=True))/(WIDTH-INNER)
        if av>Q(34,1000) or bv>Q(3,4):
            raise ArithmeticError("The true whole-height or entire transverse monotonicity bound failed")
        return dict(height_l1=str(av),transverse_derivative_l1=str(bv),minimum_true_transverse_derivative=str(1-bv),
                    true_height_abs_upper=str(Q(91,10000)+av))

    def shape(self,x):
        Y={k:v.copy() for k,v in self.base.items()}
        for co,(D,Ds,Dss) in zip(self.coefficients(x),self.frames,strict=True):
            a,as_,au,ass,asu,auu=[(v@co)[...,None] for v in self.B.values()]
            Y["x"]+=a*D;Y["Xs"]+=as_*D+a*Ds;Y["Xu"]+=au*D
            Y["Xss"]+=ass*D+2*as_*Ds+a*Dss
            Y["Xsu"]+=asu*D+au*Ds;Y["Xuu"]+=auu*D
        return Y

    def residual(self,x):
        z=actual_fields(self.shape(x),self.ds)
        a=z["logQ"][:,self.free];b=z["ac"][:,self.free]
        weight=np.sqrt(np.maximum(z["q"][:,self.free],1e-12)/np.mean(z["q"][:,self.free],axis=0))
        a=weight*(a-np.mean(a*weight*weight,axis=0))
        b=weight*(b-np.mean(b*weight*weight,axis=0))
        curv=np.maximum(z["kmax"][:,self.free]*(self.diam/10)-.995,0.)
        # The peak penalties are soft surrogates only. Full held data are read after fitting.
        return np.r_[a.ravel(),b.ravel(),.35*curv.ravel(),.30*np.max(np.abs(a),axis=0),
                     .30*np.max(np.abs(b),axis=0),.6*np.max(curv,axis=0),.002*x]


def material_read(Y,ss,uu,period,normal_phase,report_dense=True):
    ds=period/len(ss);z=actual_fields(Y,ds)
    samples=[]
    def endpoints(v,j):return v[:,j],np.roll(v[:,j],-1)
    peak=0.;restricted_upper=0.;all_upper=0.;all_k=float(np.max(z["kmax"]))
    for j,u in enumerate(uu):
        q,q1=endpoints(z["q"],j);qt,qt1=endpoints(z["qt"],j)
        f,f1=endpoints(z["f"],j);log,log1=endpoints(z["logQ"],j)
        ten=z["q"].shape[0];A,At=z["A"][j],z["At"][j]
        # Along a cell, q,qt,F/D,logQ are interpolated linearly in the original s.
        # The normalized primitive p and A*C are consequently quadratic in the cell fraction.
        p0=z["p"][:,j];y0=z["ac"][:,j]
        y1=f1-f-ds*qt+ds*q*At/A
        y2=.5*ds*((q1-q)*At/A-(qt1-qt))
        interior=np.zeros_like(y1)
        np.divide(-y1,2*y2,out=interior,where=np.abs(y2)>1e-30)
        interior=np.clip(interior,0,1)
        mid=y0+y1*interior+y2*interior**2
        yrange=max(y0.max(),mid.max())-min(y0.min(),mid.min())
        lrange=log.max()-log.min()
        clip=min(normal_phase,.5)
        liplog=float(np.max(np.abs((log1-log)*A/ds)/np.minimum(q,q1)))
        lipac=float(max(np.max(abs(y1)*A/(ds*q)),np.max(abs(y1+2*y2)*A/(ds*q1))))
        upper=min(lrange,clip*liplog)+2*np.arcsinh(min(yrange,clip*lipac)/2)
        whole=lrange+2*np.arcsinh(yrange/2)
        def read(target):
            p=np.mod(target,1.)
            k=np.clip(np.searchsorted(p0,p,side="right")-1,0,ten-1)
            b=(p-p0[k])*A/ds
            # q*x+(q1-q)*x^2/2=b. The stable positive-root formula also covers q=q1.
            x=2*b/(q[k]+np.sqrt(np.maximum(0.,q[k]**2+2*(q1[k]-q[k])*b)))
            x=np.clip(x,0,1)
            return log[k]+x*(log1[k]-log[k]),y0[k]+x*(y1[k]+x*y2[k])
        roots=np.arange(4*ten)/(4*ten)
        l0,c0=read(roots)
        phase_error=0.;visible_at=None;ine=0.
        for phase in np.linspace(0,normal_phase,17 if report_dense else 5):
            l1,c1=read(roots+phase)
            value=np.abs(l1-l0)+2*np.arcsinh(abs(c1-c0)/2)
            idx=int(np.argmax(value))
            if value[idx]>phase_error:
                phase_error=float(value[idx]);visible_at=[float(roots[idx]),float(phase)]
            if phase==normal_phase:ine=float(np.max(value))
        peak=max(peak,phase_error);restricted_upper=max(restricted_upper,upper);all_upper=max(all_upper,whole)
        samples.append(dict(u=float(u),period=float(A),phase_log_gram_sample=phase_error,endpoint_log_gram_sample=ine,
            witness_p_phase=visible_at,all_phase_pl_upper=float(whole),requested_phase_pl_upper=float(upper),
            logQ_osc=float(lrange),A_C_osc=float(yrange)))
    where=np.unravel_index(np.argmax(z["kmax"]),z["kmax"].shape)
    return dict(phase_log_sample=float(peak),all_station_requested_phase_pl_upper=float(restricted_upper),
        all_station_all_phase_pl_upper=float(all_upper),sampled_max_principal_curvature=all_k,
        sampled_curvature_at=[float(ss[where[0]]),float(uu[where[1]])],minimum_sampled_area=float(z["area"].min()),
        individual_rulings=samples),z["normal"]


def chord_radius(X,N):
    X=X.reshape(-1,3);N=N.reshape(-1,3)
    best=np.inf;pair=None
    for start in range(0,len(X),96):
        d=X[None]-X[start:start+96,None];norm=dot(d,d);proj=np.abs(np.einsum("ijk,ik->ij",d,N[start:start+96]))
        rad=np.full_like(norm,np.inf);np.divide(norm,2*proj,out=rad,where=(norm>1e-18)&(proj>1e-14))
        loc=np.unravel_index(np.argmin(rad),rad.shape)
        if rad[loc]<best:best=float(rad[loc]);pair=[int(start+loc[0]),int(loc[1])]
    return dict(sampled_all_ordered_shoulder_normal_radius=best,pair=pair)



def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("return","state","cloud","output"):
        ap.add_argument("--"+key,required=True,type=Path,dest="report" if key=="return" else key)
    ap.add_argument("--maxmode",type=int,default=2);ap.add_argument("--nfev",type=int,default=14)
    a=ap.parse_args();start=time.perf_counter_ns();a.output.mkdir(parents=True,exist_ok=True)
    if (digest(a.report)!="517004079aee15755037173ae70ce08dd0bf201e58ca57f0bf62c594d27c6c0e" or
        digest(a.state)!="cdea0fe47186d9d5fdd300f9d9f97f7f91cfa201b8d8da36f501cfb72dc46d52" or digest(a.cloud)!=CLOUD):
        raise ValueError("This fit requires the first actual all-flat 0.06 state and its genuine frames")
    doc=json.loads(a.report.read_bytes());parent=doc["wider_existence"];sub=parent["source"]
    if [sub[k] for k in ("local","graft","regular","cloud")]!=[LOCAL,GRAFT,REGULAR,CLOUD]:
        raise ValueError("Mismatched analytic physical surface")
    entry,=[v for v in doc["profiles"] if v["profile"]=="flat_to_all_orders"]
    if digest(a.state)!=entry["state_sha256"] or entry["width"]!=float(WIDTH) or entry["protected_width"]!=float(INNER):
        raise ValueError("Received shoulder address differs from the selected analytic definition")
    if not (1<=a.maxmode<=4 and 2<=a.nfev<=60):raise ValueError("Unsupported finite fit")
    frame=Frames(a.cloud);normal_phase=float(PHASE)/frame.L
    if not 0<normal_phase<.5:raise ValueError("The phase is not the addressed positive short translation")
    dup=Q(parent["whole_D_upper"]["exact"]);dlo=Q(doc["true_protected_Dlower"])
    if (Q(parent["E"])/Q(parent["m"])>=Q(91,10000) or dup!=Q(9651569049619,4398046511104)
        or Q(parent["marked_lower_over_D"]["exact"])<=Q(3,10)):
        raise ValueError("The initial actual closed height and full diameter budget are needed")
    s,u,Y,oldpeak=rectangle(a.state)
    if len(s)!=72 or not np.isclose(u[0],-float(WIDTH)) or not np.isclose(u[-1],float(WIDTH)):
        raise ValueError("Unexpected sample rectangle")
    ans=dict(source_sha256=digest(Path(__file__)),actual_parent=digest(a.report),actual_state=digest(a.state),
        L=frame.L,material_phase_fraction=normal_phase,assigned_phase_in_s=str(PHASE),Dupper=str(dup),trueDlower=str(dlo),
        controlled_true_shape=parent["marked_lower_over_D"],rounds=[],trials=[],status="entered",
        scope="Geometry and relative fixed-g comparisons at the returned two physical shoulders only. "
              "Piecewise interpolation bounds are numerical bounds on the longitudinal interpolants at stored transverse leaves. "
              "No whole exterior, post-graft reach or 1e-6 common metric is inferred.")
    def save():
        ans["science_ns"]=time.perf_counter_ns()-start
        p=a.output/"return.tmp";p.write_text(json.dumps(ans,allow_nan=False,separators=(",",":"))+"\n");p.replace(a.output/"return.json")
    def metrics(Y,s,u,short=False):
        data,normals=material_read(Y,s,u,frame.L,normal_phase,not short)
        data.update(chord_radius(Y["x"],normals))
        data["sampled_curvature_times_Dupper"]=data["sampled_max_principal_curvature"]*float(dup)
        data["sampled_chord_radius_by_Dupper"]=data["sampled_all_ordered_shoulder_normal_radius"]/float(dup)
        return data
    save()
    try:
        replay=actual_fields(Y,frame.L/len(s))
        drift=float(np.max(abs(replay["kmax"]-oldpeak)))
        if drift>2.e-7 or abs(replay["kmax"].max()-entry["sampled_max_principal_abs"])>2.e-7:
            raise ArithmeticError("The received physical second form did not replay")
        ans["replay_curvature_difference"]=drift
        ans["baseline"]=metrics(Y,s,u);save()
        tiny=np.abs(u)<=float(INNER)+1.e-12
        band={k:v[:,tiny] for k,v in Y.items()}
        ans["protected_phase_control"]=material_read(band,s,u[tiny],frame.L,normal_phase)[0]
        good=np.abs(u)>=float(INNER)-1.e-12
        sides=[];controls=[]
        for side in (-1,1):
            use=(u*side>0)&good
            base={k:v[:,use] for k,v in Y.items()}
            # Fit using only alternate real longitudinal stations and test subsequently on all original positions.
            given=Shoulder(s[::2],u[use],{k:v[::2] for k,v in base.items()},frame,side,a.maxmode,float(dup))
            full=Shoulder(s,u[use],base,frame,side,a.maxmode,float(dup))
            init=np.zeros(given.unknowns);r0=given.residual(init)
            fit=least_squares(given.residual,init,method="trf",max_nfev=a.nfev,ftol=1e-8,xtol=2e-8,
                              gtol=1e-8,x_scale=1.,diff_step=2.e-5)
            info=dict(side=side,status=int(fit.status),nfev=int(fit.nfev),message=fit.message,
                    initial_train_norm=float(np.linalg.norm(r0)),fitted_train_norm=float(np.linalg.norm(fit.fun)),
                    initial_all_stations_norm=float(np.linalg.norm(full.residual(init))),
                    fitted_all_stations_norm=float(np.linalg.norm(full.residual(fit.x))),true_guard=full.guard(fit.x),
                    modes=full.modes,free_coordinates=fit.x.tolist())
            ans["rounds"].append(info);save()
            sides.append((use,full));controls.append(fit.x)
        for damping in (.25,.5,1.):
            combined={k:v.copy() for k,v in Y.items()};guards=[];co=[]
            for (use,side),candidate in zip(sides,controls,strict=True):
                vec=candidate*damping
                proposed=side.shape(vec)
                for key in combined:combined[key][:,use]=proposed[key]
                guards.append(side.guard(vec));co.append(np.stack(side.coefficients(vec)))
            read=metrics(combined,s,u)
            chk=a.output/("leaf-height-"+str(damping).replace(".","p")+".npz")
            np.savez_compressed(chk,**combined,s=s,u=u,actual_parent=np.array(digest(a.state)),
                physical_coefficients=np.stack(co),maxmode=a.maxmode,period=frame.L)
            trial=dict(damping=damping,identity=dict(name=chk.name,sha256=digest(chk),bytes=chk.stat().st_size),
                       exact_coefficient_guards=guards,metrics=read)
            ans["trials"].append(trial);save()
        def compact(x):
            return {k:x[k] for k in ("phase_log_sample","all_station_requested_phase_pl_upper","all_station_all_phase_pl_upper",
                        "sampled_max_principal_curvature","sampled_curvature_at","sampled_curvature_times_Dupper",
                        "minimum_sampled_area","sampled_all_ordered_shoulder_normal_radius","sampled_chord_radius_by_Dupper")}
        ans["status"]="completed one fixed finite shoulder and foliation fit"
        save();print("ACTUAL_GLOBAL_LEAF_SHOULDER "+json.dumps(dict(baseline=compact(ans["baseline"]),
            trials=[dict(damping=r["damping"],checkpoint=r["identity"],**compact(r["metrics"])) for r in ans["trials"]],
            protected_control=ans["protected_phase_control"]["all_station_requested_phase_pl_upper"],
            training=[{k:r[k] for k in ("side","nfev","status","initial_train_norm","fitted_train_norm",
                      "initial_all_stations_norm","fitted_all_stations_norm")} for r in ans["rounds"]])),flush=True)
    except Exception as exc:
        ans["status"]="partial";ans["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()

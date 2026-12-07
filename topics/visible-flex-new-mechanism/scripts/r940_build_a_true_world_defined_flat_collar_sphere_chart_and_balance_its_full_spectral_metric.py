"""A true world-defined sphere chart, preserving the entire arclength hard collar.

Planar angular and radial diffeomorphisms are composed separately. Near the
origin the planar map is exactly linear; on the entire waist it is exactly
exp(i sigma s). The height uses actual world y, never a strong-axis material
clock. A finite full-mesh minimax radial density is fitted by constraint
generation in a sixteen-variable linear program.
"""
from pathlib import Path
import ast,json,sys,time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
import joint_carrier_solve as S
from joint_rotational_metric import FlatCollarRadialDensity
from joint_log_metric import JointRotationalMetric
from reference_build import named

def make_profile():
    root=Path(__file__).parent
    config=dict(seat_source=str(root/"seat_seed.py"),parallel_source=str(root/"seat_seed.py"),
                tangent_angle_amplitude=-.08)
    source=(root/"changed_waist.py").read_text()
    env=dict(Path=Path,config=config,np=np,ast=ast,solve_ivp=solve_ivp)
    segment=source[source.index("seat_source ="):source.index("period = float(g")]
    exec(compile(segment,str(root/"changed_waist.py"),"exec"),env)
    return env["g"]

class PlaneCircle:
    def __init__(self,g,cfg):
        self.g=g;self.profile=g["profile"];self.P=float(g["P"]);self.sigma=2*np.pi/self.P
        self.Jet=g["Jet"];self.smooth=g["smoothstep"];self.select=g["select"]
        self.inner=cfg["planar_linear_radius"];self.outer=cfg["planar_homogeneous_radius"]
        self.width=np.log(self.outer/self.inner)
        self.scale=np.sqrt(float(g["A"])*float(g["b"]))
        ss=np.linspace(0,self.P,cfg["waist_inverse_seed_points"])
        xy,*_=self.profile(ss)
        angle=np.unwrap(np.arctan2(xy[:,1],xy[:,0]))
        angle[0]=0.;angle[-1]=2*np.pi
        if np.any(np.diff(angle)<=0):raise ArithmeticError("The actual convex waist is not radially monotone")
        self.seed=PchipInterpolator(angle,ss)
        self.seed_radial_range=[float(np.linalg.norm(xy,axis=1).min()),float(np.linalg.norm(xy,axis=1).max())]
        if self.seed_radial_range[0]<=self.outer:
            raise ArithmeticError("The homogeneous chart does not cover the entire actual waist")
    def geometry(self,s):
        x,n,t,k,ks=self.profile(np.mod(s,self.P))
        xx=-k[:,None]*n;r2=np.sum(x*x,axis=1)
        ls=np.sum(x*t,axis=1)/r2
        lss=(np.sum(t*t+x*xx,axis=1)/r2)-2*ls*ls
        angle=np.mod(np.arctan2(x[:,1],x[:,0]),2*np.pi)
        ts=(x[:,0]*t[:,1]-x[:,1]*t[:,0])/r2
        tss=(x[:,0]*xx[:,1]-x[:,1]*xx[:,0])/r2-2*ts*ls
        return x,.5*np.log(r2),ls,lss,angle,ts,tss
    def inverse(self,theta):
        s=np.mod(self.seed(theta),self.P)
        worst=np.inf
        for iteration in range(10):
            values=self.geometry(s)
            error=(values[4]-theta+np.pi)%(2*np.pi)-np.pi
            worst=float(abs(error).max(initial=0))
            if worst<4e-13:break
            if values[5].min()<=0:raise ArithmeticError("A true waist polar derivative is nonpositive")
            s=np.mod(s-error/values[5],self.P)
        if worst>2e-11:raise ArithmeticError(("The actual waist polar inverse did not converge",worst))
        return s,values,worst
    def scalar(self,W,axis):
        return self.Jet(*(W[:,j,axis] for j in range(6)))
    def angle(self,x,z):
        J=self.Jet
        X=x.c;Z=z.c;den=X[0]**2+Z[0]**2
        cs=X[0]*Z[1]-Z[0]*X[1];cv=X[0]*Z[2]-Z[0]*X[2]
        ds=2*(X[0]*X[1]+Z[0]*Z[1]);dv=2*(X[0]*X[2]+Z[0]*Z[2])
        return J(np.mod(np.arctan2(Z[0],X[0]),2*np.pi),cs/den,cv/den,
            (X[0]*Z[3]-Z[0]*X[3])/den-cs*ds/den**2,
            (X[2]*Z[1]+X[0]*Z[4]-Z[2]*X[1]-Z[0]*X[4])/den-cs*dv/den**2,
            (X[0]*Z[5]-Z[0]*X[5])/den-cv*dv/den**2)
    def evaluate(self,W,vertical_warp):
        J=self.Jet;n=len(W)
        Y=np.zeros_like(W)
        Y[:,:,0]=W[:,:,0]/self.scale;Y[:,:,2]=W[:,:,2]/self.scale
        y=self.scalar(W,1)
        ay=self.select(y.v>=0,y,-y)
        excess=self.select(ay.v>1.08,ay-1.08,0.)
        eta=y+vertical_warp*self.select(y.v>=0,excess**3,-excess**3)
        u=self.sigma*eta
        hy=u.unary(np.sinh(u.v),np.cosh(u.v),np.sinh(u.v))
        for j in range(6):Y[:,j,1]=hy.c[j]
        active=np.sum(W[:,0,[0,2]]**2,axis=1)>self.inner*self.inner
        A=W[active];x=self.scalar(A,0);z=self.scalar(A,2)
        rr=x*x+z*z
        ell=rr.unary(.5*np.log(rr.v),.5/rr.v,-.5/(rr.v**2))
        theta=self.angle(x,z)
        s,geo,inv_error=self.inverse(theta.v)
        ts,tss=geo[5],geo[6]
        delta=(self.sigma*s-theta.v+np.pi)%(2*np.pi)-np.pi
        angle_change=theta.unary(delta,self.sigma/ts-1.,-self.sigma*tss/(ts**3))
        w=self.smooth((ell-np.log(self.inner))/self.width)
        phi=theta+w*angle_change
        geom=self.geometry(phi.v/self.sigma)
        lograd=phi.unary(geom[1],geom[2]/self.sigma,geom[3]/(self.sigma**2))
        exponent=ell-np.log(self.scale)+w*(np.log(self.scale)-lograd)
        rho=exponent.unary(np.exp(exponent.v),np.exp(exponent.v),np.exp(exponent.v))
        bx=rho*phi.cos();bz=rho*phi.sin()
        for j in range(6):Y[active,j,0]=bx.c[j];Y[active,j,2]=bz.c[j]
        tt=np.clip((ell.v-np.log(self.inner))/self.width,0,1)
        wl=30*tt*tt*(1-tt)**2/self.width
        stage1=1+w.v*(self.sigma/ts-1)
        stage2=1+wl*(np.log(self.scale)-geom[1])
        if min(stage1.min(),stage2.min())<=0:
            raise ArithmeticError("A true planar diffeomorphism factor became nonpositive")
        return Y,dict(waist_polar_inverse_error=inv_error,
            minimum_planar_angular_factor=float(stage1.min()),
            minimum_planar_log_radial_factor=float(stage2.min()),
            planar_linear_scale=self.scale,waist_seed_radial_range=self.seed_radial_range,
            vertical_warp=vertical_warp,hard_halfheight=1.08)

def minimax_density(W,Y,radial,weights,cfg):
    baseline=JointRotationalMetric(W,Y,radial,np.zeros(radial.count),weights)
    low=baseline.common.loge[:,0];high=baseline.common.loge[:,1]
    design=radial.evaluate(baseline.Q[:,0,1],np.zeros(radial.count))[2]
    ids=np.unique(np.r_[np.linspace(0,len(W)-1,cfg["radial_initial_constraints"],dtype=int),
                       np.argsort(high-low)[-64:]])
    history=[];coeff=None;gap=np.inf
    for iteration in range(cfg["radial_exchange_iterations"]):
        B=design[ids];ones=np.ones((len(ids),1))
        A=np.vstack([np.hstack([B,-ones]),np.hstack([-B,-ones])])
        b=np.r_[low[ids],-high[ids]]
        c=np.r_[np.zeros(radial.count),1.]
        ans=linprog(c,A_ub=A,b_ub=b,bounds=[(-cfg["radial_coefficient_box"],cfg["radial_coefficient_box"])]*radial.count+[(0,None)],
                    method="highs")
        if not ans.success:raise ArithmeticError(("The actual minimax radial linear program failed",ans.message))
        coeff=np.asarray(ans.x[:-1]);pred=design@coeff
        error=np.maximum(pred-low,high-pred)
        actual=float(error.max());lower=float(ans.x[-1]);gap=actual-lower
        history.append(dict(iteration=iteration,active_sites=len(ids),linear_program_lower_bound=lower,
                            actual_full_log_peak=actual,actual_gap=gap))
        if gap<=cfg["radial_exchange_tolerance"]:break
        more=np.argsort(error)[-cfg["radial_new_constraints"]:]
        enlarged=np.unique(np.r_[ids,more])
        if len(enlarged)==len(ids):break
        ids=enlarged
    state=JointRotationalMetric(W,Y,radial,coeff,weights)
    if abs(state.diagnostics()["maximum_absolute_log_eigenvalue"]-history[-1]["actual_full_log_peak"])>5e-7:
        raise ArithmeticError("The actual nonlinear radial target disagrees with its exact log-linear prediction")
    return state,dict(history=history,coefficient_box=cfg["radial_coefficient_box"],
        final_full_gap=gap,finite_full_mesh_minimax_certified_to_tolerance=bool(gap<=cfg["radial_exchange_tolerance"]),
        coefficients=coeff.tolist())

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    old=np.load(named(root,cfg["actual_original_member"]))
    W=np.asarray(old["physical_six"]);mask=np.asarray(old["mask_six"])
    faces=np.asarray(old["faces"],int);weights=np.asarray(old["full_material_area_weights"])
    oldQ=np.asarray(old["coordinate_six"])
    g=make_profile();map2=PlaneCircle(g,cfg)
    if abs(map2.P-float(old["period"]))>1e-10:raise ArithmeticError("The true saved waist has a different material period")
    radial=FlatCollarRadialDensity(map2.P,1.08,cfg["radial_coefficients"])
    hard=mask[:,0,0]==0
    candidates=[];best=None
    for warp in cfg["vertical_warp_candidates"]:
        Y,construction=map2.evaluate(W,warp)
        Q,length,_=S.sphere_six(Y)
        jac=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
        face=S.sphere_area(Q[:,0],faces)
        difference=float(np.max(abs(Q[hard]-oldQ[hard])))
        report=dict(construction=construction,hard_entire_six_jet_difference=difference,
            minimum_exact_material_jacobian=float(jac.min()),minimum_raw_normalizer=float(length.min()),
            nonpositive_faces=int(np.sum(face<=0)),degree=float(face.sum()/(4*np.pi)))
        if difference>2e-8:raise ArithmeticError(("The world-defined chart changed the literal arclength collar",report))
        okay=jac.min()>0 and length.min()>1e-8 and np.all(face>0) and abs(face.sum()/(4*np.pi)-1)<1e-8
        report["whole_finite_chart_positive"]=bool(okay)
        if okay:
            metric,fit=minimax_density(W,Y,radial,weights,cfg)
            report["minimax_radial_fit"]=fit;report["actual_full_metric"]=metric.diagnostics()
            score=report["actual_full_metric"]["maximum_absolute_log_eigenvalue"]
            if best is None or score<best[0]:best=(score,Y,Q,metric,report)
        candidates.append(report)
        S.emit("ACTUAL_WORLD_DEFINED_SPHERE_CHART",report)
        if okay and cfg["stop_after_first_positive_world_chart"]:break
    if best is None:
        result=dict(seconds=time.perf_counter()-began,actual_physical_updates=0,candidates=candidates,
                    a_positive_world_chart_was_found=False,completion_claimed=False)
    else:
        score,Y,Q,metric,report=best
        np.savez_compressed(out/"complete-actual-world-defined-sphere-chart-on-the-unchanged-nonconstant-carrier.npz",
            physical_six=W,raw_coordinate_six=Y,coordinate_six=Q,mask_six=mask,faces=faces,
            source_chart_transform=old["source_chart_transform"],full_material_area_weights=weights,
            radial_coefficients=metric.coeff,period=map2.P,planar_linear_scale=map2.scale,
            planar_linear_radius=map2.inner,planar_homogeneous_radius=map2.outer,
            vertical_warp=report["construction"]["vertical_warp"],
            basis_orbit_centers=old["basis_orbit_centers"],basis_radius=old["basis_radius"],
            physical_shape_changed=False)
        result=dict(seconds=time.perf_counter()-began,actual_physical_updates=0,
            previous_coordinate_updates_repeated=0,a_positive_world_chart_was_found=True,
            candidates=candidates,chosen=report,continuous_chart_certificate=False,
            common_metric_proved=False,metric_coefficients_not_frozen=True,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_WORLD_DEFINED_SPHERE_CHART_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

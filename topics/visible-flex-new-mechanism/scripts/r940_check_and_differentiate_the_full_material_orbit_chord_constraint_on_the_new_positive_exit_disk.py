"""Necessary full-orbit chord compatibility for a complete unmarked radial-metric sphere.

This screen assumes that the intended common metric has a global circle action
on the entire closed base surface, including both hard caps. It is not inferred
from a short time interval or from a radial metric on only one local annulus.
A later static marker perturbation is handled separately using strict tube slack.
"""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np

class AngularOrbitReachScreen:
    def __init__(self,theta,radial_indices,hard_rings_before,hard_rings_after,radius,
                 angle_stride=1,metric_tolerance=1.e-6,batch_size=32):
        self.theta=np.asarray(theta,float);self.rows=np.asarray(radial_indices,int)
        self.cols=np.arange(0,len(theta),int(angle_stride))
        if len(theta)%int(angle_stride):
            raise ValueError("The retained angular nodes must form a cyclic subgroup")
        if np.max(abs((self.theta-self.theta[0])-2*np.pi*np.arange(len(theta))/len(theta)))>1e-11:
            raise ValueError("Use a complete equally spaced material angle")
        self.before=np.asarray(hard_rings_before,float).reshape(-1,len(theta),3)[:,self.cols]
        self.after=np.asarray(hard_rings_after,float).reshape(-1,len(theta),3)[:,self.cols]
        self.radius=float(radius);self.ratio=np.sqrt((1-metric_tolerance)/(1+metric_tolerance))
        if not(0<=metric_tolerance<1) or radius<=0:raise ValueError("Invalid radius or metric tolerance")
        self.batch_size=int(batch_size)
        n=len(self.before)+len(self.rows)+len(self.after);nt=len(self.cols)
        self.i,self.j=np.triu_indices(n)
        self.shift=(np.arange(nt)[:,None]+np.arange(nt)[None,:])%nt
        self.number_of_pairs=len(self.i)

    def evaluate(self,W,weight=1.):
        W=np.asarray(W,float)
        if W.shape[1:]!=(len(self.theta),6,3):raise ValueError(("Physical field shape",W.shape))
        shoulder=W[self.rows][:,self.cols,0]
        P=np.concatenate((self.before,shoulder,self.after),axis=0)
        pload=np.zeros_like(P);r=self.radius;nt=len(self.cols);value=0.
        worst=None;maximum=0.;active_orbits=0;checked=0
        for begin in range(0,len(self.i),self.batch_size):
            ii=self.i[begin:begin+self.batch_size];jj=self.j[begin:begin+self.batch_size]
            delta=P[ii][:,None,:,:]-P[jj][:,self.shift,:]
            dist=np.linalg.norm(delta,axis=-1)
            small_index=np.argmin(dist,axis=2);large_index=np.argmax(dist,axis=2)
            dmin=np.min(dist,axis=2);dmax=np.max(dist,axis=2)
            ell=self.ratio*dmax
            lower=2*r*np.sin(np.minimum(ell,np.pi*r)/(2*r))
            residual=np.maximum(0.,lower-dmin)
            phase=np.argmax(residual,axis=1)
            row=np.arange(len(ii));v=residual[row,phase]
            value+=.5*float(weight)*float(v@v)/self.number_of_pairs
            active_orbits+=int(np.count_nonzero(v));checked+=int(residual.size)
            if len(v) and v.max()>maximum:
                q=int(np.argmax(v));sh=int(phase[q]);lo=int(small_index[q,sh]);hi=int(large_index[q,sh])
                maximum=float(v[q])
                worst=dict(first_ring=int(ii[q]),second_ring=int(jj[q]),angle_difference_index=sh,
                           minimum_angle_index=lo,maximum_angle_index=hi,
                           minimum_chord=float(dmin[q,sh]),maximum_chord=float(dmax[q,sh]),
                           necessary_lower_chord=float(lower[q,sh]),
                           close_first_position=P[ii[q],lo].tolist(),
                           close_second_position=P[jj[q],(lo+sh)%nt].tolist(),
                           far_first_position=P[ii[q],hi].tolist(),
                           far_second_position=P[jj[q],(hi+sh)%nt].tolist())
            lam=float(weight)*v/self.number_of_pairs
            lo=small_index[row,phase];hi=large_index[row,phase]
            lo2=(lo+phase)%nt;hi2=(hi+phase)%nt
            Dlo=P[ii,lo]-P[jj,lo2];Dhi=P[ii,hi]-P[jj,hi2]
            gl=-lam[:,None]*Dlo/np.maximum(dmin[row,phase,None],1.e-30)
            selected_ell=ell[row,phase]
            derivative=self.ratio*np.cos(np.minimum(selected_ell,np.pi*r)/(2*r))
            derivative[selected_ell>=np.pi*r]=0.
            gh=(lam*derivative)[:,None]*Dhi/np.maximum(dmax[row,phase,None],1.e-30)
            np.add.at(pload,(ii,lo),gl);np.add.at(pload,(jj,lo2),-gl)
            np.add.at(pload,(ii,hi),gh);np.add.at(pload,(jj,hi2),-gh)
        loads=np.zeros_like(W)
        ir,it=np.meshgrid(self.rows,self.cols,indexing="ij")
        start=len(self.before);part=pload[start:start+len(self.rows)]
        np.add.at(loads[:,:,0],(ir.ravel(),it.ravel()),part.reshape(-1,3))
        return float(value),loads,dict(maximum_orbit_chord_violation=maximum,objective=float(value),
            radial_ring_pairs=self.number_of_pairs,discrete_relative_phase_orbits=checked,
            material_angles=nt,active_radial_pairs=active_orbits,worst=worst,
            scope="Finite necessary screen for a globally angle-invariant common metric on the complete unmarked base; not a reach certificate.")

def directional_check(screen,basis,W,seed=170329):
    rng=np.random.default_rng(seed)
    c=rng.normal(size=basis.shape);c/=np.linalg.norm(c)
    d=basis.eval(c);amplitude=None
    for amplitude in (.02,.08,.32,1.28):
        Y=W+amplitude*d;value,loads,stats=screen.evaluate(Y)
        if value>1.e-7:break
    if value<=1.e-7:
        return dict(status="no_active_field_found",amplitude=amplitude,objective=value)
    grad=basis.transpose(loads);checks=[]
    for j in range(2):
        c1=rng.normal(size=basis.shape);c1/=np.linalg.norm(c1);direction=basis.eval(c1)
        exact=float(np.sum(grad*c1))
        for h in (1.e-4,1.e-5,1.e-6):
            finite=(screen.evaluate(Y+h*direction)[0]-screen.evaluate(Y-h*direction)[0])/(2*h)
            checks.append(dict(direction=j,step=h,finite_difference=float(finite),adjoint=exact,
                absolute_error=float(abs(finite-exact)),
                relative_error=float(abs(finite-exact)/max(1.e-10,abs(finite),abs(exact)))))
    return dict(status="active_perturbed_actual_field",amplitude=amplitude,objective=value,
                maximum_violation=stats["maximum_orbit_chord_violation"],checks=checks,
                scope="A derivative check on a stated interior perturbation, not a new candidate or optimization.")

def main(cfg,retained,out):
    from tensor import TensorBasis
    start=time.perf_counter();out.mkdir(exist_ok=True)
    matches=list(retained.rglob("actual-positive-exit-complete-disk.npz"))
    if len(matches)!=1:raise ArithmeticError(("Expected one original new hard disk",matches))
    path=matches[0]
    with np.load(path) as z:
        whole={k:z[k].copy() for k in ("P","s","u","six")}
    results=[]
    for level,item in enumerate(cfg["levels"]):
        rr=int(item["radial_stride"]);aa=int(item["angle_stride"])
        W=whole["six"][::rr,::aa];theta=whole["u"][::aa];s=whole["s"][::rr]
        radii=np.linspace(float(cfg["receiver_radius"]),0.,int(cfg["receiver_rings"]))
        after=np.stack((radii[:,None]*np.cos(theta),radii[:,None]*np.sin(theta),
                        np.full((len(radii),len(theta)),float(cfg["receiver_height"]))),axis=-1)
        empty=np.empty((0,len(theta),3))
        screen=AngularOrbitReachScreen(theta,np.arange(len(s)),empty,after,float(cfg["reach_radius"]),
                                       metric_tolerance=float(cfg["metric_tolerance"]))
        cost,loads,report=screen.evaluate(W)
        report.update(level=level,actual_donor_grid=[len(s),len(theta)],
                      actual_point_gradient_norm=float(np.linalg.norm(loads)))
        results.append(report);print("POSITIVE_DISK_ORBIT_SCREEN",json.dumps(report),flush=True)
        if level==0:
            B=TensorBasis(s/s[-1],theta,float(s[-1]),spans=12,modes=4)
            check=directional_check(screen,B,W)
            (out/"physical-orbit-directional-check.json").write_text(json.dumps(check,indent=2)+"\n")
            print("POSITIVE_DISK_ORBIT_DIRECTIONAL",json.dumps(check),flush=True)
    result=dict(results=results,retained_file_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                seconds=time.perf_counter()-start,old_physical_integrations_repeated=0,
                old_shoulder_optimizations_repeated=0,whole_continuum_tube_claimed=False)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("POSITIVE_DISK_ORBIT_FINAL",json.dumps(result),flush=True)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

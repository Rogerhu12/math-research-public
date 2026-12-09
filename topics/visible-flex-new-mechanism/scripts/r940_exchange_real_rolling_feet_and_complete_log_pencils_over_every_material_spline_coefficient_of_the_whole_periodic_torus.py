"""A sparse common-metric and physical shape step with all 5,427 columns free at once."""
from pathlib import Path
from fractions import Fraction
import json

import clarabel
import r940_certify_a_global_dyadic_dual_lower_bound_for_each_actual_bounded_sparse_torus_cone_direction_and_locate_its_material_loads as finite_dual
import numpy as np
from scipy import sparse
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist,squareform

import r940_assemble_all_material_coordinate_world_and_free_metric_columns_for_each_actual_log_focal_and_rolling_contact as local
import r940_differentiate_the_intrinsic_gaussian_curvature_of_the_free_torus_metric_in_every_actual_cholesky_frame_control as common_geometry
import r940_move_the_complete_torus_in_material_coordinates_by_the_true_log_gram_normal_equations_and_both_finite_curvature_cones as physics
import r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart as surface

R=physics.R
D=physics.D


def load_input():
    phases={};h=z=previous=None
    names=sorted(Path(".").rglob("independent-97-phase-torus-*.npz"))
    if not names:raise ValueError("the held station archive is required")
    for path in names:
        src=np.load(path)
        if h is None:
            h=src["H_two"];z=src["material"];previous=src["controls"]
        elif not np.array_equal(h,src["H_two"]) or not np.array_equal(z,src["material"]) or not np.array_equal(previous,src["controls"]):
            raise ArithmeticError("the time parts do not concern one physical field and one common metric")
        for k,w in zip(src["indices"],src["registered_six"]):
            if int(k) in phases:raise ArithmeticError("the time registry repeats a physical slice")
            phases[int(k)]=w
    if set(phases)!=set(range(97)):raise ValueError(("incomplete time registry",sorted(set(range(97))-set(phases))))
    return np.stack([phases[j] for j in range(97)]),h,z


def log_extremes(Rmat,keys):
    logs=np.linalg.eigvalsh(Rmat);value=abs(logs).max(axis=-1)
    for j,v in enumerate(value):
        pts=np.argsort(-v)[:2]
        keys.update(("log",j,int(p)) for p in pts)
    for id0 in np.argsort(-value.ravel())[:32]:
        j,p=np.unravel_index(id0,value.shape)
        keys.add(("log",int(j),int(p)))
    i=np.unravel_index(abs(logs).argmax(),logs.shape)
    return float(abs(logs[i])),list(map(int,i)),float((logs**2).mean()**.5)


def assess(m,y,residual):
    keys=set();peak,worst,rms=log_extremes(residual,keys)
    focal=0.;ball=0.;worst_ball=None;diameter=None
    cutoff=.93
    for j,w in enumerate(y):
        _,n,_,_,_,k,_=physics.curvature_frame(w)
        focal=max(focal,float(R*abs(k).max()))
        for s in (-1,1):
            severity=(-s*k).max(axis=1)*R
            for p in np.argsort(-severity)[:2]:
                if severity[p]>=cutoff:keys.add(("focal",j,int(p),s))
        ix=cKDTree(w[:,0]).query_pairs(2*R/cutoff,output_type="ndarray")
        if len(ix):
            a,b=ix.T
            d=w[b,0]-w[a,0];dd=np.einsum("ic,ic->i",d,d)
            if dd.min()<1.e-20:raise ArithmeticError("coincident world images at distinct material stations")
            for i,l,delta in ((a,b,d),(b,a,-d)):
                val=2*R*np.einsum("ic,ic->i",n[i],delta)/dd
                for s in (-1,1):
                    v=s*val;order=np.argpartition(-v,min(len(v)-1,3))[:min(3,len(v))]
                    for row in order:
                        if v[row]>ball:
                            ball=float(v[row]);worst_ball=[j,int(i[row]),int(l[row]),s]
                        if v[row]>=cutoff:
                            keys.add(("ball",j,int(i[row]),int(l[row]),s))
        if j==0:
            hull=ConvexHull(w[:,0]);i=hull.vertices
            dist=squareform(pdist(w[i,0]));a,b=np.unravel_index(dist.argmax(),dist.shape)
            diameter=float(dist[a,b]);keys.add(("diam",int(i[a]),int(i[b])))
    val,*_=physics.procrustes(y[0,:,0],y[-1,:,0],m.macro_weights)
    first=np.linalg.norm(y[0,0,0]-y[0,1,0]);last=np.linalg.norm(y[-1,0,0]-y[-1,1,0])
    motion=max(float(val),float(abs(last-first)/2))
    deficit=max(0.,focal-1,ball-1,diameter/D-1,1-motion/(.3*D))
    r=dict(log=peak,rms=rms,worst_log=worst,focal_rate=focal,observed_rolling_rate=ball,
           untested_pair_rate_upper=cutoff,worst_rolling=worst_ball,initial_diameter=diameter,
           material_lower_finite=motion,weighted_motion_finite=float(val),two_point_motion_finite=float(abs(last-first)/2),
           geometry_deficit=deficit)
    return r,keys


def macro_row(system):
    m=system.m;first=m.X[0,:,0];last=m.X[-1,:,0]
    val,res,Q,_=physics.procrustes(first,last,m.macro_weights)
    a,j0=system.distance(0,0,1);b,j1=system.distance(len(m.X)-1,0,1)
    if val<abs(b-a)/2+1.e-8 or not m.use_procrustes:
        return 1-abs(b-a)/(.6*D),-float(np.sign(b-a))*(j1-j0)/(.6*D)
    loaded=m.macro_weights[:,None]*res/val;steps=[]
    for t,L in ((0,-loaded@Q.T),(len(m.X)-1,loaded)):
        stations=[]
        for i in np.flatnonzero(m.macro_weights):
            v=np.zeros((6,3));v[0]=L[i];stations.append((i,v))
        steps.append(system.row(t,stations))
    return 1-val/(.3*D),-(steps[0]+steps[1])/(.3*D)


def tensor_input(system,keys):
    inequality=[];upper=[];cones=[];rhs=[]
    n=system.nvar
    def put(row,a=0.,b=0.):
        return sparse.hstack((row,sparse.csr_matrix(np.array([[a,b]]))),format="csr")
    def cone(val,J,a,b):
        ext=np.array([[a,b],[0.,0.],[0.,0.]])
        cones.append(-sparse.hstack((J,sparse.csr_matrix(ext)),format="csr"));rhs.extend(val)
    for item in sorted(keys):
        if item[0]=="log":
            v,J=system.log(*item[1:])
            for s in (-1,1):cone(-s*v,-s*J,0.,1.)
        elif item[0]=="focal":
            v,J=system.focal(*item[1:],R);cone(v,J,1.,0.)
        elif item[0]=="ball":
            v,j=system.ball(*item[1:],R);inequality.append(put(j,-1.));upper.append(-v)
        elif item[0]=="target_curvature":
            p,s=item[1:]
            row=sparse.hstack((sparse.csr_matrix((1,system.nd)),s*R**2*system.Kjac[p]),format="csr")
            inequality.append(put(row));upper.append(system.target_rate_limit-s*R**2*system.K[p])
        elif item[0]=="diam":
            v,j=system.distance(0,*item[1:]);inequality.append(put(j/D,-1.));upper.append(1-v/D)
        else:raise ValueError(item)
    val,row=macro_row(system);inequality.append(put(row,-1.));upper.append(-val)
    return sparse.vstack(inequality,format="csc"),np.asarray(upper),sparse.vstack(cones,format="csc"),np.asarray(rhs)


def solve(system,keys,p,scale):
    A,b,J,h=tensor_input(system,keys)
    n=system.nvar;N=n+2
    bounds=scale*np.r_[np.full(system.nd,.038),np.full(n-system.nd,.048)]
    identity=sparse.eye(N,format="csc")
    A=sparse.vstack([A,identity,-identity],format="csc")
    lower=np.r_[-bounds,0.,0.]
    hi=np.r_[bounds,p["geometry_deficit"]+.012,p["log"]+.048]
    b=np.r_[b,hi,-lower]
    Aall=sparse.vstack([A,J],format="csc");ball_cones=[clarabel.SecondOrderConeT(3) for _ in range(J.shape[0]//3)]
    cones=[clarabel.NonnegativeConeT(A.shape[0]),*ball_cones]
    linear_names=[]
    cone_names=[]
    for name in sorted(keys):
        if name[0]=="log":
            cone_names.extend([(*name,-1),(*name,1)])
        elif name[0]=="focal":
            cone_names.append(name)
        else:
            linear_names.append(name)
    linear_names.append(("macro",))
    linear_names.extend(("upper",i) for i in range(N))
    linear_names.extend(("lower",i) for i in range(N))
    def step(weight,rows,col,extra):
        P=sparse.diags(np.r_[np.full(n,weight),1.e-7,1.e-7],format="csc")
        q=np.zeros(N);q[col]=1.
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=140
        settings.time_limit=550.;settings.tol_gap_abs=4.e-7;settings.tol_gap_rel=4.e-7;settings.tol_feas=1.e-8
        opt=clarabel.DefaultSolver(P,q,rows,extra,cones,settings);obj=opt.solve()
        if obj.x is None or str(obj.status) in ("PrimalInfeasible","DualInfeasible","AlmostPrimalInfeasible","AlmostDualInfeasible"):
            raise ArithmeticError(("sparse complete-cone solver",str(obj.status),float(obj.solve_time)))
        x=np.asarray(obj.x)
        slack=extra-rows@x;linear=slack[:A.shape[0]]
        sc=slack[A.shape[0]:].reshape(-1,3)
        infeas=max(0.,float(-linear.min()),float(np.max(np.linalg.norm(sc[:,1:],axis=1)-sc[:,0])))
        if not np.all(np.isfinite(x)) or infeas>1.e-5:raise ArithmeticError(("raw physical cone residual",infeas))
        certified=None
        if obj.z is not None and np.all(np.isfinite(obj.z)):
            certified=finite_dual.objective_bound(rows,extra,q,lower,hi,obj.z,A.shape[0],linear_names,cone_names)
        return x,dict(exact_linearized_epigraph_lower=certified,status=str(obj.status),time=float(obj.solve_time),iters=int(obj.iterations),solver_reported_solved=str(obj.status)=="Solved",
                      max_constraint_violation=infeas,geometry=float(x[-2]),log=float(x[-1]))
    x,first=step(2.e-6,Aall,-2,np.r_[b,h])
    b[A.shape[0]-2*N+n]=min(hi[n],max(0.,x[n])+5.e-6)
    try:
        y,second=step(.0015,Aall,-1,np.r_[b,h])
        x=y
    except ArithmeticError as exc:
        second={"fallback_to_directly_verified_geometry_phase":str(exc)}
    return x[:n],dict(nvars=N,linear_rows=A.shape[0],second_order_cones=len(ball_cones),
                      phase1=first,phase2=second,norm_world=float(abs(x[:system.nd]).max()),
                      norm_target=float(abs(x[system.nd:n]).max()))


def main():
    X,h,z=load_input();t=np.arange(97)/96
    m=physics.material.JetTensor(X,h[:,0],z,t);m.Htwo=h
    rows=local.LocalRows(m);fd=local.verify(rows,R)
    witness=physics.macro_witness(m);origin,active=assess(m,X,m.R)
    rows.K,_=common_geometry.intrinsic(h)
    rows.target_rate_limit=max(1.,float(R**2*abs(rows.K).max()))
    rows.Kjac,_,target_fd=common_geometry.verify(h,z,9,6,surface)
    def target_keys(K):
        return {("target_curvature",int(i),s) for s in (-1,1) for i in np.argsort(-s*K)[:10]}
    active.update(target_keys(rows.K))
    origin["target_K_range"]=[float(rows.K.min()),float(rows.K.max())]
    origin["target_rate_design_cap"]=rows.target_rate_limit
    best=None;best_score=None;history=[];accepted={}
    name="full-sparse-material-tensor-actual-97-phase-result"
    def snapshot():
        out=dict(origin=origin,best=best,attempts=history,finite_derivative_error=fd,
                 target_curvature_differential=target_fd,selected_motion_weights=witness,held=97,material_count=len(z),world_vars=int(m.nd),
                 common_metric_vars=int(m.nvars-m.nd),complete=False)
        Path(name+".json").write_text(json.dumps(out,indent=2))
        np.savez_compressed(name+".tmp.npz",phase=t,material=z,raw_common_two=h,
                            weights=m.macro_weights,**accepted)
        Path(name+".tmp.npz").replace(name+".npz")
    snapshot()
    for turn in range(4):
        scale=(1.,.65,.45,.3)[turn]
        try:
            d,record=solve(rows,active,origin,scale)
        except ArithmeticError as exc:
            history.append(dict(turn=turn,trust_scale=scale,feasible_direction_unavailable=str(exc)))
            snapshot()
            continue
        trials=[];new=set()
        for alpha in (1.,.5,.25,.125,.0625,.03125):
            w,lg=m.finite(d,alpha)
            if lg is None:continue
            price,problems=assess(m,w,lg)
            co,hs=m.parts(alpha*d)
            jet=surface.metric_correction(h,z,hs.reshape(9,6,3),True)
            K,area=surface.intrinsic_curvature(jet)
            KR=float(R**2*abs(K).max());price["target_K_scaled"]=KR
            problems.update(target_keys(K))
            if alpha in (1.,.5):new.update(problems)
            trials.append(dict(alpha=alpha,**price))
            if origin["geometry_deficit"]>1.e-6:
                good=price["geometry_deficit"]<origin["geometry_deficit"]-2.e-7 and price["log"]<origin["log"]+.048
                score=(price["geometry_deficit"],price["log"])
            else:
                good=price["geometry_deficit"]<=3.e-8 and price["log"]<origin["log"]-1.e-7
                score=(price["log"],price["geometry_deficit"])
            if good and KR<=rows.target_rate_limit+2.e-7 and (best_score is None or score<best_score):
                best_score=score
                q=lambda v:Fraction(*float(v).as_integer_ratio())
                # sqrt(2)>1, so this remains an outward Gershgorin lower bound.
                lower=min(1+min(q(x),q(z0))-abs(q(xy)) for x,xy,z0 in hs)
                if lower<=0:raise ArithmeticError("the global common tensor lost positive definiteness")
                best=dict(turn=turn,alpha=alpha,global_common_correction_lower=str(lower),target_curvature_finite=[float(K.min()),float(K.max())],
                          new_world_coefficient=float(abs(co).max()),new_metric_coefficient=float(abs(hs).max()),**price)
                accepted=dict(physical_material_coefficients=co,shared_metric_coefficients=hs,
                              final_six=w,final_common_two=jet)
                snapshot()
        initial=len(active);active.update(new)
        record.update(turn=turn,active_before=initial,active_after=len(active),trials=trials);history.append(record)
        snapshot();print("SPARSE ALL-COLUMN EXCHANGE",turn,initial,len(active),best,flush=True)
        if len(active)==initial and best is not None:break
    report=json.loads(Path(name+".json").read_text());report["complete"]=True
    Path(name+".json").write_text(json.dumps(report,indent=2))
    print("RESULT "+json.dumps({k:report[k] for k in ("origin","best","held","material_count","world_vars","common_metric_vars")}),flush=True)


if __name__=="__main__":
    main()

"""Solve a complete multi-time Cartesian shoulder with a genuinely general common metric.

The retained input is an actual complete free shoulder, not a fixed .90 collar.
Every interior XYZ coefficient is free. The lower Euclidean disk has six rigid
pose variables at every temporal interpolation node. Initial diameter alone is
bounded, while every actual time uses the same normal-ball and curvature radius.
"""
from pathlib import Path
import json
import sys
import time

import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
from tensor import TensorBasis
import template
import physical
import newtail
import free as free_factory
import moving_geometry as geometry
from common_metric import CurrentMeanCommonGram
from time_chords import TemporalChordScreen

L=6.2
Q=1.15
A=.12


def save_json(path,data):
    path.write_text(json.dumps(data,indent=2)+"\n")


def temporal_matrix(nodes,points):
    nodes=np.asarray(nodes,float);points=np.asarray(points,float)
    w=np.array([1/np.prod(nodes[j]-np.delete(nodes,j)) for j in range(len(nodes))])
    result=np.empty((len(points),len(nodes)))
    for i,t in enumerate(points):
        d=t-nodes;j=int(np.argmin(abs(d)))
        if abs(d[j])<2.e-14:
            result[i]=0.;result[i,j]=1.
        else:
            z=w/d;result[i]=z/z.sum()
    return result


def insert_once(t,c,x,p=5):
    k=int(np.searchsorted(t,x,side="right")-1)
    if np.any(abs(t-x)<1e-15):raise ValueError("Requested knot already exists")
    out=np.zeros((len(c)+1,)+c.shape[1:])
    out[:k-p+1]=c[:k-p+1];out[k+1:]=c[k:]
    for i in range(k-p+1,k+1):
        a=(x-t[i])/(t[i+p]-t[i])
        out[i]=a*c[i]+(1-a)*c[i-1]
    return np.insert(t,k+1,x),out


def prolong_space(c,old,new):
    if new.spans%old.spans or new.modes<old.modes:
        raise ValueError("Only nested whole physical spaces may prolong")
    coeff=np.zeros((len(old.knots)-6,1+2*new.modes,3))
    coeff[old.free,:1+2*old.modes]=np.asarray(c).reshape(old.shape)
    knots=old.knots.copy()
    for j in range(1,new.spans):
        x=j/new.spans
        if np.min(abs(knots-x))<1e-15:continue
        knots,coeff=insert_once(knots,coeff,x)
    if len(knots)!=len(new.knots) or np.max(abs(knots-new.knots))>2e-15:
        raise ArithmeticError("Nested spline knots disagree")
    return coeff[new.free]


def named(root,filename):
    got=list(Path(root).rglob(filename))
    if len(got)!=1:raise ValueError((filename,len(got)))
    return got[0]


class RetainedFactory:
    def __init__(self,root,cfg):
        warm=np.load(named(root,"independent-physical-2.npz"))
        newtail.STORED=np.asarray(warm["coeff"])
        z=np.load(named(root,cfg["seed_member"]))
        self.c=np.asarray(z["coeff"])
        self.alpha=float(z["alpha"]);self.switch=float(z["switch"]);self.pose=int(z["pose"])
        self.spans=int(z["spans"]);self.modes=int(z["modes"])
        self.M,self.axis,self.center=newtail.rotation(self.pose)
        assert abs(float(z["L"])-L)<1e-12
        self.saved={k:np.asarray(z[k]) for k in z.files}
        # Verify the retained six-jets on their own original coordinates.
        B=TensorBasis(z["v"],z["u"],L,self.spans,self.modes)
        W=free_factory.physical_base(z["v"],z["u"],self.pose,self.alpha,self.switch)+B.eval(self.c)
        self.retained_error=float(np.max(abs(W-z["six"])))
        if self.retained_error>2e-10:raise ArithmeticError(("Retained whole field differs",self.retained_error))

    def baseline(self,v,u,tau):
        output=[]
        for t in tau:
            B=TensorBasis(v,u+t,L,self.spans,self.modes)
            W=free_factory.physical_base(v,u+t,self.pose,self.alpha,self.switch)+B.eval(self.c)
            R,_=geometry.rotation_and_right_jacobian(-t*self.axis)
            W=W@R.T;W[:,:,0]+=self.center-self.center@R.T
            output.append(W)
        return np.stack(output)

    def core(self,r,u,tau):
        output=[];normals=[]
        for t in tau:
            W,N=template.enneper(np.asarray(r)[:,None],np.asarray(u)[None,:]+t)
            R,_=geometry.rotation_and_right_jacobian(-t*self.axis)
            X=W[0]@R.T+self.center-self.center@R.T
            output.append(X);normals.append(N@R.T)
        return np.stack(output),np.stack(normals)

    def lower(self,r,u):
        er=np.stack([np.cos(u),np.sin(u),np.zeros_like(u)],axis=-1)@self.M.T
        X=np.asarray(r)[:,None,None]*er
        N=np.broadcast_to(-self.axis,X.shape).copy()
        return X,N


class Scene:
    def __init__(self,factory,nodes,tau,ns,na,spans,modes,radius,limit,chord_stride=4):
        self.factory=factory;self.nodes=np.asarray(nodes);self.tau=np.asarray(tau)
        self.temporal=temporal_matrix(self.nodes,self.tau)
        self.v=np.linspace(0,1,int(ns));self.theta=2*np.pi*np.arange(int(na))/int(na)
        self.B=TensorBasis(self.v,self.theta,L,int(spans),int(modes))
        self.radius=float(radius);self.limit=float(limit)
        self.base=factory.baseline(self.v,self.theta,self.tau)
        self.guide=np.maximum(.20,(1-self.v)*Q*(1+Q*Q)+A*self.v)[:,None]
        self.core_r=np.linspace(0,Q,max(11,round(len(self.v)/4)))
        self.lower_r=np.linspace(A,0,8)
        self.coreX,self.coreN=factory.core(self.core_r,self.theta,self.tau)
        self.lowerX,self.lowerN=factory.lower(self.lower_r,self.theta)
        self.nup=len(self.core_r)*len(self.theta)
        self.nlow=len(self.lower_r)*len(self.theta)
        self.hard_upper=self.coreX.reshape(len(self.tau),-1,3)
        self.hard_normal=self.coreN.reshape(len(self.tau),-1,3)
        self.low_ref=self.lowerX.reshape(-1,3)
        self.low_nref=self.lowerN.reshape(-1,3)
        H0=template.hermite(self.v,0);H1=template.hermite(self.v,1)/L
        H2=template.hermite(self.v,2)/(L*L)
        self.translation=np.stack([H0[:,3],H1[:,3],np.zeros(len(self.v)),
                                   H2[:,3],np.zeros(len(self.v)),np.zeros(len(self.v))],axis=-1)[:,None,:,None]
        K=[]
        for W in self.base:
            end=W[-1]
            pos=[end[:,0]-factory.center,end[:,2],end[:,5]]
            vel=[end[:,1],end[:,4],-end[:,1]]
            rows=[]
            for sder,uder in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                H=(H0,H1,H2)[sder]
                rows.append(H[:,3,None,None]*pos[uder][None,:,:]+L*H[:,4,None,None]*vel[uder][None,:,:])
            K.append(np.stack(rows,axis=-2))
        self.rotation_lift=np.stack(K)
        ds=np.ones(len(self.v));ds[[0,-1]]=.5
        self.metric=CurrentMeanCommonGram(0,weights=np.broadcast_to(ds[:,None],(len(self.v),len(self.theta))))
        self.chord=TemporalChordScreen(self.radius)
        # Actual complete material point clouds sampled identically at every time.
        ar=np.arange(0,len(self.theta),int(chord_stride))
        sr=np.unique(np.r_[np.arange(0,len(self.v),2),len(self.v)-1])
        self.free_ids=(sr[:,None]*len(self.theta)+ar[None,:]).ravel()
        cr=np.unique(np.r_[np.arange(0,len(self.core_r),2),len(self.core_r)-1])
        lr=np.arange(len(self.lower_r))
        self.up_ids=(cr[:,None]*len(self.theta)+ar[None,:]).ravel()
        self.low_ids=(lr[:,None]*len(self.theta)+ar[None,:]).ravel()
        self.sample_counts=[len(self.free_ids),len(self.up_ids),len(self.low_ids)]
        self.forward,self.adjoint=physical.prep(self.B,L)

    def actual(self,C,P):
        ct=np.einsum("tj,jabc->tabc",self.temporal,C,optimize=True)
        pt=self.temporal@P
        W=[];hardX=[];hardN=[];rotation=[]
        for t in range(len(self.tau)):
            R,Jr=geometry.rotation_and_right_jacobian(pt[t,3:])
            delta=self.rotation_lift[t]@R.T-self.rotation_lift[t]
            delta+=self.translation*pt[t,:3]
            W.append(self.base[t]+self.B.eval(ct[t])+delta)
            lower=self.factory.center+pt[t,:3]+self.low_ref@R.T
            lowerN=self.low_nref@R.T
            hardX.append(np.vstack([self.hard_upper[t],lower]))
            hardN.append(np.vstack([self.hard_normal[t],lowerN]))
            rotation.append((R,Jr))
        return np.stack(W),np.stack(hardX),np.stack(hardN),rotation,pt

    def objective(self,C,P,weights,metric_weight,chord_weight,diagnostics=False,triangles=False):
        W,H,N,rot,poses=self.actual(C,P)
        metric,loads,mstats=self.metric.value_and_loads(W,diagnostics=True)
        cost=metric_weight*metric;loads*=metric_weight
        hp=np.zeros_like(H);hn=np.zeros_like(N);records=[]
        nt=len(self.tau)
        for t in range(nt):
            wg=dict(weights);wg["length"]=0.
            initial=abs(self.tau[t])<1.e-14
            wg["diameter"]=weights["diameter"]*nt if initial else 0.
            val,ll,rec,hl,nl=geometry.objective(W[t],self.guide,H[t],N[t],wg,
                radius=self.radius,diameter_limit=self.limit if initial else None,
                outward_sign=1,focal_growth="quadratic")
            cost+=val/nt;loads[t]+=ll/nt;hp[t]+=hl/nt;hn[t]+=nl/nt
            records.append(rec)
        sampled=np.stack([np.vstack([W[t].reshape(-1,6,3)[self.free_ids,0],
                    H[t,self.up_ids],H[t,self.nup+self.low_ids]]) for t in range(nt)])
        chord,cl,cstats=self.chord.value_and_loads(sampled,chord_weight,diagnostics=True)
        cost+=chord
        nf,nu,nl=self.sample_counts
        for t in range(nt):
            flat=loads[t].reshape(-1,6,3)
            np.add.at(flat[:,0],self.free_ids,cl[t,:nf])
            np.add.at(hp[t],self.up_ids,cl[t,nf:nf+nu])
            np.add.at(hp[t],self.nup+self.low_ids,cl[t,nf+nu:])
        coeff_load=[];pose_load=[]
        for t,(R,Jr) in enumerate(rot):
            coeff_load.append(self.B.transpose(loads[t]))
            translation=np.sum(self.translation*loads[t],axis=(0,1,2))+hp[t,self.nup:].sum(axis=0)
            omega=geometry.rigid_load(self.rotation_lift[t],R,Jr,loads[t])
            omega+=geometry.rigid_load(self.low_ref,R,Jr,hp[t,self.nup:])
            omega+=geometry.rigid_load(self.low_nref,R,Jr,hn[t,self.nup:])
            pose_load.append(np.r_[translation,omega])
        gC=np.einsum("tj,tabc->jabc",self.temporal,np.stack(coeff_load),optimize=True)
        gP=self.temporal.T@np.stack(pose_load)
        if not np.isfinite(cost) or not np.all(np.isfinite(gC)) or not np.all(np.isfinite(gP)):
            raise ArithmeticError("Nonfinite actual all-time objective")
        if not diagnostics:return float(cost),gC,gP
        info=dict(total=float(cost),common_metric=mstats,temporal_chords=cstats,phases=self.tau.tolist(),
                  geometry=records,receiver_centers=(self.factory.center+poses[:,:3]).tolist(),
                  receiver_rotation_vectors=poses[:,3:].tolist(),
                  peak_curvature=max(x["max_abs_k"] for x in records),
                  peak_ordinary=max(max(x["ordinary_-1"],x["ordinary_1"]) for x in records),
                  peak_opposite=max(max(x["opposite_minus"],x["opposite_plus"]) for x in records),
                  initial_diameter=records[0].get("point_D"),
                  initial_inside_ball_diameter=records[0].get("inside_ball_D"),
                  temporal_representation="One common polynomial interpolation of actual coefficient and rigid-pose parameters; continuous in C2 but intermediate isometry/reach still require verification.",
                  common_metric_frozen=False,whole_closed_completion_claimed=False)
        if triangles:
            alltri=[]
            for t,(R,Jr) in enumerate(rot):
                disk=self.factory.center+poses[t,:3]+self.lowerX@R.T
                alltri.append(physical.tri_audit([*self.coreX[t,:-1],*W[t,:,:,0],*disk[1:]]))
            info["triangles"]=alltri
        return float(cost),gC,gP,info,W,H,N,poses

    def parameter_fun(self,C0,P0,weights,metric_weight,chord_weight,translation_scale,rotation_scale):
        n=len(self.nodes);size=self.B.size
        scales=np.array([translation_scale]*3+[rotation_scale]*3)
        def decode(x):
            C=C0+np.stack([self.forward(y) for y in x[:n*size].reshape(n,size)])
            P=P0+x[n*size:].reshape(n,6)*scales
            return C,P
        def fun(x):
            C,P=decode(x);value,gC,gP=self.objective(C,P,weights,metric_weight,chord_weight)
            gradient=np.r_[np.concatenate([self.adjoint(g) for g in gC]),(gP*scales).ravel()]
            return value,gradient
        return fun,decode,n*(size+6)


def derivative_audit(fun,size,seed):
    rng=np.random.default_rng(seed)
    x=rng.normal(size=size)*1.4e-4
    value,g=fun(x);rows=[]
    for i in range(2):
        direction=rng.normal(size=size);direction/=np.linalg.norm(direction)
        exact=float(g@direction)
        for h in (2.e-4,5.e-5,1.e-5,2.e-6,5.e-7):
            fd=(fun(x+h*direction)[0]-fun(x-h*direction)[0])/(2*h)
            rows.append(dict(direction=i,step=h,actual_difference=float(fd),adjoint=exact,
                absolute_error=float(abs(fd-exact)),relative_error=float(abs(fd-exact)/max(1e-10,abs(fd),abs(exact)))))
    return dict(nonzero_objective=value,checks=rows,
                scope="Actual full fields, moving hard receiver, physical normal loads, current mean metric, and time/material active-pair screen.")


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    # Independent directed arithmetic for the actual material phase used here.
    # Eight uniformly spaced rim labels have zero means and the same exact
    # covariance as the full Fourier circle (all frequencies are at most six).
    from flint import arb,ctx
    ctx.prec=160
    q=arb(23)/20;tend=arb(str(cfg["phase_end"]))
    radicand=q**4+q**12/81+2*q**8*(4*tend).cos()/9
    square=2*(q*q+q**6/9+q**4/2)-2*radicand.sqrt()-q**4*abs((2*tend).cos())
    rms=square.sqrt()
    margin=rms-arb(3)*arb(str(cfg["initial_diameter_limit"]))/10
    if not margin>0:raise ArithmeticError("The shortened actual phase does not meet the material amplitude target")
    macro=dict(q="23/20",actual_phase=str(cfg["phase_end"]),all_O3_eight_label_RMS=str(rms),
               squared_RMS=str(square),margin_over_three_tenths_initial_D_limit=str(margin),
               formula="2(q^2+q^6/9+q^4/2)-2sqrt(q^4+q^12/81+2q^8 cos(4tau)/9)-q^4 abs(cos(2tau))")
    save_json(out/"actual-shorter-phase-directed-material-amplitude.json",macro)
    print("ACTUAL_SHORTER_PHASE_DIRECTED_MATERIAL_AMPLITUDE",json.dumps(macro),flush=True)
    factory=RetainedFactory(root,cfg)
    warm=None
    if cfg.get("receiver_warm_member"):
        w=np.load(named(root,cfg["receiver_warm_member"]))
        phase=np.r_[0.,w["phases"]]
        mats=np.asarray(w["R"])
        if np.max(abs(mats@mats.swapaxes(-1,-2)-np.eye(3)))>2e-10 or np.min(np.linalg.det(mats))<.999999999:
            raise ArithmeticError("Retained receiver rotation is not a proper rigid pose")
        parameters=np.column_stack([np.asarray(w["center"])-factory.center,Rotation.from_matrix(mats).as_rotvec()])
        warm=(phase,np.vstack([np.zeros(6),parameters]))

    print("RETAINED_COMPLETE_FREE_FIELD_VERIFIED",factory.retained_error,flush=True)
    C=None;P=None;oldB=None;oldnodes=None;history=[]
    for index,stage in enumerate(cfg["stages"]):
        nodes=np.linspace(0,float(cfg["phase_end"]),int(stage["phases"]))
        scene=Scene(factory,nodes,nodes,stage["radial"],stage["angular"],stage["spans"],stage["modes"],
                    cfg["radius"],cfg["initial_diameter_limit"],stage.get("chord_stride",4))
        if C is None:
            C=np.zeros((len(nodes),)+scene.B.shape);P=np.zeros((len(nodes),6))
            if warm is not None:
                candidates=[]
                wp=np.column_stack([np.interp(nodes,warm[0],warm[1][:,j]) for j in range(6)])
                for fraction in cfg.get("receiver_warm_fractions",[0.,.5,1.]):
                    pp=float(fraction)*wp
                    test=scene.objective(C,pp,stage["geometry_weights"],stage["metric_weight"],stage["chord_weight"],diagnostics=True,triangles=True)
                    rec=test[3];rec["retained_pose_fraction"]=float(fraction)
                    save_json(out/("actual-world-pose-warm-start-"+str(fraction)+".json"),rec)
                    print("ACTUAL_WORLD_POSE_WARM_START",json.dumps(rec),flush=True)
                    intersects=max(x["nonadjacent_intersections"] for x in rec["triangles"])
                    candidates.append(((intersects>0,rec["total"]),pp))
                _,P=min(candidates,key=lambda item:item[0])

        else:
            if oldB.spans!=scene.B.spans or oldB.modes!=scene.B.modes:
                C=np.stack([prolong_space(c,oldB,scene.B) for c in C])
            T=temporal_matrix(oldnodes,nodes)
            C=np.einsum("tj,jabc->tabc",T,C,optimize=True);P=T@P
        oldB=scene.B;oldnodes=nodes.copy()
        weights=stage["geometry_weights"];mw=stage["metric_weight"];cw=stage["chord_weight"]
        initial=scene.objective(C,P,weights,mw,cw,diagnostics=True,triangles=True)
        save_json(out/f"stage-{index}-initial.json",initial[3])
        print("WHOLE_TIME_STAGE_INITIAL",index,json.dumps(initial[3]),flush=True)
        fun,decode,size=scene.parameter_fun(C,P,weights,mw,cw,.3,.25)
        if index==0:
            check=derivative_audit(fun,size,652019)
            save_json(out/"entire-multitime-moving-receiver-directional-check.json",check)
            print("ENTIRE_TIME_PHYSICAL_DIRECTIONAL_CHECK",json.dumps(check),flush=True)
        counter=[0]
        def callback(x):
            counter[0]+=1
            if counter[0]%25==0:
                cc,pp=decode(x)
                np.savez_compressed(out/"latest-actual-multitime-coefficients.npz",coeff=cc,poses=pp,tau=nodes,
                    spans=scene.B.spans,modes=scene.B.modes,L=L,initial_pose=factory.pose)
                print("WHOLE_TIME_REAL_ITERATE",index,counter[0],flush=True)
        answer=minimize(fun,np.zeros(size),jac=True,method="L-BFGS-B",callback=callback,
            options=dict(maxiter=int(stage["iterations"]),maxls=35,maxcor=22,ftol=2e-14,gtol=1e-9))
        C,P=decode(answer.x)
        train=scene.objective(C,P,weights,mw,cw,diagnostics=True,triangles=True)
        train[3].update(iterations=int(answer.nit),evaluations=int(answer.nfev),optimizer_message=str(answer.message))
        save_json(out/f"stage-{index}-work.json",train[3])
        np.savez_compressed(out/f"stage-{index}-work-actual-complete-family.npz",
             coeff=C,poses=P,tau=nodes,v=scene.v,u=scene.theta,L=L,spans=scene.B.spans,modes=scene.B.modes,
             six=train[4],hardX=train[5],hardN=train[6],initial_pose=factory.pose,
             alpha=factory.alpha,switch=factory.switch,retained_reference_coeff=factory.c)
        testtau=np.linspace(0,float(cfg["phase_end"]),2*len(nodes)-1)
        held=Scene(factory,nodes,testtau,2*int(stage["radial"])-1,2*int(stage["angular"]),
            scene.B.spans,scene.B.modes,cfg["radius"],cfg["initial_diameter_limit"],
            2*stage.get("chord_stride",4))
        measured=held.objective(C,P,weights,mw,cw,diagnostics=True,triangles=True)
        rec=measured[3]
        rec.update(stage=index,iterations=int(answer.nit),evaluations=int(answer.nfev),optimizer_message=str(answer.message))
        history.append(rec);save_json(out/f"stage-{index}-independent.json",rec)
        selected=np.array([0,len(testtau)//2,len(testtau)-1])
        np.savez_compressed(out/f"stage-{index}-held-physical-slices.npz",
             tau=testtau[selected],v=held.v,u=held.theta,six=measured[4][selected],
             hardX=measured[5][selected],hardN=measured[6][selected],coeff=C,poses=P,
             train_tau=nodes,L=L,spans=scene.B.spans,modes=scene.B.modes)
        print("INDEPENDENT_COMPLETE_GENERAL_COMMON_METRIC_FAMILY",index,json.dumps(rec),flush=True)
        save_json(out/"progress.json",dict(stages=history,seconds=time.perf_counter()-began))
    report=dict(stages=history,retained_six_error=factory.retained_error,seconds=time.perf_counter()-began,
        original_geometry_solves_repeated=0,entire_outer_bridge_released=True,
        receiver_motion="Six rigid degrees at every temporal node, including the initial node.",
        radius=cfg["radius"],initial_diameter_limit=cfg["initial_diameter_limit"],directed_material_amplitude=macro,
        fixed_metric_selected=False,whole_closed_completion_claimed=False)
    save_json(out/"summary.json",report)
    print("WHOLE_TIME_GENERAL_METRIC_FINAL",json.dumps(report),flush=True)


if __name__=="__main__":
    config=json.loads(Path(sys.argv[1]).read_text())
    main(config,Path(sys.argv[2]),Path(sys.argv[3]))

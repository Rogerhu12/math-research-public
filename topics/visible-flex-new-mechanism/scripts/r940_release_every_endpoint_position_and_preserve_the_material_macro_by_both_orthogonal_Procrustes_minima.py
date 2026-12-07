"""Free endpoint positions with exact global material macro constraints.

This continues the saved 65-state physical field, freeing every initial and
final marker position. Two exact orthogonal-component minima retain the
material macro. The reference, map and all completed updates are reused.
"""
from pathlib import Path
import json,math,sys,time
import numpy as np
from scipy.optimize import minimize
from scipy.sparse.linalg import LinearOperator,lsmr
from endpoint_family import (WholeEndpointFamily,FirstMaterialBasis,FeasibleFamilyState as BaseFeasibleFamilyState,
    audit_chain,violating_material_ids,snapshot,named,save)
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace,temporal_matrix


class IndependentKnotFamily(WholeEndpointFamily):
    def __init__(self,data,cfg):
        self.cfg=cfg
        self.W0=np.asarray(data["reference_six"]);self.N=len(self.W0)
        self.times=np.asarray(data["material_times"])
        self.Y=np.asarray(data["material_points"]);self.U=np.asarray(data["material_first"])
        if len(self.times)!=65 or self.Y.shape!=(65,self.N,3) or self.U.shape!=(65,self.N,2,3):
            raise ValueError("The registered actual 65-knot material input is required")
        self.centers=np.asarray(data["basis_centers"])
        self.support=float(data["basis_support"]);self.origin=np.asarray(data["basis_origin"])
        self.linear_scale=float(data["basis_linear_scale"]);self.background=float(data["basis_background"])
        self.scales=np.asarray(data["coefficient_scales"])
        self.control_ids=np.arange(len(self.times));self.nodes=self.times.copy()
        self.T=np.eye(len(self.times))
        self.E=WholeAmbientBasis(self.W0,self.centers,self.support,
            origin=self.origin,linear_scale=self.linear_scale,background=self.background)
        self.L=[FirstMaterialBasis(y,u,self.centers,self.support,self.origin,
            self.linear_scale,self.background) for y,u in zip(self.Y,self.U)]
        self.endpoint_spaces={}
        self.shape=(len(self.times),self.E.size,3);self.size=int(np.prod(self.shape))

    def coefficients_at(self,Z,times):
        """The complete physical family uses continuous piecewise affine controls."""
        query=np.asarray(times,float)
        if np.any(query<self.nodes[0]) or np.any(query>self.nodes[-1]):raise ValueError("Outside fixed interval")
        j=np.clip(np.searchsorted(self.nodes,query,side="right")-1,0,len(self.nodes)-2)
        a=(query-self.nodes[j])/(self.nodes[j+1]-self.nodes[j])
        C=self.node_coefficients(Z)
        return (1-a)[:,None,None]*C[j]+a[:,None,None]*C[j+1]

    def report(self):
        a=super().report()
        a.update(time_representation="Continuous piecewise affine, at every fixed material-map junction",
            global_time_derivative_matching_imposed=False,
            original_spatial_basis_changed=False,all_existing_material_junctions_are_controls=True)
        a.update(initial_and_final_eight_markers_fixed=False,
            all_sixteen_endpoint_world_positions_free=True,
            global_macro_constraints="Two weighted orthogonal Procrustes minima")
        return a

class EndpointMacro:
    """Two weighted Procrustes minima, one for each component of O(3).

    The weights are fixed probability measures on the same material labels.
    Every actual trial recomputes each global orthogonal minimum. A selected
    minimizing alignment is frozen only for its local linear row and audit.
    """
    def __init__(self,X,Y,cfg):
        self.X=np.asarray(X);self.Y=np.asarray(Y);self.cfg=cfg
        self.target=float(cfg["material_macro_target"])
        self.den=self.target*self.target
        self.branches=[];self.h=[];self.gx=[];self.gy=[]
        for spec in cfg["material_macro_weights"]:
            w=np.asarray(spec["weights"],float);orientation=int(spec["orientation"])
            if w.shape!=(8,) or np.min(w)<0 or abs(float(w.sum())-1)>1e-14:
                raise ValueError("Macro weights must be a probability on the eight material labels")
            xc=self.X-w@self.X;yc=self.Y-w@self.Y
            C=xc.T@(w[:,None]*yc)
            U,s,Vh=np.linalg.svd(C)
            D=np.eye(3);D[-1,-1]=orientation*np.linalg.det(Vh.T@U.T)
            Q=Vh.T@D@U.T
            r=yc-xc@Q.T
            E=float(np.sum(w[:,None]*r*r))
            # An independent 4 by 4 eigenvalue identity checks the branch.
            J=np.diag([1.,1.,float(orientation)])
            B=J@C
            sigma=float(np.trace(B))
            z=np.array([B[1,2]-B[2,1],B[2,0]-B[0,2],B[0,1]-B[1,0]])
            K=np.empty((4,4));K[0,0]=sigma;K[0,1:]=z;K[1:,0]=z
            K[1:,1:]=B+B.T-sigma*np.eye(3)
            ev=np.linalg.eigvalsh(K)
            variance=float(np.sum(w[:,None]*(xc*xc+yc*yc)))
            eq=variance-2*float(ev[-1])
            if abs(E-eq)>5e-12*max(1.,variance):
                raise ArithmeticError(("Orthogonal branch and quaternion identities differ",E,eq))
            if abs(np.linalg.det(Q)-orientation)>1e-12:
                raise ArithmeticError("Orthogonal component changed")
            self.h.append(1-E/self.den)
            self.gx.append(2*w[:,None]*(r@Q)/self.den)
            self.gy.append(-2*w[:,None]*r/self.den)
            self.branches.append(dict(orientation=orientation,weights=w.tolist(),
                squared_minimum=E,lower_bound=math.sqrt(max(0.,E)),
                singular_values=s.tolist(),quaternion_eigenvalues=ev.tolist(),
                selected_alignment=Q.tolist(),quaternion_identity_error=abs(E-eq)))
        self.h=np.asarray(self.h);self.gx=np.asarray(self.gx);self.gy=np.asarray(self.gy)

    def jvp(self,dx,dy):
        return np.einsum("kij,ij->k",self.gx,dx)+np.einsum("kij,ij->k",self.gy,dy)

    def frozen_values(self,X,Y):
        values=[]
        for b in self.branches:
            w=np.asarray(b["weights"]);Q=np.asarray(b["selected_alignment"])
            xc=X-w@X;yc=Y-w@Y;r=yc-xc@Q.T
            values.append(1-float(np.sum(w[:,None]*r*r))/self.den)
        return np.asarray(values)


class FeasibleFamilyState(BaseFeasibleFamilyState):
    """The complete metric, geometry and free-endpoint macro constraints."""
    def __init__(self,view,Z,metric_ids=None):
        super().__init__(view,Z,metric_ids)
        if not np.array_equal(view.ids[-8:],np.arange(view.master.N-8,view.master.N)):
            raise ValueError("The actual eight labels must be retained, in order")
        self.geometry_h=self.h.copy()
        self.macro=EndpointMacro(self.L[0,-8:,0],self.L[-1,-8:,0],self.cfg)
        self.h=np.r_[self.geometry_h,self.macro.h]
        self.selected=np.flatnonzero(self.h>=-self.cfg["linear_constraint_band"])
        self.a=self.scale*self.h[self.selected]
        self.macro_basis=[view.L[t].subset(np.arange(view.n-8,view.n)) for t in (0,view.nt-1)]

    def macro_jvp(self,dZ):
        C=self.view.master.coefficients(dZ)
        dx=self.macro_basis[0].eval(C[0])[:,0]
        dy=self.macro_basis[1].eval(C[-1])[:,0]
        return self.macro.jvp(dx,dy)

    def macro_vjp(self,load):
        C=np.zeros(self.view.master.shape)
        for k,t in enumerate((0,self.view.nt-1)):
            a=np.zeros((8,3,3))
            gradients=self.macro.gx if k==0 else self.macro.gy
            a[:,0]=np.einsum("k,kij->ij",np.asarray(load),gradients)
            C[t]=self.macro_basis[k].transpose(a)
        return self.view.master.coefficient_transpose(C)

    def raw_jvp(self,dZ):
        E=self.view.geometry_variation(dZ)
        rows=np.concatenate([g.jvp(w) for g,w in zip(self.geos,E)])
        return np.r_[rows,self.macro_jvp(dZ)]

    def inequality_jvp(self,dZ):
        return self.scale*self.raw_jvp(dZ)[self.selected]

    def inequality_vjp(self,load):
        rows=np.zeros(len(self.h));rows[self.selected]=self.scale*np.asarray(load)
        E=np.stack([g.vjp(rows[self.offset[t]:self.offset[t+1]])[0]
                    for t,g in enumerate(self.geos)])
        return self.view.transpose(geometry_load=E)+self.macro_vjp(rows[-2:])

    def frozen_inequality_values(self,Z):
        E,L=self.view.fields(Z)
        rows=np.concatenate([g.frozen_values(w) for g,w in zip(self.geos,E)])
        macro=self.macro.frozen_values(L[0,-8:,0],L[-1,-8:,0])
        return self.scale*np.r_[rows,macro][self.selected]

    def report(self):
        ans=super().report()
        ans["endpoint_marker_departure_from_seed"]=ans.pop("endpoint_marker_error")
        ans.update(maximum_dimensionless_geometry_violation=float(max(0.,self.geometry_h.max())),
            maximum_dimensionless_macro_violation=float(max(0.,self.macro.h.max())),
            finite_geometry_feasible=bool(np.max(self.geometry_h)<=self.cfg["nonlinear_geometry_tolerance"]),
            finite_geometry_and_macro_feasible=self.feasible(),
            true_orientation_branch_minima=self.macro.branches,
            finite_material_macro_lower=min(b["lower_bound"] for b in self.macro.branches),
            required_material_macro_target=self.macro.target,
            all_endpoint_positions_free=True,
            original_sixteen_world_marker_positions_imposed=False,
            all_raw_geometry_rows=len(self.geometry_h),macro_rows=2,
            lower_bound_directed_certification_done=False)
        return ans


class EndpointPairHalfspaces:
    """The initial and final geometry coupled only by two exact macro rows."""
    def __init__(self,state,cfg):
        self.state=state;self.cfg=cfg;self.master=state.view.master
        self.first=TimeHalfspaces(state,0,cfg)
        self.last=TimeHalfspaces(state,len(self.master.times)-1,cfg)
        self.block_n=self.first.n;self.n=2*self.block_n
        self.offset=np.array([0,len(self.first.h),len(self.first.h)+len(self.last.h)])
        self.h=np.r_[self.first.h,self.last.h,state.macro.h]
        self.bound=np.r_[self.first.bound,self.last.bound,
            -float(cfg["linear_slack_fraction"])*state.macro.h-float(cfg["macro_linear_inward_guard"])]
        self.rows={}
        out=[]
        for i in range(2):
            weights=np.zeros(2);weights[i]=1
            allcoeff=state.macro_vjp(weights).reshape(self.master.shape)
            out.append(np.r_[allcoeff[0].ravel(),allcoeff[-1].ravel()])
        self.macro_rows=np.asarray(out)

    def jvp(self,x):
        x=np.asarray(x).ravel()
        return np.r_[self.first.jvp(x[:self.block_n]),
            self.last.jvp(x[self.block_n:]),self.macro_rows@x]

    def row(self,i):
        i=int(i)
        if i not in self.rows:
            if i<self.offset[1]:a=np.r_[self.first.row(i),np.zeros(self.block_n)]
            elif i<self.offset[2]:a=np.r_[np.zeros(self.block_n),self.last.row(i-self.offset[1])]
            else:a=self.macro_rows[i-self.offset[2]]
            self.rows[i]=a
        return self.rows[i]

    def label(self,i):
        i=int(i)
        if i<self.offset[1]:return dict(time_index=0,**self.first.label(i))
        if i<self.offset[2]:return dict(time_index=len(self.master.times)-1,
            **self.last.label(i-self.offset[1]))
        branch=self.state.macro.branches[i-self.offset[2]]
        return dict(kind="material_macro",orientation=branch["orientation"],
            raw_before=float(self.h[i]),row=i)

class TimeHalfspaces:
    """Exact raw geometric rows in one 1815-dimensional physical control block."""
    def __init__(self,state,t,cfg):
        self.state=state;self.t=t;self.g=state.geos[t];self.view=state.view
        self.master=self.view.master;self.h=self.g.residual().copy()
        self.n=self.master.E.size*3;self.cfg=cfg
        self.buffer=np.zeros_like(self.h)
        guard=float(cfg["linear_inward_guard"])
        for k,(tag,block) in enumerate(zip(self.g.tags,self.g.blocks)):
            sl=slice(self.g.offset[k],self.g.offset[k+1])
            weight=np.ones(block["size"])
            if tag[0] in ("ordinary","opposite"):
                delta=self.g.pos[block["i"]]-self.g.pos[block["j"]]
                weight=np.minimum(1.,np.sum(delta*delta,axis=1)/(self.g.R*self.g.R))
            self.buffer[sl]=guard*weight
        self.bound=-float(cfg["linear_slack_fraction"])*self.h-self.buffer
        self.rows={}

    def coefficients(self,x):
        z=np.asarray(x).reshape(self.master.E.size,3)
        if self.t in self.master.endpoint_spaces:z=self.master.endpoint_spaces[self.t].project(z)
        return self.master.scales[:,None]*z

    def jvp(self,x):
        return self.g.jvp(self.view.E.eval(self.coefficients(x)))

    def row(self,i):
        i=int(i)
        if i not in self.rows:
            weights=np.zeros(len(self.h));weights[i]=1.
            load=self.g.vjp(weights)[0]
            a=self.master.scales[:,None]*self.view.E.transpose(load)
            if self.t in self.master.endpoint_spaces:a=self.master.endpoint_spaces[self.t].project(a)
            self.rows[i]=a.ravel()
        return self.rows[i]

    def label(self,i):
        k=int(np.searchsorted(self.g.offset,int(i),side="right")-1)
        return dict(row=int(i),kind=self.g.tags[k][0],
                    local_row=int(i-self.g.offset[k]),raw_before=float(self.h[i]))


def polish_nonnegative_dual(G,v,initial,cfg):
    """Resolve the small active dual to primal precision, not objective tolerance.

    Direct support solves and nonnegative coordinate minimizations use the
    same Gram quadratic. Every result is still checked in the original rows.
    """
    lam=np.maximum(np.asarray(initial,float),0.).copy()
    tol=float(cfg["dual_polish_normalized_tolerance"])
    history=[];best=lam.copy()
    def score(x):
        w=v-G@x
        return float(max(0.,np.max(w))),float(.5*x@(G@x)-v@x)
    best_score=score(best)
    support=set(map(int,np.flatnonzero(lam>1e-14*max(1.,float(lam.max(initial=0.))))))
    seen=set()
    for it in range(int(cfg["dual_polish_support_steps"])):
        if not support:
            w=v-G@lam;j=int(np.argmax(w))
            if w[j]<=tol:break
            support.add(j)
        key=tuple(sorted(support))
        if key in seen:break
        seen.add(key);ids=np.asarray(key,int)
        matrix=G[np.ix_(ids,ids)]
        answer=np.linalg.lstsq(matrix,v[ids],rcond=cfg["dual_polish_rcond"])
        z=np.asarray(answer[0])
        if z.min(initial=0.) < -tol:
            support.remove(int(ids[np.argmin(z)]))
            history.append(dict(kind="support_remove",step=it,size=len(ids),
                minimum_solution=float(z.min()),rank=int(answer[2])))
            continue
        candidate=np.zeros_like(lam);candidate[ids]=np.maximum(z,0.)
        q=score(candidate)
        if q<best_score:best=candidate.copy();best_score=q
        w=v-G@candidate
        history.append(dict(kind="support_solve",step=it,size=len(ids),
             rank=int(answer[2]),maximum_normalized_primal_violation=q[0]))
        lam=candidate
        if q[0]<=tol:
            return lam,dict(support_history=history,coordinate_sweeps=0,
                            maximum_normalized_primal_violation=q[0])
        inactive=np.ones(len(lam),bool);inactive[ids]=False
        if not np.any(inactive):break
        masked=np.where(inactive,w,-np.inf);j=int(np.argmax(masked))
        if masked[j]<=tol:break
        support.add(j)
    # Hildreth's nonnegative coordinate minimizations. Unlike a function-value
    # termination test, these directly reduce the unresolved primal rows.
    lam=best.copy();w=v-G@lam;diagonal=np.diag(G)
    sweeps=0
    for sweep in range(int(cfg["dual_polish_coordinate_sweeps"])):
        sweeps=sweep+1
        for i in range(len(lam)):
            if diagonal[i]<=1e-24:continue
            value=max(0.,lam[i]+w[i]/diagonal[i]);change=value-lam[i]
            if change:
                lam[i]=value;w-=change*G[:,i]
        w=v-G@lam
        q=score(lam)
        if q<best_score:best=lam.copy();best_score=q
        if q[0]<=tol:break
    return best,dict(support_history=history,coordinate_sweeps=sweeps,
                    maximum_normalized_primal_violation=best_score[0])


def project_block(half,p,cfg):
    """Dual active-set cuts for min ||x-p||^2/2 subject to every raw A x <= b.

    The optimizer's success flag never substitutes for checking every actual
    linear row. Row normalization changes only the numerical representation.
    """
    p=np.asarray(p).ravel();x=p.copy();active=[];normrows=[];bounds=[]
    multipliers=np.zeros(0);records=[];last=None
    tol=float(cfg["projection_raw_tolerance"])
    for outer in range(int(cfg["projection_cut_rounds"])):
        raw=half.jvp(x);excess=raw-half.bound
        worst=float(np.max(excess))
        if worst<=tol:
            return x,dict(success=True,cuts=len(active),rounds=outer,
                maximum_linear_bound_violation=max(0.,worst),
                maximum_actual_linear_violation=float(max(0.,np.max(half.h+raw))),
                correction_norm=float(np.linalg.norm(x-p)),dual_history=records,
                active_labels=[half.label(i) for i in active])
        order=np.argsort(excess)[::-1]
        newly=[]
        for i in order:
            if excess[i]<=tol:break
            if int(i) in half.rows and int(i) in active:continue
            a=half.row(i);length=float(np.linalg.norm(a))
            if length<1e-22:
                return x,dict(success=False,reason="A violated row has numerically zero gradient",
                              offending=half.label(i),violation=float(excess[i]))
            active.append(int(i));normrows.append(a/length);bounds.append(half.bound[i]/length)
            newly.append(int(i))
            if len(newly)>=int(cfg["projection_rows_per_cut"]):break
        if len(active)>int(cfg["projection_maximum_active_rows"]):
            return x,dict(success=False,reason="Registered active-row capacity exhausted",
                active_rows=len(active),maximum_linear_bound_violation=worst,dual_history=records)
        A=np.asarray(normrows);b=np.asarray(bounds)
        G=A@A.T;v=A@p-b
        if len(multipliers)<len(active):multipliers=np.pad(multipliers,(0,len(active)-len(multipliers)))
        def fun(lam):return .5*float(lam@(G@lam))-float(v@lam),G@lam-v
        answer=minimize(fun,multipliers,jac=True,bounds=[(0.,None)]*len(active),
             method="SLSQP",options=dict(maxiter=int(cfg["projection_dual_iterations"]),
                 ftol=float(cfg["projection_dual_ftol"]),disp=False))
        multipliers,polish=polish_nonnegative_dual(G,v,answer.x,cfg)
        x=p-A.T@multipliers
        selected_excess=A@x-b
        record=dict(round=outer,active_rows=len(active),added_rows=len(newly),
            iterations=int(answer.nit),optimizer_success=bool(answer.success),
            optimizer_status=int(answer.status),dual_polish=polish,
            maximum_selected_normalized_violation=float(max(0.,selected_excess.max())),
            maximum_raw_violation_before=worst,
            complementary_max=float(np.max(abs(multipliers*selected_excess))),
            correction_norm=float(np.linalg.norm(x-p)))
        records.append(record)
        if not np.isfinite(x).all():
            return p,dict(success=False,reason="Nonfinite halfspace projection",dual_history=records)
        # A second solve with the same set is allowed only to resolve its actual
        # nonzero dual/primal residual, never as an unrecorded outer restart.
        key=(len(active),float(np.max(selected_excess)))
        if not newly and last is not None and key[1]>=last[1]*(1-1e-5) and key[1]>tol:
            return x,dict(success=False,reason="The current active dual has an unresolved primal residual",
                maximum_selected_normalized_violation=key[1],dual_history=records)
        last=key
    return x,dict(success=False,reason="Registered cut-round limit",
        maximum_linear_bound_violation=float(max(0.,np.max(half.jvp(x)-half.bound))),
        dual_history=records)


def accurate_direction(state,cfg):
    n=state.view.master.size;m=len(state.r);master=state.view.master
    J=LinearOperator((m,n),matvec=state.metric_jvp,rmatvec=state.metric_vjp,dtype=float)
    result=lsmr(J,-state.r,damp=math.sqrt(cfg["qp_damping"]),
        atol=cfg["krylov_tolerance"],btol=cfg["krylov_tolerance"],
        maxiter=int(cfg["krylov_iterations"]))
    gradient=state.metric_vjp(state.r)
    desired=[("gauss_newton",result[0]),("projected_gradient",-gradient)]
    allrecords=[]
    for name,raw in desired:
        world=master.maximum_world_step(raw)
        trust=min(1.,float(cfg["world_trust"])/max(world,1e-30))
        p=(raw*trust).reshape(master.shape);d=np.empty_like(p);reports=[]
        valid=True
        pair=EndpointPairHalfspaces(state,cfg)
        pair_value,pair_report=project_block(pair,np.r_[p[0].ravel(),p[-1].ravel()],cfg)
        d[0]=pair_value[:pair.block_n].reshape(p[0].shape)
        d[-1]=pair_value[pair.block_n:].reshape(p[-1].shape)
        pair_report["time_indices"]=[0,len(master.times)-1];reports.append(pair_report)
        valid=pair_report["success"]
        if valid:
            for t in range(1,len(master.times)-1):
                half=TimeHalfspaces(state,t,cfg)
                value,report=project_block(half,p[t].ravel(),cfg)
                d[t]=value.reshape(p[t].shape)
                report["time_index"]=t;reports.append(report)
                if not report["success"]:
                    valid=False;break
        if not valid:
            allrecords.append(dict(kind=name,block_reports=reports,success=False));continue
        world_after=master.maximum_world_step(d)
        post=min(1.,float(cfg["world_trust"])/max(world_after,1e-30))
        d*=post
        rawlin=state.raw_jvp(d)
        peak=float(max(0.,np.max(state.h+rawlin)))
        jr=state.metric_jvp(d)
        predicted=.5*float((state.r+jr)@(state.r+jr))
        descent=float(gradient@d.ravel())
        rec=dict(kind=name,success=peak<=cfg["projection_actual_linear_tolerance"],
            block_reports=reports,raw_desired_world_step=world,
            desired_world_trust_factor=trust,projected_world_step=world_after,
            post_projection_trust_factor=post,maximum_actual_linear_violation=peak,
            actual_metric_gradient_dot_direction=descent,predicted_metric_cost=predicted,
            maximum_world_step_after_projection=master.maximum_world_step(d))
        allrecords.append(rec)
        if rec["success"] and predicted<state.cost and descent<0:
            return d,dict(success=True,selected_kind=name,
                actual_krylov_iterations=int(result[2]),krylov_stop=int(result[1]),
                chosen=rec,attempts=allrecords,metric_has_no_geometry_penalty=True)
    return None,dict(success=False,actual_krylov_iterations=int(result[2]),
        krylov_stop=int(result[1]),attempts=allrecords,
        reason="No actually linearly feasible descent direction in the two registered projections")


def audit_time_geometry(state,cfg):
    master=state.view.master;rng=np.random.default_rng(9417308)
    records=[]
    for t in (0,17,32,64):
        half=TimeHalfspaces(state,t,cfg)
        x=rng.normal(size=half.n);x/=np.linalg.norm(x)
        j=half.jvp(x)
        # Include the most nearly active curvature row and a raw pair row.
        curvature=np.arange(2*state.view.n)
        i=int(curvature[np.argmax(half.h[curvature])])
        pair_start=state.geos[t].offset[5]
        pair=int(pair_start+np.argmax(half.h[pair_start:]))
        for row in (i,pair):
            a=half.row(row);dot=float(a@x)
            absolute=abs(dot-j[row]);relative=absolute/max(1e-12,abs(j[row]),np.linalg.norm(a))
            records.append(dict(time_index=t,row=half.label(row),
                 adjoint_absolute_error=absolute,normalized_error=relative))
    peak=max(a["normalized_error"] for a in records)
    if peak>1e-9:raise ArithmeticError(("New individual-time halfspace adjoint",records))
    # This also tests the definition between the stored control nodes.
    z=rng.normal(size=master.shape)*1e-4
    query=(master.times[:-1]+master.times[1:])/2
    actual=master.coefficients_at(z,query)
    nodal=master.node_coefficients(z)
    interpolation=float(np.max(abs(actual-(nodal[:-1]+nodal[1:])/2)))
    if interpolation>1e-14:raise ArithmeticError("Piecewise physical interpolation mismatch")
    return dict(actual_individual_time_rows=records,
        maximum_normalized_adjoint_error=peak,piecewise_midpoint_identity_error=interpolation,
        original_material_map_definition_changed=False)


def initial_from_retained(master,old,cfg):
    old_times=np.asarray(old["actual_times"])
    nodes=np.asarray(old["control_times"])
    indices=np.asarray([np.argmin(abs(old_times-t)) for t in nodes],int)
    if np.max(abs(old_times[indices]-nodes))>1e-14:raise ValueError("Old stored control time changed")
    physical=np.asarray(old["actual_coefficients"])[indices]
    newC=np.einsum("ti,ikc->tkc",temporal_matrix(nodes,master.times),physical)
    Z=newC/master.scales[None,:,None]
    for i,space in master.endpoint_spaces.items():Z[i]=space.project(Z[i])
    return Z



def audit_free_endpoint_macro(state,cfg):
    master=state.view.master;rng=np.random.default_rng(202612071044)
    d=rng.normal(size=master.size);d/=np.linalg.norm(d)
    v=state.macro_jvp(d);out=[]
    step=float(cfg["audit_difference_step"])
    C=master.coefficients(d)
    dx=state.macro_basis[0].eval(C[0])[:,0]
    dy=state.macro_basis[1].eval(C[-1])[:,0]
    X=state.L[0,-8:,0];Y=state.L[-1,-8:,0]
    fd=(state.macro.frozen_values(X+step*dx,Y+step*dy)-
        state.macro.frozen_values(X-step*dx,Y-step*dy))/(2*step)
    actualfd=(EndpointMacro(X+step*dx,Y+step*dy,cfg).h-
        EndpointMacro(X-step*dx,Y-step*dy,cfg).h)/(2*step)
    half=EndpointPairHalfspaces(state,cfg)
    pair=np.r_[d.reshape(master.shape)[0].ravel(),d.reshape(master.shape)[-1].ravel()]
    for i in range(2):
        w=np.zeros(2);w[i]=1
        row=state.macro_vjp(w);adjoint=abs(float(row@d)-v[i])
        frozen_error=abs(fd[i]-v[i])
        pairerror=abs(float(half.macro_rows[i]@pair)-v[i])
        if max(adjoint,pairerror)>1e-10 or frozen_error>2e-8:
            raise ArithmeticError(("Free endpoint macro derivative",i,adjoint,frozen_error,pairerror))
        out.append(dict(orientation=state.macro.branches[i]["orientation"],
            adjoint_absolute_error=adjoint,frozen_alignment_fd_absolute_error=frozen_error,
            recomputed_minimum_centered_fd_error=float(abs(actualfd[i]-v[i])),
            endpoint_pair_row_error=pairerror,
            frozen_alignment_only_for_linearization=True))
    return dict(branches=out,all_sixteen_world_marker_positions_free=True,
        both_components_of_O3_minimized_for_every_actual_trial=True,
        physical_time_interval_changed=False,initial_metric_is_free=True)

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    olddata=np.load(named(root,cfg["material_map_member"]))
    data={k:olddata[k] for k in olddata.files}
    extra=np.load(named(root,cfg["new_knots_member"]))
    reused=np.asarray(extra["original_reused_ids"],int)
    for name in ("material_times","material_points","material_first","material_field_means"):
        v=np.asarray(extra[name])
        old=np.asarray(olddata[name])
        same=(np.max(abs(v[reused]-old))<=1e-14) if name=="material_times" else np.array_equal(v[reused],old)
        if not same:raise ArithmeticError(("Original completed state changed",name))
        data[name]=v
    master=IndependentKnotFamily(data,cfg)
    previous=np.load(named(root,cfg["previous_family_member"]))
    previous_history=json.loads(named(root,cfg["previous_history_member"]).read_text())
    additions=list(cfg.get("base_work_additions",[]))+[i for r in previous_history for i in r.get("added_point_ids",[])]
    original=np.asarray(data["work_ids"],int)
    workids=np.r_[np.unique(np.r_[original[:-8],additions]),np.arange(master.N-8,master.N)]
    full=master.view(np.arange(master.N));view=master.view(workids)
    if cfg.get("resume_same_independent_time_field",False):
        if not np.array_equal(np.asarray(previous["actual_times"]),master.times):
            raise ArithmeticError("The resumed physical time grid changed")
        oldZ=np.asarray(previous["actual_coefficients"])/master.scales[None,:,None]
        error=float(np.max(abs(master.coefficients(oldZ)-previous["actual_coefficients"])))
        if error>1e-12:raise ArithmeticError(("The retained actual physical coefficients changed",error))
    else:
        oldZ=initial_from_retained(master,previous,cfg)
    initial_trials=[];chosen=None
    for fraction in cfg["retained_field_fractions"]:
        Z=float(fraction)*oldZ
        state=FeasibleFamilyState(view,Z);held=FeasibleFamilyState(full,Z)
        row=dict(retained_fraction=float(fraction),work=state.report(),held=held.report())
        initial_trials.append(row)
        save(out/"retained-physical-field-at-new-times.json",initial_trials)
        print("ACTUAL_RETAINED_PHYSICAL_FIELD_AT_ALL_JUNCTIONS",json.dumps(row),flush=True)
        if state.feasible() and held.feasible():
            chosen=(Z,state,held);break
    if chosen is None:raise ArithmeticError("Even the already certified fixed-image seed was not finite-feasible")
    Z,state,held=chosen
    chain=audit_chain(state,cfg)
    chain["only_endpoint_marker_values_eliminated"]=False
    chain["frozen_macro_alignment_included"]=True
    blockaudit=audit_time_geometry(state,cfg)
    macroaudit=audit_free_endpoint_macro(state,cfg)
    save(out/"free-endpoint-macro-and-full-family-derivative-audit.json",
         dict(chain=chain,blocks=blockaudit,macro=macroaudit))
    print("ACTUAL_FREE_ENDPOINT_MACRO_AND_FAMILY_AUDIT",
          json.dumps(dict(chain=chain,blocks=blockaudit,macro=macroaudit)),flush=True)
    initial=dict(work=state.report(),held=held.report(),parameter_space=master.report(),
        retained_fraction=initial_trials[-1]["retained_fraction"])
    save(out/"initial-independent-time-family.json",initial)
    if not cfg.get("resume_same_independent_time_field",False):
        snapshot(out,"initial-actual-independent-time-family.npz",master,Z,held)
    history=[];accepted=0;krylov=0;refinements=0
    for step in range(int(cfg["outer_steps"])):
        direction,qp=accurate_direction(state,cfg);krylov+=qp["actual_krylov_iterations"]
        record=dict(step=step,linear_direction=qp,before=state.report(),held_before=held.report(),trials=[])
        if direction is None:
            record.update(accepted=False,reason=qp["reason"]);history.append(record)
            save(out/"actual-free-endpoint-constrained-steps.json",history)
            print("ACTUAL_FREE_ENDPOINT_LINEAR_PROJECTION_STOP",
                json.dumps(dict(step=step,reason=qp["reason"],attempts=qp["attempts"])),flush=True)
            break
        selected=None;newids=set()
        for alpha in cfg["line_fractions"]:
            trialZ=Z+float(alpha)*direction
            try:
                trial=FeasibleFamilyState(view,trialZ)
                row=dict(alpha=float(alpha),work=trial.report())
                if not trial.feasible():
                    row["rejected"]="Actual work geometry";record["trials"].append(row);continue
                if trial.cost>=state.cost-max(1e-14,1e-9*state.cost):
                    row["rejected"]="Actual work metric";record["trials"].append(row);continue
                check=FeasibleFamilyState(full,trialZ);row["held"]=check.report()
                if not check.feasible():
                    row["rejected"]="Actual held geometry"
                    newids.update(violating_material_ids(check,cfg["points_added_per_refinement"]))
                    record["trials"].append(row);continue
                if check.cost>=held.cost-max(1e-14,1e-9*held.cost):
                    row["rejected"]="Actual held metric";record["trials"].append(row);continue
                selected=(trialZ,trial,check,float(alpha));record["trials"].append(row);break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
                record["trials"].append(dict(alpha=float(alpha),error=str(error)))
        if selected is None:
            ids=sorted(newids-set(map(int,workids)))
            if ids and refinements<cfg["maximum_active_point_refinements"]:
                ordinary=np.unique(np.r_[workids[:-8],ids]);ordinary=ordinary[ordinary<master.N-8]
                workids=np.r_[ordinary,np.arange(master.N-8,master.N)]
                view=master.view(workids);state=FeasibleFamilyState(view,Z);refinements+=1
                record.update(accepted=False,refined=True,added_point_ids=ids,new_work_points=len(workids))
                history.append(record);save(out/"actual-free-endpoint-constrained-steps.json",history)
                print("ACTUAL_FREE_ENDPOINT_HELD_REFINEMENT",
                    json.dumps(dict(step=step,added_point_ids=ids,new_work_points=len(workids))),flush=True)
                continue
            record.update(accepted=False,reason="No actual nonlinear feasible descent among registered fractions")
            history.append(record);save(out/"actual-free-endpoint-constrained-steps.json",history)
            print("ACTUAL_FREE_ENDPOINT_NONLINEAR_STOP",
                json.dumps(dict(step=step,reason=record["reason"],trials=record["trials"])),flush=True)
            break
        Z,state,held,alpha=selected;accepted+=1
        record.update(accepted=True,fraction=alpha,after=state.report(),held_after=held.report())
        history.append(record);save(out/"actual-free-endpoint-constrained-steps.json",history)
        snapshot(out,"latest-actual-free-endpoint-family.npz",master,Z,held)
        progress=dict(step=step,accepted_steps=accepted,actual_krylov_iterations=krylov,
            seconds=time.perf_counter()-began,alpha=alpha,
            actual_linear_violation=qp["chosen"]["maximum_actual_linear_violation"],
            work=state.report(),held=held.report())
        save(out/"progress.json",progress)
        print("ACTUAL_FREE_ENDPOINT_GEOMETRICALLY_FEASIBLE_ACCEPTED",json.dumps(progress),flush=True)
        if held.metric.base.diagnostics()["maximum_relative_gram_error"]<cfg["finite_metric_target"]:break
    snapshot(out,"final-actual-free-endpoint-family.npz",master,Z,held)
    (out/"latest-actual-free-endpoint-family.npz").unlink(missing_ok=True)
    result=dict(seconds=time.perf_counter()-began,accepted_steps=accepted,
        actual_krylov_iterations=krylov,point_refinements=refinements,
        parameter_space=master.report(),initial=initial,work=state.report(),held=held.report(),
        actual_new_chain_audit=chain,actual_new_block_audit=blockaudit,
        all_sixty_five_existing_junction_controls_independent=True,
        previous_eleven_accepted_steps_repeated=False,
        previous_four_independent_time_updates_repeated=False,
        completed_derivative_audit_reused=False,
        actual_new_macro_audit=macroaudit,all_endpoint_world_positions_free=True,
        original_material_map_or_reference_recomputed=False,
        true_geometry_checked_before_every_acceptance=True,
        whole_continuous_embedding_proved=False,whole_continuous_reach_proved=False,
        fixed_common_metric_refined=False,unmarked_motion_proved=False,completion_claimed=False)
    save(out/"summary.json",result)
    print("ACTUAL_COMPLETE_FREE_ENDPOINT_MACRO_GEOMETRY_CONSTRAINED_FAMILY",json.dumps(result),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

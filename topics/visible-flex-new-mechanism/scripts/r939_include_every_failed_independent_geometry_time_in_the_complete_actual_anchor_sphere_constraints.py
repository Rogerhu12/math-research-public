"""Use the original nine coordinate equations on all newly promoted times and sites.

The additional coordinates are the SAME CubicSpline interpolation as in the
independent physical reading. Their responses interpolate the nine paid
response arrays. No extra time-specific coordinate equation is introduced.
Normal-ball supports differentiate actual Cartesian normals at the base.
All model statements remain finite first variations; actual candidates
are checked again on every promoted cloud.
"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.distance import pdist

import r939_move_the_true_reference_frame_and_every_physical_sphere_with_complete_implicit_coordinate_responses as parent

previous,adj,bend,green=parent.previous,parent.adj,parent.bend,parent.green
cart=previous.cart
import r939_solve_the_unchanged_physical_quadratic_by_sparse_splitting_and_check_every_original_primal_dual_equation as qp
coupled,orientation=parent.coupled,parent.orientation
emit=previous.emit


def nearest_ball_read(W,radius,diameter=False):
    """Both signs and every supplied point, using exact nearest-neighbour search."""
    result,N,_=cart.surface_read(W)
    X=W[0]
    tree=cKDTree(X)
    for sign,name in ((1.,"plus"),(-1.,"minus")):
        distance,ids=tree.query(X+sign*radius*N,k=2,eps=0.,workers=1)
        i=np.arange(len(X))
        j=np.where(ids[:,0]!=i,ids[:,0],ids[:,1])
        d=X[j]-X
        value=sign*2*radius*np.einsum("nc,nc->n",N,d)-np.einsum("nc,nc->n",d,d)
        at=int(np.argmax(value))
        result["maximum_"+name+"_ball_residual"]=float(value[at])
        result[name+"_pair"]=[at,int(j[at])]
    result.update(radius=float(radius),points=len(X),all_ordered_sampled_pairs=True,
        numerical_exact_nearest_neighbor_search=True,continuous_reach_not_certified=True)
    if diameter:
        vertices=ConvexHull(X).vertices
        distances=pdist(X[vertices],metric="sqeuclidean")
        at=int(np.argmax(distances));n=len(vertices)
        counts=n-1-np.arange(n-1)
        cumulative=np.cumsum(counts)
        i=int(np.searchsorted(cumulative,at,side="right"))
        before=int(cumulative[i-1]) if i else 0
        j=i+1+at-before
        result["sampled_diameter"]=float(np.sqrt(distances[at]))
        result["diameter_pair"]=[int(vertices[i]),int(vertices[j])]
    else:
        result["sampled_diameter"]=None
        result["diameter_pair"]=None
    return result


def normal_ball_row(W,scalar,time_basis,radius,sign,i,j):
    """The full normal derivative, not a fixed-normal point displacement."""
    X,Xs,Xu=W[:3]
    d=X[j]-X[i]
    cross=np.cross(Xs[i],Xu[i]);area=np.linalg.norm(cross);normal=cross/area
    normal_dot=float(normal@d)
    value=sign*2*radius*normal_dot-float(d@d)
    tangent=(d-normal*normal_dot)/area
    displacement=sign*2*radius*normal-2*d
    first_x=sign*2*radius*np.cross(Xu[i],tangent)
    first_u=sign*2*radius*np.cross(tangent,Xs[i])
    local=((scalar[0,j]-scalar[0,i])[:,None]*displacement
          +scalar[1,i,:,None]*first_x+scalar[2,i,:,None]*first_u)
    row=np.einsum("t,bc->tbc",time_basis,local).ravel()
    scale=max(float(d@d),1e-8)
    return row/scale,value/scale,scale


class ObservedActualAnchor(parent.JointActualAnchor):
    def __init__(self,cfg,out):
        self.observation_records=[]
        self.ball_linearization_records=[]
        super().__init__(cfg,out)
        self.observation_specs=cfg["promoted_specs"]
        selected_read=[row for row in self.old_summary["evaluations"]
            if row["serial"]==cfg["selected_evaluation_serial"]]
        if len(selected_read)!=1:
            raise ArithmeticError("The selected prior observation record is ambiguous")
        self.retained_geometry_by_name={}
        self.retained_metric_by_name={}
        for spec in self.observation_specs:
            index=spec["source_index"]
            if spec["retained_source"]=="promoted":
                metric=selected_read[0]["promoted_layouts"][index]
                geometry=self.old_summary["promoted_final_geometry"][index]
            elif spec["retained_source"]=="held":
                metric=self.old_summary["held"][index]
                geometry=metric["geometry"]
            else:
                raise ValueError("Unknown retained observation source")
            self.retained_metric_by_name[spec["name"]]=metric
            self.retained_geometry_by_name[spec["name"]]=geometry
        self.observed_layouts=[self.geometry_layout(np.linspace(0,1,spec["time_count"]),
            spec["layout"],spec["name"]) for spec in self.observation_specs]
        self.observed_weights=[CubicSpline(self.times,np.eye(len(self.times)))(layout["times"])
            for layout in self.observed_layouts]
        self.current_constraint_frames=[]
        self.save_summary()

    def save_summary(self):
        super().save_summary()
        file=self.out/"summary.json"
        data=json.loads(file.read_text())
        data.update(promoted_observations=getattr(self,"observation_records",[]),
            normal_ball_linearizations=getattr(self,"ball_linearization_records",[]),
            promoted_time_responses_are_the_same_chart_spline=True,
            additional_time_coordinate_equations=0,
            joint_error_includes_every_promoted_layout=True,
            promoted_final_geometry=getattr(self,"promoted_final_geometry",None),
            separate_bending_radius=self.cfg.get("bending_radius",self.cfg["radius"]),
            unchanged_normal_ball_radius=self.cfg["radius"],
            observation_specs=getattr(self,"observation_specs",self.cfg.get("promoted_specs")))
        file.write_text(json.dumps(previous.plain(data),indent=2,allow_nan=False)+"\n")

    def geometry_layout(self,times,description,name):
        if (self.selected/("geometry-base-%s.npz"%name)).exists():
            return super().geometry_layout(times,description,name)
        return previous.Experiment.geometry_layout(self,times,description,name)

    def geometry(self,coeff,layout,label,all_pairs=True):
        # Reuse the exact old finite geometry at precisely the unchanged input.
        if np.array_equal(coeff,self.start_coeff) and layout["name"] in self.retained_geometry_by_name:
            return dict(self.retained_geometry_by_name[layout["name"]],
                unchanged_old_physical_geometry_restored=True)
        reads=[]
        for it,(t,W0) in enumerate(zip(layout["times"],layout["base"])):
            W=W0+self.basis.jets(coeff,float(t),scalars=layout["scalars"])
            rec=nearest_ball_read(W,self.cfg["radius"],diameter=(it==0))
            rec["time"]=float(t);reads.append(rec)
            np.savez_compressed(self.out/("geometry-%s-time-%02d.npz"%(label,it)),
                world_six_jets=W,time=t,xs=layout["xs"],angles=layout["angles"],
                physical_coefficients=coeff)
        return dict(label=label,frames=reads,
            maximum_sampled_curvature=max(v["maximum_sampled_absolute_curvature"] for v in reads),
            maximum_ball_residual=max(max(v["maximum_plus_ball_residual"],
                v["maximum_minus_ball_residual"]) for v in reads),
            initial_sampled_diameter=reads[0]["sampled_diameter"],finite_points_only=True)

    def evaluate(self,physical_coeff,label,restore=False,with_adjoint=False):
        state=super().evaluate(physical_coeff,label,restore,with_adjoint)
        for frame in state["fields"]:
            frame["bending"]=bend.DenseCovariantBending(
                frame["W"],self.cfg.get("bending_radius",self.cfg["radius"]))
        number=state["read"]["serial"]
        charts=np.stack([f["chart"] for f in state["fields"]])
        shifts=np.stack([f["shift"] for f in state["fields"]])
        observed=[];reads=[]
        for il,layout in enumerate(self.observed_layouts):
            CC=CubicSpline(self.times,charts)(layout["times"])
            SS=CubicSpline(self.times,shifts)(layout["times"])
            interpolation_error=float(np.max(abs(np.tensordot(
                self.observed_weights[il],charts,axes=(1,0))-CC)))
            if interpolation_error>2e-12:
                raise ArithmeticError("The response interpolation differs from the actual chart spline")
            x,u=layout["X"].ravel(),layout["U"].ravel()
            B0=self.R.reg.matrix(x,u).reshape(len(x),-1)
            Bx=self.R.reg.matrix(x,u,1,0).reshape(len(x),-1)
            Bu=self.R.reg.matrix(x,u,0,1).reshape(len(x),-1)
            records=[]
            for it,(t,W0,cc,shift) in enumerate(zip(layout["times"],layout["base"],CC,SS)):
                W=W0+self.basis.jets(physical_coeff,float(t),scalars=layout["scalars"])
                P=np.moveaxis(W[1:3],0,-1);I=P.swapaxes(1,2)@P
                chart=green.Chart(self.R.reg,cc);chart.constant=shift
                pos,J=chart.get(layout["X"],layout["U"])
                point=self.point(I,pos.reshape(-1,2),J.reshape(-1,2,2))
                error=float(np.max(abs(np.linalg.eigvalsh(point["relative_tensor"])-1)))
                minimum=float(np.linalg.det(J).min())
                rec=dict(layout=il,time=float(t),maximum_sampled_metric_error=error,
                    minimum_sampled_jacobian=minimum)
                records.append(rec)
                file=self.out/("observed-field-%03d-layout-%d-time-%02d.npz"%(number,il,it))
                np.savez_compressed(file,physical_coefficients=physical_coeff,
                    world_six_jets=W,metric=I,coordinates=pos,coordinate_jacobian=J,
                    chart_coefficients=cc,chart_shift=shift,
                    relative_tensor=point["relative_tensor"],time=t,
                    original_points=np.column_stack((x,u)))
                observed.append(dict(W=W,point=point,bending=bend.DenseCovariantBending(W,self.cfg.get("bending_radius",self.cfg["radius"])),
                    time=float(t),scalars=layout["scalars"],basis_zero=B0,basis_x=Bx,basis_u=Bu,
                    time_weights=self.observed_weights[il][it],layout=il,layout_time=it,
                    saved_field=file.name,chart=cc,shift=shift))
            reads.append(dict(layout=il,frames=records,
                maximum_sampled_metric_error=max(v["maximum_sampled_metric_error"] for v in records)))
        old_working=state["read"]["maximum_sampled_metric_error"]
        peak=max([old_working]+[v["maximum_sampled_metric_error"] for v in reads])
        state["read"].update(working_maximum_sampled_metric_error=old_working,
            maximum_sampled_metric_error=peak,promoted_layouts=reads,
            minimum_sampled_jacobian=min([state["read"]["minimum_sampled_jacobian"]]
                +[v["minimum_sampled_jacobian"] for r in reads for v in r["frames"]]))
        state["observed_fields"]=observed
        state["constraint_frames"]=[dict(f,time=float(t),scalars=self.scalars)
            for t,f in zip(self.times,state["fields"])]+observed
        state["reference"].baseline_maximum_error=peak;state["reference"].save_manifest()
        self.observation_records.append(dict(serial=number,working_error=old_working,
            promoted_peaks=[v["maximum_sampled_metric_error"] for v in reads],joint_peak=peak,
            new_time_coordinate_equations=0))
        self.save_summary()
        emit("PROMOTED_ACTUAL_ANCHOR_EVALUATION",self.observation_records[-1])
        return state

    def complete_responses(self,state,iteration):
        groups=super().complete_responses(state,iteration)
        originals=[r[0].current for r in groups]
        anchor=originals[int(self.cfg["true_reference_frame"])]
        response_stack=np.stack([r.response for r in originals])
        extra=[]
        for k,f in enumerate(state["observed_fields"]):
            R=originals[0].on_other_points(f["W"],f["point"],
                f["basis_zero"],f["basis_x"],f["basis_u"],f["scalars"])
            R.time=f["time"]
            R.response=np.tensordot(f["time_weights"],response_stack,axes=(0,0))
            R.loads=None
            data=self.reference.paired_query(R.point["coordinates"])
            x,u=data["original_coordinates"].T
            B0=self.R.reg.matrix(x,u).reshape(len(x),-1)
            Bx=self.R.reg.matrix(x,u,1,0).reshape(len(x),-1)
            Bu=self.R.reg.matrix(x,u,0,1).reshape(len(x),-1)
            point=adj.general_tensor_terms(data["anchor_original_metric"],data["coordinates"],
                data["anchor_chart_jacobian"],R.G,R.dG,
                spectral_temperature=0.,exponent_shift=self.cfg["exponent_shift"])
            A=anchor.on_other_points(data["anchor_world_six_jets"],point,B0,Bx,Bu,
                self.basis.six_scalars(x,u))
            band=coupled.ActualFrameReferenceBand(R,A);groups.append([band])
            extra.append(dict(time=f["time"],layout=f["layout"],**band.read))
            np.savez_compressed(self.out/("observed-response-%02d-frame-%02d.npz"%(iteration,k)),
                time=f["time"],time_weights=f["time_weights"],coordinate_response=R.response,
                current_coordinates=R.point["coordinates"],
                anchor_original_coordinates=data["original_coordinates"],
                anchor_query_sha256=data["query_sha256"],
                reference_definition_sha256=self.reference.definition_sha256,
                zero_additional_coordinate_right_sides=True)
        emit("PROMOTED_TIME_RESPONSES",dict(iteration=iteration,frames=len(extra),
            additional_coordinate_equations=0,
            maximum_paired_anchor_tensor_scaled_mismatch=max(
                v["paired_anchor_tensor_scaled_mismatch"] for v in extra)))
        return groups

    def position_rows(self,direction):
        rows,bounds,worst=[],[],0.
        for f in self.current_constraint_frames:
            t,scalar=f["time"],f["scalars"]
            displacement=self.basis.jets(direction,t,scalars=scalar)[0]
            lengths=np.linalg.norm(displacement,axis=1)
            worst=max(worst,float(lengths.max()))
            ids=np.flatnonzero(lengths>self.cfg["maximum_position_step"]+2e-10)
            ids=ids[np.argsort(lengths[ids])[-self.cfg["position_rows_per_time"]:]]
            if len(ids):
                rays=displacement[ids]/lengths[ids,None]
                rows.append(np.einsum("t,nb,nc->ntbc",self.basis.time_basis(t),
                    scalar[0,ids],rays).reshape(len(ids),self.basis.count))
                bounds.append(np.full(len(ids),self.cfg["maximum_position_step"]))
        return rows,bounds,worst

    def initialize_ball_frames(self,state,geometry):
        # These are the promoted point clouds; the old worst pairs are paid data.
        frames=[]
        for f in state["observed_fields"]:
            old=geometry[f["layout"]]["frames"][f["layout_time"]]
            record=dict(f,seeds=[(sign,*old[name+"_pair"])
                for sign,name in ((1.,"plus"),(-1.,"minus"))])
            record["diameter_pair"]=old.get("diameter_pair")
            frames.append(record)
        return frames

    def ball_supports(self,frames,direction,exchange,seen):
        rows,bounds,records=[],[],[]
        radius=self.cfg["radius"]
        for k,f in enumerate(frames):
            W,scalar,t=f["W"],f["scalars"],f["time"]
            candidates=list(f["seeds"])
            Y=W+self.basis.jets(direction,t,scalars=scalar)
            if exchange:
                cross=np.cross(Y[1],Y[2]);normal=cross/np.linalg.norm(cross,axis=1)[:,None]
                tree=cKDTree(Y[0]);ii=np.arange(W.shape[1])
                for sign in (1.,-1.):
                    _,ids=tree.query(Y[0]+sign*radius*normal,k=2,eps=0.,workers=1)
                    jj=np.where(ids[:,0]!=ii,ids[:,0],ids[:,1])
                    d=Y[0,jj]-Y[0]
                    value=sign*2*radius*np.einsum("nc,nc->n",normal,d)-np.einsum("nc,nc->n",d,d)
                    ids=np.flatnonzero(value>self.cfg["ball_tolerance"])
                    ids=ids[np.argsort(value[ids])[-self.cfg["ball_rows_per_frame"]:]]
                    candidates.extend((sign,int(i),int(jj[i])) for i in ids)
            for sign,i,j in candidates:
                key=(k,sign,i,j)
                if key in seen:continue
                row,base,scale=normal_ball_row(W,scalar,self.basis.time_basis(t),radius,sign,i,j)
                value=float(row@direction+base)
                if value<=self.cfg["affine_ball_tolerance"] and exchange:continue
                seen.add(key);rows.append(row);bounds.append(-base)
                records.append(dict(frame=k,time=t,sign=sign,pair=[i,j],
                    base_scaled_residual=base,linear_scaled_residual=value,normalizer=scale))
            if f["layout_time"]==0:
                # Separation of the convex finite diameter norm at the current virtual shape.
                if exchange:
                    nodes=ConvexHull(Y[0]).vertices
                    ds=pdist(Y[0,nodes],metric="sqeuclidean")
                    at=int(np.argmax(ds));nn=len(nodes);acc=np.cumsum(nn-1-np.arange(nn-1))
                    ii0=int(np.searchsorted(acc,at,side="right"))
                    jj0=ii0+1+at-(int(acc[ii0-1]) if ii0 else 0)
                    pair=[int(nodes[ii0]),int(nodes[jj0])]
                else:
                    pair=f["diameter_pair"]
                if pair is not None:
                    i,j=pair;d=Y[0,j]-Y[0,i];length=np.linalg.norm(d)
                    if ((exchange==0 and length>self.cfg["initial_diameter_limit"]-self.cfg["diameter_cut_margin"])
                        or length>self.cfg["initial_diameter_limit"]+2e-10):
                        ray=d/length
                        row=np.einsum("t,b,c->tbc",self.basis.time_basis(t),
                            scalar[0,j]-scalar[0,i],ray).ravel()
                        rows.append(row)
                        bounds.append(self.cfg["initial_diameter_limit"]-float(ray@(W[0,j]-W[0,i])))
        return rows,bounds,records

    def uniform_direction(self, state, groups, iteration):
        self.current_constraint_frames=state["constraint_frames"]
        ball_seen=set()
        scalar = np.zeros((3 * self.basis.scalar_count,) * 2)
        for t, weight, f in zip(self.times, self.tw, state["fields"]):
            local = self.basis.scalar_riesz(f["bending"], self.weights, self.scalars,
                                           self.cfg["riesz_length"])
            scalar += weight * self.basis.time_riesz(local, t)
        scalar += max(1., float(np.max(np.diag(scalar)))) * 1e-11 * np.eye(len(scalar))
        H = np.kron(scalar, np.eye(3))
        H /= max(1., float(np.max(np.diag(H))))
        n = self.basis.count
        coefficient_bound = self.cfg["coefficient_trust_bound"]
        hard_C = [np.eye(n), -np.eye(n)]
        hard_b = [np.full(n, coefficient_bound), np.full(n, coefficient_bound)]
        metric_C, metric_b = [], []
        direction, rho = np.zeros(n), 0.
        requested = self.cfg["requested_uniform_fraction"] * state["read"]["maximum_sampled_metric_error"]
        exchanges, final_scan = [], None
        for exchange in range(self.cfg["maximum_uniform_exchanges"]):
            added_h, added_m, scans = 0, 0, []
            for it, (f, regions) in enumerate(zip(state["constraint_frames"], groups)):
                t, scalar_jets = f["time"], f["scalars"]
                Y = f["W"] + self.basis.jets(direction, t, scalars=scalar_jets)
                bending = f["bending"].scan(Y, maximum_rows=self.cfg["new_rows_per_time"],
                                            tolerance=2e-9, lower_metric_floor=.05)
                C, upper, _ = f["bending"].support_rows(
                    bending, n, lambda m, ids, tt=t, ss=scalar_jets: self.basis.column(m, tt, ids, ss))
                if len(upper):
                    hard_C.append(C); hard_b.append(upper); added_h += len(upper)
                region_reads = []
                for region_number, R in enumerate(regions):
                    scan = R.scan(direction, requested,
                                  maximum_rows=self.cfg["metric_rows_per_region"],
                                  tolerance=rho + self.cfg["affine_cut_tolerance"])
                    C, upper = R.support_rows(scan)
                    if len(upper):
                        metric_C.append(C); metric_b.append(upper); added_m += len(upper)
                    region_reads.append(scan["read"])
                    np.savez_compressed(self.out / ("metric-witness-%02d-%02d-time-%02d-region-%d.npz"
                        % (iteration, exchange, it, region_number)),
                        direction=direction, requested_error=requested, model_slack=rho,
                        **{key: value for key, value in scan.items() if key != "read"})
                scans.append(dict(time=float(t), bending=bending["read"], regions=region_reads))
            ball_C,ball_b,ball_records=self.ball_supports(
                state["ball_frames"],direction,exchange,ball_seen)
            if ball_b:
                hard_C.append(np.asarray(ball_C));hard_b.append(np.asarray(ball_b))
                added_h+=len(ball_b)
            self.ball_linearization_records.append(dict(iteration=iteration,exchange=exchange,
                new_rows=len(ball_b),normal_ball_rows=ball_records))
            pos_C, pos_b, maximum_displacement = self.position_rows(direction)
            hard_C.extend(pos_C); hard_b.extend(pos_b)
            added_h += sum(len(b) for b in pos_b)
            final_scan = dict(all_retained_regions_separated=added_h + added_m == 0,
                              maximum_sampled_displacement=maximum_displacement, frames=scans)
            if added_h + added_m == 0:
                exchanges.append(dict(exchange=exchange, final_scan=final_scan,
                                      phase_metric_slack=rho, new_rows=0))
                break
            Ch, bh = np.vstack(hard_C), np.concatenate(hard_b)
            Cm = np.vstack(metric_C) if metric_C else np.empty((0, n))
            bm = np.concatenate(metric_b) if metric_b else np.empty(0)
            C, upper = np.vstack([Ch, Cm]), np.r_[bh, bm]
            np.savez_compressed(self.out / ("uniform-master-%02d-%02d.npz" % (iteration, exchange)),
                                H=H, C=C, upper=upper, hard_rows=len(bh),
                                requested_error=requested, prior_direction=direction)
            self.save_summary()
            stream = io.StringIO()
            try:
                with contextlib.redirect_stdout(stream):
                    direction, kkt = qp.solve_many_curvature_qp(
                        H, np.zeros(n), C, upper, len(bh),
                        feasibility_tolerance=5e-8, stationarity_tolerance=3e-6,
                        maximum_iterations=self.cfg["quadratic_iterations"])
            finally:
                (self.out / ("uniform-master-%02d-%02d.txt" % (iteration, exchange))).write_text(stream.getvalue())
            rho = float(kkt["minimum_common_curvature_shortfall"])
            exchanges.append(dict(exchange=exchange, added_hard_rows=added_h, added_metric_rows=added_m,
                                  requested_error=requested, phase_metric_slack=rho, kkt=kkt,
                                  preceding_scan=final_scan))
            np.savez_compressed(self.out / ("uniform-direction-%02d-exchange-%02d.npz" % (iteration, exchange)),
                                physical_direction=direction, requested_error=requested, model_slack=rho)
            previous.emit("UNIFORM_MASTER", dict(iteration=iteration, exchange=exchange,
                hard_rows=len(bh), metric_rows=len(bm), requested_error=requested,
                phase_metric_slack=rho, maximum_violation=kkt["maximum_inequality_violation"],
                stationarity=kkt["stationarity_relative_error"]))
        # A final exhaustive scan records the actual affine-band/position status even if
        # the registered exchange budget ended immediately after its last quadratic solve.
        all_reads = []
        for regions in groups:
            all_reads.append([R.scan(direction, requested, maximum_rows=0,
                tolerance=rho + self.cfg["affine_cut_tolerance"])["read"] for R in regions])
        actual_pos = max(float(np.linalg.norm(self.basis.jets(direction, f["time"], scalars=f["scalars"])[0], axis=1).max())
                         for f in state["constraint_frames"])
        norm = float(np.linalg.norm(direction))
        read = dict(iteration=iteration, requested_error=requested, phase_metric_slack=rho,
                    exchanges=exchanges, final_metric_scans=all_reads,
                    maximum_sampled_position_step=actual_pos, coefficient_norm=norm,
                    all_columns=self.basis.count, quadratic_is_not_a_finite_shape_certificate=True)
        self.uniform_models.append(read)
        self.save_summary()
        if norm < 1e-13:
            raise ArithmeticError("The uniform metric program returned a zero physical direction")
        return direction, read



    def ball_response_difference(self,frames,direction):
        h=self.cfg["ball_difference_step"]
        maximum=0.
        records=[]
        for k,f in enumerate(frames):
            W=f["W"];delta=self.basis.jets(direction,f["time"],scalars=f["scalars"])
            for sign,i,j in f["seeds"]:
                row,base,scale=normal_ball_row(W,f["scalars"],
                    self.basis.time_basis(f["time"]),self.cfg["radius"],sign,i,j)
                def value(Y):
                    d=Y[0,j]-Y[0,i];cross=np.cross(Y[1,i],Y[2,i])
                    normal=cross/np.linalg.norm(cross)
                    return sign*2*self.cfg["radius"]*float(normal@d)-float(d@d)
                actual=(value(W+h*delta)-value(W-h*delta))/(2*h*scale)
                prediction=float(row@direction)
                error=abs(actual-prediction)/max(1.,abs(prediction))
                maximum=max(maximum,error)
                records.append(dict(frame=k,sign=sign,pair=[i,j],step=h,
                    scaled_difference=actual,scaled_prediction=prediction,relative_error=error))
        np.savez_compressed(self.out/"normal-ball-row-direction-check.npz",
            physical_direction=direction,records_json=np.asarray(json.dumps(records)))
        rec=dict(step=h,maximum_scaled_directional_difference=maximum,
            number_of_new_normal_response_checks=len(records),new_coordinate_equations=0,
            new_physical_ode_queries=0)
        self.finite_difference.append(rec);self.save_summary();emit("NORMAL_BALL_RESPONSE_DIFFERENCE",rec)
        if maximum>self.cfg["ball_difference_tolerance"]:
            raise ArithmeticError("The Cartesian-normal ball row failed its algebraic difference")

    def initial_geometry(self):
        if self.cfg["selected_evaluation_serial"]==0 and self.old_summary.get("initial",{}).get("geometry"):
            return dict(self.old_summary["initial"]["geometry"],unchanged_input_geometry_restored=True)
        return super().initial_geometry()

    def run(self):
        state=self.evaluate(self.start_coeff.copy(),"promoted-known-failures-input",restore=True)
        self.initial_read=state["read"]
        expected=[v for v in self.old_summary["evaluations"]
            if v["serial"]==self.cfg["selected_evaluation_serial"]]
        if len(expected)!=1:
            raise ArithmeticError("Ambiguous restored actual world")
        old_working=expected[0].get("working_maximum_sampled_metric_error",
            expected[0]["maximum_sampled_metric_error"])
        if abs(state["read"]["working_maximum_sampled_metric_error"]-old_working)>3e-9:
            raise ArithmeticError("The original working tensor peak changed at the restored world")
        old_observed=[self.retained_metric_by_name[spec["name"]] for spec in self.observation_specs]
        for new,old in zip(state["read"]["promoted_layouts"],old_observed):
            if abs(new["maximum_sampled_metric_error"]-old["maximum_sampled_metric_error"])>3e-9:
                raise ArithmeticError("The previously paid independent tensor read changed")
        self.initial_chart_certificate=dict(self.old_summary["final_chart_certificate"],
            restored_unchanged_physical_world_certificate=True)
        state["all_time_certificate"]=self.initial_chart_certificate
        working=self.geometry_layout(self.times,self.cfg["geometry"],"working")
        geo=self.initial_geometry()
        promoted=[self.retained_geometry_by_name[spec["name"]] for spec in self.observation_specs]
        self.initial_read["geometry"]=geo
        self.initial_read["promoted_geometry_restored_without_old_all_pairs_scan"]=promoted
        self.save_summary()
        for iteration in range(self.cfg["physical_iterations"]):
            self.reference=state["reference"]
            state["ball_frames"]=self.initialize_ball_frames(state,promoted)
            groups=self.complete_responses(state,iteration)
            direction,model=self.uniform_direction(state,groups,iteration)
            if iteration==0 and self.cfg.get("check_ball_difference",True):
                self.ball_response_difference(state["ball_frames"],direction)
            old_error=state["read"]["maximum_sampled_metric_error"]
            selected=None;trials=[]
            for amplitude in self.cfg["amplitudes"]:
                coeff=state["physical_coeff"]+amplitude*direction
                label="promoted-iteration-%02d-amplitude-%g"%(iteration,amplitude)
                # Exact linear physical basis and retained base jets determine this entire trial.
                np.savez_compressed(self.out/("physical-trial-%s.npz"%label),
                    physical_coefficients=coeff,base_coefficients=state["physical_coeff"],
                    physical_direction=direction,amplitude=amplitude)
                scans=[f["bending"].scan(
                    f["W"]+amplitude*self.basis.jets(direction,f["time"],scalars=f["scalars"]),
                    maximum_rows=0,tolerance=2e-9,lower_metric_floor=.05)["read"]
                    for f in state["constraint_frames"]]
                trial=dict(amplitude=amplitude,accepted=False,all_promoted_dense_bending=scans)
                if any(v["bending_violations"] or v["metric_violations"] for v in scans):
                    trial["rejection"]="all_promoted_actual_bending";trials.append(trial);continue
                g=self.geometry(coeff,working,label+"-working")
                pg=[self.geometry(coeff,layout,label+"-observed-%d"%i)
                    for i,layout in enumerate(self.observed_layouts)]
                trial.update(geometry=g,promoted_geometry=pg)
                combined=[g]+pg
                if (max(v["maximum_sampled_curvature"] for v in combined)>1/self.cfg["radius"]+1e-8
                    or max(v["maximum_ball_residual"] for v in combined)>self.cfg["ball_tolerance"]
                    or max(v["initial_sampled_diameter"] for v in combined)>self.cfg["initial_diameter_limit"]):
                    trial["rejection"]="every_promoted_actual_geometry";trials.append(trial);continue
                try:
                    candidate=self.evaluate(coeff,label)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    trial.update(rejection="actual_coordinate_or_anchor_read",error=repr(err))
                    trials.append(trial);continue
                trial.update(evaluation_serial=candidate["read"]["serial"],
                    maximum_sampled_metric_error=candidate["read"]["maximum_sampled_metric_error"],
                    working_maximum_sampled_metric_error=candidate["read"]["working_maximum_sampled_metric_error"],
                    actual_reference_definition_sha256=candidate["reference"].definition_sha256)
                if (candidate["read"]["maximum_sampled_metric_error"]<old_error-self.cfg["required_metric_decrease"]
                    and candidate["read"]["minimum_sampled_jacobian"]>.04):
                    charts=[]
                    for f in candidate["fields"]:
                        ch=green.Chart(self.R.reg,f["chart"]);ch.constant=f["shift"];charts.append(ch)
                    certificate=orientation.certify(charts,self.R.reg,self.cfg["orientation_sectors"])
                    trial["all_time_material_chart_certificate"]=certificate
                    if not certificate["regular_everywhere"]:
                        trial["rejection"]="whole_time_material_chart";trials.append(trial);continue
                    candidate["all_time_certificate"]=certificate
                    candidate["reference"].certificate=certificate;candidate["reference"].save_manifest()
                    trial["accepted"]=True;trials.append(trial);selected=(candidate,g,pg);break
                trial["rejection"]="joint_peak_over_every_promoted_cloud";trials.append(trial)
            self.steps.append(dict(iteration=iteration,model_index=iteration,trials=trials,
                accepted=selected is not None,actual_reference_moves_with_candidate=True,
                former_validation_layouts_are_now_constraints=True))
            self.save_summary()
            emit("PROMOTED_ACTUAL_ANCHOR_STEP",dict(iteration=iteration,accepted=selected is not None,
                trials=len(trials),previous_joint_peak=old_error,
                selected_joint_peak=selected[0]["read"]["maximum_sampled_metric_error"] if selected else None,
                rejection_reasons=[v.get("rejection") for v in trials if not v["accepted"]]))
            if selected is None:break
            state,geo,promoted=selected
            np.savez_compressed(self.out/("accepted-promoted-world-%02d.npz"%iteration),
                physical_coefficients=state["physical_coeff"],
                charts=np.stack([f["chart"] for f in state["fields"]]),
                shifts=np.stack([f["shift"] for f in state["fields"]]),times=self.times)
        self.reference=state["reference"]
        self.certificate=state["all_time_certificate"]
        self.reference.certificate=self.certificate;self.reference.save_manifest()
        self.promoted_final_geometry=promoted
        for i,description in enumerate(self.cfg["held"]):
            layout=self.geometry_layout(np.linspace(0,1,self.cfg["validation_time_count"]),
                description,self.cfg["validation_names"][i])
            rec=previous.Experiment.held_read(self,state,layout,"promoted-validation-%d"%i)
            self.held.append(rec);self.save_summary()
            emit("PROMOTED_INDEPENDENT_VALIDATION",dict(layout=i,
                maximum_sampled_metric_error=rec["maximum_sampled_metric_error"],
                maximum_sampled_curvature=rec["geometry"]["maximum_sampled_curvature"],
                maximum_ball_residual=rec["geometry"]["maximum_ball_residual"],
                initial_sampled_diameter=rec["geometry"]["initial_sampled_diameter"]))
        for name in ["fixed_true_frame_reference.npz","fixed_true_frame_reference_manifest.json"]:
            shutil.copy2(self.reference.folder/name,self.out/name)
        retained=self.out/"retained_true_frame_queries";retained.mkdir(exist_ok=True)
        for file in set(self.reference.query_files.values()):
            digest=hashlib.sha256(file.read_bytes()).hexdigest()
            shutil.copy2(file,retained/(digest+".npz"))
        np.savez_compressed(self.out/"final_cartesian_world_and_two_global_charts.npz",
            physical_coefficients=state["physical_coeff"],charts=np.stack([f["chart"] for f in state["fields"]]),
            shifts=np.stack([f["shift"] for f in state["fields"]]),times=self.times,
            original_shape=self.R.data["shape"],reference=self.R.data["reference"],
            archived_unused_scalar=self.R.data["scalar"],
            reference_kind="selected actual anchor after full promoted geometry constraints",
            reference_file="fixed_true_frame_reference.npz",
            physical_basis=self.cfg["physical_basis"],cartesian_knots=self.basis.knots,
            cartesian_controls=self.basis.controls,fixed_spectral_temperature=0.,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        self.final_reference_frozen=True
        self.save_summary()
        emit("PROMOTED_ACTUAL_ANCHOR_CHART",self.certificate)


if __name__=="__main__":
    ObservedActualAnchor(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()

"""Train all original residuals using the R932 physical position on every tile."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import symmetric_tail_dwell_torus as field
from actual_extreme_gram_response import ValidationMetric
import continuous_dwell_rotating_inverse as original
from continuous_dwell_lip_system import control,stencil
rotation=original.rotation


class Problem(original.Problem):
    def __init__(self, world, sp):
        self.w = world
        self.sp = sp
        self.cut=sp["inverse_radius"]
        self.ts = np.linspace(0., 1., sp["intervals"]+1)
        count = sp["angular_train"] + sp["exterior_angles"]
        donor = world.donor
        fixed = []
        for lo, hi in ((.027,.083),(.117,.243)):
            for offset in (0.,):
                fixed.extend(donor.psi_at_longitude(np.linspace(lo, hi, 7)+offset, 0.))
        nodes = np.sort(np.r_[2*np.pi*(np.arange(count)+.233)/count, fixed, .009,
                              donor.center, donor.center+donor.shift, donor.psi_at_longitude(1.98-1.46,0.),
                              donor.psi_at_longitude(1.98+1.46,0.)])
        self.q = nodes[np.r_[True, np.diff(nodes)>.00015]]
        self.v = np.unique(np.r_[np.linspace(0,control.L,sp["radial_train"]),.003,.008,.012,
                                 control.L-.012,control.L-.008,control.L-.003])
        sleeve=world.edge*np.array([.125,.25,.5,.75,.875,1.,1.05])
        self.v=np.unique(np.r_[self.v,sleeve,control.L-sleeve,world.width,control.L-world.width])
        D = (stencil.differential(self.q,1,2*np.pi),stencil.differential(self.q,2,2*np.pi),
             stencil.differential(self.v,1))
        self.angular_D=D[0]
        self.tiles = []
        self.cores = []
        xx, qq = np.meshgrid(np.linspace(.02,.98,7),self.q,indexing="ij")
        for t in self.ts:
            # Every angular row is differentiated, including both sides of
            # the old static cell and the fixed-core grip longitudes.
            self.tiles.append([field.Tile(world,i,self.q,self.v,t,D) for i in range(2)])
            self.cores.append([world.chart(i,xx,qq,t) for i in (0,2)])
        self.old = world.chart(0,np.array([1.]),np.array([donor.center]),0.)[0,0]
        ri, ai, ti = np.indices(world.z.shape[1:4])
        self.pen = (1+(ri/5)**2+((ai+1)//2/7)**2+(ti/4)**2)[None,:,:,:,None]
        self.scale = 1/np.sqrt(2*len(self.ts)*len(self.q)*len(self.v))
        self.ls = dict(inverse_radius=sp["inverse_radius"],gram_weight=0.,
                 curvature_weight=sp["curvature_weight"],placement_weight=sp["placement_weight"],
                 placement_radius=sp["placement_radius"],witness_weight=sp["witness_weight"],
                 witness_distance=1.02)
        if world.family == "long-gc":
            self.ls["curvature_weight"] *= 1.4
        self.lip_tangents=original.PositionTangents()
        self.core_tangents=original.PositionTangents()
        self.validation=ValidationMetric(world,sp)

    def prepare_joint(self,z,c,ref,cref):
        original_rows=super().prepare_joint(z,c,ref,cref)
        self.ordinary_joint_size=original_rows.size
        addressed=self.validation.prepare(z)
        return np.concatenate((original_rows,addressed))

    def joint_mat(self,x):
        dz,_=self.split(x)
        return np.concatenate((super().joint_mat(x),self.validation.mat(dz)))

    def joint_adj(self,y):
        o=self.ordinary_joint_size
        dz,dc=self.split(super().joint_adj(y[:o]))
        self.validation.adj(y[o:],dz)
        return self.pack(dz,dc)

    def optimize_all(self,z,c):
        sp=self.sp;ref=z.copy();cref=c.copy()
        damp=sp["damping"];history=[]
        for it in range(sp["iterations"]):
            self.prepare_joint(z,c,ref,cref)
            self.validation.remember()
            r=self.prepare_joint(z,c,ref,cref);cost=float(r@r)
            op=LinearOperator((len(r),z.size+c.size),matvec=self.joint_mat,rmatvec=self.joint_adj,dtype=float)
            delta=lsmr(op,-r,damp=damp,atol=3.e-5,btol=3.e-5,maxiter=sp["linear_iterations"])[0]
            dz,dc=self.split(delta)
            amp=min(1.,sp["step_radius"]/max(np.linalg.norm(delta),1.e-16))
            accepted=0.
            for _ in range(sp["line_search"]):
                trial_z=z+amp*dz;trial_c=c+amp*dc
                try:
                    test=self.prepare_joint(trial_z,trial_c,ref,cref)
                    if np.all(np.isfinite(test)) and test@test<cost:
                        z,c=trial_z,trial_c;accepted=amp;break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                    pass
                amp*=.5
            history.append(dict(iteration=it,objective=cost,accepted=accepted))
            damp=max(.00002,.75*damp) if accepted else min(3.,3*damp)
        residual=self.prepare_joint(z,c,ref,cref)
        lips=[]
        for i in range(2):
            metrics=np.array([r[i].summary for r in self.metrics])
            k=int(np.argmax(metrics[:,0]))
            lv,qv=np.unravel_index(np.argmax(self.metrics[k][i].relative),self.metrics[k][i].relative.shape)
            models=[row[i].model for row in self.tiles]
            stats=[m.stats(self.w.radial_q) for m in models]
            local=[row[i] for row in self.locals]
            shapes=[item.shape.facts for item in local]
            lips.append(dict(piece=1+2*i,maximum_true_initial_operator=float(metrics[:,0].max()),
                maximum_mixed_difference=float(metrics[:,1].max()),maximum_angular_difference=float(metrics[:,2].max()),
                physical_l=float(self.v[lv]),material_psi=float(self.q[qv]),alpha=float(self.ts[k]),
                maximum_vector_exit=max(s["actual_endpoint_error"] for s in stats),
                minimum_exit_singular=min(s["minimum_unscaled_four_anchor_moment_singular"] for s in stats),
                minimum_physical_covariance_eigenvalue=min(s["minimum_unscaled_covariance_around_returned_mean"] for s in stats),
                minimum_six_waypoint_hull_scaled_margin=min(s["actual_full_six_hull_minimum"] for s in stats),
                minimum_true_anchor_dwell=min(s["minimum_physical_anchor_dwell"] for s in stats),
                actual_length_covariance_lower=min(s["minimum_true_dwell_covariance_bound"] for s in stats),
                maximum_true_transverse_curvature=max(max(m.curvature_seen,s["maximum_true_transverse_curvature"]) for m,s in zip(models,stats)),
                actual_five_arc_reservation_length_range=[min(s["minimum_reserved_length"] for s in stats),max(s["maximum_reserved_length"] for s in stats)],
                fixed_preallocation_factor=1.,
                full_second_form={key:np.max([s[key] for s in shapes],axis=0).tolist() for key in shapes[0]},
                minimum_normalized_sampled_signed_flow=min(s.flow_min for s in local),
                minimum_normalized_sampled_signed_flow_unit_weight=min(s.flow_min_unit for s in local),
                optimized_primary_ambient_flow_weight=16.,
                three_chart_transport_training_by_phase=[dict(phase=float(a),**s.transport.facts) for a,s in zip(self.ts,local)],
                full_width_transport_by_phase=[dict(phase=float(a),**s.whole.facts) for a,s in zip(self.ts,local)]))
        report=dict(objective=float(residual@residual),iterations=history,
            all_static_and_phase_coefficients=int(z.size),training_phases=self.ts.tolist(),
            angular_nodes=len(self.q),transverse_nodes=len(self.v),lips=lips,
            maximum_sampled_inverse_normal_chord=max(c.maximum for c in self.chords),
            unpaid_normal_pairs=[max((ch.extra.facts[k] for ch in self.chords),
                      key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)],
            shared_rotating_field=dict(coefficients=int(c.size),coefficient_norm=float(np.linalg.norm(c)),
                maximum_absolute_coefficient=float(np.max(abs(c))),pieces=["outer","inner","upper","lower"],
                minimum_normalized_by_piece=[min(group[i].least for group in self.rotating) for i in range(4)],
                evaluated_offset_sites=sum(term.count for group in self.rotating for term in group),
                nonpositive_worst_offset_sites_by_piece=[sum(group[i].negative for group in self.rotating) for i in range(4)]))
        report["actual_extreme_gram_training"]=self.validation.facts()
        try:report["actual_extreme_gram_training"]["same_position_derivative_checks"]=self.validation.checks(z)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:
            report["actual_extreme_gram_training"]["derivative_error"]={"type":type(error).__name__,"message":str(error)}
        return z,c,report

    def response(self,z,c,ref,cref):
        r=self.prepare_joint(z,c,ref,cref)
        grad,_=self.split(self.joint_adj(2*r))
        old_count=self.sp["normal_modes_per_turn"];new_count=self.sp["symmetric_modes_per_turn"]
        new_size=5*new_count;old_size=5*old_count
        return dict(objective=float(r@r),validation_extreme_by_lip=self.validation.facts()["worst_by_lip"],
                    symmetric_word_gradient_norm=float(np.linalg.norm(grad[:,-new_size:])),
                    old_R932_turn_gradient_norm=float(np.linalg.norm(grad[:,-new_size-old_size:-new_size])),
                    original_word_gradient_norm=float(np.linalg.norm(grad[:,:-field.extra(self.sp)])),
                    nonplanar_word_gradient_norm=float(np.linalg.norm(grad[:,-field.extra(self.sp):])),
                    by_lip_and_turn=np.linalg.norm(grad[:,-new_size:].reshape(2,5,-1),axis=-1).tolist())

    def optimize(self,z,c):
        initial_z=z.copy()
        initial_c=c.copy()
        def observed_gradient(x,y):
            try:
                return self.response(x,y,initial_z,initial_c)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                return dict(error=dict(type=type(e).__name__,message=str(e)))
        before=observed_gradient(z,c)
        z,c,report=self.optimize_all(z,c)
        after=observed_gradient(z,c)
        change=z-initial_z
        report["physical_shape_response"]=dict(first=before,last=after,
            original_word_change_by_lip=np.linalg.norm(change[:,:-field.extra(self.sp)].reshape(2,-1),axis=1).tolist(),
            nonplanar_word_change_by_lip_and_turn=np.linalg.norm(change[:,-5*self.sp["symmetric_modes_per_turn"]:].reshape(2,5,-1),axis=-1).tolist(),
            accepted_steps=sum(row["accepted"]>0 for row in report["iterations"]),
            completed_iterations=len(report["iterations"]))
        new_size=5*self.sp["symmetric_modes_per_turn"]
        report["physical_shape_response"]["new_symmetric_change_by_lip_turn"]=np.linalg.norm(change[:,-new_size:].reshape(2,5,-1),axis=-1).tolist()
        report["physical_shape_response"]["old_R932_change_by_lip_turn"]=np.linalg.norm(change[:,-field.extra(self.sp):-new_size].reshape(2,5,-1),axis=-1).tolist()
        return z,c,report

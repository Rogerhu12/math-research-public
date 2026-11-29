"""Joint full-width R876 shell and one R881 ambient coefficient vector across both cores and lips."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import mixed_type_lip_inverse as previous
import rotating_meridian_world_flow as rotation


class PositionTangents:
    """Differentiate the represented world positions on the physical training grid."""
    def __init__(self,radial,angular):
        self.radial=radial;self.angular=angular

    def jets(self,j):
        p=j[...,0,:]
        u=np.einsum("ir,rqc->iqc",self.radial,p,optimize=True)
        v=np.einsum("iq,rqc->ric",self.angular,p,optimize=True)
        return np.stack((p,u,v),axis=-2)

    def pull(self,j):
        out=np.zeros_like(j)
        out[...,0,:]=j[...,0,:]+np.einsum("ir,iqc->rqc",self.radial,j[...,1,:],optimize=True)
        out[...,0,:]+=np.einsum("iq,ric->rqc",self.angular,j[...,2,:],optimize=True)
        return out


class Problem(previous.Problem):
    def __init__(self,world,sp):
        super().__init__(world,sp)
        self.lip_tangents=PositionTangents(previous.stencil.differential(self.v,1),self.angular_D)
        core_x=np.linspace(.02,.98,7)
        self.core_tangents=PositionTangents(previous.stencil.differential(core_x,1),self.angular_D)


    def pack(self,z,c):
        return np.concatenate((z.ravel(),c.ravel()))

    def split(self,x):
        n=self.w.z.size
        return x[:n].reshape(self.w.z.shape),x[n:].reshape(rotation.word_shape(self.sp))

    def prepare_joint(self,z,c,ref,cref):
        base=super().prepare(z,ref)
        self.base_size=base.size
        self.rotating=[]
        blocks=[base]
        for k,alpha in enumerate(self.ts):
            current=[]
            # The two moving tiles use physical l; chart_read reverses it on
            # the inner lip. Both rigid charts use their own oriented x.
            jets=(*self.js[k],*self.cores[k])
            for i,(j,orientation) in enumerate(zip(jets,(1.,-1.,1.,1.))):
                tangent=self.lip_tangents if i<2 else self.core_tangents
                part=rotation.Residual(tangent.jets(j),orientation,alpha,self.w.height,c,self.sp,
                                       self.sp["rotating_flow_weight"]*self.scale)
                current.append(part);blocks.append(part.r.ravel())
            self.rotating.append(current)
        blocks.extend((self.sp["flow_regularizer"]*c.ravel(),
                       self.sp["flow_predictor"]*(c-cref).ravel()))
        return np.concatenate(blocks)

    def joint_mat(self,x):
        dz,dc=self.split(x)
        parts=[super().mat(dz.ravel())]
        for k,group in enumerate(self.rotating):
            for i,term in enumerate(group):
                j=self.lip_tangents.jets(self.tiles[k][i].mat(dz[i])) if i<2 else None
                parts.append(term.forward(j,dc))
        parts.extend((self.sp["flow_regularizer"]*dc.ravel(),self.sp["flow_predictor"]*dc.ravel()))
        return np.concatenate(parts)

    def joint_adj(self,y):
        off=self.base_size
        dz=super().adj(y[:off]).reshape(self.w.z.shape).copy()
        dc=np.zeros(rotation.word_shape(self.sp))
        for k,group in enumerate(self.rotating):
            for i,term in enumerate(group):
                n=term.r.size
                j,contrib=term.pull(y[off:off+n],i<2)
                off+=n;dc+=contrib
                if i<2:dz[i]+=self.tiles[k][i].adj(self.lip_tangents.pull(j))
        n=dc.size
        dc+=(self.sp["flow_regularizer"]*y[off:off+n]+
             self.sp["flow_predictor"]*y[off+n:off+2*n]).reshape(dc.shape)
        return self.pack(dz,dc)

    def optimize(self,z,c):
        sp=self.sp;ref=z.copy();cref=c.copy()
        damp=sp["damping"];history=[]
        for it in range(sp["iterations"]):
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
            beams=[row[i].b for row in self.tiles]
            local=[row[i] for row in self.locals]
            shapes=[item.shape.facts for item in local]
            lips.append(dict(piece=1+2*i,maximum_true_initial_operator=float(metrics[:,0].max()),
                maximum_mixed_difference=float(metrics[:,1].max()),maximum_angular_difference=float(metrics[:,2].max()),
                physical_l=float(self.v[lv]),material_psi=float(self.q[qv]),alpha=float(self.ts[k]),
                maximum_vector_exit=max(b.error for b in beams),
                minimum_exit_singular=min(b.minimum_singular for b in beams),
                minimum_physical_covariance_eigenvalue=min(b.d.physical_minimum_singular for b in beams),
                minimum_six_waypoint_hull_scaled_margin=min(float(np.min(b.d.remaining_margin)) for b in beams),
                minimum_curvature_reserve_factor=min(float(np.min(b.d.lam)) for b in beams),
                maximum_true_transverse_curvature=max(float(np.max(np.linalg.norm(b.A.ts,axis=-1)/b.d.p)) for b in beams),
                maximum_scaled_dual_norm=max(float(np.max(np.linalg.norm(b.d.c,axis=1))) for b in beams),
                actual_five_arc_reservation_length_range=[min(float(np.min(b.curve.full_mass)) for b in beams),
                                                          max(float(np.max(b.curve.full_mass)) for b in beams)],
                finite_entropy_recovery_angles=sum(b.d.recovered_angles for b in beams),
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
        return z,c,report

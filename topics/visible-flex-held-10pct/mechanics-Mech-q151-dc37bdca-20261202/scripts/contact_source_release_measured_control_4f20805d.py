"""Source-rule release of one registered held state with the original world-pose and finger coordinates."""
from copy import copy
import hashlib
import json
import numpy as np
from scipy.spatial.transform import Rotation

from contact_F15_30deg_fine_4f20805d import check, digest, raw


class ReleaseControl:
    """A waist release removes both fingers. A polar release frees all six world-pose coordinates."""

    def __init__(self, shell, experiment, contact, parameters, theta, parent, kind, W, A):
        check(kind in ('waist', 'polar'), 'Unknown released hand')
        self.shell = shell
        self.ex = experiment
        self.cp = contact
        self.p = parameters
        self.theta = theta
        self.kind = kind
        self.W = W
        self.A = A
        self.rows = A / np.linalg.norm(A, axis=1)[:, None]
        self.free_pose = kind == 'polar'
        self.soft = self.free_pose and parameters.gap == 'compliant'
        self.ntail = 6 * int(self.free_pose) + 2 * int(self.soft)
        expected = 6 if self.free_pose or parameters.end == 'free' else 7
        check(A.shape == (expected, shell.size) and W.shape == (shell.size, shell.size - expected),
              'Wrong released shape space or pose rows')
        check(np.max(abs(self.rows @ W)) < 1.e-7 and np.linalg.matrix_rank(W) == W.shape[1],
              'The released tangent omits an admissible coordinate or changes a retained constraint')
        identity = dict(parent=parent, hand=kind, theta=float(theta).hex(), A=raw(A), W=raw(W),
                        gap=parameters.gap, end=parameters.end, kp=parameters.penalty,
                        kf=parameters.finger_stiffness if self.soft else None,
                        pose_order='rotvec_rad_times_30_then_translation_mm')
        if self.free_pose:
            from contact_released_pose_tangent_4f20805d import assembled_pose_contact
            identity['pose_contact_tangent_sha256']=digest(assembled_pose_contact.__code__.co_filename)
        self.operator_identity = hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()

    def initial(self, fingers):
        tail = np.zeros(self.ntail)
        if self.soft:
            tail[:2] = fingers
        return tail

    def split(self, tail):
        check(tail.shape == (self.ntail,), 'Incorrect released spring/pose coordinates')
        fingers = tail[:2] if self.soft else np.zeros(2)
        if self.free_pose:
            return fingers, tail[-6:-3] / 30., tail[-3:]
        return fingers, np.zeros(3), np.zeros(3)

    def trial(self, x, tail, displacement):
        n = self.W.shape[1]
        return x + self.W @ displacement[:n], tail + displacement[n:]

    def contact(self, x, tail):
        from contact_cycle_4f20805d import left_jacobian
        fingers, rot, shift = self.split(tail)
        if not self.free_pose:
            return 0., np.zeros(self.W.shape[1]), dict(contact_J=0., finger_J=0., fingers=[],
                      finger_N=[], finger_travel_mm=[], pose_rotation_rad=rot.tolist(), pose_translation_mm=shift.tolist())
        cp, gc, gd, _, stats = self.cp.value(x, self.theta, fingers, self.p.penalty,
                                             Rotation.from_rotvec(rot).as_matrix(), shift)
        spring = .5 * self.p.finger_stiffness * (fingers @ fingers) if self.soft else 0.
        parts = [self.W.T @ gc]
        if self.soft:
            parts.append(gd + self.p.finger_stiffness * fingers)
        parts += [left_jacobian(rot).T @ stats['pose_moment_Nmm'] / 30., np.asarray(stats['pose_force_N'])]
        values = dict(contact_J=cp/1000., finger_J=spring/1000., fingers=stats['fingers'],
                      finger_N=(-gd).tolist(), finger_travel_mm=fingers.tolist(),
                      pose_rotation_rad=rot.tolist(), pose_translation_mm=shift.tolist())
        return cp + spring, np.concatenate(parts), values

    def read(self, rule, x, tail):
        u, gs, fields = rule(x)
        hand, gradient, values = self.contact(x, tail)
        gradient[:self.W.shape[1]] += self.W.T @ gs
        C, S = self.shell.natural_observables + self.shell.observables @ x
        pose = self.ex.pose_branch(x, self.kind == 'waist' and self.p.end == 'sync')
        data = dict(fields, **values, **pose)
        data.update(source_rule=rule.name, x_sha256=raw(x), extra_sha256=raw(tail),
                    operator_identity=self.operator_identity, projected_inf=float(np.max(abs(gradient))),
                    projected_l2=float(np.linalg.norm(gradient)), constraint_residual=float(np.max(abs(self.rows@x))),
                    total_potential_J=float((u+hand)/1000.), drive_torque_Nm=None,
                    projected_C_mm=float(C), projected_S_mm=float(S), C_over_C0=float(C/self.shell.natural_C),
                    amplitude_ratio=float(np.hypot(C,S)/abs(self.shell.natural_C)))
        return u + hand, gradient, data

    def allowed(self, data):
        return bool(data['proper_pose'] and data['constraint_residual'] < 1.e-7 and
                    data['projected_inf'] <= self.p.gtol)

    def local_matrix(self, predictor, x, tail, guard, validated):
        if self.free_pose:
            # The loaded-state Hessian excludes the free world pose. L-BFGS sees the full current gradient.
            return None, dict(complete_polar_gradient=True, direction='L-BFGS-B')
        tangent, errors = predictor.stream.tangent(x, self.W)
        return (tangent+tangent.T)/2, dict(contact_removed=True, shell_HVP_error=errors)

    def active(self, x, tail, boundary):
        if not self.free_pose:
            return set(), dict(nodes_within_contact_boundary_band=0, active_material_nodes=0)
        from contact_loaded_tangent_4f20805d import visit
        from contact_waist_4f20805d import SIGNS, rotate_z
        fingers, rot, shift = self.split(tail)
        rotation = Rotation.from_rotvec(rot).as_matrix() @ rotate_z(np.eye(3),self.theta).T
        centers = self.cp.rest_centers.copy()
        centers[:,1] += SIGNS * fingers
        # Active material IDs are invariant under this common rotation/translation; the original hand law remains above.
        probe = copy(self.cp)
        probe.rest_centers = (centers-shift) @ rotation
        return visit(probe, x, 0., np.zeros(2), self.p.penalty, boundary, None)

    def center_line_orbit(self, x, tail):
        """Compare physical potential at finite rotations about the actual two-sphere line, at unchanged spring travel."""
        from contact_cycle_4f20805d import left_jacobian
        from contact_waist_4f20805d import SIGNS
        fingers, rot, shift = self.split(tail)
        centers = self.cp.rest_centers.copy()
        centers[:,1] += SIGNS*fingers
        axis = centers[1]-centers[0]
        distance = np.linalg.norm(axis)
        check(distance>0.,'Degenerate line between the two actual finger centers')
        axis = axis/distance
        origin = centers[0]
        base_rotation = Rotation.from_rotvec(rot)
        base,gradient,_ = self.contact(x,tail)
        samples = []
        for phase in (-.03,.03,.3):
            world = Rotation.from_rotvec(phase*axis)
            moved = tail.copy()
            moved[-6:-3] = 30*(world*base_rotation).as_rotvec()
            moved[-3:] = origin+world.apply(shift-origin)
            e,g,_ = self.contact(x,moved)
            samples.append(dict(phase_rad=phase,energy_difference_Nmm=float(e-base),
                 complete_shell_gradient_l2_difference=float(np.linalg.norm(g[:self.W.shape[1]]-gradient[:self.W.shape[1]])),
                 sphere_center_max_displacement_mm=float(np.max(np.linalg.norm(origin+world.apply(centers-origin)-centers,axis=1)))))
        jac = left_jacobian(rot)
        dr = np.linalg.lstsq(jac,axis,rcond=None)[0]
        tangent = np.zeros_like(gradient)
        tangent[-6:-3] = 30*dr
        tangent[-3:] = np.cross(axis,shift-origin)
        return dict(axis_world=axis.tolist(),point_on_line_mm=origin.tolist(),center_separation_mm=float(distance),
                    finite_orbit=samples,local_rotvec_residual=float(np.linalg.norm(jac@dr-axis)),
                    pose_tangent_norm=float(np.linalg.norm(tangent)),coordinate_gradient_along_orbit_Nmm_rad=float(gradient@tangent),
                    scope='Rotation of the released body about the line through its two current isotropic spherical pad centers preserves every pad distance at fixed travel. The material shell is unchanged; other shape and pose directions still require the full tangent.')

    def spectrum(self, fine, x, tail, guard, columns=None):
        """Differentiate only the released contact/pose for each column; assemble the material matrix once."""
        guard()
        actual = self.read(fine,x,tail)[2]
        check(self.allowed(actual), 'A release spectrum requires its own stationary G5 field')
        n = self.W.shape[1]
        m = n + len(tail)
        hs, shell_check = fine.stream.tangent(x, self.W)
        step = self.p.hessian_step
        mats = []
        base_active, base_meta = self.active(x,tail,1.e-8)
        changes = []
        inactive = self.free_pose and not base_active and base_meta['nodes_within_contact_boundary_band']==0
        if inactive:
            _,_,hand=self.contact(x,tail)
            check(hand['contact_J']==0 and len(hand['fingers'])==2 and all(f['active_nodes']==0 for f in hand['fingers']),
                  'The independent body-coordinate active search and original released contact disagree')
        assembled=None;contact_audit=None
        if self.free_pose and not inactive and not base_meta['nodes_within_contact_boundary_band']:
            from contact_released_pose_tangent_4f20805d import assembled_pose_contact
            try:
                assembled,contact_audit=assembled_pose_contact(self,x,tail,step,guard)
            except (ValueError,ArithmeticError) as error:
                contact_audit=dict(method='complete original contact-gradient columns at both step sizes',
                                   fallback_reason=str(error)[:400])
        for level,t in enumerate((step,step/2)):
            H=assembled[level] if assembled is not None else np.zeros((m,m))
            if inactive:
                # At this discrete configuration every signed gap is strictly open. Contact is locally constant;
                # the soft springs retain both independent travel curvatures and all six world directions remain.
                if self.soft:H[n:n+2,n:n+2]=self.p.finger_stiffness*np.eye(2)
            elif self.free_pose and assembled is None:
                for j in range(m):
                    if columns is not None:
                        saved = columns(t, j, None)
                        if saved is not None:
                            H[:,j] = saved
                            continue
                    guard()
                    v=np.zeros(m);v[j]=1.
                    xp, ep = self.trial(x,tail,t*v)
                    xm, em = self.trial(x,tail,-t*v)
                    gp = self.contact(xp,ep)[1]
                    gm = self.contact(xm,em)[1]
                    H[:,j] = (gp-gm)/(2*t)
                    if columns is not None:
                        columns(t, j, H[:,j])
            H[:n,:n] += hs
            mats.append(H)
        a,b = mats
        raw_skew = max(np.linalg.norm(v-v.T,2)/2 for v in mats)
        change = np.linalg.norm((b+b.T-a-a.T)/2,2)
        eig,V = np.linalg.eigh((b+b.T)/2)
        mode = V[:,0]
        checks = []
        for t in (step,step/2):
            xp,ep = self.trial(x,tail,t*mode)
            xm,em = self.trial(x,tail,-t*mode)
            gp = self.read(fine,xp,ep)[1]
            gm = self.read(fine,xm,em)[1]
            hv = (gp-gm)/(2*t)
            pa,_ = self.active(xp,ep,0.)
            ma,_ = self.active(xm,em,0.)
            changes.append(len((base_active ^ pa) | (base_active ^ ma)))
            checks.append(dict(step=t, rayleigh=float(mode@hv), eigen_residual=float(np.linalg.norm(hv-eig[0]*mode)),
                               active_nodes_changed=changes[-1]))
        tol = max(2.e-4, 5*raw_skew, 5*change, 5*max(z['eigen_residual'] for z in checks),
                  5*abs(checks[0]['rayleigh']-checks[1]['rayleigh']))
        kink = any(changes) or bool(base_meta['nodes_within_contact_boundary_band'])
        status = ('inconclusive_contact_boundary' if kink else 'resolved_negative' if eig[0] < -tol
                  else 'resolved_positive' if eig[0] > tol else 'neutral_or_unresolved')
        result = dict(classification=status, dimension=m, shell_coordinates=n, finger_coordinates=2*int(self.soft),
                    pose_coordinates=6*int(self.free_pose), complete_eigenvalues=eig.tolist(),
                    smallest=float(eig[0]), tolerance=float(tol), raw_skew_norm=float(raw_skew),
                    step_half_matrix_change_norm=float(change), current_boundary=base_meta, mode_checks=checks,
                    stationary_projected_inf=actual['projected_inf'], Cartesian_shell_HVP_error=shell_check,
                    pose_directional_curvatures=np.diag(b)[-6:].tolist() if self.free_pose else [],
                    scope='Finite-dimensional stationary release. Material HVP plus two full contact-gradient difference matrices.')
        result['inactive_contact_exact_block']=bool(inactive)
        if contact_audit is not None:result['released_pose_contact_matrix_audit']=contact_audit
        if assembled is not None:
            result['scope']='Actual stationary polar release. Exact full G5 shell tangent and body-frame shell/contact block. All released travel and world-pose columns use original world-gradient differences at two radii; the lowest mode uses two complete physical source-gradient differences.'
        if self.free_pose:
            orbit=self.center_line_orbit(x,tail);result['two_sphere_axis_orbit']=orbit
            axis=np.asarray(orbit['axis_world']);origin=np.asarray(orbit['point_on_line_mm'])
            _,rot,shift=self.split(tail)
            from contact_cycle_4f20805d import left_jacobian
            dr=np.linalg.lstsq(left_jacobian(rot),axis,rcond=None)[0]
            tangent=np.zeros(m)
            tangent[-6:-3]=30.*dr;tangent[-3:]=np.cross(axis,shift-origin)
            tangent/=np.linalg.norm(tangent)
            # When arbitrary world rotations about the actual centers' line leave all gaps unchanged,
            # the component of any unit vector perpendicular to this tangent along v0 is at most sqrt(1-c²).
            c2=float(np.clip((mode@tangent)**2,0.,1.))
            lower=float(eig[0]*(1-c2)+eig[1]*c2)
            sm=(b+b.T)/2
            orbit.update(numerical_hessian_action_on_unit_orbit_l2=float(np.linalg.norm(sm@tangent)),
                         numerical_rayleigh_on_unit_orbit=float(tangent@sm@tangent),
                         squared_lowest_mode_overlap=c2,second_ordered_eigenvalue=float(eig[1]),
                         lower_bound_for_computed_matrix_perpendicular_to_this_orbit=lower,
                         negative_modes_below_minus_tolerance=int(np.sum(eig<-tol)),
                         modes_inside_numerical_zero_band=int(np.sum(np.abs(eig)<=tol)),
                         positive_transverse_to_this_orbit_at_declared_numerical_resolution=bool(not kink and
                              abs(eig[0])<=tol and lower>tol and orbit['local_rotvec_residual']<1.e-7),
                         interpretation='Finite computed matrix on the orthogonal complement of the known orbit in the registered scaled coordinates. Negative modes and additional neutral directions remain in the full spectrum.')
        if inactive:result['scope']='Finite-model released spectrum from the true source material Hessian, two optional spring diagonals and six pose directions. The strict inactive contact set has zero pointwise contact Hessian. The two complete lowest-mode finite differences still include the actual contact.'
        return result, mode

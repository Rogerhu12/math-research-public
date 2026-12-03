"""Exact K12 to K16 displacement-coordinate inclusion for the held F15 fixture.

The two physical shell integration rules and contact integration are supplied
by the caller. This module changes only the regular Cartesian harmonic space.
"""
from hashlib import sha256

import numpy as np
from scipy.linalg import eigh, lstsq


def _raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def _relative(a, b):
    delta = np.linalg.norm(np.asarray(a) - b)
    return float(delta/max(np.linalg.norm(b), np.finfo(float).tiny))


def coordinate_indices(old, fine):
    """Physical coefficients are indexed by parity/m, radial harmonic j, then XYZ."""
    if (old.K, fine.K, old.M, fine.M, old.size, fine.size) != (12, 16, 8, 8, 627, 831):
        raise ValueError('Expected the signed K12/M8/F15 to K16/M8/F15 coordinate sizes')
    if (old.enrichment != fine.enrichment or len(old.enrichment) != 15
            or tuple(old.angles) != tuple(fine.angles)):
        raise ValueError('Source-phase or rigid-motion enrichment identity changed')
    index = np.arange(fine.basis.size).reshape(fine.basis.shape)
    kept = np.r_[index[:, :old.K, :].ravel(), np.arange(fine.basis.size, fine.size)]
    added = index[:, old.K:, :].ravel()
    if not np.array_equal(np.sort(np.r_[kept, added]), np.arange(fine.size)):
        raise ValueError('The inclusion is not a partition of the full fine space')
    return kept, added


def embed(x, fine_size, kept):
    x = np.asarray(x)
    if x.shape[0] != len(kept):
        raise ValueError('Wrong old coefficient dimension')
    y = np.zeros((fine_size,) + x.shape[1:], dtype=x.dtype)
    y[kept] = x
    return y


def _basis_equal(old, fine, oldK):
    harmonics=old.H[0].shape[1]
    if (not all(np.array_equal(a, b[:,:harmonics]) for a,b in zip(old.H, fine.H))
            or not all(np.array_equal(a, b[:,:harmonics,:oldK]) for a,b in zip(old.B, fine.B))
            or len(old.extra) != len(fine.extra)
            or not all(np.array_equal(a,b) for a,b in zip(old.extra, fine.extra))):
        raise ValueError('Old Cartesian jets differ in the extended physical basis')


def audit_field(old, fine, x, kept):
    from q151_ritz import L, R
    y = embed(x, fine.size, kept)
    for attr in ('q','u','side','w','d','dq','dqq','polar','polq','polqq','y0'):
        if not np.array_equal(getattr(old.grid, attr), getattr(fine.grid, attr)):
            raise ValueError('Different native material grid or reference ' + attr)
    _basis_equal(old.basis, fine.basis, old.K)
    if (not np.array_equal(old.weights, fine.weights) or not np.array_equal(old.rings, fine.rings)
            or not np.array_equal(old.natural_observables, fine.natural_observables)
            or not np.array_equal(old.natural_C, fine.natural_C)
            or _relative(fine.observables[:,kept], old.observables) > 1.e-11):
        raise ValueError('Different physical weights, equator or observables')
    probes = {}
    for chart, q in [('shoulder',L*np.array([0.,.113,.577,.941,1.])),
                     ('cap', R*np.array([1.e-5,1.e-3,1/3,.711,1.]))]:
        for side in (1,-1):
            u = np.array([.021,.117,.619,1.303,2.161,3.019,4.017,5.319,6.157])
            left, right = old.sample(chart,q,u,side), fine.sample(chart,q,u,side)
            _basis_equal(left.basis, right.basis, old.K)
            if not np.array_equal(left.grid.y0, right.grid.y0):
                raise ValueError('Off-grid natural geometry changed')
            a, b = left.basis.apply(x), right.basis.apply(y)
            delta = b-a
            rec = dict(displacement_jet_l2_relative=_relative(b, a),
                       max_absolute_by_jet=np.max(abs(delta),axis=(1,2,3)).tolist())
            if rec['displacement_jet_l2_relative'] > 1.e-10:
                raise ValueError('Embedded old displacement jets differ on independent samples')
            probes[chart+str(side)] = rec
    return dict(native_factors_identical=True, offgrid=probes, old_x_sha256=_raw(x),
                embedded_x_sha256=_raw(y), added_coordinates_zero=bool(np.all(y[np.setdiff1d(np.arange(fine.size),kept)]==0)))


def nested_tangent(old, fine, Aold, Wold, Afine, kept, added):
    """Keep every old allowed column and scale only the 204 appended directions."""
    if Aold.shape != (6,627) or Afine.shape != (6,831) or Wold.shape != (627,621):
        raise ValueError('Wrong dimensions for the old and fine upper-patch control')
    relative_A = _relative(Afine[:,kept], Aold)
    if relative_A > 1.e-11 or np.linalg.matrix_rank(Aold) != 6:
        raise ValueError('The native six upper control rows do not restrict to the parent')
    old_coordinates = embed(Wold, fine.size, kept)
    scale = np.linalg.norm(Aold, axis=1)
    lifted, _, rank, _ = lstsq(Aold/scale[:,None], Afine[:,added]/scale[:,None], lapack_driver='gelsy')
    if rank != 6:
        raise ValueError('The six constraints cannot be lifted into the old space')
    additions = -embed(lifted, fine.size, kept)
    additions[added] = np.eye(len(added))
    H = fine.reference_stiffness()
    H0 = old.reference_stiffness()
    relative_H = _relative(H[np.ix_(kept,kept)], H0)
    if relative_H > 2.e-9:
        raise ValueError('Natural Koiter metric on the old field changed')
    # A floor affects only the choice and scale of a basis. No column is removed.
    def scaled_eigh(matrix):
        ev, vec = eigh((matrix+matrix.T)*.5)
        floor = max(1.e-10, float(ev[-1])*1.e-13)
        if not np.isfinite(ev).all() or ev[0] < -1.e-9*max(1.,ev[-1]):
            raise ValueError('Indefinite natural Koiter Gram matrix')
        return ev, vec, floor
    off = old_coordinates.T@H@additions
    old_values, Q, floor_old = scaled_eigh(old_coordinates.T@H@old_coordinates)
    additions -= old_coordinates@(Q@((Q.T@off)/np.maximum(old_values, floor_old)[:,None]))
    values, V, floor = scaled_eigh(additions.T@H@additions)
    new_coordinates = (additions@V)/np.sqrt(np.maximum(values, floor))
    tangent = np.column_stack((old_coordinates, new_coordinates))
    error = float(np.max(abs((Afine/np.linalg.norm(Afine,axis=1)[:,None])@tangent)))
    actual_rank = int(np.linalg.matrix_rank(tangent))
    if actual_rank != 825 or error > 1.e-7 or not np.array_equal(tangent[kept,:621], Wold):
        raise ValueError('A physical allowed direction is missing or changes the old controls')
    receipt = dict(old_coordinates=627, fine_coordinates=831, old_allowed=621, fine_allowed=actual_rank, added=204,
                   old_columns_retained_exact=True, relative_A_restriction=relative_A, relative_H0_restriction=relative_H,
                   control_residual=error, old_W_sha256=_raw(Wold), fine_W_sha256=_raw(tangent),
                   old_metric_min=float(old_values[0]), old_metric_floor=floor_old,
                   new_metric_min=float(values[0]), new_metric_floor=floor,
                   new_metric_floor_count=int(np.count_nonzero(values<floor)),
                   Koiter_cross_after=float(np.linalg.norm(old_coordinates.T@H@new_coordinates)))
    return tangent, receipt



def contact_inclusion(old, fine, cp, x, z, d, theta, p, kept):
    """Independently rebuild the parent finger bands, then compare all material weights and active nodes."""
    from contact_waist_4f20805d import Contact, SIGNS, rotate_z
    old_contact = Contact(old, p.contact_radial, p.contact_angular, p.radius)
    rotation = rotate_z(np.eye(3), theta).T
    def active_ids(band, centers, field, thickness, band_number):
        ri,ui = band.candidates(field, centers@rotation, p.radius, thickness)
        if not len(ri):
            return []
        a = field[:band.nbase].reshape(band.coeff_shape)
        values=[]
        for j,(rq,ua) in enumerate(((0,0),(1,0),(0,1))):
            prod=band.B[rq][ri]*band.H[ua][ui,:,None]
            harm=np.einsum('amk,mkc->ac',prod,a,optimize=True)
            values.append(band.ref[j,ri,ui]+harm+band.extra[j][ri,ui]@field[band.nbase:])
        pos,du,dv=values
        m=np.cross(du,dv)
        surf=pos+(band.sign[ri,ui]*thickness/2)[:,None]*m/np.maximum(np.linalg.norm(m,axis=-1),1.e-16)[:,None]
        world=surf@rotation.T
        out=[]
        for i,center in enumerate(centers):
            used=np.linalg.norm(world-center,axis=1)<p.radius
            out.extend((band_number,i,int(j),int(k)) for j,k in zip(ri[used],ui[used]))
        return out
    if (len(cp.bands)!=len(old_contact.bands) or not np.array_equal(old_contact.rest_centers,cp.rest_centers)
            or old_contact.short_axis_skin_width_mm!=cp.short_axis_skin_width_mm):
        raise ValueError('Physical short-axis finger centers or split band count changed')
    centers=cp.rest_centers.copy()
    centers[:,1]+=SIGNS*d
    active_old,active_new=[],[]
    weight_sum=0.
    for number,(a,b) in enumerate(zip(old_contact.bands,cp.bands)):
        for key in ('ref','weights','sign','q','u','side','dq'):
            if not np.array_equal(getattr(a,key),getattr(b,key)):
                raise ValueError('Different material contact band '+key)
        _basis_equal(a,b,old.K)
        weight_sum+=float(np.sum(b.weights))
        active_old.extend(active_ids(a,centers,x,old.h,number))
        active_new.extend(active_ids(b,centers,z,fine.h,number))
    if active_old!=active_new:
        raise ValueError('Embedding changes active material nodes')
    uc,gc,gd,m,st=old_contact.value(x,theta,d,p.penalty)
    vc,hc,hd,n,sf=cp.value(z,theta,d,p.penalty)
    gc_error=float(np.linalg.norm(hc[kept]-gc))
    if (gc_error>2.e-9+1.e-7*np.linalg.norm(gc) or abs(vc-uc)>1.e-9+1.e-7*abs(uc)
            or not np.allclose(gd,hd,rtol=2.e-8,atol=2.e-9) or not np.isclose(m,n,rtol=2.e-8,atol=2.e-9)):
        raise ValueError('Signed parent contact energy, reaction or old raw gradient changed')
    counts=[sum(i==f for _,i,_,_ in active_new) for f in (0,1)]
    if counts!=[f['active_nodes'] for f in sf['fingers']] or counts!=[f['active_nodes'] for f in st['fingers']]:
        raise ValueError('Independent active-node extraction disagrees with the production band')
    cu,hu,du,mu,_=cp.value(z,theta+np.pi,d[::-1],p.penalty)
    flip=cp.rest_centers@np.diag([-1.,-1.,1.])
    return dict(material_bands=len(cp.bands),total_reference_weight_mm2=weight_sum,all_band_geometries_and_weights_equal=True,
            all_old_basis_factors_equal=True,rest_centers_mm=cp.rest_centers.tolist(),
            short_axis_skin_width_mm=cp.short_axis_skin_width_mm,active_counts=counts,
            active_material_id_sha256=_raw(np.asarray(active_new,dtype='<i8').reshape(-1,4)),
            old_contact_energy_Nmm=uc,new_contact_energy_Nmm=vc,embedded_contact_gradient_l2_error=gc_error,
            peak_angular_fixture_residual_mm=float(np.max(abs(flip-cp.rest_centers[::-1]))),
            same_field_half_turn=dict(energy_abs_Nmm=float(abs(cu-vc)),full_gradient_l2=float(np.linalg.norm(hu-hc)),
                                     swapped_finger_max_N=float(np.max(abs(du-hd[::-1]))),torque_abs_Nmm=float(abs(mu-n))))


def pose_inclusion(old, fine, ex0, ex, x, z, kept):
    """Check the proper pose branch and unused whole-body registration coordinates on the identical field."""
    if not (np.array_equal(old.registration_weights,fine.registration_weights)
            and np.array_equal(old.registration_template,fine.registration_template)):
        raise ValueError('The whole-body material registration changed')
    gauge_error=_relative(fine.gauge[:,kept],old.gauge)
    old_pose=ex0.pose_branch(x,False)
    fine_pose=ex.pose_branch(z,False)
    discrepancy=max(abs(fine_pose[k]-old_pose[k]) for k in ('upper_pose_min_correlation','lower_yaw_correlation'))
    if gauge_error>1.e-11 or discrepancy>1.e-9 or not old_pose['proper_pose'] or not fine_pose['proper_pose']:
        raise ValueError('Rigid registration, physical upper pose or lower reporting pose changed')
    return dict(old_pose=old_pose,embedded_pose=fine_pose,global_gauge_relative=gauge_error,
                proper_pose_measurements_max_abs_difference=float(discrepancy),registration_weights_identical=True,
                registration_template_identical=True)

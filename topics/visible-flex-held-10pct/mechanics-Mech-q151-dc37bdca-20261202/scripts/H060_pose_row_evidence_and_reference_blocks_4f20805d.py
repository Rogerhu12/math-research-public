"""Construct the six physical pose measurements and document the unresolved old angular rows."""
from hashlib import sha256
from io import BytesIO
import json
import math
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def pose_fields(shell):
    from q151_ritz import D
    grid = shell.grid
    selected = ((grid.d <= .1*D) & (grid.side > 0))[:, None]
    weights = shell.weights * selected
    io.require(float(weights.sum()) > 0 and np.all(weights >= 0), 'Different upper patch weights')
    weights = weights / weights.sum()
    surface = grid.y0[0]
    centered = surface - (weights[..., None]*surface).sum(axis=(0, 1))
    directions = [weights[..., None]*e for e in np.eye(3)]
    directions += [weights[..., None]*np.cross(e, centered) for e in np.eye(3)]
    return selected, weights, directions


def direct_pose(shell, x, fields, norms):
    # The position is measured on the physical chart. No material quadrature is requested.
    displacement = shell.basis.apply(x)[0]
    moments = np.array([np.sum(f*displacement) for f in fields])
    normalized = moments / norms
    io.require(np.isfinite(normalized).all(), 'Nonfinite direct upper pose')
    return dict(row_norm=norms.tolist(), moments=moments.tolist(), normalized=normalized.tolist(),
                max_abs=float(np.max(np.abs(normalized))), x=raw(x))


def signed_M20(a, p, folder):
    report = io.doc(p['copied_M20'])
    item = report['A']
    member, size, digest = item['output']
    io.require(item['byte_identical'] and item['verified'] and report['A_H0_verified'] and
               item['shape'] == [6, 2967], 'Different signed control-row registration')
    folder.mkdir(parents=True, exist_ok=True)
    path = folder/'original_M20_control.npz'
    if path.exists():
        io.require(path.stat().st_size == size and io.digest(path) == digest, 'Changed original M20 control file')
    else:
        transport = io.module(p['transport'])
        source, _, _ = transport.backup_file(p['M20_archive'], a.grid_dir/'pose_source')
        with ZipFile(source) as z:
            io.write(path, io.signed_member(z, [member, size, digest]))
    with np.load(path, allow_pickle=False) as f:
        matches = [f[k].copy() for k in f.files if list(f[k].shape) == item['shape'] and f[k].dtype.str == '<f8']
    io.require(len(matches)==1 and raw(matches[0])==item['expected_raw_sha256']==item['actual_raw_sha256'],
               'Different original M20 control values')
    return matches[0]


def geometric_lever_envelope(base):
    """Bound upper-ring positions from the frozen geometry coefficients independently of F27 quadrature weights."""
    from q151_geometry import Q151Geometry, INNER, OUTER
    from q151_ritz import D
    geom=base._geom
    if not isinstance(geom,Q151Geometry):
        geom=geom.source
    io.require(isinstance(geom,Q151Geometry) and base.scale==1. and geom.height==2*geom.pole and geom.pole>0,
               'Different frozen upper surface')
    u=np.finfo(float).eps
    # On cap r/R in [0,OUTER/R] the original routine uses powers. Elsewhere
    # it uses Chebyshev polynomials on [-1,1]. The conversion defines fixed rational
    # coefficient midpoints. Account for evaluation with a generous absolute envelope.
    rad=[]
    for modes,chebs,powers in geom.cap_series:
        C,P=chebs[0],powers[0]
        degree=max(len(C),len(P))
        t=np.nextafter(OUTER/geom.R, np.inf)
        io.require(0<=t<=1 and 32*(degree+1)**3*u<.01,'Unexpected cap coefficient scales')
        near=np.sum(np.abs(P)*t**np.arange(len(P))[:,None])
        far=np.sum(np.abs(C))
        rad.append((1+32*(degree+1)**3*u)*max(float(near),float(far)))
    cap=np.maximum(np.asarray(rad),[geom.R,geom.R,0.])
    # The cutoff is a convex blend. Ten ulps times the cutoff polynomial
    # operation count cover its arithmetic, including subtraction in the blend.
    cap += 1e-10*(cap+geom.R+1.)
    cap[2] += 3*(INNER/16)**2*2.**-17
    # Every selected shoulder has s >= L-.1D, so the center lift is absent.
    # The unwarped/Fourier position factors remain bounded by one even with
    # angular reparameterization. Use all intersecting Hermite intervals.
    lower=geom.L-.1*D
    io.require(geom.data['lift_width'].item()<lower and lower>0 and geom.rep.x[-1]>=geom.L,
               'Different shoulder position branch')
    x=geom.rep.x
    h=np.diff(x)
    ix=np.flatnonzero(x[1:]>=lower-1.e-12)
    io.require(len(ix)>0,'Empty upper shoulder intervals')
    absjets=np.abs(geom.rep.jets.astype(float))
    y=np.maximum(absjets[0][:,ix],absjets[0][:,ix+1])
    d=np.maximum(absjets[1][:,ix],absjets[1][:,ix+1])*h[ix]
    q=np.maximum(absjets[2][:,ix],absjets[2][:,ix+1])*h[ix]**2
    # The original coefficients use longdouble; this wider binary64 error
    # allowance covers their difference from the exact endpoint polynomial.
    err=4096*u*(1.+y+d+q)
    ab=np.sum(np.abs(geom.rep._normalized[:,:,ix]).astype(float),axis=0)+err
    bound=np.max(ab,axis=1)
    n=len(geom.data['odd'])
    io.require(len(bound)==2*n+1+len(geom.data['even']),'Different Fourier coefficient layout')
    shoulder=np.array([np.sum(bound[:n]),np.sum(bound[n:2*n]),np.sum(bound[2*n:])+abs(geom.pole)])
    # Both charts are measured about the upper pole. Subtracting the actual
    # force-weighted center increases the absolute coordinate envelope at most twofold.
    xyz=(1+1e-8)*(150/geom.height)*np.maximum(cap,shoulder)
    lever=[2*float(np.linalg.norm(np.delete(xyz,j)))*(1+1e-10) for j in range(3)]
    io.require(np.isfinite(lever).all(),'Nonfinite physical upper lever')
    return dict(cap_about_pole=cap.tolist(),shoulder_about_pole=shoulder.tolist(),
                coordinate_upper_mm=xyz.tolist(),rotation_lever_upper_mm=lever,
                source='frozen cap coefficient sums, centered-marker bound and upper shoulder Hermite/Fourier sums',
                geometry_source='56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d',
                Hermite_source='8b2a452ff74bb685bf0b264bce1f40d598e47d36f26a3bdc269ecac2b50aac5e')


def row_evidence(base, A, A20, p):
    from q151_ritz import D, R, L
    obs = io.doc(p['comparison_558'])
    io.require(obs['complete'], 'Incomplete signed 558 comparison')
    io.require(obs['rows']['original_M20']==raw(A20) and obs['retained_physical_columns']['old_M24_to_M28_relative_frobenius']==0.
               and obs['retained_physical_columns']['old_M20_to_M24_relative_frobenius']>0,
               'Different registered restriction between M20 and M28')
    selected, weights, forces = pose_fields(base)
    io.require(base.basis.shape==(57,24,3) and np.all(base.s.mask[0]==1),
               'Different free Cartesian harmonics')
    keep=np.r_[np.arange(2952),np.arange(4104,4119)]
    high=slice(2952,4104)
    old_low=float(obs['retained_physical_columns']['old_M20_to_M28_absolute_frobenius'])
    low=np.linalg.norm(A[:,keep]-A20,axis=1)+old_low
    current_hi=np.linalg.norm(A[:,high],axis=1)
    norms=np.linalg.norm(A,axis=1)
    u=np.finfo(np.float64).eps/2
    polar=base.grid.polar
    rings=selected[:,0]
    # HALF=L+integral(sqrt(1+slope^2),0,R) >= L+R.  Positive upper-cap rows alone contribute.
    cap_angle=math.pi*.1*D/(2*(L+R))
    io.require(rings.any() and np.all(polar[rings]>=0) and np.max(polar[rings])<=cap_angle*(1+1e-12),
               'Different polar coordinate on upper patch')
    # Derivative of P_l is a positive multiple of a Gegenbauer polynomial whose
    # absolute maximum on [-1,1] occurs at 1. This bounds |Y_lm| at each radius.
    # The frozen real basis uses Re(Y_lm(theta,0)) times cos(mu) or sin(mu), without sqrt(2).
    pair_envelope = []
    for m in range(21,29):
        ls=np.arange(m,m+24)
        constants=np.array([math.exp(.5*(math.log((2*l+1)/(4*math.pi))+math.lgamma(l+m+1)-
                  math.lgamma(l-m+1))-m*math.log(2)-math.lgamma(m+1)) for l in ls])
        pair_envelope.append((m,constants*(1+1e-11)))
    abs_no_fourier = math.sqrt(sum(float(c@c)*(math.sin(cap_angle)**(2*m)) for m,c in pair_envelope))*(1+1e-11)
    try:
        lever=geometric_lever_envelope(base)
    except (ArithmeticError,AttributeError,ValueError,KeyError) as err:
        lever=dict(rotation_lever_upper_mm=None,unsupported_reason=type(err).__name__+': '+str(err))
    rows=[]
    for index, force in enumerate(forces):
        squared=0.
        maximum_moment=0.
        for m,constants in pair_envelope:
            idx=2*m-1
            H=base.basis.H[0][:,idx:idx+2]
            io.require(np.array_equal(base.basis.m[idx:idx+2],[m,m]), 'Different cosine/sine coordinates')
            ang=np.einsum('ruc,ut->rtc',force[rings],H,optimize=True)
            # Floating weighted sums and evaluation of original sin/cos at the stored angle.
            err=(256*u+8e-14)*np.sum(np.abs(force[rings]),axis=1)
            absolute=np.abs(ang)+err[:,None,:]
            maximum_moment=max(maximum_moment,float(np.max(absolute)))
            radial=np.sin(polar[rings])[:,None]**m * constants[None,:]
            upper=np.einsum('rk,rtc->tkc',radial,absolute)
            squared+=float(np.sum(upper**2))
        candidate=math.sqrt(squared)*(1+1e-10)
        # No hash of the original M28 weights or positions is registered in its
        # signed summary. The measured F27 angular moments cannot establish them.
        if index<3 or lever['rotation_lever_upper_mm'] is not None:
            magnitude=1. if index<3 else lever['rotation_lever_upper_mm'][index-3]
            high_old=abs_no_fourier*magnitude
            unit_error=min(2.,2*(low[index]+current_hi[index]+high_old)/norms[index])
            reason='old positive normalized weights, frozen polar envelopes and original geometric lever bound'
        else:
            high_old=None
            unit_error=2.
            reason='rotation lever unavailable; using the distance bound between two unit rows'
        rows.append(dict(row=index,old_low_absolute_upper=float(low[index]),current_norm=float(norms[index]),
             current_high_norm=float(current_hi[index]),F27_fourier_high_estimate=candidate,
             maximum_F27_angular_moment=maximum_moment,universal_old_high_upper=high_old,
             normalized_row_difference_upper=unit_error*(1+1e-12),basis='real cos/sin, l=m..m+23',reason=reason))
    exact=raw(A)==obs['rows']['original_M28']
    return dict(original_high_columns_recovered=exact,source_558=p['comparison_558'],M20=p['copied_M20'],
             high_indices=[2952,4104],captured_grid=raw(base.grid.y0),captured_weights=raw(base.weights),
             original_M28_angular_weights_sha256=None,source_kernel='frozen position_adjoint, harmonics and positive weights',
             source_lever=lever,cap_angle_upper=cap_angle,universal_translation_high_norm=abs_no_fourier,rows=rows,
             normalized_row_difference_operator_upper=(0. if exact else float(np.linalg.norm([r['normalized_row_difference_upper'] for r in rows]))))


def H0_comparison(H, summary):
    entries=summary['terminal_arrays']['files']
    rows=[]
    for index in range(0,4119,128):
        spec=entries['H0_rows_'+str(index)]
        part=H[index:index+128]
        io.require(list(part.shape)==spec['shape'],'Different registered M28 row dimensions')
        actual=raw(part)
        rows.append(dict(offset=index,shape=spec['shape'],original=spec['raw_sha256'],actual=actual,
                         matched=actual==spec['raw_sha256']))
    full=raw(H)
    return dict(source='original 0.6 mm unforced natural-reference construction on the present physical chart',
                new_current_material_integrations=0,reference_stiffness_called_or_restored=True,
                raw=full,expected=summary['target_frame_identity']['H0_sha256'],
                matched=full==summary['target_frame_identity']['H0_sha256'],
                matching_blocks=sum(r['matched'] for r in rows),blocks=rows)

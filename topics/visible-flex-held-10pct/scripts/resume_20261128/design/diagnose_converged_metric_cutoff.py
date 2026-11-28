#!/usr/bin/env python3
"""One real, metric-failing radial section; full original fields and no Jacobian.

The saved physical quintic is evaluated at the original audit's worst section.
The complete G metric is split into reference, cross and correction terms.  A
single original physical RHS evaluation separates its represented radial defect
from the unprojected velocity defect.  All FFT observations are finite numerical
diagnostics, not a continuous enclosure or acceptance of the source field.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import time

for _name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_name] = '1'

import numpy as np
from scipy.interpolate import PPoly


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


def atom(path, value):
    temporary = path.with_name(path.name+'.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False)+'\n')
    temporary.replace(path)


def complex_value(z):
    return dict(real=float(z.real), imag=float(z.imag), absolute=float(abs(z)))


def scalar_spectrum(values, focus, count=8):
    values = np.asarray(values)
    coefficients = np.fft.fft(values)/len(values)
    frequencies = np.fft.fftfreq(len(values), 1./len(values)).astype(int)
    order = np.argsort(-abs(coefficients), kind='stable')[:count]
    return dict(pointwise_max_abs=float(abs(values).max()),
        finite_FFT_l1=float(abs(coefficients).sum()),
        focus_positive_bin=int(focus), focus=complex_value(coefficients[focus]),
        top=[dict(bin=int(frequencies[i]), **complex_value(coefficients[i]))
             for i in order])


def vector_spectrum(values, focus, count=8):
    values = np.asarray(values)
    coefficients = np.fft.fft(values, axis=0)/len(values)
    norms = np.linalg.norm(coefficients, axis=1)
    frequencies = np.fft.fftfreq(len(values), 1./len(values)).astype(int)
    order = np.argsort(-norms, kind='stable')[:count]
    return dict(pointwise_max_norm=float(np.linalg.norm(values, axis=1).max()),
        finite_vector_FFT_l1=float(norms.sum()),
        focus_positive_bin=int(focus), focus_norm=float(norms[focus]),
        focus_xyz=[complex_value(z) for z in coefficients[focus]],
        top=[dict(bin=int(frequencies[i]), norm=float(norms[i]),
                  xyz=[complex_value(z) for z in coefficients[i]]) for i in order])


def psi_derivative(values):
    values = np.asarray(values)
    frequencies = np.fft.fftfreq(len(values), 1./len(values))
    multiplier = (1j*frequencies).reshape((len(values),)+(1,)*(values.ndim-1))
    result = np.fft.ifft(multiplier*np.fft.fft(values, axis=0), axis=0)
    return result.real, float(abs(result.imag).max())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--source-run', type=Path, required=True)
    parser.add_argument('--execution-command', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    began = time.monotonic()
    root = args.repo.resolve()
    source = args.source_run.resolve()
    out = args.outdir.resolve()
    if out == root or root in out.parents:
        raise ValueError('Numerical diagnostics must stay outside the repository')
    out.mkdir(parents=True, exist_ok=False)
    report = dict(kind='one_real_metric_failing_physical_section_diagnostic',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source_role='original_BVP_converged_but_original_metric_gate_failed',
        source_run=dict(path=str(source), sha256=sha(source)),
        execution_command=dict(path=str(args.execution_command.resolve()),
                               sha256=sha(args.execution_command)),
        command=sys.argv, source_accepted=False, bvp_invoked=False,
        jacobian_invoked=False, full_audit_repeated=False,
        exact_or_continuous_certificate=False)
    record = json.loads(source.read_text())
    execution = json.loads(args.execution_command.read_text())
    audit = record['prefix_audit']
    if (record['solver_success'] is not True or record['raw_return']['success'] is not True
            or not audit['metric_l1'] > 1.e-6):
        raise ValueError('This diagnostic requires the real metric-only failed terminal')
    bindings = dict(execution['source_hashes'])
    bindings.update(record['source_hashes'])
    bindings.update(record['inputs'])
    for path, expected in bindings.items():
        if sha(path) != expected:
            raise ValueError('A recorded source or input changed: '+path)
    scripts = root/'topics/visible-flex-held-10pct/scripts'
    loader_path = scripts/'resume_m3/actual_m3_metric_model.py'
    physical_path = scripts/'resume_m3/audit_full_relative_metric.py'
    lifetime_path = scripts/'resume_20261128/analytic/material_support_dead_array_release.py'
    additional = {str(p): sha(p) for p in
        (Path(__file__).resolve(), loader_path, physical_path, lifetime_path)}
    raw_path = source.parent/record['raw_return']['file']
    saved_physical_path = source.parent/'physical.npz'
    if sha(raw_path) != record['raw_return']['sha256']:
        raise ValueError('Raw terminal bytes changed')
    if sha(saved_physical_path) != record['physical_sha256']:
        raise ValueError('Physical quintic bytes changed')
    with np.load(raw_path, allow_pickle=False) as raw:
        raw_p = raw['p'].copy()
        scales = raw['pscale'].copy()
        raw_pp = PPoly.construct_fast(raw['cubic_c'].copy(), raw['cubic_x'].copy(),
                                     extrapolate=False, axis=1)
    report.update(source_hashes=bindings, additional_source_hashes=additional,
        raw=dict(path=str(raw_path), sha256=sha(raw_path)),
        physical=dict(path=str(saved_physical_path), sha256=sha(saved_physical_path)),
        original_metric=audit['metric_l1'], original_RMS=record['raw_return']['rms'],
        original_nodes=record['raw_return']['nodes'], M=record['modes'],
        original_angular=record['angular'], original_all_source_bindings_verified=True)
    atom(out/'diagnostic.json', {**report, 'status':'loading_original_geometry'})
    loader = module('_one_section_actual_loader', loader_path)
    physical_api = module('_one_section_physical_loader', physical_path)
    obj = loader.load_model({'source_run':str(source)})
    if obj._core is not None:
        raise ValueError('The storage-only lifetime patch must precede the first core')
    dead_arrays = module('_one_section_dead_array_release', lifetime_path)
    actual_material = sys.modules['material_flattened_support_core']
    lifetime_record, restore = dead_arrays.install(actual_material)
    report['same_validated_dead_array_release'] = lifetime_record
    physical = physical_api.load_physical(saved_physical_path)
    if not np.array_equal(raw_p, physical.p) or not np.array_equal(scales, obj.pscale):
        raise ValueError('The physical/raw parameter or support-scale identities differ')
    obj.initial(physical.p)
    flow = obj.flow(physical.p[0])
    worst = audit['metric_observation']['worst']
    if worst['component'] != 'G_over_a_squared_minus_1':
        raise ValueError('This narrow decomposition is for the actual worst G component')
    s = np.array([float(worst['s'])])
    N = int(audit['samples_psi'])
    focus = int(worst['dominant_absolute_fft_bin'])
    if N != max(512,16*(3*obj.M+1)) or focus != 3*obj.M:
        raise ValueError('Unexpected original audit angular or cutoff-bin contract')
    B, B1, B2 = flow.basis(N)
    Y, Yp = physical.sol(s), physical.sol(s,1)
    fr = flow.frame(s, obj.q*Y, B1, B2)
    g = fr['geo']
    a, ap, _ = flow.profile(s)
    rho, v = g['rho'][0], g['v'][0]
    d, dd = fr['d'][0], fr['dd'][0]
    reference = g['p1'][0]
    correction = flow.values(obj.q*Y, B1)[0]
    D = a[0]**2*rho**2
    Ft = d/rho[:,None]
    # Keep the exact grouping used by the actual original audit for its G row.
    G = np.sum(Ft*Ft,axis=1)/a[0]**2-1.
    G_summary = scalar_spectrum(G, focus)
    metric_difference = abs(G_summary['finite_FFT_l1']-worst['metric_l1'])
    if metric_difference > 5.e-12:
        raise ValueError('The actual worst-row metric was not reproduced')
    parts = dict(reference=np.sum(reference*reference,axis=1)/D-1.,
        cross=2.*np.sum(reference*correction,axis=1)/D,
        correction_square=np.sum(correction*correction,axis=1)/D)
    physical_rhs = flow.fun(s,Y,physical.p)
    mean = float(np.mean(fr['V'][0,:,2]))
    Fsc = g['s1'][0]+obj.q*flow.values(Yp,B)[0]
    Fsc[:,2] += mean
    e_total = Fsc-fr['V'][0]
    e_rad = obj.q*flow.values(Yp-physical_rhs,B)[0]
    e_spec = g['s1'][0]+obj.q*flow.values(physical_rhs,B)[0]-fr['V'][0]
    e_spec[:,2] += mean
    e_rad_psi = obj.q*flow.values(Yp-physical_rhs,B1)[0]
    e_spec_psi, spec_imag = psi_derivative(e_spec)
    spec_transport = 2.*np.sum(d*e_spec_psi,axis=1)/D
    radial_transport = 2.*np.sum(d*e_rad_psi,axis=1)/D
    # Actual finite reference jets versus the same finite-grid derivatives.
    derivative_d, d_imag = psi_derivative(d)
    derivative_gs, gs_imag = psi_derivative(g['s1'][0])
    zeta = derivative_d-dd
    c = g['sp'][0]-derivative_gs
    jet_transport = (2.*np.sum(d*c,axis=1)-
                     2.*np.sum(zeta*fr['Vnormal'][0],axis=1))/D
    derivative_G, G_imag = psi_derivative(G)
    rho_s = g['vp'][0]*rho+v*g['rhop'][0]
    d_s = g['sp'][0]+obj.q*flow.values(Yp,B1)[0]
    G_s = 2.*np.sum(d*d_s,axis=1)/D-2.*(ap[0]/a[0]+rho_s/rho)*(G+1.)
    transport_lhs = G_s-v*derivative_G
    transport_rhs = spec_transport+radial_transport+jet_transport
    # This is a second quadrature of the SAME represented vector only; no new
    # physical field or original acceptance test is generated.
    audit_projected_rhs = flow.project((fr['V']-g['s1']),B)/obj.q
    projected_rhs_delta = obj.q*flow.values(audit_projected_rhs-physical_rhs,B)[0]
    projected_rhs_delta_psi = obj.q*flow.values(audit_projected_rhs-physical_rhs,B1)[0]
    quadrature_transport = 2.*np.sum(d*projected_rhs_delta_psi,axis=1)/D
    t = obj.inverse_chart(s, physical.p[0])
    checked_s, ds = obj.chart(t, physical.p[0])
    raw_Y = raw_pp(t)
    raw_Yp = raw_pp(t,1)/ds[None,:]
    raw_d = g['p1'][0]+flow.values(obj.q*raw_Y,B1)[0]
    raw_Ft = raw_d/rho[:,None]
    raw_G = np.sum(raw_Ft*raw_Ft,axis=1)/a[0]**2-1.
    raw_y_delta = obj.q*flow.values(Y-raw_Y,B)[0]
    raw_yp_delta = obj.q*flow.values(Yp-raw_Yp,B)[0]
    i = int(np.searchsorted(physical.x,s[0],side='right')-1)
    i = min(max(i,0),len(physical.x)-2)
    report.update(status='one_actual_complete_section_diagnostic_returned',
        actual_angular=N, physical_s=float(s[0]), numerical_t=float(t[0]),
        original_worst_row=worst, G_original_grouping=G_summary,
        G_original_metric_l1_reproduction_absolute_difference=metric_difference,
        G_decomposition={name:scalar_spectrum(value,focus) for name,value in parts.items()},
        G_decomposition_reconstruction_max_abs=float(abs(sum(parts.values())-G).max()),
        actual_profile_radius=float(a[0]), actual_profile_radial_derivative=float(ap[0]),
        actual_chart_rho_min=float(rho.min()), actual_chart_v_max=float(abs(v).max()),
        actual_core_delta=float(flow.cfg['delta']) if hasattr(flow,'cfg') else None,
        complete_velocity_defect=dict(total=vector_spectrum(e_total,focus),
            spectral_projection_and_original_quadrature=vector_spectrum(e_spec,focus),
            physical_quintic_radial_RHS=vector_spectrum(e_rad,focus),
            decomposition_max_abs=float(abs(e_total-e_spec-e_rad).max())),
        G_transport_terms=dict(spectral_projection=scalar_spectrum(spec_transport,focus),
            physical_quintic_radial_RHS=scalar_spectrum(radial_transport,focus),
            finite_reference_jet_consistency=scalar_spectrum(jet_transport,focus),
            LHS_from_saved_physical_derivatives=scalar_spectrum(transport_lhs,focus),
            identity_finite_grid_defect=scalar_spectrum(transport_lhs-transport_rhs,focus)),
        finite_reference_jet_consistency=dict(
            d_psi_minus_dd=vector_spectrum(zeta,focus),
            g_sp_minus_FFT_psi_g_s=vector_spectrum(c,focus),
            maximum_FFT_derivative_imaginary_discard=max(spec_imag,d_imag,gs_imag,G_imag)),
        represented_projection_quadrature_comparison=dict(
            original_N=int(flow.nt), diagnostic_N=N,
            complete_coefficient_max_abs=float(abs(audit_projected_rhs-physical_rhs).max()),
            complete_physical_velocity_difference=vector_spectrum(projected_rhs_delta,focus),
            induced_G_transport=scalar_spectrum(quadrature_transport,focus),
            scope='Float64 audit frame at N versus the actual longdouble-internal original RHS; no continuous quadrature error bound.'),
        physical_quintic_versus_saved_raw_cubic=dict(
            physical_chart_roundtrip_max_abs=float(abs(checked_s-s).max()),
            same_parameters_bitwise=True, same_pscale_bitwise=True,
            physical_interval=i, physical_interval_left=float(physical.x[i]),
            physical_interval_right=float(physical.x[i+1]),
            physical_interval_width=float(physical.x[i+1]-physical.x[i]),
            distance_to_nearest_saved_node=float(abs(physical.x-s[0]).min()),
            full_Y_max_abs=float(abs(Y-raw_Y).max()),
            full_physical_radial_Yp_max_abs=float(abs(Yp-raw_Yp).max()),
            physical_position_difference=vector_spectrum(raw_y_delta,focus),
            physical_velocity_difference=vector_spectrum(raw_yp_delta,focus),
            raw_cubic_G=scalar_spectrum(raw_G,focus),
            G_change=scalar_spectrum(G-raw_G,focus)),
        interpretation_scope='One actual finite psi section only. Terms are local derivatives and cannot by themselves prove the accumulated source of the global metric defect. No source acceptance or full-tail eligibility is conferred.')
    restore()
    for path, expected in {**bindings,**additional}.items():
        if sha(path) != expected:
            raise ValueError('A bound source/input changed during the diagnostic: '+path)
    report.update(seconds=time.monotonic()-began,
        maximum_process_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    atom(out/'diagnostic.json', report)
    print(json.dumps(dict(status=report['status'], report=str(out/'diagnostic.json'),
        sha256=sha(out/'diagnostic.json'), seconds=report['seconds'],
        maximum_process_RSS_KiB=report['maximum_process_RSS_KiB'],
        original_G_l1=G_summary['finite_FFT_l1'],
        spectral_G_transport_focus=report['G_transport_terms']['spectral_projection']['focus'],
        radial_G_transport_focus=report['G_transport_terms']['physical_quintic_radial_RHS']['focus'])),flush=True)


if __name__ == '__main__':
    main()

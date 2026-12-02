"""Small independent numerical checks of the c813950b free-shell solver, mm/N."""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np

from amplitude_free_spline import FreeShell, N_EXTRA, PHASES, _geom_data
from amplitude_readback import _metrics


def reflected(x, model):
    coeff = x[:-N_EXTRA].reshape(-1, 3)
    result = coeff.copy()
    m = model.n_angular
    interior = coeff[3:-3].reshape(-1, m, 3)
    result[3:-3] = interior[:, (-np.arange(m)) % m].reshape(-1, 3)
    result[[2, -1]] *= -1
    result[:, 1] *= -1
    extra = x[-N_EXTRA:].copy()
    for j, phase in enumerate(PHASES):
        counterpart = 90. if phase==90. else -phase
        extra[1+j] = x[1-N_EXTRA+PHASES.index(counterpart)]
    extra[-3:] *= [-1., 1., -1.]  # an axial vector under y reflection
    return np.r_[result.ravel(), extra]


def centered_slope(model, x, a, f, delta, angular):
    records = []
    for sign in (-1., 1.):
        step = sign*delta
        angle = a+np.rad2deg(step) if angular else a
        fraction = f if angular else f+step/model.C0
        _, r = model.solve(angle, fraction, initial=x, tolerance=8e-10)
        records.append(r)
    return dict(central=(records[1]['U_J']-records[0]['U_J'])*1000/(2*delta),
                perturbation=delta, residuals=[r['projected_gradient_dual_norm'] for r in records])


def run(cache):
    start = time.monotonic()
    n, m, quad = 6, 8, 3
    model = FreeShell(cache, 'H150', .6, n, m, quad)
    rng = np.random.default_rng(13777)
    x, rec = model.solve(30., .65, tolerance=8e-10)
    mirror = reflected(x, model)
    xm, rm = model.solve(-30., .65, tolerance=8e-10)
    sample = x+rng.normal(scale=.005, size=model.n)
    rng_direction = rng.normal(size=model.n)
    v = rng_direction/np.linalg.norm(rng_direction)
    f, g = model.value(sample)
    h = 1.e-4
    lo, g_lo = model.value(sample-h*v)
    hi, g_hi = model.value(sample+h*v)
    hv = model.hessian(sample)@v
    reflection = model.value(reflected(sample, model))[0]
    obs = model.q0+model.A@sample
    obs_mirror = model.q0+model.A@reflected(sample, model)
    # Translations are an exact partition of unity; rotation modes are explicit.
    rigid = np.zeros((model.n, 6))
    ind = np.arange((model.n-N_EXTRA)//3)
    constants = np.r_[0, ind[3:-3], ind[-3]]
    for c in range(3):
        rigid[3*constants+c, c] = 1.
        rigid[-3+c, 3+c] = 1.
    gauge = model.G@rigid
    rigid_energy = rigid.T@(model.reference_hessian@rigid)
    xzero, zero = model.solve(0., 0., tolerance=8e-10)
    zero_45 = model.record(xzero, 45., 0.)
    d = _geom_data(cache, n, m, quad, False)
    force = np.zeros(model.n)
    energy = defaultdict(float)
    jet_error = 0.
    native_jets = model._jets(sample).reshape(len(d['q']), len(d['u']), 5, 3)
    for side in (1,-1):
        for chart in ('cap','shoulder'):
            rows = (d['side']==side)&(d['cap']==(chart=='cap'))
            natural, mats = model.evaluation_design(chart, side, d['q'][rows], d['u'])
            current = natural+np.stack([(m0@sample).reshape(*natural.shape[:2], 3) for m0 in mats], axis=2)
            jet_error = max(jet_error, np.max(np.abs(current[:, :, 1:]-native_jets[rows])))
            vals, fy = _metrics(natural.reshape(-1,6,3), current.reshape(-1,6,3),
                                np.outer(d['w'][rows], d['wu']).ravel(), model.h_mm)
            for key in ('Um_J','Ub_J','U_J'):
                energy[key] += vals[key]
            for j in range(5):
                force += mats[j+1].T@fy[:,j].ravel()
    eps_mid = model.record(sample, 30., .65)
    # Geometric enrichments are copied exactly when prolonging to a different
    # spline mesh. A general projected state is only an initializer on that mesh.
    larger = FreeShell(cache, 'H150', .6, 8, 12, quad)
    mode = model.seed(30., .6)
    target = larger.transfer(model, mode)
    q, u = np.array([.13, .57, 1.41]), np.arange(13)*2*np.pi/13
    old_field = model.evaluate_grid(mode, 'shoulder', 1, q, u)[1]
    new_field = larger.evaluate_grid(target, 'shoulder', 1, q, u)[1]
    preload_error = np.max(np.abs(old_field-new_field))
    transferred = larger.transfer(model, x)
    _, relaxed = larger.solve(30., .65, initial=transferred, tolerance=2e-6)
    slopes = [centered_slope(model, x, 30., .65, h, False) for h in (.01, .001)]
    torques = [centered_slope(model, x, 30., .65, h, True) for h in (.0005, .0001)]
    energy_rel = max(abs(energy[k]-eps_mid[k])/max(1.e-12, abs(eps_mid[k])) for k in energy)
    force_rel = np.linalg.norm(force-g)/np.linalg.norm(g)
    tangent_error = np.linalg.norm((g_hi-g_lo)/(2*h)-hv)/np.linalg.norm(hv)
    # The h used above for pointwise finite differences is local to run; Python
    # list comprehensions for the continuation probes do not replace it.
    audit = dict(mesh=[n,m,quad], unknowns=model.n, C0_mm=model.C0,
                 gauge_rank=int(np.linalg.matrix_rank(gauge)),
                 gauge_singular_values=np.linalg.svd(gauge, compute_uv=False).tolist(),
                 rigid_stiffness_max_abs=float(np.max(np.abs(rigid_energy))),
                 directional_dU_N=float(g@v), directional_fd_N=(hi-lo)/(2*h),
                 direction_hessian_rel=float(tangent_error),
                 arbitrary_mirror_U_Nmm_abs=abs(reflection-f),
                 arbitrary_mirror_moment_mm_abs=float(np.max(abs(obs-[obs_mirror[0],-obs_mirror[1]]))),
                 paired_min_U_J_abs=abs(rec['U_J']-rm['U_J']),
                 mirrored_shape_difference_rms_mm=float(np.sqrt(np.mean(((model.position_basis@(xm-mirror)).reshape(-1,3))**2))),
                 orbit_gauge_eigen_mm2=rec['gauge_covariance_min_eig_mm2'],
                 Czero_U_J=zero['U_J'], Czero_dU_dqy_N=zero['dU_dqy_N'],
                 Czero_45_dU_dC_N=zero_45['dU_dC_N'],
                 amplitude_reaction_N=rec['dU_dC_N'], amplitude_central_difference=slopes,
                 phase_torque_Nmm=rec['torque_Nmm'], phase_central_difference=torques,
                 native_to_independent_energy_relative=energy_rel,
                 native_to_independent_gradient_relative=float(force_rel),
                 arbitrary_grid_jet_max_abs=float(jet_error),
                 transferred_enrichment_jet_max_abs=float(preload_error),
                 transferred_general_state_final_dual_residual=relaxed['projected_gradient_dual_norm'],
                 model_native_dual_residual=rec['projected_gradient_dual_norm'],
                 prescribed_F90_quadrature_diagnostic=model.quadrature_audit(),
                 elapsed_seconds=time.monotonic()-start)
    checks = dict(six_rigid=audit['gauge_rank']==6 and audit['rigid_stiffness_max_abs']<2e-7,
                  mirror=abs(reflection-f)<1e-8 and audit['arbitrary_mirror_moment_mm_abs']<2e-12,
                  zero_reaction=abs(zero['dU_dqy_N'])<1e-5,
                  gradient=abs((hi-lo)/(2*h)-g@v)<2e-7*max(1.,abs(g@v)),
                  tangent=tangent_error<2e-8, independent=energy_rel<2e-9 and force_rel<2e-9,
                  shape_transfer=preload_error<1e-10 and jet_error<1e-10 and relaxed['converged'],
                  reaction=abs(slopes[-1]['central']-rec['dU_dC_N'])<2e-5*max(1.,abs(rec['dU_dC_N'])),
                  torque=abs(torques[-1]['central']-rec['torque_Nmm'])<2e-5*max(1.,abs(rec['torque_Nmm'])))
    return dict(audit=audit, checks={k:bool(v) for k,v in checks.items()}, passed=bool(all(checks.values())))


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', required=True)
    p.add_argument('--out', required=True)
    args = p.parse_args()
    result = run(args.cache)
    scripts = Path(__file__).parent
    result.update(source=os.environ.get('GITHUB_SHA'), run_id=os.environ.get('GITHUB_RUN_ID'),
                  sha256={f:hashlib.sha256((scripts/f).read_bytes()).hexdigest() for f in
                          ('amplitude_free_spline.py','amplitude_readback.py',Path(__file__).name)})
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(path.read_text(), flush=True)
    raise SystemExit(0 if result['passed'] else 1)

"""Choose physical heights and optional metric windows from R177's true tangents using omitted modes and both rim jets."""
import argparse
import copy
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

GEOMETRY = Path(__file__).resolve().parents[1] / 'resume_a1252693' / 'geometry'
sys.path.insert(0, str(GEOMETRY))
from affine_macro_model import BASE, install_background, metric_key, specification
from annulus_angular_spectrum import sample
from annulus_lobatto import Annulus, Q, fl, interpolated
from radial977_joint_columns import GEO, fixed_basis
from radial977_joint_design import ALL, CUT, FIELD, METRIC, OUTER, PACK, PHYS, REF, SH, SHJ
from run_angular_refinement import digest, read, write
from e459_macro_coupling import collar

TANGENTS = '6af01993c8682cefab818424f921df65b644f70c88b90791c69c47751fa7aff8'
FRACTIONS = (0., .25, .5, .75)
ANGLE_COUNT = 264


def samples(x, y, v):
    # Flatten any trailing column dimension, preserving the old Hermite interpolant.
    shape = y.shape[1:]
    flat_y = y.reshape(len(x), -1)
    flat_v = v.reshape(len(x), -1)
    for frac in FRACTIONS:
        yp, vp = interpolated(flat_y, flat_v, np.diff(x), frac)
        yield x[:-1] + frac * np.diff(x), yp.reshape(-1, *shape), vp.reshape(-1, *shape)
    yield x[-1:], y[-1:], v[-1:]


def spectral_rows(at, Y, V, dY, dV, model, dw, dwp):
    """Physical off-band cosine coefficients and the signed top-eight radial covariant Hessians."""
    m = model.M
    r, w, A = model.background(at)
    a, E = w / r, 1 + w**2
    cs, dt, dtt = model.co.T, model.dt.T, model.dtt.T
    P = Y[:, m:] @ cs.T
    Ut = Y[:, :m] @ dt[:, 1:].T
    Utt = Y[:, :m] @ dtt[:, 1:].T
    mixed = Y[:, m:] @ dt.T - Ut
    Px = V[:, m:] @ cs.T
    dP = cs @ dY[:, m:]
    dUt = dt[:, 1:] @ dY[:, :m]
    dUtt = dtt[:, 1:] @ dY[:, :m]
    dB = dt @ dY[:, m:] - dUt
    dPx = cs @ dV[:, m:]
    E, A, w, a = (z[:, None] for z in (E, A, w, a))
    S = 1 + P + E * Utt
    N = S * Px + A * (2*P + P**2 + (1+P)*Utt + (w*Ut)**2) - E*mixed**2
    dN = ((Px + A*(2+2*P+Utt))[:, :, None] * dP
          + (E*Px + A*(1+P))[:, :, None] * dUtt
          + (2*A*w**2*Ut)[:, :, None] * dUt
          - (2*E*mixed)[:, :, None] * dB + S[:, :, None] * dPx)
    weight = (a/E)**2
    dphysical = weight[:, :, None]*dN
    if dw is not None:
        # The thirteen ramps are relative to the unchanged w0. At fixed radius
        # A=r*w_r/w and weight=(w/(r*E))**2. Differentiate the original polynomial.
        dE = 2*w*dw
        dA = (r[:,None]*dwp-A*dw)/w
        dlog = dw/w-dE/E
        explicit = ((Utt*Px-mixed**2+A*Ut**2)[:,:,None]*dE[:,None,:]
                    + (2*P+P**2+(1+P)*Utt+(w*Ut)**2)[:,:,None]*dA[:,None,:])
        dphysical += weight[:,:,None]*(explicit+2*N[:,:,None]*dlog[:,None,:])
    # Fourier degree is at most 4M and Ntheta>8M, including for dN.
    frequencies = 2*np.arange(m+1, 2*m+1)
    off = (2/ANGLE_COUNT)*np.fft.rfft(weight*N, axis=1)[:, frequencies].real
    doff = (2/ANGLE_COUNT)*np.fft.rfft(dphysical, axis=1)[:, frequencies].real
    radial = a/E*(V[:, -8:] + A/E*Y[:, -8:])
    dradial = (a/E)[:, :, None]*(dV[:, -8:] + (A/E)[:, :, None]*dY[:, -8:])
    if dw is not None:
        dAe=(dA-A*dE/E)/E
        dradial+=radial[:,:,None]*dlog[:,None,:] + (a/E*Y[:,-8:])[:,:,None]*dAe[:,None,:]
    return off, doff, radial, dradial


def spectrum(model, x, y, v, dy, dv, background, scale, vary_metric):
    arrays = [[], [], [], []]
    checks = []
    # The signed tangent coordinates have already been scaled by their physical height amplitudes.
    for (t, Y, V), (_, dY, dV) in zip(samples(x, y, v), samples(x, dy, dv), strict=True):
        dw = dwp = None
        if vary_metric:
            eta, ep = fixed_basis(background, t)
            dw=np.pad(eta*scale[:13], ((0,0),(0,model.M)))
            dwp=np.pad(ep*scale[:13], ((0,0),(0,model.M)))
        for j in range(0, len(t), 8):
            section = slice(j, j+8)
            rows = spectral_rows(t[section], Y[section], V[section], dY[section], dV[section], model,
                                 dw[section] if vary_metric else None, dwp[section] if vary_metric else None)
            for column, vals in zip(arrays, rows, strict=True):
                column.append(vals)
            if j == 0 or j <= len(t)//2 < j+8:
                weights = np.cos(np.arange(len(scale))+.25) / len(scale)
                direction_y, direction_v = dY[j:j+1] @ weights, dV[j:j+1] @ weights
                base = model.background(t[j:j+1])
                def independent(h):
                    check_model = model
                    if vary_metric:
                        check_model=copy.copy(model)
                        r,w,A = base
                        wc=w+h*(dw[j]@weights)
                        Ac=(A*w+h*r*(dwp[j]@weights))/wc
                        check_model.background=lambda _: (r,wc,Ac)
                    z=sample(check_model,t[j:j+1],Y[j:j+1]+h*direction_y,
                             V[j:j+1]+h*direction_v,model.M,ANGLE_COUNT)
                    return np.r_[z['coefficients'][0,model.M:], z['high8_radial_hessian'][0]]
                # The last component checks derivatives of the signed radial components
                # through the l1 norm where each component is away from its cusp.
                signed=rows[2][0]
                radial_deriv=rows[3][0]@weights
                eps=.001 if vary_metric else 1.
                use_radial=bool(np.all(abs(signed)>4*eps*abs(radial_deriv)))
                expected=np.r_[rows[1][0]@weights,np.sign(signed)@radial_deriv]
                def observation(h):
                    return (independent(h)-independent(-h))/(2*h)
                observed=observation(eps)
                if vary_metric:
                    observed=(4*observation(eps/2)-observed)/3
                if not use_radial:
                    observed,expected=observed[:-1],expected[:-1]
                err=np.max(abs(expected-observed))/max(1.,np.max(abs(expected)))
                assert err < (2e-10 if vary_metric else 5e-12), err
                checks.append(float(err))
    return [np.concatenate(z) for z in arrays], max(checks)


class Constraints:
    def __init__(self, m):
        self.m = m
        self.rows, self.rhs = [], []

    def add(self, A, b, t=0., u=0.):
        # Primal variables: normalized physical heights, common objective t, trust radius u.
        A = np.atleast_2d(A)
        M = np.column_stack((A, np.full(len(A),t), np.full(len(A),u)))
        b = np.broadcast_to(b, (len(A),))
        den = np.maximum.reduce((np.max(abs(M),axis=1), abs(b), np.full(len(M),1e-15)))
        self.rows.append(M/den[:,None])
        self.rhs.append(b/den)

    def minimize(self, objective, target, trust):
        cost = np.zeros(self.m+2)
        cost[objective] = 1.
        return linprog(cost, A_ub=np.concatenate(self.rows), b_ub=np.concatenate(self.rhs),
                       bounds=[(-trust,trust)]*self.m+[(0,target),(0,trust)], method='highs',
                       options={'primal_feasibility_tolerance':1e-9, 'dual_feasibility_tolerance':1e-9})


def worst(values, tolerance):
    ids = np.flatnonzero(values > tolerance)
    return ids[np.argsort(-values[ids], kind='stable')[:20]]


def guard_step(model, background, x, y, v, H, shape, tang, packet, receipt, options, *, independent_rim_budget=None):
    m = len(H)
    b = packet['actual_shoulder_values'] - packet['value']
    J = packet['actual_shoulder_jacobian'] - packet['Jphysical']
    newton = np.linalg.lstsq(J[:m], -b[:m], rcond=1e-13)[0]
    k = np.arange(1,m+1)
    scale = np.maximum.reduce((abs(newton), .35*abs(H), max(abs(H[0]),1e-8)*2e-7/k**2))
    vary_metric = options.metric_windows
    windows=json.loads(packet['windows'].item())
    if vary_metric:
        scale=np.r_[[.22 if kind=='relative' else .015 for kind,_,_ in windows],scale]
        J=np.c_[-packet['columns'],J]
    cols=slice(None) if vary_metric else slice(13,None)
    q=len(scale)
    dy=tang['y_tangent'][:,:,cols]*scale
    dv=tang['dy_tangent'][:,:,cols]*scale
    (off, doff, rad, drad), check=spectrum(model,x,y,v,dy,dv,background,scale,vary_metric)
    rms0 = float(np.max(np.linalg.norm(off, axis=1)) / np.sqrt(2))
    radial0 = float(np.max(np.abs(rad).sum(axis=1)))
    assert rms0 > 0 and radial0 > 0
    C = Constraints(q)
    if vary_metric:
        for _,_,w0,A in collar(windows):
            A=np.asarray(A,dtype=float); w0=np.asarray(w0,dtype=float)
            current=w0+A@packet['coefficient_origin']
            C.add(np.c_[-A,np.zeros((len(A),m))]*scale,current-.2*w0)
    I = np.eye(q)
    C.add(I, 0., u=-1.)
    C.add(-I, 0., u=-1.)
    traces = []
    cosine = np.cos(np.linspace(0, np.pi/2, 1025)[:,None] * (2*k))
    rim=None
    if options.darboux_rim:
        from rim_trace_objective import RimObjective
        rim=RimObjective(packet,vary_metric,independent_budget=independent_rim_budget)
        for label,base,derivative in rim.groups:
            norm=np.max(abs(base))
            traces.append((label,base,derivative*scale,norm))
            C.add(derivative*scale,-base,t=-norm)
            C.add(-derivative*scale,base,t=-norm)
        rim.add_budget(C,scale)
    else:
        for j in (0,1):
            sl = slice(j*m, (j+1)*m)
            for label, base, derivative in (
                ('coefficients', b[sl], J[sl]),
                ('circle', b[2*m+j] + cosine@b[sl], J[2*m+j] + cosine@J[sl])):
                norm = np.max(abs(base))
                traces.append((('slope','second')[j]+'_'+label,base,derivative*scale,norm))
                C.add(derivative*scale, -base, t=-norm)
                C.add(-derivative*scale, base, t=-norm)
    # Keep the material-axis displacement witness to first order.
    dG = np.r_[np.zeros(q-m),packet['support_gap_height_jacobian']]*scale
    requested_g_floor=getattr(options,'g_floor',None)
    g_floor=receipt['actual_G'] if requested_g_floor is None else requested_g_floor
    if not np.isfinite(g_floor) or g_floor>receipt['actual_G']:
        raise ValueError('The selected lower support guard excludes the actual base')
    C.add(-dG, receipt['actual_G']-g_floor)
    base = shape['base_S_K_X_Y_Z_D'].reshape(-1,6)
    dS = shape['dS'][:,:,cols].reshape(-1,q)*scale
    dB = shape['dshape_X_Y_Z'][:,:,:,cols].reshape(-1,3,q)*scale
    s_floor = .85*base[:,0].min() if options.s_floor is None else options.s_floor
    k_max = 3.335
    assert base[:,0].min() > 0 and base[:,1].max() < k_max
    history = []
    def separate(point):
        step, t = point[:q], point[q]
        cap = options.spectral_cap-getattr(options,'spectral_linear_margin',0.) if options.spectral_cap is not None else t
        om = off + doff@step
        rr = rad + drad@step
        rms = np.linalg.norm(om,axis=1)/np.sqrt(2)
        radial = abs(rr).sum(axis=1)
        S = base[:,0] + dS@step
        B = base[:,2:5] + dB@step
        X,Y,Z = B.T
        K = (abs(X+Z)+np.hypot(X-Z,2*Y))/2
        spectral = worst(rms/rms0-cap, 2e-7)
        hessian = worst(radial/radial0-cap, 2e-7)
        s_ids = worst(s_floor-S, 2e-7)
        k_ids = worst(K-k_max, 2e-7)
        # Standard supporting planes of the Euclidean, l1, and symmetric matrix operator norms.
        for i in spectral:
            u = om[i]/(2*rms[i])
            C.add(u@doff[i], -(u@off[i])+(cap*rms0 if options.spectral_cap is not None else 0.),
                  t=0. if options.spectral_cap is not None else -rms0)
        for i in hessian:
            u = np.sign(rr[i])
            C.add(u@drad[i], -(u@rad[i])+(cap*radial0 if options.spectral_cap is not None else 0.),
                  t=0. if options.spectral_cap is not None else -radial0)
        if len(s_ids):
            C.add(-dS[s_ids], base[s_ids,0]-s_floor)
        for i in k_ids:
            vals, vectors = np.linalg.eigh([[X[i],Y[i]],[Y[i],Z[i]]])
            j = np.argmax(abs(vals)); a,bv = vectors[:,j]
            u = np.sign(vals[j])*np.array([a*a,2*a*bv,bv*bv])
            C.add(u@dB[i], k_max-u@base[i,2:5])
        metrics = dict(offband_rms_max=float(rms.max()),top8_radial_max=float(radial.max()),
                       min_S=float(S.min()),max_K=float(K.max()),G_change=float(dG@step))
        metrics.update({key:float(max(abs(v+dv@step))/den) for key,v,dv,den in traces})
        return metrics, list(map(len,(spectral,hessian,s_ids,k_ids)))
    def solve(index, target):
        for _ in range(80):
            z = C.minimize(index, target, options.trust)
            if not z.success:
                raise ArithmeticError(z.message)
            metrics, violations = separate(z.x)
            history.append(dict(predicted_ratio=float(z.x[q]),cuts=violations))
            if not any(violations):
                return z, metrics
        raise RuntimeError('Cutting planes did not settle inside the original sampled inequalities')
    best, _ = solve(q, 1.)
    selected_t = max(options.goal_floor, 1.+options.advance*(best.x[q]-1.))
    chosen, metrics = solve(q+1, selected_t)
    rim_path=[]
    if rim is not None and options.rim_acceptance=='affine' and rim.probe(scale*chosen.x[:q])['affine_trace_independent']>rim.budget:
        center=np.zeros(q)
        current_ratio=1.
        for iteration in range(32):
            local=Constraints(q)
            rim.linearized_budget_at(local,scale,center)
            radius=.15
            local.add(np.eye(q),center+radius)
            local.add(-np.eye(q),radius-center)
            fixed_ids={id(arr) for arr in local.rows}
            C.rows.extend(local.rows); C.rhs.extend(local.rhs)
            try:
                trial,_=solve(q,1.)
            finally:
                persistent=[(r,b) for r,b in zip(C.rows,C.rhs) if id(r) not in fixed_ids]
                C.rows=[entry[0] for entry in persistent]
                C.rhs=[entry[1] for entry in persistent]
            accepted=False
            for cut in range(16):
                fraction=2.**(-cut)
                point=center+fraction*(trial.x[:q]-center)
                guard=rim.probe(point*scale)
                value=max(float(np.max(abs(base+D@point))/den) for _,base,D,den in traces)
                if value<current_ratio-1e-8 and guard['affine_trace_independent']<=rim.budget:
                    center,current_ratio=point,value
                    rim_path.append(dict(iteration=iteration,alpha=fraction,ratio=value,
                                         independent=guard['affine_trace_independent']))
                    accepted=True
                    break
            if not accepted or current_ratio<.8:
                break
        if np.any(center):
            chosen.x[:q]=center
            chosen.x[q]=current_ratio
            chosen.x[-1]=np.max(abs(center))
            metrics,_=separate(chosen.x)
    alpha = chosen.x[:q]
    step = scale*alpha
    def direct(test):
        Y = y + test*(dy@alpha); V = v + test*(dv@alpha)
        probe_model=model
        if vary_metric:
            probe_model=copy.copy(model)
            probe_model.background=background
            install_background(probe_model,packet['coefficient_origin']+test*step[:13])
        rms = radial = 0.
        for at, YY, VV in samples(x,Y,V):
            for left in range(0,len(at),32):
                part=slice(left,left+32)
                original=sample(probe_model,at[part],YY[part],VV[part],m,ANGLE_COUNT)
                rms=max(rms,float(np.max(original['root_mean_square_high'])))
                radial=max(radial,float(np.max(original['high8_radial_hessian'])))
        scores={name:float(np.max(abs(B+test*G@alpha))/den) for name,B,G,den in traces}
        if rim is not None:
            scores.update(rim.probe(test*step))
        return dict(fraction=test, direct_affine_state_offband_rms_ratio=rms/rms0,
                    direct_affine_state_radial_ratio=radial/radial0, **scores)
    probes=[direct(2.**(-j)) for j in range(6)]
    def accepts(probe):
        seam=max(probe[name] for name,_,_,_ in traces)
        spectral=max(probe[k] for k in ('direct_affine_state_offband_rms_ratio','direct_affine_state_radial_ratio'))
        cap=options.spectral_cap if options.spectral_cap is not None else 1-1e-5
        independent_ok=(rim is None or options.rim_acceptance=='corrected'
                        or probe['affine_trace_independent']<=rim.budget*(1+5e-8))
        return seam<1-1e-5 and spectral<=cap+1e-10 and independent_ok
    keep=next((probe for probe in probes if accepts(probe)),None)
    report=dict(field=receipt['field'],metric=receipt['metric'],origin_true_cut=receipt['true_cut'],
                columns=receipt['guard_and_column_packet'],tangents=receipt['nodal_tangent_file'],
                shape=receipt['archived_sampled_shape'],
                fixed_window_coefficients=not vary_metric,spectral_cap=options.spectral_cap,darboux_rim=options.darboux_rim,
                rim_acceptance=options.rim_acceptance if rim is not None else None,
                corrected_rim_independent_budget_verified=False,
                minimum_sampled_S_guard=float(s_floor),minimum_predicted_G=float(g_floor),height_basis=32,radial_samples=len(off),angles=ANGLE_COUNT,
                offband_physical_frequencies=[2*(m+1),4*m],signed_top8_radial_frequencies=[2*(m-7),2*m],
                initial=dict(offband_rms_max=rms0,top8_radial_max=radial0,sampled_min_S=float(base[:,0].min()),
                             sampled_max_K=float(base[:,1].max()),G=receipt['actual_G']),
                tangent_symmetric_original_replay_max=check,optimum_ratio=float(best.x[q]),trust=options.trust,
                selected_trust_radius=float(chosen.x[-1]),selected_predicted_ratio=float(chosen.x[q]),
                selected_full_physical_step_linear=metrics,rim_constrained_iterations=rim_path,original_spectrum_on_affine_state=probes,
                accepted_predictor_fraction=keep['fraction'] if keep else None,cutting_plane_iterations=history,
                scope='Local physical tangent design. Spectra from the displaced tangent field use original equations; the shoulder jets are linear predictions. A changed physical input needs nonlinear annulus, physical shoulder and native deep return.')
    if getattr(options,'spectral_linear_margin',0.):
        report['spectral_linear_margin']=options.spectral_linear_margin
        report['direct_spectral_cap']=options.spectral_cap
    return report, step*(keep['fraction'] if keep else 0.)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','columns','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--trust',type=float,default=.25)
    parser.add_argument('--metric-windows',action='store_true',help='Also vary the original 13 fixed-basis physical radial ramps.')
    parser.add_argument('--spectral-cap',type=float,help='Fix both normalized spectral budgets to this value instead of minimizing them with the seams.')
    parser.add_argument('--advance',type=float,default=.5,help='Fraction of the predicted optimal reduction used for the minimum-trust secondary LP.')
    parser.add_argument('--goal-floor',type=float,default=.9,help='Smallest secondary minimax ratio. Smaller values allow larger physical steps.')
    parser.add_argument('--s-floor',type=float,help='Optional numerical characteristic guard; default is 85 percent of the minimum in the source node/midpoint samples.')
    parser.add_argument('--darboux-rim', action='store_true',help='Minimize the full rim slope and its mixed derivative while guarding the independent R14 residual.')
    parser.add_argument('--rim-acceptance',choices=('corrected','affine'),default='corrected',
                        help='Corrected defers the independent rim error test to actual nonlinear roots. Affine additionally limits the pre-corrector predictor.')
    args=parser.parse_args()
    if not 0<args.advance<=1 or not 0<=args.goal_floor<1:
        parser.error('--advance must be in (0,1] and --goal-floor in [0,1)')
    if args.s_floor is not None and not np.isfinite(args.s_floor):
        parser.error('--s-floor must be finite')
    if args.spectral_cap is not None and not 0<args.spectral_cap<=1:
        parser.error('--spectral-cap must be in (0,1]')
    if not 0<args.trust<=1:
        parser.error('--trust must be in (0,1]')
    args.out.mkdir(parents=True,exist_ok=True)
    tang_path=args.columns/'all-node-tangents.npz'; sh_path=args.columns/'all-sampled-shape.npz'
    pack_path=args.columns/'macro-columns.npz'
    for path,expected in [(args.field,FIELD),(args.geometry,GEO),(tang_path,TANGENTS),(sh_path,ALL),(pack_path,PACK)]:
        assert digest(path)==expected,path
    g=read(args.geometry);receipt=read(args.columns/'receipt.json')
    assert receipt['field']==FIELD and receipt['true_cut']==CUT and receipt['actual_outer']==OUTER
    with np.load(args.field) as z, np.load(tang_path) as tang, np.load(sh_path) as shape, np.load(pack_path) as packet:
        H=z['Hphysical']; c=z['coefficients']; x=z['x']; y=z['y'].T; v=z['dy'].T
        assert g==specification(g['log_bernstein'],c) and metric_key(g)==METRIC==z['geometry'].item()
        assert np.array_equal(H,tang['physical_H']) and np.array_equal(x,tang['x'])
        assert receipt['actual_shoulder']==SH and receipt['actual_shoulder_physical']==PHYS and receipt['shoulder_jacobian']==SHJ
        fl.RO=Q(1,100000)
        mesh=fl.numerical([(Q(l),Q(r),list(map(Q,b))) for l,r,b in g['log_bernstein']])
        model=Annulus(mesh,H.copy(),np.zeros(len(H)),ANGLE_COUNT)
        background=install_background(model,c)
        report,step=guard_step(model,background,x,y,v,H,shape,tang,packet,receipt,args)
        dh=step[-len(H):]
        dc=step[:13] if args.metric_windows else np.zeros_like(c)
        if report['accepted_predictor_fraction'] is not None:
            target=dict(base_field_sha256=REF,base_metric=BASE,target_height_hex=[float(h).hex() for h in H+dh],
                        coefficients_hex=[float(value).hex() for value in c+dc],fixed_peak_hex='0x1.1d3c562975534p-1',
                        fixed_turn_caps_hex=[float(1.95).hex(),float(1.8).hex()],current_field=FIELD,current_metric=METRIC,
                        source_shoulder=SH,source_tangent=SHJ,source_tail=OUTER,source_macro_columns=PACK)
            write(args.out/'target.json',target)
            report.update(target_sha256=digest(args.out/'target.json'),max_physical_height_change=float(max(abs(dh))),
                          max_metric_window_change=float(max(abs(dc))))
    write(args.out/'design.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('cutting_plane_iterations','original_spectrum_on_affine_state')},allow_nan=False))


if __name__=='__main__':
    main()

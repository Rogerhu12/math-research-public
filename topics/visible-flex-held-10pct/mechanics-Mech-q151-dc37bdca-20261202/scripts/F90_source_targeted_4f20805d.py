"""Target the first F90 link, zero-amplitude endpoint and prescribed metric on the signed source rule."""
import argparse
import io
import json
import math
from pathlib import Path, PurePosixPath
import tempfile
import time
from types import SimpleNamespace
import zipfile

import numpy as np

import amplitude_feasible_source_spans_4f20805d as span
from amplitude_feasible_path_4f20805d import Frame, source_fields
from amplitude_radial_equilibrium_4f20805d import RadialRule
from contact_readback_4f20805d import Sample
from q151_ritz import NU

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent / 'parameters/F90_source_targeted_4f20805d.json'
CHARTS = (('shoulder', 1), ('shoulder', -1), ('cap', 1), ('cap', -1))
GRAM_COLUMNS = ('area_mm2', 'covariant_membrane_J', 'area_weighted_strain_frobenius_squared',
                'samples', 'one_or_more_Gram_entries_beyond_dot_roundoff')
TYPES = (np.float64, np.longdouble)
OLD_T = np.linspace(0., 1., 17)
TAIL = 1. - 2. ** -np.arange(5, 10)


def signed_member(z, root, name, digest):
    key = str(root / name)
    info = [v for v in z.infolist() if v.filename == key]
    if len(info) != 1:
        raise ValueError(f'Missing or duplicate signed ZIP member {key}')
    raw = z.read(info[0])
    if span.sha(raw) != digest:
        raise ValueError(f'Wrong signed ZIP member {key}')
    return raw


def prior_arrays(archive, parent, live_identity):
    """Pin final published identity, prefix, numeric payloads and completion, without replaying 425 samples."""
    with zipfile.ZipFile(archive) as z:
        roots = [PurePosixPath(n).parent for n in z.namelist()
                 if PurePosixPath(n).parts[-2:] == ('G5-n128', 'complete.json')]
        if len(roots) != 1 or roots[0].is_absolute() or '..' in roots[0].parts:
            raise ValueError('Prior numerical ZIP has no unique G5-n128 result')
        root = roots[0]
        docs = {name: span.verified(signed_member(z, root, name, digest), name)[0]
                for name, digest in parent['signed_json_sha256'].items()}
        ident = docs['identity.json']
        prefix = docs['prefix-000742.json']
        complete = docs['complete.json']
        expected = parent['signed_json_sha256']
        if (ident != live_identity or prefix['last_block'] != ident['all_blocks']
                or complete['terminal_prefix'] != expected['prefix-000742.json']
                or complete['identity'] != expected['identity.json'] or prefix['identity'] != complete['identity']):
            raise ValueError('Prior source, runtime, rule, signed terminal or 25-state identity changed')
        file = prefix['cumulative_npz']
        if file['name'] != 'cumulative-000742.npz' or file['sha256'] != parent['numeric_sha256']:
            raise ValueError('Prior final numeric filename or digest differs')
        raw = signed_member(z, root, file['name'], file['sha256'])
        if len(raw) != file['bytes']:
            raise ValueError('Prior final bank size differs')
        return span.checked_arrays(io.BytesIO(raw), file, span.empty(25, len(OLD_T))), complete


def gram(natural, prescribed, quadrature_weight, membrane_constant, dtype):
    """Evaluate differences of the covariant metrics on the same stored Cartesian jets."""
    p, q = (np.asarray(v, dtype=dtype) for v in natural[1:3])
    P, Q = (np.asarray(v, dtype=dtype) for v in prescribed[1:3])
    def dot(a, b):
        return np.sum(a * b, axis=-1, dtype=dtype)
    a, c, b = dot(p, p), dot(p, q), dot(q, q)
    cross = np.cross(p, q)
    jac = np.sqrt(dot(cross, cross))
    if np.any(jac <= 0):
        raise ValueError('Degenerate natural metric')
    fp, fc, fb = dot(P, P), dot(P, Q), dot(Q, Q)
    deltas = np.array([fp-a, fc-c, fb-b])
    # Conservative arithmetic-only envelope for products, summation and subtraction of fixed jets.
    eps = np.finfo(dtype).eps
    gamma = 8 * eps / (1 - 8 * eps)
    bounds = gamma * np.array([dot(abs(P), abs(P)) + dot(abs(p), abs(p)),
                               dot(abs(P), abs(Q)) + dot(abs(p), abs(q)),
                               dot(abs(Q), abs(Q)) + dot(abs(q), abs(q))])
    t11 = np.sqrt(b) / jac
    t21 = -c / (np.sqrt(b) * jac)
    t22 = 1 / np.sqrt(b)
    u, v, w = deltas / 2
    e = (t11*t11*u + 2*t11*t21*v + t21*t21*w, t22*(t11*v + t21*w), t22*t22*w)
    frob2 = e[0]**2 + 2*e[1]**2 + e[2]**2
    nu = dtype(NU)
    density = (1-nu)*frob2 + nu*(e[0]+e[2])**2
    weight = jac * np.asarray(quadrature_weight, dtype=dtype)
    energy = dtype(membrane_constant) / 1000 * np.sum(weight*density, dtype=dtype)
    sums = [weight.sum(dtype=dtype), energy, np.sum(weight*frob2, dtype=dtype),
            jac.size, np.count_nonzero(np.any(abs(deltas) > bounds, axis=0))]
    maxima = [*(np.max(abs(x)) for x in deltas), *(np.max(abs(x)) for x in e)]
    return np.asarray(sums, dtype=float), np.asarray(maxima, dtype=float)


def empty(nt):
    return {'first_J': np.zeros((nt, 4)), 'L_J': np.zeros(1), 'zero_components_J': np.zeros(2),
            'gram_sums': np.zeros((4, 2, len(GRAM_COLUMNS))), 'gram_max': np.zeros((4, 2, 6)),
            'minimum_area_ratio': np.full(2, np.inf), 'minimum_radial_mm': np.full(2, np.inf)}


def combine(a, b):
    for k in a:
        if k.startswith('minimum_'):
            np.minimum(a[k], b[k], out=a[k])
        elif k == 'gram_max':
            np.maximum(a[k], b[k], out=a[k])
        else:
            a[k] += b[k]


def block(shell, geom, xs, rule, desc, ts, read_zero):
    chart, side, i, j = desc
    q, w, u, wu = rule.integration(chart, side)
    view = Sample(shell, chart, side, q[i:j], u)
    natural = view.field.grid.y0
    F = np.asarray(geom.jets(chart, q[i:j], u, alpha=np.pi/2, side=side))*shell.scale*150/geom.height
    weight = w[i:j, None]*wu[None, :]
    ans = empty(len(ts))
    frame = Frame(view, shell, weight)
    sign = -side if chart == 'shoulder' else side
    first = frame.segment(frame.field(F), frame.field(view.field.jets(xs[0])), ts, sign)
    ans['first_J'] = first[0]
    ans['L_J'][0] = first[1]
    ans['minimum_area_ratio'][0] = np.sqrt(first[2].min())
    ans['minimum_radial_mm'][0] = first[3].min()
    if read_zero:
        zero = frame.field(view.field.jets(xs[-1]))
        val, _, area, rad = frame.segment(zero, zero, np.array([0., 1.]), sign)
        ans['zero_components_J'] = val[0, :2]
        ans['minimum_area_ratio'][1] = np.sqrt(area.min())
        ans['minimum_radial_mm'][1] = rad.min()
    else:
        # No duplicate zero-endpoint quadrature on the previous rule. Only slot zero is reported.
        ans['minimum_area_ratio'][1] = ans['minimum_area_ratio'][0]
        ans['minimum_radial_mm'][1] = ans['minimum_radial_mm'][0]
    c = CHARTS.index((chart, side))
    for k, dtype in enumerate(TYPES):
        ans['gram_sums'][c,k], ans['gram_max'][c,k] = gram(natural, F, weight, shell.Cm, dtype)
    return ans


def shape_checked(src, shapes):
    if set(src) != set(shapes):
        raise ValueError('Invalid targeted accumulator keys')
    values = {k: np.asarray(src[k]) for k in shapes}
    if any(a.shape != shapes[k].shape or a.dtype != np.float64 or not np.isfinite(a).all()
           for k, a in values.items()):
        raise ValueError('Invalid targeted accumulator shape, type or value')
    if min(values['minimum_area_ratio']) <= 0 or min(values['L_J']) < 0:
        raise ValueError('Invalid area or derivative bound')
    return values


def restore_groups(archive, folder, identity):
    if archive is None:
        return
    with zipfile.ZipFile(archive) as z:
        roots = [PurePosixPath(n).parent for n in z.namelist()
                 if PurePosixPath(n).parts[-2:] == (folder.name, 'identity.json')]
        if not roots:
            return
        if len(roots) != 1 or roots[0].is_absolute() or '..' in roots[0].parts:
            raise ValueError('Duplicate or unsafe targeted progress root')
        root = roots[0]
        signed_member(z, root, 'identity.json', identity)
        seen = set()
        for item in z.infolist():
            path = PurePosixPath(item.filename)
            if path.parent != root or not path.name.startswith('group-') or path.suffix != '.receipt':
                continue
            name = path.name
            middle = name.removeprefix('group-').removesuffix('.receipt')
            if not (len(middle) == 6 and middle.isdigit()) or name in seen:
                raise ValueError('Invalid or repeated targeted group')
            seen.add(name)
            raw = z.read(item)
            payload, _ = span.verified(raw, name)
            if payload['identity'] != identity or payload['last'] != int(middle):
                raise ValueError('Targeted group identity changed')
            bank = 'group-' + middle + '.npz'
            numeric = signed_member(z, root, bank, payload['numeric_sha256'])
            span.immutable(folder/bank, numeric)
            span.immutable(folder/name, raw)


def integrate_groups(folder, identity, desc, ts, evaluate, deadline):
    shape = empty(len(ts))
    total = empty(len(ts))
    parent = None
    ends = list(range(8, len(desc), 8)) + [len(desc)]
    known = {p.name for p in folder.glob('group-*.receipt')}
    valid = {f'group-{end:06}.receipt' for end in ends}
    if not known <= valid:
        raise ValueError('Unexpected targeted group receipt')
    first = 0
    for n, end in enumerate(ends):
        path = folder/f'group-{end:06}.receipt'
        bank = path.with_suffix('.npz')
        if path.exists():
            row, digest = span.receipt(path)
            if (row['identity'], row['first'], row['last'], row['parent']) != (identity, first+1, end, parent):
                raise ValueError('Broken targeted group chain')
            span.verify_file(bank, row['numeric_sha256'])
            with np.load(bank, allow_pickle=False) as src:
                chunk = shape_checked(src, shape)
        else:
            if any(f'group-{v:06}.receipt' in known for v in ends[n+1:]):
                raise ValueError('Targeted archive has a gap in its committed prefix')
            if deadline and time.monotonic() >= deadline:
                return total, first, parent
            chunk = empty(len(ts))
            for location in desc[first:end]:
                combine(chunk, shape_checked(evaluate(location), shape))
            buffer = io.BytesIO()
            np.savez_compressed(buffer, **chunk)
            numeric = span.immutable(bank, buffer.getvalue())
            digest = span.publish(path, dict(identity=identity, first=first+1, last=end, parent=parent,
                                              numeric_sha256=numeric))
        combine(total, chunk)
        parent = digest
        first = end
    return total, first, parent


def bounds(ts, values, L):
    dt = np.diff(ts)
    if ts[0] != 0. or ts[-1] != 1. or np.any(dt <= 0):
        raise ValueError('The Lipschitz certificate needs ordered full-link endpoints')
    energy = values[:, :2].sum(axis=1)
    deriv = values[:, 2:].sum(axis=1)
    if np.any(np.abs(np.diff(deriv)) > L*dt + 1e-12):
        raise ValueError('First-link sampled derivatives violate their full-link bound')
    upper = (deriv[:-1] + deriv[1:] + L*dt)/2
    lower = (deriv[:-1] + deriv[1:] - L*dt)/2
    envelope = np.maximum(energy[:-1], energy[1:]) + np.where((upper <= 0) | (lower >= 0), 0., L*dt**2/8)
    return dict(cells=len(dt), certified_nonincreasing=int(np.sum(upper<=0)),
                unresolved=[[float(ts[i]),float(ts[i+1])] for i in np.flatnonzero(upper>0)],
                derivative_upper_J=upper.tolist(), sampled_derivative_J=deriv.tolist(),
                energy_upper_J=envelope.tolist(), upper_max_J=float(envelope.max()),
                tail_upper_max_derivative_J=float(upper[ts[:-1]>=15/16].max()))


def difference(coarse, fine):
    c, f = float(coarse), float(fine)
    delta = abs(c-f)
    return dict(coarse=c, fine=f, absolute_difference=delta, relative_to_abs_fine=delta/abs(f) if f else None,
                passes_two_percent=(delta/abs(f) <= .02) if f else None)


def grams(total):
    rows = []
    for j, (chart, side) in enumerate(CHARTS):
        for k, dtype in enumerate(TYPES):
            s = total['gram_sums'][j,k]
            if min(s[0], s[3]) <= 0:
                raise ValueError('Incomplete quadrature chart')
            rows.append(dict(chart=chart, side=side, precision=np.dtype(dtype).name,
                             mantissa=int(np.finfo(dtype).nmant), **dict(zip(GRAM_COLUMNS,s.tolist(),strict=True)),
                             rms_strain_frobenius=float(np.sqrt(s[2]/s[0])),
                             max_abs_covariant_metric_delta=total['gram_max'][j,k,:3].tolist(),
                             max_abs_orthonormal_strain=total['gram_max'][j,k,3:].tolist()))
    return dict(charts=rows, double_covariant_membrane_J=float(total['gram_sums'][:,0,1].sum()),
                extended_covariant_membrane_J=float(total['gram_sums'][:,1,1].sum()),
                extended_precision_available=bool(np.finfo(np.longdouble).nmant > np.finfo(np.float64).nmant))


def level_result(total, ts, nt, prior, accepted, direct, signed, identity, last, parent):
    all_t = np.unique(np.r_[OLD_T, TAIL])
    anchors = {}
    if nt == 128:
        prof = np.empty((len(all_t), 4))
        prof[np.searchsorted(all_t, OLD_T)] = prior['sum'][0]
        mask = (ts > 0) & (ts < 1)
        prof[np.searchsorted(all_t, ts[mask])] = total['first_J'][mask]
        zero = prior['sum'][-1,-1,:2]
        for i,j in ((0,0),(-1,-1)):
            anchors[str(OLD_T[i])] = np.abs(total['first_J'][j]-prior['sum'][0,i]).tolist()
        anchors['L_J'] = abs(float(total['L_J'][0]-prior['L'][0]))
        limits = 256*np.finfo(float).eps
        if (np.max(np.abs(total['first_J'][[0,-1]]-prior['sum'][0,[0,-1]])) > limits
                or anchors['L_J'] > limits):
            raise ValueError('Replayed first-link anchors or bound differ from signed prior')
        # Both endpoint-pair bounds cover [0,1]. Retain the larger before testing dyadic subcells.
        L = max(float(total['L_J'][0]), float(prior['L'][0]))
    else:
        if not np.array_equal(ts, all_t):
            raise ValueError('Angular comparison times differ')
        prof = total['first_J']
        zero = total['zero_components_J']
        L = float(total['L_J'][0])
    temporal = bounds(all_t, prof, L)
    start = float(prof[0,:2].sum())
    roundoff = 128*np.finfo(float).eps*max(abs(temporal['upper_max_J']),abs(accepted))
    count = 2 if nt==256 else 1
    return dict(identity_sha256=identity, terminal_group_sha256=parent, blocks=last, nt=nt,
                t=all_t.tolist(), first_link_columns=list(span.COLUMNS), first_link_values_J=prof.tolist(),
                complete_source_rule_reused=signed, first_link_absolute_second_derivative_bound_J=L,
                zero_components_J=zero.tolist(), zero_components_source='prior G5-n128' if nt==128 else 'targeted G5-n256',
                temporal=temporal, angular_all_other_links_checked=False,
                prescribed_reference=dict(accepted_total_J=accepted, raw_sampled_start_J=start,
                     start_minus_reference_J=start-accepted, analytic_prescribed_membrane_J=0.,
                     sampled_Frame_membrane_J=float(prof[0,0]), sampled_bending_J=float(prof[0,1]),
                     original_direct_90_components_J=direct, finite_rule_minus_original_direct_components_J=
                         (prof[0,:2]-direct).tolist(), direct_total_minus_accepted_J=sum(direct)-accepted,
                     coordinate_arithmetic_scope='Stored Cartesian jets are fixed in both precisions.',
                     finite_rule_upper_minus_reference_J=temporal['upper_max_J']-accepted,
                     floating_allowance_J=roundoff, finite_rule_first_link_under_reference=
                         bool(temporal['upper_max_J']<=accepted+roundoff)),
                prior_anchor_absolute_differences=anchors, gram_diagnostic=grams(total),
                geometric_minimum_order=['first link','zero endpoint'][:count],
                minimum_area_ratio=total['minimum_area_ratio'][:count].tolist(),
                minimum_radial_mm=total['minimum_radial_mm'][:count].tolist())


def compare_levels(lo, hi, old_complete):
    if lo['t'] != hi['t']:
        raise ValueError('Mismatched targeted time grid')
    left = np.asarray(lo['first_link_values_J'])
    right = np.asarray(hi['first_link_values_J'])
    groups = {}
    for col, a, b in zip((*span.COLUMNS,'total_J','total_derivative_J'),
                          (*left.T,left[:,:2].sum(1),left[:,2:].sum(1)),
                          (*right.T,right[:,:2].sum(1),right[:,2:].sum(1)), strict=True):
        groups[col] = [difference(v,w) for v,w in zip(a,b,strict=True)]
    c0, f0 = lo['zero_components_J'], hi['zero_components_J']
    prior_t16 = old_complete['summary']['temporal'][-1]
    if prior_t16['subdivisions'] != 16 or prior_t16['interval_count'] != 400:
        raise ValueError('Unexpected old full-path time result')
    return dict(t=lo['t'], nt128_to_256_first_link=groups,
                zero_endpoint={k:difference(v,w) for k,v,w in zip(('membrane_J','bending_J','total_J'),
                                                                   (*c0,sum(c0)),(*f0,sum(f0)),strict=True)},
                old_nt128_all_links_frozen=dict(cells=400,certified=prior_t16['intervals_certified_nonincreasing_on_quadrature']),
                new_nt128_first_link=lo['temporal']['certified_nonincreasing'],
                new_nt256_first_link=hi['temporal']['certified_nonincreasing'],
                source_radial_near_zero_membrane_gate_passed=False, whole_path_nt256_tested=False,
                constrained_Emin_obtained=False, whole_physical_case_converged=False)


def self_test():
    from amplitude_feasible_path_4f20805d import self_test as check_frame
    check_frame()
    ts = np.unique(np.r_[OLD_T,TAIL])
    v = np.zeros((len(ts),4))
    v[:,0] = 2-ts+.2*ts**2
    v[:,2] = -1+.4*ts
    test = bounds(ts,v,.4)
    assert test['certified_nonincreasing']==len(ts)-1 and test['upper_max_J']==2
    jets = np.zeros((6,1,1,3))
    jets[1,0,0,0] = jets[2,0,0,1] = 1.
    for dtype in TYPES:
        s, m = gram(jets,jets,np.ones((1,1)),1.,dtype)
        assert np.array_equal(s, [1,0,0,1,0]) and not m.any()
        stretched = jets.copy()
        stretched[1]*=1.25
        s, m = gram(jets,stretched,np.ones((1,1)),1.,dtype)
        assert abs(s[1]-(.28125**2/1000))<1e-18 and s[4]==1
    assert difference(0,0)['relative_to_abs_fine'] is None
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'focus-128'
        f.mkdir()
        ident=span.publish(f/'identity.json',{'manufactured':True})
        calls=[]
        def evaluate(d):
            calls.append(d)
            a=empty(2)
            for item in a.values():
                item.fill(d+1)
            return a
        desc=list(range(11))
        partial, last, _ = integrate_groups(f,ident,desc[:8],np.array([0.,1.]),evaluate,None)
        assert last==8 and partial['first_J'][0,0]==36
        result, last, _ = integrate_groups(f,ident,desc,np.array([0.,1.]),evaluate,None)
        assert calls==desc and last==11 and result['first_J'][0,0]==66
        archive=Path(tmp)/'groups.zip'
        with zipfile.ZipFile(archive,'w') as z:
            for file in f.iterdir():
                z.write(file,'worker/'+f.name+'/'+file.name)
        new=Path(tmp)/'retry'/f.name
        new.mkdir(parents=True)
        span.publish(new/'identity.json',{'manufactured':True})
        restore_groups(archive,new,ident)
        result, last, _ = integrate_groups(new,ident,desc,np.array([0.,1.]),evaluate,None)
        assert calls==desc and last==11 and result['first_J'][0,0]==66
    print('First-link bound, Gram arithmetic and restored targeted groups passed.', flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=HERE.parent)
    p.add_argument('--plan',type=Path,default=PLAN)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--archive',type=Path,help='Original H150 h=.6 signed equilibrium archive')
    p.add_argument('--prior-quadrature-archive',type=Path,help='Completed G5-n128 quadrature ZIP')
    group=p.add_mutually_exclusive_group()
    group.add_argument('--resume-archive',type=Path,help='Previous targeted partial ZIP')
    group.add_argument('--resume-artifact-id',type=int)
    p.add_argument('--resume-archive-sha256')
    p.add_argument('--minutes',type=float,default=0.)
    p.add_argument('--self-test',action='store_true')
    args=p.parse_args()
    if args.self_test:
        self_test()
        return
    if args.cache is None or args.grid_dir is None or args.out is None or not math.isfinite(args.minutes) or args.minutes<0:
        p.error('Provide cache, native grid, output and a finite nonnegative time budget')
    self_test()
    task=json.loads(args.plan.read_bytes())
    if task['schema']!='q151-F90-targeted-source-plan-v1':
        raise ValueError('Unknown targeted plan')
    span.verify_file(Path(__file__),task['worker_sha256'])
    span.verify_file(Path(span.__file__),task['source_span_reader_sha256'])
    previous=args.base/task['original_plan']
    span.verify_file(previous,task['original_plan_sha256'])
    plan=json.loads(previous.read_bytes())
    for name,h in plan['pinned_files'].items():
        span.verify_file(args.base/name,h)
    for name,h in plan['material_files'].items():
        span.verify_file(args.cache/name,h)
    direct_path=args.base/task['accepted_direct_90']['file']
    span.verify_file(direct_path,task['accepted_direct_90']['sha256'])
    direct_rows=[v for v in json.loads(direct_path.read_bytes()) if v['alpha_deg']==90.]
    if len(direct_rows)!=1:
        raise ValueError('Original direct 90 degree component record is not unique')
    direct=[direct_rows[0][key]/1000 for key in ('Um_Nmm','Ub_Nmm')]
    parent=task['prior_quadrature']
    args.out.mkdir(parents=True,exist_ok=True)
    # Restore authenticated parent banks before making any new source-span measurements.
    with tempfile.TemporaryDirectory(prefix='q151-F90-targeted-') as tmp:
        scratch=Path(tmp)
        prior_request=SimpleNamespace(base=args.base,resume_archive=args.prior_quadrature_archive,
                      resume_artifact_id=None if args.prior_quadrature_archive else parent['artifact_id'],
                      resume_archive_sha256=parent['archive_sha256'])
        oldzip=span.resume_zip(prior_request,scratch)
        resume=span.resume_zip(args,scratch)
        shell,geom,xs,detail=source_fields(args,scratch)
        deadline=time.monotonic()+60*args.minutes if args.minutes else None
        old_rule=RadialRule(geom,5,128,32)
        old_desc=span.blocks(old_rule,plan['max_points_per_block'])
        source_plan_arg=SimpleNamespace(plan=previous)
        live=span.source_identity(source_plan_arg,plan,detail,xs,geom,old_rule,old_desc,OLD_T,'G5-n128')
        prior, complete=prior_arrays(oldzip,parent,live)
        result={}
        for nt in (128,256):
            folder=args.out/f'F90-targeted-G5-n{nt}'
            folder.mkdir(parents=True,exist_ok=True)
            rule=old_rule if nt==128 else RadialRule(geom,5,nt,32)
            desc=old_desc if nt==128 else span.blocks(rule,plan['max_points_per_block'])
            ts=np.unique(np.r_[([0.,1.] if nt==128 else OLD_T),TAIL])
            contract=dict(schema='q151-F90-targeted-first-link-v1',runtime=live['common']['runtime'],
                previous_identity=parent['signed_json_sha256']['identity.json'],previous_bank=parent['numeric_sha256'],
                previous_common=live['common_sha256'],monitored_x_sha256=[detail['states'][i]['x_sha256'] for i in (0,24)],
                plan_sha256=span.sha(args.plan.read_bytes()),worker_sha256=task['worker_sha256'],
                rule=rule.meta,descriptor_sha256=span.sha(span.canonical(desc)),blocks=len(desc),t=ts.tolist(),
                seal_every_blocks=8,gram_columns=list(GRAM_COLUMNS),mantissa=[int(np.finfo(k).nmant) for k in TYPES])
            with span.writer(folder):
                identity=span.publish(folder/'identity.json',contract)
                restore_groups(resume,folder,identity)
                total,last,terminal=integrate_groups(folder,identity,desc,ts,
                    lambda d:block(shell,geom,xs,rule,d,ts,nt==256),deadline)
                if last<len(desc):
                    span.publish(args.out/f'F90_targeted_partial_n{nt}_{last:06}.json',
                                 dict(rule_nt=nt,complete=False,last_block=last,blocks=len(desc),terminal=terminal,
                                      identity_sha256=identity,complete_prior_levels=list(result)))
                    return
                result[nt]=level_result(total,ts,nt,prior,live['common']['F90_J'],direct,
                                        parent['signed_json_sha256']['complete.json'],identity,last,terminal)
                span.publish(folder/'complete.json',result[nt])
        span.publish(args.out/'F90_targeted_comparison_4f20805d.json',compare_levels(result[128],result[256],complete))
        print('Targeted first link, angular endpoints and covariant metric audited.',flush=True)


if __name__=='__main__':
    main()

"""Conditional H060 F27 -> F51 geometry and natural border for the signed 80-degree field.

Call register() inside the already authenticated 4197-frame construction. This module
does not start a solver. Material forces at the nonzero field have a separate owner.
"""
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from types import MethodType
from zipfile import ZipFile

import numpy as np

BASE = Path(__file__).resolve().parents[1]
SCHEMA = 'q151-h060-fixed-free80-conditional-f51-geometry-v1'
RULE = 'g5t4096'
J = np.arange(4131, 4155)
I = np.r_[np.arange(4131), np.arange(4155, 4227)]
ANGLES = tuple(3.75 + 7.5*j for j in range(24))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def signed(ref):
    check(isinstance(ref, list) and len(ref) == 2, 'Missing signed input')
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and sha(path) == ref[1], 'Different signed input ' + str(ref[0]))
    return json.loads(path.read_bytes())


def encoded(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save_record(path, value):
    data = encoded(value)
    check(len(data) < 100000, 'Registration exceeds small JSON limit')
    with NamedTemporaryFile(dir=path.parent,delete=False) as tmp:
        tmp.write(data)
    Path(tmp.name).replace(path)


def zip_member(z, ref):
    name = ref['member']
    info = z.getinfo(name)
    check(info.file_size == ref['bytes'] < 200000, 'Different 4197 evidence member size')
    data = z.read(info)
    check(sha256(data).hexdigest() == ref['sha256'], 'Different 4197 evidence member ' + name)
    return data


def common_source(plan_ref, archive_path):
    """Require the actual stationary primary and complete original G5 response before any F51 work."""
    from contact_F15_30deg_fine_4f20805d import raw
    p = signed(plan_ref)
    check(p['schema'] == SCHEMA and p['entry'] == [str(Path(__file__).resolve().relative_to(BASE)),
          sha(__file__)], 'Different F51 registration implementation')
    arc = p['archive']
    check(isinstance(arc, dict) and p['completed_4197_receipt'] and p['completed_reader_request'],
          'The current 4197 ZIP and its complete same-field G5 readback are required')
    r, request = signed(p['completed_4197_receipt']), signed(p['completed_reader_request'])
    accepted = signed(p['accepted_447'])['current']
    base = signed(p['comparison_4185'])
    native = signed(p['old_geometry_plan'])
    original = signed(p['registered_4197_frame'])
    check(p['accepted_447'][1] == '6baa76d7aa137119587c8e10de71e432ef415aae3743cb28d57f9fc5ad6056be'
          and p['comparison_4185'][1] == 'fb551faa6aa98425ae04f16f264f2333a25982dc871448e5c21ad89a68cbd249'
          and p['old_geometry_plan'][1] == 'c342725400783daa0c22925e511172ed41be627b42f533f8e92ad9abaf355d37'
          and p['registered_4197_frame'][1] == '94ad9224dcb63555bb4fc69751c710f08a21fb03914d2dbdcf2253b7436c9c03',
          'Different original state, geometry or common-source baseline')
    for ref in p['implementations']:
        check(sha(BASE/ref[0]) == ref[1], 'Different registered implementation ' + ref[0])
    producer = r['producer']
    check(r['verified_archive_read'] is True and r['archive'] == request['archive'] == arc
          and r['signed_447'] == p['accepted_447'] and accepted == r['accepted'] and accepted['step'] == 1
          and [producer['entry'], producer['request'], producer['job']] ==
          [request['producer'], request['producer_request'], request['producer_job']]
          and (producer['source_commit'], producer['run_id']) == (arc['source_commit'], arc['run_id'])
          and arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-'+str(producer['run_attempt'])+'-'+producer['case'],
          'Different completed physical execution or accepted 4197 field')
    verified = r['verified_primary']
    primary = verified['receipt']
    x, d = accepted['x'], accepted['d']
    check(primary['original_primary_check_passed'] is True and primary['new_8192_material_tiles'] == 0
          and primary['origin'] == producer and primary['current'] == [x,d,accepted['g']]
          and primary['raw_projected'] == accepted['projected_total'] and primary['primary_source'] == 'g5t8192'
          and primary['orthogonal_residual'] == accepted['field']['projected_inf'] <= 2e-5
          and accepted['field']['proper_pose'] and accepted['field']['constraint_residual'] < 1e-7,
          'Different original 8192 primary replay')
    current = r['current_sources'][RULE]
    obs, cursor = current['observed'], r['cursors'][RULE]
    ident = primary['identity']
    frame = base['physical_frame']
    check(cursor['done'] == cursor['total'] == 4436 and
          all(ident[k] == frame[k] for k in ('A','W','H0')) and
          ident['operator'] == base['physical_owner'] and
          (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule']) == (x,d,ident['operator'],RULE)
          and np.isfinite([obs['projected_inf'],obs['constraint_residual']]).all() and obs['projected_inf'] >= 0
          and current['stationary'] == bool(obs['proper_pose'] and obs['constraint_residual'] < 1e-7
                                            and obs['projected_inf'] <= 2e-5),
          'Incomplete G5 response, wrong owner or inconsistent residual')
    pack = Path(archive_path)
    check(pack.stat().st_size == arc['archive_bytes'] and sha(pack) == arc['archive_sha256'], 'Different 4197 ZIP')
    with ZipFile(pack) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate physical member')
        check(json.loads(zip_member(z,verified['source'])) == primary, 'Different primary proof in ZIP')
        source = json.loads(zip_member(z,current['source']))['source_results'][RULE]
        check(source['observed'] == obs and source['stationary'] == current['stationary'] and
              source['checkpoint_sha256'] == cursor['member']['sha256'], 'Different current G5 source in ZIP')
        with np.load(BytesIO(zip_member(z,cursor['member'])),allow_pickle=False) as f:
            m = json.loads(f['metadata'].item())
            require_id = dict(root=ident, accepted=x, check=RULE)
            check(m['done'] == 4436 and m['identity'] == cursor['identity'] and
                  m['identity']['group'] == require_id and m['identity']['schedule_length'] == 4436 and
                  m['payload'] == cursor['payload'] and f['G'].shape == (1,4203) and raw(f['G']) == m['payload']['G'],
                  'Different completed old shell-gradient accumulator')
        with np.load(BytesIO(zip_member(z,dict(member='source434/accepted.npz',**accepted['member']))),
                     allow_pickle=False) as f:
            meta = json.loads(f['metadata'].item())
            check(raw(f['x']) == x and raw(f['d']) == d and raw(f['gradient']) == accepted['g'] and
                  meta['field'] == accepted['field'] and meta['identity'] == ident and meta['step'] == 1,
                  'Different signed accepted field')
    peaks = obs['quadrature_strain_extrema']
    values = (peaks['middle_min'],peaks['middle_max'])
    check(np.isfinite(values).all() and values[0] <= values[1], 'Invalid middle-surface extrema')
    fine = max(map(abs,values))
    coarse = base['common_source_4185_to_4197']['middle_max_abs_strain']['retained']
    check(fine > 0 and coarse == 0.0031234546695618997, 'Undefined original relative comparison')
    relative = abs(fine-coarse)/fine
    check(relative > .02, 'The actual common G5 middle peak does not trigger F51')
    evidence = dict(archive=arc, readback=p['completed_4197_receipt'], cursor=cursor['member'],
                    actual=obs['projected_inf'], current_g5_stationary=current['stationary'],
                    original_primary=verified['source'], accepted=[x,d], accepted_g=accepted['g'],
                    coarse_4185=coarse, current_4197=fine, relative_to_4197=relative,
                    common_source=RULE, quantity='middle_max_abs_strain')
    return evidence, native, original['members']['reference/frame.json'], frame

def checkpoint(path, owner, calculate):
    """Restore only an exact source-owned array bundle; commit each finished column atomically."""
    from contact_F15_30deg_fine_4f20805d import raw
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        with np.load(path, allow_pickle=False) as z:
            meta = json.loads(z['metadata'].item())
            check(meta['owner'] == owner and set(z.files) == {'metadata',*meta['payload']},
                  'Different registered column ' + path.name)
            values = {k:z[k] for k in meta['payload']}
            check(all(raw(v) == meta['payload'][k] for k,v in values.items()), 'Changed column payload')
    else:
        values = calculate()
        meta = dict(owner=owner,payload={k:raw(v) for k,v in values.items()})
        with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            temp = Path(tmp.name)
            try:
                np.savez_compressed(tmp, metadata=encoded(meta).decode(), **values)
                tmp.flush()
            except BaseException:
                temp.unlink(missing_ok=True)
                raise
        temp.replace(path)
    return values, dict(file=path.name,bytes=path.stat().st_size,sha256=sha(path),payload=meta['payload'])


def signed_old_geometry(old, foot, cache, geometry_plan, capture_path, frame_path, expected_frame, frame):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
    from q151_geometry import Q151Geometry
    capture_path, frame_path = Path(capture_path), Path(frame_path)
    check(sha(capture_path) == geometry_plan['geometry_capture']['capture_sha256'] and
          sha(frame_path) == expected_frame, 'Different signed native geometry or pressure frame')
    cap = json.loads(capture_path.read_bytes())
    fr = json.loads(frame_path.read_bytes())
    check(old.K == 24 and old.M == 28 and old.h == .6 and old.basis.size == 4104 and
          old.size == 4131 and len(old.basis.extra) == 27 and cap['enrichment_order'] == old.enrichment and
          old.enrichment[15:] == ['phase_'+format(deg,'g') for deg in np.arange(7.5,180.,15.)] and
          tuple(old.angles) == tuple(np.arange(7.5,180.,7.5)) and foot.size == 72 and
          len(foot.patches) == 4 and foot.patches == fr['owner']['patches'] and
          fr['owner']['reference_plan'] == geometry_plan['reference_columns'] and
          fr['owner']['direct_native_coefficients'] == cap['owner']['phase']['native_coefficients'] and
          all(fr['checks']['joint_'+k+'_sha256'] == frame[k] for k in ('A','W','H0')),
          'Different retained H060 K24/M28/F27 geometry, frame or footprint order')
    for i, label in enumerate(old.enrichment):
        for key, value in [('extra_'+str(i),old.basis.extra[i]),('triangle_'+label,old.enrichment_coeff[label])]:
            spec = cap['arrays'][key]
            check(raw(value) == spec['raw_sha256'] and list(value.shape) == spec['shape'] and
                  value.dtype.str == spec['dtype'], 'Different signed geometric column ' + key)
    for name in ('weights','registration_weights','rings','natural_observables'):
        check(raw(getattr(old,name)) == cap['arrays'][name]['raw_sha256'], 'Different source ' + name)
    for name, expected in cap['owner']['coordinates'].items():
        check(raw(getattr(old.grid,name)) == expected, 'Different native grid ' + name)
    material = cap['owner']['source_geometry']
    for name, expected in material.items():
        check(sha(Path(cache)/name) == expected, 'Different physical geometry ' + name)
    check(type(old._geom.source) is Q151Geometry, 'Different physical geometry implementation')
    return TiledGeometry(Q151Geometry.from_cache(cache)), cap


def append_geometry(old, geom, owner, folder, guard):
    from contact_F15_append_direct_midphases_4f20805d import native_delta, physical_delta
    from contact_common_phase_carrier_fields_4f20805d import shared_shell
    from q151_ritz import forms
    fine = shared_shell(old)
    weights = old.weights/old.area
    def inner(a,b):
        return sum(np.einsum('ruc,ruc,ru->',p,q,weights) for p,q in zip(a,b))
    records = []
    prefix = owner
    for j, deg in enumerate(ANGLES):
        guard()
        label = 'phase_'+format(deg,'g')
        check(label not in fine.enrichment, 'Repeated phase ' + label)
        def calculate():
            direct = native_delta(fine,geom,deg)
            v = direct.copy()
            initial = float(np.sqrt(inner(v,v)))
            coeff = np.zeros(len(fine.basis.extra))
            for _ in range(2):
                for i, prior in enumerate(fine.basis.extra):
                    proj = inner(v,prior)
                    coeff[i] += proj
                    v -= proj*prior
            norm = float(np.sqrt(inner(v,v)))
            check(norm > 1e-11*max(1.,initial), 'Unresolved direct native phase ' + label)
            return dict(extra=v/norm, triangle=np.r_[coeff,norm], source_norm=np.array([initial]))
        cols, ref = checkpoint(folder/('geometry_%02d.npz'%j),
                               dict(parent=prefix,kind='native_direct_phase',label=label),calculate)
        v, co = cols['extra'], cols['triangle']
        check(v.shape == old.basis.extra[0].shape and co.shape == (28+j,) and
              co[-1] > 1e-11*max(1.,cols['source_norm'].item()), 'Different native phase geometry')
        fine.basis.extra.append(v)
        fine.enrichment.append(label)
        fine.enrichment_coeff[label] = co
        records.append(ref)
        prefix = ref['sha256']
    fine.size = fine.basis.size + len(fine.basis.extra)
    fine.s.size = fine.size+2
    fine.angles = tuple(sorted(set(old.angles)|set(ANGLES)))
    fine._geom = geom

    def arbitrary(current,chart,q,u,side):
        field = copy(old.sample(chart,q,u,side))
        field.basis = copy(field.basis)
        field.basis.extra = list(field.basis.extra)
        natural = np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))
        natural *= current.scale*150/geom.height
        for deg in ANGLES:
            co = current.enrichment_coeff['phase_'+format(deg,'g')]
            delta = physical_delta(current,geom,chart,q,u,side,deg,natural)
            for i, col in enumerate(field.basis.extra):
                delta -= co[i]*col
            field.basis.extra.append(delta/co[-1])
        field.size = current.size
        return field
    fine.sample = MethodType(arbitrary,fine)
    g = fine.grid
    jac = forms(g.yr)[3]
    rev_weight = jac*g.w[:,None]*(2*np.pi/g.nt)
    pose = fine.pose_rows(rev_weight,g.yr[0])
    fine.gauge = np.column_stack((old.gauge,pose[:,old.size:]))
    er = np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    out = []
    for trig in (np.cos,np.sin):
        f = np.zeros_like(g.y0[0])
        f[fine.rings] = er*(2*trig(2*g.u)/(len(fine.rings)*len(g.u)))[:,None]
        out.append(fine.position_adjoint(f))
    fine.observables = np.column_stack((old.observables,np.asarray(out)[:,old.size:]))
    return fine, records

def complete_frame(shell, old_A, old_W, old_H, owner, folder, guard):
    from scipy.linalg import cho_factor, cho_solve, eigh, lstsq
    from contact_F15_30deg_fine_4f20805d import raw
    from q151_ritz import D
    zero = np.zeros(4227)
    action = shell.hessian_action(zero)
    border = np.empty((4227,24))
    records = []
    for j, physical_index in enumerate(J):
        guard()
        def calculate():
            unit = np.zeros_like(zero)
            unit[physical_index] = 1.
            return dict(column=action(unit))
        item, ref = checkpoint(folder/('natural_%02d.npz'%j),
                               dict(parent=owner,kind='natural_H0_unit',row=int(physical_index)),calculate)
        column = item['column']
        check(column.shape == (4227,) and np.isfinite(column).all(), 'Invalid natural border action')
        border[:,j] = column
        records.append(ref)
    H = np.empty((4227,4227),dtype=old_H.dtype)
    H[np.ix_(I,I)] = old_H
    H[np.ix_(I,J)] = border[I]
    H[np.ix_(J,I)] = border[I].T
    block = border[J]
    H[np.ix_(J,J)] = (block+block.T)/2
    measured = shell.frame(((shell.grid.d <= .1*D) & (shell.grid.side == 1))[:,None])
    norms = np.linalg.norm(old_A,axis=1)
    old_error = float(max(np.linalg.norm(measured[:,I]-old_A,axis=1)/norms))
    check(measured.shape == (6,4227) and old_error < 2e-10 and not np.any(measured[:,4155:]),
          'Changed original upper pose rows or compact supports')
    A = measured.copy()
    A[:,I] = old_A
    oldw = np.zeros((4227,4197),dtype=old_W.dtype)
    oldw[I] = old_W

    def new_modes():
        guard()
        lift,_,rank,_ = lstsq(old_A/norms[:,None], A[:,J]/norms[:,None], lapack_driver='gelsy')
        check(rank == 6, 'Lost a registered upper pose constraint')
        columns = np.zeros((4227,24))
        columns[I] = -lift
        columns[J] = np.eye(24)
        G = oldw.T@(H@oldw)
        G = (G+G.T)/2
        cross = oldw.T@(H@columns)
        try:
            projection = cho_solve(cho_factor(G,check_finite=False),cross,check_finite=False)
        except np.linalg.LinAlgError:
            val,V = eigh(G)
            floor = max(1e-10,1e-13*float(val[-1]))
            check(val[0] >= -1e-9*max(1.,val[-1]), 'Indefinite retained native reference')
            projection = V@((V.T@cross)/np.maximum(val,floor)[:,None])
        columns -= oldw@projection
        small = columns.T@(H@columns)
        val,V = eigh((small+small.T)/2)
        floor = max(1e-10,1e-13*float(val[-1]))
        check(np.isfinite(val).all() and val[0] >= -1e-9*max(1.,val[-1]), 'Indefinite new phase metric')
        return dict(modes=(columns@V)/np.sqrt(np.maximum(val,floor)),eigenvalues=val)
    modes, mode_ref = checkpoint(folder/'new_allowed_modes.npz',
                                 dict(parent=owner,borders=[r['sha256'] for r in records],A=raw(A)),new_modes)
    new = modes['modes']
    check(new.shape == (4227,24) and np.isfinite(new).all(), 'Invalid saved allowed modes')
    W = np.column_stack((oldw,new))
    pose_error = float(np.max(np.abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(raw(H[np.ix_(I,I)]) == raw(old_H) and raw(A[:,I]) == raw(old_A) and
          raw(W[I,:4197]) == raw(old_W) and not np.any(W[J,:4197]) and
          np.linalg.matrix_rank(new[J]) == 24 and pose_error < 1e-7,
          'Changed signed parent matrix blocks or original held tangent construction')
    shell._reference = H
    record = dict(A=raw(A),W=raw(W),H0=raw(H),retained_indices=raw(I),added_indices=J.tolist(),
                  retained_row_relative=old_error,pose_residual=pose_error,natural_actions=records,
                  new_allowed_modes=mode_ref)
    return A,W,H,record


def register(plan_ref, archive_path, cache, output, old, foot, old_A, old_W, old_H,
             accepted_x, travel, guard):
    """Use the live F27 bulk, four patches and signed frame from the verified H060 parent."""
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_footprint_shell_embedding_4f20805d import augmented_shell
    gate, native, old_frame_digest, frame = common_source(plan_ref,archive_path)
    p = signed(plan_ref)
    capture_path, frame_path = (BASE/p[k][0] for k in ('native_capture','native_frame'))
    check(p['native_capture'][1] == native['geometry_capture']['capture_sha256']
          and p['native_frame'][1] == old_frame_digest, 'Different retained capture registration')
    geom, cap = signed_old_geometry(old,foot,cache,native,capture_path,frame_path,old_frame_digest,frame)
    check(old_A.shape == (6,4203) and old_W.shape == (4203,4197) and old_H.shape == (4203,4203)
          and [raw(v) for v in (old_A,old_W,old_H)] == [frame[k] for k in ('A','W','H0')]
          and accepted_x.shape == (4203,) and travel.shape == (2,) and not np.any(travel)
          and [raw(accepted_x),raw(travel)] == gate['accepted'], 'Different actual F27 frame or accepted field')
    folder = Path(output)
    folder.mkdir(parents=True,exist_ok=True)
    stamp = dict(schema=SCHEMA,plan=plan_ref,source=gate,old_frame=p['native_frame'],
                 native_capture=p['native_capture'],phase_degrees=list(ANGLES),old_raw=frame,
                 patches=foot.patches,old_4197_material_owner=gate['cursor'])
    owner = sha256(encoded(stamp)).hexdigest()
    fine, geometric = append_geometry(old,geom,owner,folder,guard)
    check(fine.size == 4155 and fine.enrichment[:27] == cap['enrichment_order'] and
          np.array_equal(fine.gauge[:,:4131],old.gauge) and np.array_equal(fine.observables[:,:4131],old.observables),
          'Different geometric prefix')
    functionals, functional_ref = checkpoint(folder/'geometric_rows.npz',
        dict(last=geometric[-1]['sha256'],kind='appended_gauge_and_observables'),
        lambda:dict(gauge=fine.gauge[:,4131:],observables=fine.observables[:,4131:]))
    check(np.array_equal(functionals['gauge'],fine.gauge[:,4131:]) and
          np.array_equal(functionals['observables'],fine.observables[:,4131:]), 'Changed geometric row capture')
    shell = augmented_shell(fine,foot)
    border_owner = sha256(encoded([owner,geometric[-1]['sha256'],functional_ref['sha256']])).hexdigest()
    A,W,H,registered = complete_frame(shell,old_A,old_W,old_H,border_owner,folder,guard)
    x = np.zeros(4227,dtype=accepted_x.dtype)
    x[I] = accepted_x
    d = travel.copy()
    check(raw(x[I]) == gate['accepted'][0] and not np.any(x[J]) and raw(d) == gate['accepted'][1],
          'Changed retained accepted state or travel')
    record = dict(owner=stamp,geometry=geometric,geometric_rows=functional_ref,frame=registered,
                  embedded_x=raw(x),travel=raw(d),old_coordinate_order='4104 regular, 27 phases, 72 footprints',
                  coordinate_order='4104 regular, 27 retained phases, 24 new phases, 72 retained footprints',
                  source_directional_work={},stage='embedded parent and natural border only')
    save_record(folder/'H060_F51_geometry_and_natural_border.json',record)
    return dict(bulk=fine,shell=shell,A=A,W=W,H0=H,x=x,d=d,registration=record)

def _rule_input(z,r,tag):
    """Identify the completed old source and recover its retained true gradient."""
    from contact_F15_30deg_fine_4f20805d import raw
    accepted = r['accepted']
    if tag == 'g5t8192':
        ref = dict(member='source434/accepted.npz',**accepted['member'])
        with np.load(BytesIO(zip_member(z,ref)),allow_pickle=False) as f:
            g = f['gradient'].copy()
            m = json.loads(f['metadata'].item())
        check(raw(g) == accepted['g'] and m['field'] == accepted['field'], 'Different primary material gradient')
        return g, m['field'], m['identity']['source'], ref, 2, None
    current, c = r['current_sources'][tag], r['cursors'][tag]
    record = json.loads(zip_member(z,current['source']))['source_results'][tag]
    check(c['done'] == c['total'] and c['total'] > 0 and current['observed'] == record['observed']
          and record['checkpoint_sha256'] == c['member']['sha256'], 'Incomplete old independent source')
    with np.load(BytesIO(zip_member(z,c['member'])),allow_pickle=False) as f:
        g = f['G']
        m = json.loads(f['metadata'].item())
        check(g.shape == (1,4203) and raw(g) == c['payload']['G'] == m['payload']['G'] and
              m['identity'] == c['identity'] and m['done'] == c['total'] and
              m['identity']['group'] == dict(root=r['verified_primary']['receipt']['identity'],
                                             accepted=accepted['x'],check=tag), 'Different old source gradient')
        return (g[0].copy(),record['observed'],m['identity']['source'],c['member'],
                m['identity']['material_rows_per_tile'],c['total'])


def _tile_work(block,x,direction,full_audit):
    b = block.basis
    check(b.size == 4104 and len(b.extra) == 51+72, 'Different H060 F51 source coordinates')
    retained = copy(b)
    retained.extra = list(b.extra[:27])+list(b.extra[51:])
    modes = np.stack([v[1:] for v in b.extra[27:51]])
    old_action = retained.apply(direction)[1:]
    y = block.grid.y0+retained.apply(x)
    z = np.zeros(4227,dtype=x.dtype)
    z[I] = x
    measured = copy(block)
    measured.basis = copy(b)
    measured.jets = lambda _: y
    def reduce(force):
        return np.r_[np.einsum('aruvc,ruvc->a',modes,force,optimize=False),np.vdot(old_action,force).real]
    measured.basis.adj = reduce
    energy,g = measured.energy_gradient(z)
    audit = None
    if full_audit:
        energy_full,full = block.energy_gradient(z)
        truth = np.r_[full[J],full[I]@direction]
        err = float(np.max(abs(g-truth)))
        check(abs(energy_full-energy)<1e-10+1e-9*abs(energy_full) and err<1e-9+1e-8*np.max(abs(truth)),
              'Reduced new phase work differs from the original full adjoint on an audit tile')
        audit = dict(energy_abs_Nmm=abs(energy_full-energy),work_max_abs_Nmm=err)
    return np.r_[g,energy],audit


def register_material_work(plan_ref, archive_path, registered, foot, tag, folder, guard):
    """Optionally measure only a named rule's new material components at the embedded parent."""
    from types import SimpleNamespace
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_footprint_source_tangent_4f20805d import FootprintStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_multiple_source_tiles_4f20805d import _atomic_state
    check(tag in ('g5t4096','g3t4096','g5t8192'), 'Unregistered H060 material source')
    gate,_,_,_ = common_source(plan_ref,archive_path)
    p = signed(plan_ref)
    r = signed(p['completed_4197_receipt'])
    frame = registered['registration']
    chart, x1 = registered['bulk'], registered['x']
    x = x1[I]
    check(frame['owner']['source'] == gate and frame['owner']['plan'] == plan_ref and
          frame['owner']['patches'] == foot.patches and chart.size == 4155 and
          len(chart.basis.extra) == 51 and raw(x1) == frame['embedded_x'] and
          raw(x) == gate['accepted'][0] and not np.any(x1[J]), 'Different F51 frame or embedded material point')
    with ZipFile(archive_path) as z:
        g0, obs, expected_rule, source_ref, rows, old_count = _rule_input(z,r,tag)
    check(obs['x_sha256'] == raw(x) and obs['d_sha256'] == gate['accepted'][1] and
          obs['source_rule'] == tag and obs['operator_identity'] == r['verified_primary']['receipt']['identity']['operator'],
          'Different retained source field or physical model')
    order,nt,cap = {'g5t4096':(5,4096,32),'g3t4096':(3,4096,16),'g5t8192':(5,8192,32)}[tag]
    folder = Path(folder)
    folder.mkdir(parents=True,exist_ok=True)

    class WorkStream(FootprintStream):
        # The inherited block/local methods append the same 72 compact Cartesian columns.
        def __init__(self):
            StreamedShell.__init__(self,chart,SimpleNamespace(geometry=chart._geom.source),None,'source',
                                   nt,None,cap,order,folder,0.,rows,guard)
            self.foot,self.size = foot,4227
    stream = WorkStream()
    try:
        check(stream.rule == expected_rule and (old_count is None or len(stream.schedule) == old_count),
              'Different node weights or tile schedule for new material work')
        direction = np.sin(.827*(1+np.arange(4203)))
        direction /= np.linalg.norm(direction)
        owner = dict(kind='new_24_material_components_at_embedded_parent',geometry=frame['geometry'][-1]['sha256'],
                     frame=frame['frame']['W'],field=raw(x),embedded=raw(x1),readback=p['completed_4197_receipt'],
                     retained_source=source_ref,old_gradient=raw(g0),rule=stream.rule,travel=gate['accepted'][1],
                     schedule=len(stream.schedule),rows_per_tile=rows,old_probe=raw(direction))
        totals = np.zeros(26)
        done, audits = 0, {}
        dest = folder/(tag+'_F51_added_work.npz')
        if dest.is_file():
            with np.load(dest,allow_pickle=False) as f:
                meta = json.loads(f['metadata'].item())
                totals = f['totals']
                done, audits = meta['done'],meta['audits']
                check(meta['owner'] == owner and totals.shape == (26,) and raw(totals) == meta['payload']['totals']
                      and type(done) is int and 0<=done<=len(stream.schedule), 'Different F51 work checkpoint')
        start = done
        groups = {}
        for i,(kind,side,_,_) in enumerate(stream.schedule):
            groups.setdefault((kind,side),[]).append(i)
        sample = {a[len(a)//2] for a in groups.values()}
        for patch in foot.patches:
            sig = patch['sigma0']
            side = 1 if sig>=0 else -1
            sample.add(min(groups['shoulder',side],key=lambda i:float(np.min(np.abs(side*stream.schedule[i][2]-sig)))))
        for i in range(done,len(stream.schedule)):
            guard()
            block,_ = stream.block(i)
            v, audit = _tile_work(block,x,direction,i in sample)
            totals += v
            if audit is not None:
                audits[str(i)] = audit
            if (i+1)%32 == 0 or i+1 == len(stream.schedule):
                _atomic_state(dest,dict(owner=owner,done=i+1,audits=audits,payload={'totals':raw(totals)}),{'totals':totals})
        e = 1000.*obs['shell_J']
        work = float(g0@direction)
        check(abs(totals[-1]-e)<=2e-8+2e-8*abs(e) and abs(totals[-2]-work)<=2e-8+2e-7*abs(work),
              'New-direction reducer failed the old source energy/work consistency test')
        g = np.zeros(4227,dtype=g0.dtype)
        g[I],g[J] = g0,totals[:24]
        check(raw(g[I]) == raw(g0),'Changed old measured gradient')
        record = dict(owner=owner,rule=tag,done=len(stream.schedule),restored=start,
                       source=dest.name,source_bytes=dest.stat().st_size,sha256=sha(dest),
                       retained_material_gradient=raw(g0),added_work=raw(g[J]),embedded_gradient=raw(g),
                       absolute_old_energy_check_Nmm=abs(totals[-1]-e),absolute_old_work_check_Nmm=abs(totals[-2]-work),
                       full_adjoint_audit_tiles=audits)
        save_record(folder/(tag+'_F51_added_work.json'),record)
        return g, record
    finally:
        stream.close()

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Verify the original H060 middle-strain comparison from the actual ZIP.')
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--archive-zip',type=Path,required=True)
    args = parser.parse_args()
    ref = [str(args.plan.resolve().relative_to(BASE)),args.plan_sha256]
    evidence,_,_,_ = common_source(ref,args.archive_zip)
    print(encoded(evidence).decode(),end='')

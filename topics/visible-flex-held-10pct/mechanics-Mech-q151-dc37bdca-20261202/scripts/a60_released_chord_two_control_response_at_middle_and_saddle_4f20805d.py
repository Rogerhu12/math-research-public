"""Read saved 60-degree Cartesian tangents with the final chord coefficient free."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from scipy.linalg import lapack, lu_factor, lu_solve

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source

require = source.require
BASE = source.BASE


def lists(x):
    return np.asarray(x, dtype=np.float64).tolist()


def saved_array(z, folder, parts, shape):
    flat = np.empty(int(np.prod(shape)), dtype=np.float64)
    end = 0
    for part in parts:
        name = part['sha256'] + '.npz'
        require(part['file'] == name and part['start'] == end and end < part['stop'] <= flat.size,
                'Different physical shard sequence')
        payload = z.read(str(folder / name))
        require(source.digest(payload) == part['sha256'], 'Different numerical shard')
        with np.load(BytesIO(payload), allow_pickle=False) as packet:
            values = packet['values']
            require(values.dtype == flat.dtype and values.shape == (part['stop'] - end,) and np.isfinite(values).all(),
                    'Different material accumulator representation')
            flat[end:part['stop']] = values
        end = part['stop']
    require(end == flat.size, 'Incomplete material accumulator')
    return flat.reshape(shape)


def response(H, g, rows):
    """The two lifts change C and the original chord coefficient by one source unit."""
    n = len(g) - 1
    row_norm = np.linalg.norm(rows[:, :n], axis=1)
    require(np.all(row_norm > 0), 'Zero control row')
    singular = np.linalg.svd(rows[:, :n] / row_norm[:, None], compute_uv=False)
    require(singular[-1] > np.finfo(float).eps * max(rows.shape) * singular[0], 'Dependent retained control rows')
    old = H[:n, :n]
    control = rows[:, :n]
    # Scaling here changes only the coordinates of the linear solve.
    largest = np.max(abs(old), axis=1)
    require(np.all(largest > 0), 'Old physical coordinate has no recorded Hessian entries')
    scale = 1.0 / np.sqrt(largest)
    dual_scale = 1.0 / np.linalg.norm(control * scale, axis=1)
    scaled_rows = (control * scale) * dual_scale[:, None]
    K = np.empty((n + 8, n + 8), order='F')
    K[:n, :n] = (old * scale) * scale[:, None]
    K[:n, n:] = scaled_rows.T
    K[n:, :n] = scaled_rows
    K[n:, n:] = 0.
    norm_one = float(np.linalg.norm(K, 1))
    factor = lu_factor(K, overwrite_a=True)
    rc, info = lapack.dgecon(factor[0], norm_one)
    require(info == 0 and np.isfinite(rc) and rc > 0, 'Recorded constrained tangent is singular')
    rhs = np.zeros((n + 8, 2))
    rhs[n + 6, 0] = 1.
    rhs[:n, 1] = -H[:n, n]
    rhs[n:, 1] = -rows[:, n]
    scales = np.r_[scale, dual_scale]
    def solve(b):
        return scales[:, None] * lu_solve(factor, scales[:, None] * b)
    u = solve(rhs)
    hp = np.asarray(H, dtype=np.longdouble)
    A = np.asarray(rows, dtype=np.longdouble)
    gp = np.asarray(g, dtype=np.longdouble)
    def residual(v):
        return np.vstack((rhs[:n] - hp[:n,:n] @ v[:n] - A[:,:n].T @ v[n:],
                          rhs[n:] - A[:,:n] @ v[:n]))
    # The stored doubles are authoritative; extended contractions measure cancellation in that input.
    before = residual(u)
    correction = solve(np.asarray(before, dtype=float))
    trial = u + correction
    old_res = np.max(abs(scales[:, None] * before), axis=0)
    new_res = np.max(abs(scales[:, None] * residual(trial)), axis=0)
    u[:, new_res < old_res] = trial[:, new_res < old_res]
    rest = residual(u)
    require(np.isfinite(u).all() and np.isfinite(rest).all(), 'Nonfinite physical solve')
    v = np.vstack((u[:n], [0., 1.])).astype(np.longdouble)
    action = hp @ v
    k = v.T @ action
    gred = v.T @ gp
    # Using multipliers supplies a second evaluation of the reduced Hessian and mixed derivative.
    dual = np.vstack((-u[n+6], action[-1] + A[:, -1] @ u[n:]))
    gram_abs = abs(v).T @ (abs(hp) @ abs(v))
    work_abs = abs(v).T @ abs(gp)
    step_unc = np.vstack((solve(np.asarray(rest, dtype=float))[:n], [0., 0.])).astype(np.longdouble)
    dk = abs(step_unc.T @ action) + abs(action.T @ step_unc)
    gamma = float(len(g) * np.finfo(float).eps / (1. - len(g) * np.finfo(float).eps))
    # These are cancellation and backward-solve diagnostics for the finite arrays, not source error bounds.
    force_scale = gamma * work_abs + abs(step_unc.T @ gp)
    stiffness_scale = 2 * gamma * gram_abs + dk + abs(k - dual) + abs(k - k.T)
    out = dict(control_row_singular_values=lists(singular), affine_fixed_section_dimension=n-8,
        chord_released_fixed_CS_dimension=n+1-8, scaled_saddle_system_reciprocal_condition=float(rc),
        old_coordinate_balance_inf=lists(np.max(abs(rest[:n]),axis=0)),
        eight_control_balance_inf=lists(np.max(abs(rest[n:]),axis=0)),
        coordinate_response_l2=lists(np.linalg.norm(np.asarray(v,float),axis=0)),
        raw_last_coordinate_work=float(g[-1]), raw_last_coordinate_curvature=float(H[-1,-1]),
        relaxed_force_C_and_chord=lists(gred), relaxed_H_C_and_chord=lists(k),
        relaxed_H_from_constraint_multipliers=lists(dual), absolute_work_summands=lists(work_abs),
        absolute_H_summands=lists(gram_abs), work_numerical_scales=lists(force_scale),
        stiffness_numerical_scales=lists(stiffness_scale), long_double_epsilon=float(np.finfo(np.longdouble).eps),
        chord_stiffness_above_dense_roundoff=bool(abs(k[1,1]) > stiffness_scale[1,1]),
        chord_work_above_dense_roundoff=bool(abs(gred[1]) > force_scale[1]))
    if abs(k[0,0]) > stiffness_scale[0,0]:
        ratio = k[0,1] / k[0,0]
        out['chord_with_amplitude_relaxed'] = dict(
            reduced_force=float(gred[1] - ratio * gred[0]),
            reduced_curvature=float(k[1,1] - ratio * k[0,1]))
    return out


def read_field(z, entry, role, label, plan, physical, common, previous):
    order = int(label[1:])
    count = {3:328, 5:556}[order]
    path = Path(entry['state'])
    data = z.read(str(path))
    digest = entry['state_sha256']
    require(path.name == digest+'.npz' and source.digest(data) == digest, 'Different actual coefficient file')
    with np.load(BytesIO(data), allow_pickle=False) as packet:
        x = np.ascontiguousarray(packet['x'])
        meta = json.loads(str(packet['metadata']))
        gauge, c, offset = [packet[name].copy() for name in ('gauge','control_rows','offset')]
    require(x.shape == (3745,) and x.dtype == np.float64 and source.digest(x.tobytes()) == meta['x_sha256'] == entry['x']
            and meta['plan_sha256'] == physical['fold_plan'][1] and meta['order'] == order
            and (meta['K'],meta['M'],meta['angle_deg'],meta['h_mm'],meta['C_mm']) == (65,9,60,plan['h_mm'],entry['C_mm'])
            and meta['mode'] == 'section' and meta['status'] == 'solved'
            and x[-1] == plan['chord'] and gauge.shape == (6,3745) and c.shape == (2,3745)
            and np.max(abs(gauge@x)) < 1.e-8 and np.max(abs(offset + c@x - [entry['C_mm'],0.])) < 1.e-8,
            'Changed actual field, affine chord, material controls or state')
    if previous:
        require(meta['parent']['state_sha256'] == previous['state_sha256'] and meta['x_sha256'] == previous['x'],
                'G5 did not continue the exact G3 section')
    elif role == 'middle':
        require(meta['parent']['state_sha256'] == common['parent'], 'Different original wall parent')
    coverage = meta['source_block_coverage']['full_section']
    folder = path.parent/'blocks'/'full_section'
    body = z.read(str(folder/'index.json'))
    index = json.loads(body)
    require(source.digest(body) == coverage['index_sha256'] == entry['index']
            and index['contract_sha256'] == coverage['contract_sha256'] and
            index['total'] == index['completed'] == coverage['completed_blocks'] == count and
            index['phase'] == 'full_section', 'Different original physical H/force bank')
    raw = saved_array(z,folder,index['members']['H'],(3745,3745))
    g = saved_array(z,folder,index['members']['force'],(3745,))
    H = (raw + raw.T)*.5
    require(np.linalg.norm(raw-raw.T) <= 1.e-7 * max(1., np.linalg.norm(raw)), 'Changed original tangent symmetry')
    raw_sha = source.digest(raw.tobytes())
    del raw
    if role=='middle' and order==5:
        require(raw_sha == common['response']['full_H_sha256'] and
                source.digest(g.tobytes()) == common['response']['total_gradient_sha256'], 'Different original center operator')
    out = response(H,g,np.vstack((gauge,c)))
    old = meta['latest_observation']
    k0 = out['relaxed_H_C_and_chord'][0][0]
    r0 = out['relaxed_force_C_and_chord'][0]
    require(old['k_N_per_mm']==entry['k'] and old['relaxed_radial_force_N']==entry['r'], 'Changed radial reference values')
    out.update(role=role, rule=label, physical_coordinates=3745, state_sha256=digest, x=meta['x_sha256'],
        h_mm=meta['h_mm'], C_mm=meta['C_mm'], parent=meta['parent'], original_fixed_D_sha256=meta['fixed_section_D_sha256'],
        original_lift_sha256=meta['one_mm_radial_lift_sha256'], source_blocks=count, source_index_sha256=coverage['index_sha256'],
        source_contract=coverage['contract_sha256'], force_sha256=source.digest(g.tobytes()), H_sha256=source.digest(H.tobytes()), raw_H_sha256=raw_sha,
        measured_affine_radial_force=entry['r'], measured_affine_radial_stiffness=entry['k'],
        radial_force_replay_difference=r0-entry['r'], radial_stiffness_replay_difference=k0-entry['k'],
        original_radial_replay_at_source_precision=bool(abs(r0-entry['r'])<1e-9 and abs(k0-entry['k'])<1e-9))
    return out


def read_archive(z, role, reg, plan, physical, branch, pair):
    require(len(z.namelist())==len(set(z.namelist())), 'Repeated archive entries')
    common = branch['sections']['same_amplitude']
    entries = {}
    if role=='middle':
        require(source.digest(z.read('wall_and_sections.json')) == branch['producer_document_sha256'] and
                common['response']['checkpoint'] == pair['common_middle_G5'], 'Different original common section')
        for label, obs in common['field_and_force'].items():
            entries[label]=dict(state=obs['state'], state_sha256=obs['state_sha256'], x=obs['x_sha256'],
                index=obs['source_index']['index_sha256'], C_mm=common['C_mm'],
                k=obs['stiffness_N_per_mm'], r=obs['relaxed_force_N'])
    else:
        body=z.read('connected_root.json')
        require(len(body)==reg['root_bytes'] and source.digest(body)==reg['root_sha256'],'Changed accepted saddle record')
        doc=json.loads(body)
        root=doc['qualified_root']
        require(doc['role']=='saddle' and doc['original_middle']==pair['common_middle_G5'] and
                root['actual_G5_checkpoint']==pair['by_rule']['G5']['saddle']['state'] and root['fixed_section_positive'],
                'Different connected saddle or section')
        for label in ('G3','G5'):
            obs=root['measurement']['by_rule'][label]
            rec=pair['by_rule'][label]['saddle']
            require((obs['state_sha256'],obs['x_sha256'],obs['C_mm'],obs['k_N_per_mm'])==
                    (rec['state'],rec['x'],rec['C_mm'],rec['k_N_per_mm']),'Changed recorded endpoint')
            entries[label]=dict(state=obs['state'],state_sha256=rec['state'],x=rec['x'],
                index=rec['full_section_index_sha256'],C_mm=rec['C_mm'],k=rec['k_N_per_mm'],r=rec['relaxed_r_N'])
    results={}
    for label in ('G3','G5'):
        results[label]=read_field(z,entries[label],role,label,plan,physical,common,results.get('G3'))
    return results


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(source.original(BASE/a.registration,a.sha256))
    data={key:json.loads(source.original(BASE/spec[0],spec[1])) for key,spec in p['records'].items()}
    for file,digest in p['operators'].items():
        source.original(BASE/file,digest)
    branch, pair, well = data['branch'], data['pair']['a60_affine'], data['released_well']['alpha60']
    require(pair['physical_coefficients']==3745 and pair['fixed_C_S_dimensions']==3736 and
            branch['coordinates']['independent_directions']==3736 and
            pair['affine_chord_coordinate']==branch['coordinates']['preserved_chord_coordinate']==p['chord'] and
            pair['h_mm']==branch['h_mm']==well['h_mm']==p['h_mm'] and
            pair['by_rule']['G5']['well']['x']==well['affine_field'], 'Different physical branch or measured well')
    for label in ('G3','G5'):
        require(pair['by_rule'][label]['well']['state']==well['source_work'][label]['state']['state_sha256'],
                'Direct source result belongs to a different well')
    out=dict(h_mm=p['h_mm'],angle_deg=60,physical_coefficients=3745,
        common_middle=pair['common_middle_G5'],fields={'well_measured_direction':well['source_work']},
        original_chord_coordinate=p['chord'],field_motion_or_new_material_quadrature=0,
        unresolved_source_geometry=well['scope'],unrestricted_equilibrium_or_fold_certified=False,
        scope='The eight retained rows release one algebraic coordinate in the saved Cartesian model. Numerical KKT condensation uses physical H and g at each field. The well also has a directly integrated chord derivative. The dense matrices alone do not establish the rank of the underlying displacement on the integrated domain.')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    dest=a.out/'a60_eight_constraint_released_chord_responses.json'
    for role in ('middle','saddle'):
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            path=Path(tmp)/'source.zip'
            reg=p['archives'][role]
            source.archive_download(reg,path)
            with ZipFile(path) as z:
                out['fields'][role]=read_archive(z,role,reg,p,data['physical'],branch,pair)
        source.save(dest,out)
    print(json.dumps(dict(sha256=source.digest(dest.read_bytes()),fields=list(out['fields']),new_material_blocks=0)),flush=True)


if __name__=='__main__':
    main()

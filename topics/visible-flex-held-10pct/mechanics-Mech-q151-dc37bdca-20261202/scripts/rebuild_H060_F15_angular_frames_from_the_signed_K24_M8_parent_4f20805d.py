"""Rebuild one registered H060 angular coordinate frame from its actual parent matrices.

The caller creates the two original frozen FreeShell objects and manages checkpoint
storage. This function performs reference-matrix and basis algebra only. Returned
arrays can enter the next stage only after every whole and registered row digest
matches. The original compressed containers have their own identities.
"""
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
PLAN = ('parameters/H060_F15_angular_frame_matrices_at_the_five_original_source_registrations_4f20805d.json',
        'f52da6ee568d0117df93b27480130067b476f1743aa3324f8117bf18f4bbb005')


class FrameMismatch(ValueError):
    def __init__(self, message, observations):
        self.observations = observations
        super().__init__(message)


def verified_source(ref):
    name, size, expected = ref
    path = (BASE / name).resolve()
    if not path.is_relative_to(BASE) or not path.is_file():
        raise ValueError('Missing registered angular frame input ' + name)
    data = path.read_bytes()
    if len(data) != size or sha256(data).hexdigest() != expected:
        raise ValueError('Different registered angular frame input ' + name)
    return path, data


def read_stage(target_m, plan_ref):
    if tuple(plan_ref) != PLAN:
        raise ValueError('Different angular frame registration')
    blob = (BASE / PLAN[0]).read_bytes()
    if sha256(blob).hexdigest() != PLAN[1]:
        raise ValueError('Different angular frame registration bytes')
    q = json.loads(blob)
    if q['schema'] != 'q151-H060-original-F15-angular-frame-chain-v1':
        raise ValueError('Different angular frame registration schema')
    parent = q['seed']
    for stage in q['stages']:
        if stage['target']['m'] == target_m:
            return q, parent, stage
        parent = stage['target']
    raise ValueError('Unknown registered angular order')


def stage_frame(target_m, coarse, fine, parent_A, parent_W, parent_H0, D, plan_ref):
    """Return exact A, W, H0 and source observations, or raise with available evidence."""
    import numpy as np

    q, previous, stage = read_stage(target_m, plan_ref)
    target = stage['target']
    if ((coarse.K, fine.K, coarse.M, fine.M) != (24, 24, previous['m'], target_m) or
            (coarse.size, fine.size) != (previous['size'], target['size'])):
        raise ValueError('Different original physical coordinate spaces')
    verified_source(stage['worker'])
    _, data = verified_source(stage['request'])
    request = json.loads(data)
    control = request['anchor']['registered_control']
    if ((control['K'], control['M'], request['target_M']) != (24, previous['m'], target_m) or
            control['A_sha256'] != previous['A'] or control['W_sha256'] != previous['W']):
        raise ValueError('Different original angular parent registration')
    shared, _ = verified_source(q['shared_map_primitives'])
    source, _ = verified_source(stage['map'])
    op = import_module(source.stem)
    if (Path(op.__file__).resolve() != source or
            any(Path(fn.__code__.co_filename).resolve() != shared
                for fn in (op._raw, op._relative, op.embed))):
        raise ValueError('Different loaded angular coordinate implementation')
    raw = op._raw
    nr, nc = coarse.size, previous['allowed']
    inputs = (('A', parent_A, (6, nr)), ('W', parent_W, (nr, nc)),
              ('H0', parent_H0, (nr, nr)))
    seen = dict(source_commit=stage['source_commit'], map=stage['map'],
                registered_request=stage['request'], original_worker=stage['worker'],
                parent_m=previous['m'], target_m=target_m, parent={}, target={},
                verified=False, row_source=target['summary'])
    for name, matrix, shape in inputs:
        actual = raw(matrix)
        seen['parent'][name] = dict(shape=list(matrix.shape), raw_sha256=actual,
                                    expected_sha256=previous[name])
        if matrix.shape != shape or actual != previous[name]:
            raise FrameMismatch('Different signed parent ' + name, seen)

    # All five producers used Experiment.constraint_rows for their free end. In
    # the frozen original Experiment those rows are exactly top = shell.frame(mask).
    # Only the M20->M24 and M24->M28 producers preload coarse._reference.
    if stage['coarse_H0'] == 'signed_parent':
        coarse._reference = parent_H0
    old_A = coarse.frame(((coarse.grid.d <= .1 * D) & (coarse.grid.side > 0))[:, None])
    old_H = coarse.reference_stiffness()
    aerr = np.linalg.norm(old_A-parent_A, axis=1) / np.linalg.norm(parent_A, axis=1)
    seen['parent_A_relative_rows'] = aerr.tolist()
    if not max(aerr) < 2.e-10:
        raise FrameMismatch('Original six physical rows disagree with the signed parent', seen)
    if stage['coarse_H0'] == 'natural_reference':
        change = old_H - parent_H0
        metric = np.linalg.norm(parent_W.T @ change @ parent_W, 2) / max(
            1., np.linalg.norm(parent_W.T @ parent_H0 @ parent_W, 2))
        difference = np.linalg.norm(change)
        norm = np.linalg.norm(parent_H0)
        seen['parent_H0_relative_frobenius'] = float(difference / norm)
        seen['parent_H0_projected_relative'] = float(metric)
        if not (metric < 2.e-4 and difference < 2.e-8 * norm):
            raise FrameMismatch('Original parent natural matrix disagrees with its signed source', seen)

    # Use this stage's original signed map, including its eigenvector scaling and
    # preserved-column tests. No endpoint, contact, material work or equilibrium
    # state is used in these source lines.
    try:
        kept, added = op.coordinate_indices(coarse, fine)
        A = fine.frame(((fine.grid.d <= .1 * D) & (fine.grid.side > 0))[:, None])
        W, inclusion = op.nested_tangent(coarse, fine, parent_A, parent_W, A, kept, added)
        H = fine.reference_stiffness()
    except Exception as exc:
        seen['original_exception'] = dict(type=type(exc).__name__, message=str(exc))
        raise FrameMismatch('Original angular coordinate construction stopped: ' + str(exc), seen) from exc

    n, allowed = fine.size, target['allowed']
    seen['inclusion'] = inclusion
    equal = True
    for name, matrix, shape in (('A', A, (6,n)), ('W', W, (n,allowed)), ('H0', H, (n,n))):
        sig = raw(matrix)
        same = matrix.shape == shape and sig == target[name]
        seen['target'][name] = dict(shape=list(matrix.shape), raw_sha256=sig,
                                    expected_sha256=target[name], matches=bool(same))
        equal = equal and same
    # Compare the original boundaries even if the caller uses smaller files to
    # store the verified arrays in a new artifact.
    stride = target['source_rows_per_member']
    if [b[0] for b in target['blocks']] != list(range(0,n,stride)):
        raise FrameMismatch('Incomplete original angular frame row registration', seen)
    seen['rows'] = []
    for start, w_expected, h_expected in target['blocks']:
        stop = min(n, start+stride)
        w_actual, h_actual = raw(W[start:stop]), raw(H[start:stop])
        same = w_actual == w_expected and h_actual == h_expected
        seen['rows'].append(dict(start=start, stop=stop, W=w_actual, H0=h_actual,
                                 W_expected=w_expected, H0_expected=h_expected, matches=bool(same)))
        equal = equal and same
    if not equal:
        raise FrameMismatch('Rebuilt angular frame differs from the original registered arrays', seen)
    seen['verified'] = True
    return A, W, H, seen

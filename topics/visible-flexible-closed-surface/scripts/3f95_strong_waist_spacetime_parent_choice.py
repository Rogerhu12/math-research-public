"""Choose a complete R395 physical parent for new world-Cartesian spacetime corrections.

The historical rolled space is returned verbatim. The normal alternatives use
the same complete material target, roots, periodic basis and twelve labels.
Pass the class from make_space(kind) to the solver's own Space binding.
"""
import argparse
import hashlib
import importlib.util
import json
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


R = module('3f95_root_rolled_complete_spacetime')
ROLLED_SPACE = R.Space
NORMAL = '3f95_strong_waist_rolled_normal_parent'
R427_SHOULDER = '8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42'
R427_BAND = '9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64'
R427_ID = '97221e3cd3330fdb8de7fa09685c25fe20b920a938e512962bbc268f723b1bcf'
FRESH_KIND = 'fresh-complete-rolled-normal-marked-world-Cartesian'
KINDS = ('rolled', 'registered-normal', 'fresh-normal')


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check_shoulder(path):
    with np.load(path, allow_pickle=False) as f:
        r, a, tag = (f[k] for k in ('radii', 'coeff', 'source'))
        if (r.dtype != np.float64 or a.dtype != np.complex128 or
                not np.array_equal(r, np.linspace(1.02, 1.068, 97)) or
                a.shape != (97, 3, 109, 3) or np.any(a[0]) or not np.isfinite(a).all()):
            raise ValueError('expected the complete M108 R395 shoulder with its clamped inlet')
        if tag.shape != (5,) or not np.isfinite(tag).all() or not np.array_equal(tag[2:], [1.02, 480, 108]):
            raise ValueError('unexpected shoulder source, radius, sample count or angular degree')
    return digest(path)


def fresh_outer(seed, field):
    shoulder_sha = check_shoulder(seed)
    band_sha = digest(field)
    if (shoulder_sha, band_sha) == (R427_SHOULDER, R427_BAND):
        raise ValueError('these are the registered R427 archives; select registered-normal')

    # A private module graph is used for this one object. The original public
    # readers continue to enforce their original archive checks.
    registered = module(NORMAL)
    p = registered.P
    with np.load(field, allow_pickle=False) as f:
        c = f['c']
        if (int(f['spans']) != 128 or not np.array_equal(f['ks'], np.arange(1, 34))
                or c.ndim != 2 or c.shape[1] != 3 or c.dtype != np.float64
                or not np.isfinite(c).all()):
            raise ValueError('expected the current 128-span, degree-33, full two-band position')
        coeff_sha = hashlib.sha256(c.tobytes()).hexdigest()
        anchors = [float(f[k]) for k in ('upper_anchor', 'lower_anchor')]
        if str(f['physics']) != shoulder_sha or str(f['target']) != p.P.S.TARGET:
            raise ValueError('the actual band and the archived shoulder or metric disagree')
    p.P.R.EXPECTED = shoulder_sha
    p.P.FIELDS = {band_sha: coeff_sha}
    actual = p.Outer(seed, field)
    if c.shape != (actual.bands.nr * actual.bands.nu, 3):
        raise ValueError('unexpected number of active XYZ rows')
    if not np.isfinite(anchors).all() or not np.allclose(
            anchors, [actual.bands.u0, actual.bands.l0], rtol=0., atol=2e-13):
        raise ValueError('incompatible physical band endpoints')

    sources = dict(registered.SOURCES)
    for name, sha in sources.items():
        if digest(Path(__file__).with_name(name + '.py')) != sha:
            raise ValueError('changed normal-graph definition: ' + name)
    for item in (p.P, p.P.R, p.P.S, p.P.R.S, p.P.R.R):
        sources[item.__name__] = digest(item.__file__)
    for name in ('3f95_r262_waist_rolled_seam_jets', '3f95_r262_waist_rolled_continuation'):
        sources[name] = digest(Path(__file__).with_name(name + '.py'))
    actual.descriptor = dict(parent_kind=FRESH_KIND, metric=R.TARGET, registered_R427=False,
                             shoulder_archive=shoulder_sha, band_archive=band_sha,
                             band_coefficients=coeff_sha, rates=['1/5', '1/2', '2'], sources=sources)
    packed = json.dumps(actual.descriptor, sort_keys=True, separators=(',', ':')).encode('ascii')
    actual.physical_id = hashlib.sha256(packed).hexdigest()
    return actual


def make_space(kind, engine=None):
    if kind == 'rolled':
        return ROLLED_SPACE if engine is None else engine.Space
    if kind not in KINDS:
        raise ValueError('unknown physical parent ' + str(kind))
    registered = kind == 'registered-normal'
    factory = module(NORMAL).Outer if registered else fresh_outer
    # The constructor resolves its Outer through the defining module globals.
    # This fresh copy retains all its original domain and material methods.
    private = module('3f95_root_rolled_complete_spacetime')
    private.R = SimpleNamespace(Outer=factory)

    class NormalSpace(private.Space):
        def __init__(self, shoulder, parent, spans, modes, time_degree):
            super().__init__(shoulder, parent, spans, modes, time_degree)
            if registered and self.parent.physical_id != R427_ID:
                raise ValueError('unexpected registered normal physical identity')
            if not np.array_equal(self.parent.bs, self.m.bs):
                raise ValueError('physical parent and original complete target roots differ')

        def identity(self):
            ids = super().identity()
            # R.load_field reads these fields as strings, preserving the full
            # archive and coefficient checks as well as the distinct physical ID.
            ids.update(parent_kind=self.parent.descriptor['parent_kind'],
                       parent_physical_id=self.parent.physical_id,
                       registered_R427='true' if registered else 'false')
            return ids
    return NormalSpace


def inspect(kind, shoulder, band):
    space = make_space(kind)(shoulder, band, 12, 2, 1)
    c = np.zeros(space.shape)
    errors = []
    for chart in range(6):
        t = np.array([.07, .83])
        u = np.array([.17, 4.3])
        for phase in (0., .3, R.END):
            position = space.points(c, chart, t, u, phase)
            actual = space.parent.six(chart, t, u, phase)[0]
            errors.append(float(np.max(np.abs(position - actual))))
    if max(errors) > 5e-14 or not np.isfinite(errors).all():
        raise ArithmeticError('zero correction failed the complete parent position check')
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'zero.npz'
        R.save(path, space, c)
        if not np.array_equal(R.load_field(path, space, observe=True), c):
            raise ValueError('the current parent did not round-trip')
    return dict(identity=space.identity(), descriptor=getattr(space.parent, 'descriptor', None),
                maximum_position_difference=max(errors), zero_archive_roundtrip=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('kind', choices=KINDS)
    parser.add_argument('shoulder', type=Path)
    parser.add_argument('band', type=Path)
    args = parser.parse_args()
    print(json.dumps(inspect(args.kind, args.shoulder, args.band)), flush=True)

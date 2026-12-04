"""Resume the actual H060 compliant/free 270-degree iterate using its originally signed pad weights."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback


BASE = Path(__file__).resolve().parents[1]
DISABLE_AVX512 = 'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def publish(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_suffix('.partial')
    pending.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    pending.replace(path)


def pad_nodes(radial, angular, length):
    import numpy as np
    qmax = min(length, np.ceil(.30 * 16 / length) * length / 16)
    nodes, weights = np.polynomial.legendre.leggauss(3)
    edges = np.linspace(0., qmax, radial + 1)
    q = ((edges[:-1, None] + edges[1:, None]) / 2 + np.diff(edges)[:, None] * nodes / 2).ravel()
    w = (np.diff(edges)[:, None] * weights / 2).ravel()
    u = np.arange(angular) * 2 * np.pi / angular
    return q, w, u


def probe(a, reg):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import DEFAULT, raw
    from contact_resume_4f20805d import freeze
    manifest_owner = json.loads(DEFAULT.read_bytes())
    path = BASE / manifest_owner['frozen_model_manifest']
    require(digest(path) == manifest_owner['frozen_model_manifest_sha256'], 'Different original frozen model')
    manifest = json.loads(path.read_bytes())
    require(manifest['source_fields_sha256'] == reg['physical_geometry'] and
            all(digest(a.cache / k) == h for k, h in reg['physical_geometry'].items()), 'Different canonical geometry')
    attempt = dict(profile=a.profile, bands=[], numpy=np.__version__, source=reg['physical_geometry'],
                   cpu_environment={k: os.environ.get(k) for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})
    with tempfile.TemporaryDirectory(prefix='q151-signed-pad-probe-') as temp:
        frozen, _ = freeze(Path(temp), manifest)
        sys.path.insert(0, str(frozen))
        from q151_geometry import Q151Geometry
        from q151_ritz import L
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
        geom = TiledGeometry(Q151Geometry.from_cache(a.cache))
        for radial, angular, field in ((48, 1536, 'old_weights'), (96, 3072, 'fine_weights')):
            q, w, u = pad_nodes(radial, angular, L)
            y = np.asarray(geom.jets('shoulder', q, u[:256], side=1)) * (1. * 150 / geom.height)
            jac = np.linalg.norm(np.cross(y[1], y[2]), axis=-1)
            mass = jac * w[:, None] * (2 * np.pi / angular)
            actual = raw(mass)
            attempt['bands'].append(dict(grid=[radial,angular], index=1, q=raw(q), u=raw(u[:256]),
                                        actual=actual, expected=reg[field][1], matches=actual==reg[field][1]))
        attempt['numpy_active_cpu_features'] = None
        try:
            module = getattr(getattr(np, '_core', None), '_multiarray_umath', None)
            flags = getattr(module, '__cpu_features__', None)
            if isinstance(flags, dict):
                attempt['numpy_active_cpu_features'] = sorted(k for k,v in flags.items() if v)
        except Exception:
            pass
    publish(a.out/'numeric_profiles'/(a.profile+'.json'), attempt)
    return 0 if all(row['matches'] for row in attempt['bands']) else 3


def execute(a, reg):
    import numpy as np
    import contact_H060_soft_free270_finerpad_true_newton_4f20805d as solver
    import contact_H060_soft_free_270_phase_finer_fingers_4f20805d as original
    from contact_F15_30deg_fine_4f20805d import raw
    reference = BASE / reg['original_registration']
    require(digest(Path(original.__file__)) == reg['implementation_sha256']['source_finer_pad'] and
            digest(BASE/'scripts'/'contact_H060_captured_phase_free_parent_4f20805d.py') == reg['implementation_sha256']['captured_native_loader'] and
            digest(BASE/'scripts'/'contact_common_phase_carrier_fields_4f20805d.py') == reg['implementation_sha256']['numeric_tiled_geometry'] and
            digest(reference)==reg['original_registration_sha256'] and
            Path(solver.__file__).name==reg['solver'] and digest(Path(solver.__file__))==reg['solver_sha256'],
            'Different actual 635-dimensional Newton source or registered iterate')
    previous_install = original.install
    active_hook = []
    report = dict(profile=a.profile, original_registration_sha256=reg['original_registration_sha256'],
                  previous_failure=reg['failure'], x=reg['endpoint_x'], d=reg['endpoint_d'],
                  state=reg['endpoint_npz'], shell_gradient=reg['shell_gradient'], grids={})
    pointer = a.out/'exact_reference_weights.json'
    def install(*args, **kwargs):
        shell = previous_install(*args, **kwargs)
        from contact_cycle_4f20805d import Contact
        prior = Contact.__init__
        require(not active_hook, 'Duplicate reference quadrature installer')
        def capture(cp, shell, radial_panels, angular_nodes, radius=10.):
            prior(cp, shell, radial_panels, angular_nodes, radius)
            key = {(48,1536):'old_weights', (96,3072):'fine_weights'}[(radial_panels,angular_nodes)]
            wanted = reg[key]
            masses = [raw(band.weights) for band in cp.bands]
            report['grids'][key] = dict(grid=[radial_panels,angular_nodes], actual=masses, expected=wanted,
                                        centers=raw(cp.rest_centers), matching=(masses==wanted))
            publish(pointer, report)
            require(masses==wanted and raw(cp.rest_centers)==reg['original_fine_centers'],
                    'Original all-band or finger-center SHA differs for '+key)
            directory=a.out/'captured_pad_weights'/key
            directory.mkdir(parents=True, exist_ok=True)
            arrays=[]
            for index, band in enumerate(cp.bands):
                dest=directory/('band_%02d.npz'%index)
                with tempfile.NamedTemporaryFile(dir=directory,delete=False) as stream:
                    pending=Path(stream.name)
                    np.savez_compressed(stream, weights=band.weights, q=band.q, u=band.u, side=band.side)
                    stream.flush()
                    os.fsync(stream.fileno())
                pending.replace(dest)
                arrays.append(dict(path=str(dest.relative_to(a.out)),file_sha256=digest(dest),shape=list(band.weights.shape),
                                   weights_sha256=masses[index], q_sha256=raw(band.q), u_sha256=raw(band.u),
                                   side_sha256=raw(band.side)))
            report['grids'][key]['archive_arrays']=arrays
            publish(pointer, report)
        Contact.__init__ = capture
        active_hook.append((Contact,prior))
        return shell
    original.install = install
    options = argparse.Namespace(registration=reference, registration_sha256=reg['original_registration_sha256'],
                cache=a.cache, out=a.out, grid_dir=a.grid_dir, kernel_cache_mib=a.kernel_cache_mib,
                tile_rings=a.tile_rings, minutes=a.minutes, verify_only=False)
    try:
        return solver.main(options)
    finally:
        original.install = previous_install
        for cls, method in active_hook:
            cls.__init__ = method


def run(a):
    require(digest(a.registration)==a.registration_sha256, 'Different physical recovery registration')
    reg=json.loads(a.registration.read_bytes())
    if a.stage=='probe':
        return probe(a,reg)
    if a.stage=='execute':
        return execute(a,reg)
    probes=[]
    for profile, overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':DISABLE_AVX512}),
                               ('native',{}), ('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                               ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':DISABLE_AVX512})]:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(overrides)
        for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
            env[k]='1'
        argv=[sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], '--profile', profile]
        probe_status=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if probe_status not in (0,3):
            raise RuntimeError('Source-weight probe failed for '+profile+' with exit '+str(probe_status))
        probes.append(dict(profile=profile,screen_passed=probe_status==0))
        publish(a.out/'numeric_profile_selection.json',dict(attempts=probes,
                criterion='First interior band on each grid is a prefilter. All 38 signed bands and both centers are verified during physical construction.'))
        if probe_status==0:
            return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No tested numeric runtime reproduced the two original interior-band SHA values')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    try:
        raise SystemExit(run(a))
    except Exception as err:
        publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(err).__name__,error=str(err),
              profile=a.profile,traceback=traceback.format_exc()[-4400:]))
        raise

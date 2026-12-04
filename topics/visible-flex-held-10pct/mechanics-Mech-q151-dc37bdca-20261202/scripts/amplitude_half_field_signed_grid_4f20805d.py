"""Install the observed native material grid for the existing canonical runtime replay."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

import amplitude_exact_native_runtime_4f20805d as runtime


def install(entry):
    if '-h' in sys.argv or '--help' in sys.argv:
        return
    a = runtime.args_for(sys.argv[1:])
    p = json.loads(a.plan.read_bytes())
    capture = p['captured_native_grid']
    member = capture['member']
    basename = Path(member).name
    if os.environ.get('Q151_EXACT_RUNTIME_CHILD') != '1':
        if runtime.sha(__file__) != p['operators'][Path(__file__).name]:
            raise ValueError('Changed material-grid installer')
        a.out.mkdir(parents=True, exist_ok=True)
        a.grid_dir.mkdir(parents=True, exist_ok=True)
        # Keep every temporary lane under a survey-owned subdirectory; do not alter
        # a cache populated by another task sharing the grid parent.
        private_grid = a.grid_dir / ('joint_phase_runtime_'+a.plan_sha[:16])
        private_grid.mkdir(exist_ok=True)
        a.grid_dir = private_grid
        sys.argv[sys.argv.index('--grid-dir')+1] = str(private_grid)
        target = a.grid_dir / basename
        for spec in capture['producers']:
            run, attempt, case, _, _ = spec['producer'].split('/')
            manifest = runtime.read_signed(a.base, f'results/runs/{run}/extension-{attempt}-{case}/run.json', spec['manifest_sha256'])
            payload = manifest['outputs'][member]
            if (str(manifest['run_id']) != run or manifest['case'] != case or
                    payload['sha256'] != capture['sha256'] or payload['bytes'] != capture['bytes'] or
                    payload['npy_raw_payload_sha256'] != capture['raw_payload_sha256']):
                raise ValueError('Changed captured native grid, source or numerical payload')
        if not target.exists():
            spec = capture['producers'][-1]['producer'].split('/')
            with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
                subprocess.run([sys.executable, str(a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'),
                                '--out', tmp, spec[3]], check=True)
                archive = Path(tmp) / (spec[3]+'.zip')
                if runtime.sha(archive) != spec[4]:
                    raise ValueError('Different transport archive for the captured source grid')
                with zipfile.ZipFile(archive) as z:
                    data = z.read(member)
                if hashlib.sha256(data).hexdigest() != capture['sha256'] or len(data) != capture['bytes']:
                    raise ValueError('Different native grid member')
                target.write_bytes(data)
        if runtime.sha(target) != capture['sha256']:
            raise ValueError('An existing native grid differs from the accepted source')
        # All 6 CPU variants × 3 feature settings of the signed selector may use
        # the captured NPZ on first entry. Its fresh lane subsequently rebuilds
        # from source; its reloaded lane keeps the captured array layout.
        for mode in range(18):
            for layout in ('fresh','reloaded'):
                lane = a.grid_dir/f'exact_runtime_{mode:02d}_{layout}'
                lane.mkdir(exist_ok=True)
                path = lane/basename
                if path.exists():
                    if runtime.sha(path) != capture['sha256']:
                        path.unlink()
                    else:
                        continue
                os.link(target, path)
        (a.out/'survey_native_grid.json').write_text(json.dumps(dict(grid_sha256=capture['sha256'],
            captured_grid_path=str(target), sources=capture['producers'], new_material_integrations=0,
            seeded_lanes=['fresh initial lookup','reloaded'], exact_selector_still_required=True), indent=2)+'\n')
    runtime.ensure_runtime(entry)

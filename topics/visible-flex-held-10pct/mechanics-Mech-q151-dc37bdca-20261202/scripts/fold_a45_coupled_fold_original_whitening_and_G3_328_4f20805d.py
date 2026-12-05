"""Resume the measured 45-degree coupled section using its own natural whitening error."""
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

import fold_a45_connected_pair_actual_center_4f20805d as original

branch, center, radial, require = original.branch, original.center, original.radial, original.require
archive = original.archive_reader
REGISTER = 'parameters/fold_a45_coupled_fold_original_whitening_and_G3_328_4f20805d.json'
SHA = '4eebf04b43cff365e79547ac928ab769ce73c6a76602fa0d5218cee20bc48812'


def restore(a, contract, temporary, reg):
    if a.resume != reg['producer']:
        require(a.resume, 'Expected an actual 45-degree predecessor')
        return branch.bound(branch.restore, __file__=__file__)(a, contract, temporary)
    mf = reg['manifest']
    raw = archive.original(a.base / mf['path'], mf['sha256'])
    require(len(raw) == mf['bytes'] and
            hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == mf['git_blob'],
            'Different 45-degree attempt manifest')
    m = json.loads(raw)
    require(str(m['run_id']) == str(reg['run_id']) and str(m['attempt']) == '1' and
            m['case'] == reg['case'] and m['solver_step'] == 'failure' and
            m['source_sha'] == reg['source_commit'] and m['script_sha256'] == reg['entry'][1] and
            a.request_sha in m['job']['args'] and all(m['outputs'][k] == v for k,v in reg['source_files'].items()),
            'Different partial center or source rule')
    with TemporaryDirectory(dir=temporary) as reader:
        path = Path(reader) / 'center.zip'
        archive.archive_download(reg, path)
        with ZipFile(path) as pack:
            def read(name):
                data = pack.read(name)
                item = m['outputs'][name]
                require(len(data) == item['bytes'] and archive.digest(data) == item['sha256'],
                        'Changed source checkpoint '+name)
                return data
            identity = json.loads(read('identity.json'))
            error = json.loads(read('incomplete.json'))
            saved = json.loads(read('material_registration.json'))
            require(identity['contract'] == contract and identity['request_sha256'] == a.request_sha and
                    error['exception'] == 'AttributeError' and 'reference_whitening_error' in error['reason'] and
                    saved['complete_natural_whitening_inf'] == reg['registered_whitening_inf'],
                    'Different recorded failure or physical frame')
            for name in m['outputs']:
                if name.startswith('points/'):
                    relative = Path(name)
                    require(not relative.is_absolute() and '..' not in relative.parts, 'Invalid physical source path')
                    target = a.out / relative
                    target.parent.mkdir(exist_ok=True, parents=True)
                    target.write_bytes(read(name))
    radial.save(a.out/'original_center_recovery.json', dict(producer=reg['producer'], original_run_sha256=mf['sha256'],
        physical_contract=contract, physical_request_sha256=a.request_sha, original_entry_sha256=reg['entry'][1],
        current_entry_sha256=radial.sha(Path(__file__)), original_whitening_inf=reg['registered_whitening_inf']))


def run(a, plan, tmp):
    reg = json.loads(archive.original(a.base / REGISTER, SHA))
    archive.original(a.base / reg['entry'][0], reg['entry'][1])
    require(a.request_sha == reg['physical_request'][1] and
            radial.sha(a.base/reg['physical_request'][0]) == a.request_sha, 'Different original 45-degree physical request')
    contract = branch.nested.signature([a.request_sha, reg['entry'][1], plan['seed_state']])
    require(contract == reg['physical_contract'], 'Different immutable physical contract')
    def frame(a, p, tmp):
        setup, state = original.source_frame(a, p, tmp)
        error = float(state['complete_natural_whitening_inf'])
        require(state['natural_h_mm'] == .034 and 0 <= error < 1e-5, 'Different 45-degree natural whitening')
        a.reference_whitening_error = error
        return setup, state
    src = inspect.getsource(center.run)
    edits = [
        ('contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p[\'seed_state\']])',
         'contract=measured_contract'),
        ('branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)',
         'restore_registered(a,contract,tmp,registration)'),
        ('K=65,M=9,angle_deg=90,native_grid=raw', 'K=65,M=9,angle_deg=a.angle,native_grid=raw')]
    for old, new in edits:
        require(src.count(old) == 1, 'Different coupled source expression: '+old)
        src = src.replace(old, new)
    sections = branch.bound(center.roots.make_section_solver, section=original.section, branch=branch)
    env = dict(center.run.__globals__, __file__=__file__, frame=frame, seed=original.restored_seed,
               roots=SimpleNamespace(make_section_solver=sections), section=original.section, branch=branch,
               measured_contract=contract, restore_registered=restore, registration=reg)
    exec(compile(src, __file__+'::measured_fold', 'exec'), env)
    try:
        return env['run'](a,plan,tmp)
    finally:
        path = a.out/'connected_fold.json'
        if path.is_file():
            report = json.loads(path.read_bytes())
            print('measured_fold_status '+json.dumps(dict(source_sha256=radial.sha(path),status=report.get('status'),
                  local_fold_h_mm=report['local_fold_h_mm'], actual_centers=list(report['measured_centers']),
                  measured_trials=len(report['trials'])),allow_nan=False),flush=True)


if __name__ == '__main__':
    branch.bound(branch.main, __file__=__file__, run=run)()

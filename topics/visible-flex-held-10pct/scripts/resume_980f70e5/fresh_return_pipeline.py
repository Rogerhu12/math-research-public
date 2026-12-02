"""Replay the signed fresh 45-column target through the original annulus, shoulder, native F/J and physical directions."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TOPIC_SCRIPTS = Path(os.environ.get('HELD10_TOPIC_SCRIPTS', HERE.parent))
sys.path.insert(0, str(TOPIC_SCRIPTS / 'resume_a1252693/twofold'))
from e459_feedback import current_field, digest, read, run, write

TARGET = 'e86e2435853a6cb30a33766f7b0f58eb4c4d70cc4c79c72ad147e91daec23da5'
CENTER_COLUMNS = '39f2f386da2114c5b3afe292df998ab501798ecd799f97461619e1060c23e799'
CENTER_QUAD = 'e3d7a77cde9884ec5ee3844ffb007a7c9805bb40898f5373fe10d6d47c8cd44b'
CENTER_FIELD = 'a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f'
REF = '5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
STAGES = ('ring', 'shoulder', 'native', 'quad', 'single', 'bind', 'columns')


def stage_paths(stage):
    core = ('annulus', 'quartic.jsonl', 'commands.jsonl', 'stages.jsonl', 'source-identity.json', 'rules-read-heads.txt')
    shoulder = ('shoulder', 'measured.json')
    native = ('native/native', 'native/root', 'native/final-wire', 'native/original-root.json',
              'native/inputs.json', 'native/commands.jsonl')
    quad = ('quad', 'native/root-quad', 'native/jets-quad', 'native/cut-quad', 'native/outer-quad',
            'native/quad-commands.jsonl', 'native/quad-reentry.json')
    if stage == 'ring':
        return core
    if stage == 'shoulder':
        return core + shoulder
    if stage == 'native':
        return core + native
    if stage == 'quad':
        return core + native + quad
    if stage == 'single':
        return core + shoulder + ('shoulder-only',)
    if stage == 'bind':
        return core + shoulder + ('shoulder-only', 'shoulder-bound')
    return core + shoulder + native + quad + ('shoulder-only', 'shoulder-bound', 'columns')


def checkpoint(out, stage, *, target=TARGET, earned_case=None, parent_artifact='15589554169', extra=()):
    names = stage_paths(stage) + tuple(extra)
    if earned_case is not None:
        names += ('earned-null-pair.json', 'actual-spectra.json', 'verified.json', 'null-return-commands.jsonl')
    paths = [name for name in names if (out/name).exists()]
    sources = {}
    for name in paths:
        path = out / name
        for file in ([path] if path.is_file() else path.rglob('*.json')):
            if file.is_file() and file.stat().st_size < 100000:
                sources[str(file.relative_to(out))] = digest(file)
    report = out / ('checkpoint-' + stage + '.json')
    write(report, dict(phase=stage, snapshot_utc=datetime.now(timezone.utc).isoformat(), original_root=str(out),
         parent_center_artifact=parent_artifact, reference_artifact='15490943896', target=target,
         included=paths, small_receipts=sources))
    tar = out / ('checkpoint-' + stage + '.tgz')
    subprocess.run(['tar','-I','gzip -1','-cf',str(tar),'-C',str(out),*paths,report.name], check=True)
    print('EARNED_STAGE_ARCHIVE', stage, digest(tar), flush=True)


def verify_files(center, work, target, expected_target=TARGET):
    prior = center / 'strong-quad-native'
    rev = read(center / 'spectral-strong-return/final.json')
    anchor = center / 'spectral-strong-return' / rev['field']
    base = work / 'reference/replay/field-021.npz'
    assert digest(target) == expected_target and digest(base) == REF
    assert digest(center / 'strong-columns/receipt.json') == CENTER_COLUMNS
    assert digest(prior / 'result.json') == CENTER_QUAD
    assert digest(anchor) == rev['field_sha256'] == read(prior/'result.json')['field'] == CENTER_FIELD
    return base, anchor, prior


def physical_stage(phase, work, out, source, target, anchor, prior, prior_quad, row, field, geometry, workers, factors, *, earned_selector=None, earned_case=None):
    standard = TOPIC_SCRIPTS / 'resume_980f70e5'
    center = source
    if bool(earned_selector)!=bool(earned_case):raise ValueError('The fractional root requires its signed selector and case')
    selection=['--earned-selector',earned_selector,'--earned-case',earned_case] if earned_selector else []
    base = work / 'reference/replay/field-021.npz'
    assert digest(base) == REF and digest(prior/'result.json') == prior_quad
    ring, native, quad = out/'annulus', out/'native', out/'quad'
    shoulder = out/'shoulder/dirichlet-001'
    single, bound, columns = out/'shoulder-only', out/'shoulder-bound', out/'columns'
    ledger = out/'commands.jsonl'
    if phase == 'native':
        templates = [path.parent for path in (center/'template').rglob('design.json')
                     if digest(path) == '8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d']
        assert len(templates) == 1
        run(ledger, 'all 1152 original stages and a fresh final F/J at the new field', standard/'new_affine_native.py',
            '--ring', ring, '--target', target, '--base-field', base, '--anchor-field', anchor,
            '--port', work/'reference/port32/linear-port.json', '--prior', prior, '--quad-prior-sha256', prior_quad,
            '--template', templates[0], '--factory', center/'factory/bundle/topics/visible-flexible-closed-surface',
            '--chord', center/'source-work/chord-source', '--out', native, '--workers', workers, '--span', 12, '--root-only', *selection)
        rec = read(native/'original-root.json'); assert rec['field'] == digest(field) and rec['metric'] == row['metric']
        for suffix,key in [('input','input'), ('output','output'), ('output.parallel.json','FJ_receipt')]:
            assert digest(native/'final-wire'/('004.'+suffix)) == rec[key]
    elif phase == 'quad':
        run(ledger, 'binary128 all-node tangent, physical cut and original exterior', standard/'quad_affine_native.py',
            '--ring', ring, '--target', target, '--native', native, '--out', quad, *selection)
        gate = read(native/'quad-reentry.json')['reentry']
        assert gate['accepted'] and read(quad/'result.json')['reentry'] == gate
    elif phase == 'single':
        run(ledger, '32 original one-sided shoulder variational columns', standard/'shoulder_only_dn.py', 'solve',
            '--field', field, '--geometry', geometry, '--shoulder', shoulder,
            '--source', center/'native-shoulder/bundle/topics/visible-flexible-closed-surface',
            '--workspace', factors, '--out', single)
    elif phase == 'bind':
        run(ledger, 'bind the actual shoulder to its verified exterior', standard/'shoulder_only_dn.py', 'bind',
            '--field', field, '--geometry', geometry, '--shoulder', shoulder,
            '--one-sided', single/'shoulder-only.npz', '--native', quad, '--out', bound)
    elif phase == 'columns':
        run(ledger, '13 macro and all 32 physical height directions at the actual new center', standard/'new_physical_columns.py',
            '--field', field, '--geometry', geometry, '--history', ring/'history.json',
            '--native', quad, '--shoulder', shoulder, '--shoulder-dn', bound/'shoulder-dn.npz', '--out', columns)
        result = read(columns/'receipt.json')
        assert result['field'] == digest(field) and result['shape'] == [98,45] and result['cases'] == 45
        assert result['true_cut'] == read(quad/'result.json')['cut'] and result['actual_outer'] == read(quad/'result.json')['outer']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, required=True, help='Contains the restored center/ and original reference/')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--phase', choices=(*STAGES, 'check', 'archive'), required=True)
    parser.add_argument('--checkpoint', choices=STAGES)
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--earned-null', choices=('keep','floor2990'),
        help='Continue a fully archived, authenticated annulus and shoulder at this signed nullspace target')
    args = parser.parse_args()
    work, out = args.work.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    standard = TOPIC_SCRIPTS / 'resume_980f70e5'
    token = TARGET
    target = standard / 'parameters/cloud-two-direction-target.json'
    if args.earned_null is not None:
        from null_target_return import CASES
        token = CASES[args.earned_null]['target']
        target = standard / 'parameters' / ('cloud-null-'+args.earned_null+'-target.json')
        authenticated = read(out/'earned-null-pair.json')
        assert authenticated['target'] == token and authenticated['case'] == args.earned_null
        assert authenticated['actual_spectra'] == digest(out/'actual-spectra.json')
        assert authenticated['measured'] == digest(out/'measured.json')
        if args.phase in ('check','ring','shoulder'):
            parser.error('The authenticated pair already contains the complete original annulus and shoulder')
    if args.phase == 'archive':
        if not args.checkpoint:
            parser.error('A checkpoint phase is required for archiving')
        checkpoint(out, args.checkpoint, target=token, earned_case=args.earned_null)
        return
    center = work / 'center'
    base, anchor, prior = verify_files(center, work, target, token)
    ring, native, quad = out/'annulus', out/'native', out/'quad'
    shoulder = out/'shoulder/dirichlet-001'
    single, bound, columns = out/'shoulder-only', out/'shoulder-bound', out/'columns'
    ledger = out/'commands.jsonl'
    if args.phase == 'check':
        for p in (standard/'quad_native_prior.py', standard/'new_affine_native.py', HERE/'plane_quartic_step.py'):
            assert p.is_file(), p
        assert '--quad-prior-sha256' in (standard/'new_affine_native.py').read_text()
        run(ledger, 'authenticate original 45 directions and both actual center data', HERE/'fresh_joint_return.py',
            '--center', center, '--work', work, '--target', target, '--out', out, '--phase', 'check',
            '--line-search','two')
        write(out/'source-identity.json', dict(commit=os.environ.get('GITHUB_SHA'), target=TARGET, center_quad=CENTER_QUAD,
            center_columns=CENTER_COLUMNS, center_field=CENTER_FIELD, reference=REF,
            base_sources={p.name:digest(p) for p in [Path(__file__),HERE/'fresh_joint_return.py', HERE/'plane_quartic_step.py',
                standard/'quartic_macro_solve.py',standard/'new_affine_native.py',standard/'quad_native_prior.py',
                standard/'quad_affine_native.py',standard/'shoulder_only_dn.py',standard/'new_physical_columns.py']}))
        return
    if args.phase in ('ring','shoulder'):
        run(ledger, 'original equations of the '+args.phase, HERE/'fresh_joint_return.py',
            '--center', center, '--work', work, '--target', target, '--out', out, '--phase', args.phase,
            '--line-search', 'two')
    row, field, geometry = current_field(ring, target)
    assert row['anchor_field_sha256'] == CENTER_FIELD and row['native_boundary_sha256'] == read(prior/'result.json')['cut']
    if args.earned_null is not None:
        assert digest(field) == authenticated['field'] and digest(geometry) == authenticated['geometry']
        assert row['metric'] == authenticated['metric'] and row['target_sha256'] == token
    physical_stage(args.phase, work, out, center, target, anchor, prior, CENTER_QUAD, row, field, geometry, args.workers, work/'e86e-one-sided-factors')
    progress = dict(phase=args.phase, field=digest(field), geometry=digest(geometry), metric=row['metric'],
                    target=token, prior_quad=CENTER_QUAD, utc=datetime.now(timezone.utc).isoformat())
    with (out/'stages.jsonl').open('a') as handle:
        handle.write(json.dumps(progress)+'\n')
    print('ORIGINAL_FRESH_STAGE',json.dumps(progress),flush=True)


def refresh_rules():
    path = Path(os.environ['RUNNER_TEMP']) / 'rules'
    topic = os.environ['TOPIC']
    command = ['git', '-C', str(path)]
    subprocess.run([*command, 'pull', '--rebase', 'origin', 'main'], check=True)
    files = ('README.md', topic+'/README.md')
    subprocess.run([*command, 'diff', '--exit-code', os.environ['RULES_READ'], 'HEAD', '--', *files], check=True)
    head = subprocess.check_output([*command, 'rev-parse', 'HEAD'], text=True).strip()
    values = {name:digest(path/name) for name in files}
    record = dict(head=head, utc=datetime.now(timezone.utc).isoformat(), read=values)
    out = Path(sys.argv[sys.argv.index('--out')+1]).resolve()/'rules-read-heads.txt'
    with out.open('a') as handle:
        handle.write(json.dumps(record)+'\n')


def watched_stage(driver=None):
    import signal
    refresh_rules()
    args = [word for word in sys.argv[1:] if word != '--watch-rules']
    proc = subprocess.Popen([sys.executable,'-u',str(Path(__file__).resolve() if driver is None else Path(driver).resolve()),*args], start_new_session=True)
    try:
        while True:
            try:
                code = proc.wait(timeout=1500)
                break
            except subprocess.TimeoutExpired:
                refresh_rules()
    finally:
        if proc.poll() is None:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
    refresh_rules()
    if code:
        raise SystemExit(code)


if __name__ == '__main__':
    if '--watch-rules' in sys.argv:
        watched_stage()
    else:
        main()

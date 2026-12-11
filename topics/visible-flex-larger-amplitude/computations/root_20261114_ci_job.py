# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/root_20261114_public_job.py','13a48e03b2a6e3196f5f93209842c5b0ce751780f9375b2e0c64e42fa1837ce1','50c6883f2699c3766ff728b1a3c8da061ec1648c35c056906a5e9f10558829e8',[[1, 2, '"""Run one explicitly recorded numerical job on the public rule-14 runner.\n'], [22, 23, 'import root_20261114_ci_prepare as preparation\n'], [50, 51, "        restored = preparation.prepare(repo, work, out / 'preparation.json',\n                                       restore_a_raw=args.plan is not None)\n        bindings = dict(PYTHON=sys.executable, RUNTIME_TOPIC=restored['runtime_topic'],\n                        SOURCE_TOPIC=restored['source_topic'], OUT_DIR=str(out), WORK=str(work))\n"], [56, 70, ''], [81, 87, '        code = subprocess.run(command, cwd=cwd, check=False).returncode\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

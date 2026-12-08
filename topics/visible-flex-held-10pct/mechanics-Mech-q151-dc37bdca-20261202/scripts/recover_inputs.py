"""Recover the original R152 fields and the byte-identical published cap basis.

The cache is external, disposable, and contains no credentials. Pass --cache
PATH. HELD10_GH_TOKEN may be supplied to the upstream artifact downloader.
"""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys
import time

SCRIPTS=Path(__file__).resolve().parents[2]/'scripts'
Q20=SCRIPTS/'resume_605683e0/q20'
ARCHIVES={
    '15391678210':'0f9c787abcf06f5961522d07114b4d9905a601b12d6e3170cd09ea6f88106ed4',
    '15391484434':'b5997cb3f2c0419ea33d4ef2c00e68b107d474284a0a023cfff90aaa8c009e02',
    '15390973981':'1f4f6677b90d608b2d100aae7a8202b5bbfcec34f23459e55a030442e9b9d10f',
}
INPUTS={
    '15391678210/cap-field.npz':'0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77',
    '15391484434/tensor.npz':'8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07',
    '15390973981/unjoined-fit-data.npz':'61512aaf2d4ab1524f3a1aef623ac98dca8af438d153145e43d1017156cb0a9e',
}
CANONICAL_ARTIFACT='15480168552'  # Five-mesh source run 46635492522 also archived its joined cap.
CANONICAL_ZIP='caeb8374193b014e8937d519fd6687615fd3eaaf0beacfe72697689760190735'
BASIS='96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e'


def matches(path,expected):
    if not path.is_file():
        return False
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()==expected


def archived_basis(cache,stage,rate_wait_deadline=None):
    if rate_wait_deadline is None:
        rate_wait_deadline=time.time()+3600.
    zip_path=cache/(CANONICAL_ARTIFACT+'.zip')
    if not zip_path.is_file():
        subprocess.run([sys.executable,Path(__file__).resolve().with_name('recover_artifacts_with_official_rate_limit_wait_4f20805d.py'),
                        '--rate-wait-deadline',str(rate_wait_deadline),'--out',cache,CANONICAL_ARTIFACT],check=True)
    if not matches(zip_path,CANONICAL_ZIP):
        raise RuntimeError('Canonical joined-cap archive SHA-256 mismatch')
    with ZipFile(zip_path) as package:
        member,=[p for p in package.namelist()
                 if PurePosixPath(p).name=='cartesian-cap-basis.npz']
        (stage/'cartesian-cap-basis.npz').write_bytes(package.read(member))
        definition=PurePosixPath(member).with_name('definition.json').as_posix()
        (stage/'definition.json').write_bytes(package.read(definition))
    if not matches(stage/'cartesian-cap-basis.npz',BASIS):
        raise RuntimeError('Canonical artifact contains a different cap basis')


def recover(cache,force_archive=False):
    rate_wait_deadline=time.time()+3600.
    cache=cache.expanduser().resolve()
    cache.mkdir(exist_ok=True,parents=True)
    needed=[rel.split('/')[0] for rel,sha in INPUTS.items() if not matches(cache/rel,sha)]
    if needed:
        subprocess.run([sys.executable,Path(__file__).resolve().with_name('recover_artifacts_with_official_rate_limit_wait_4f20805d.py'),
                        '--rate-wait-deadline',str(rate_wait_deadline),'--out',cache,*needed],check=True)
    for filename,sha in INPUTS.items():
        if not matches(cache/filename,sha):
            raise RuntimeError(f'Wrong or missing original q151 field: {filename}')
    for artifact,sha in ARCHIVES.items():
        archive=cache/(artifact+'.zip')
        if archive.exists() and not matches(archive,sha):
            raise RuntimeError(f'Original q151 archive hash mismatch: {artifact}')
    joined=cache/'joined/cartesian-cap-basis.npz'
    if force_archive or not matches(joined,BASIS):
        joined.parent.mkdir(exist_ok=True,parents=True)
        # Fit into a private stage. A runner-dependent numerical fit can never
        # replace the actual mechanics input unless its full SHA-256 agrees.
        with TemporaryDirectory(dir=joined.parent) as tmp:
            stage=Path(tmp)
            candidate=stage/joined.name
            if not force_archive and not (cache/(CANONICAL_ARTIFACT+'.zip')).exists():
                subprocess.run([sys.executable,Q20/'regular_tensor_cap.py',
                                '--tensor',cache/'15391484434/tensor.npz',
                                '--capstate',cache/'15391678210/cap-field.npz',
                                '--disk',cache/'15390973981/unjoined-fit-data.npz',
                                '--angular','127','--radial','24','--order','8',
                                '--out',stage],check=False)
            if not matches(candidate,BASIS):
                print('Restoring published joined cap from run 46635492522, artifact '+CANONICAL_ARTIFACT,flush=True)
                archived_basis(cache,stage,rate_wait_deadline)
            if not matches(candidate,BASIS):
                raise RuntimeError('Joined cap basis SHA-256 mismatch')
            (stage/'definition.json').replace(joined.parent/'definition.json')
            candidate.replace(joined)
    print('Verified three original fields and the exact R152 joined cap basis.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--archived-basis',action='store_true',
                   help='Recover the exact published join directly, independent of the local fit.')
    args=p.parse_args()
    recover(args.cache,args.archived_basis)
    from preload_preserved_H080_native_inputs_at_registered_paths_4f20805d import prepare
    prepare(args.cache)

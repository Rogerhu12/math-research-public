"""Download the three original R152 artifacts and rebuild the joined cap basis.

The cache is external, disposable, and contains no credentials. Pass --cache
PATH. HELD10_GH_TOKEN may be supplied to the upstream artifact downloader.
"""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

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
BASIS='96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e'


def matches(path,expected):
    if not path.is_file():
        return False
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()==expected


def recover(cache):
    cache=cache.expanduser().resolve()
    cache.mkdir(exist_ok=True,parents=True)
    needed=[rel.split('/')[0] for rel,sha in INPUTS.items() if not matches(cache/rel,sha)]
    if needed:
        subprocess.run([sys.executable,SCRIPTS/'resume_a1252693/recover_artifacts.py',
                        '--out',cache,*needed],check=True)
    for filename,sha in INPUTS.items():
        if not matches(cache/filename,sha):
            raise RuntimeError(f'Wrong or missing original q151 field: {filename}')
    for artifact,sha in ARCHIVES.items():
        archive=cache/(artifact+'.zip')
        if archive.exists() and not matches(archive,sha):
            raise RuntimeError(f'Original q151 archive hash mismatch: {artifact}')
    joined=cache/'joined/cartesian-cap-basis.npz'
    if not matches(joined,BASIS):
        subprocess.run([sys.executable,Q20/'regular_tensor_cap.py',
                        '--tensor',cache/'15391484434/tensor.npz',
                        '--capstate',cache/'15391678210/cap-field.npz',
                        '--disk',cache/'15390973981/unjoined-fit-data.npz',
                        '--angular','127','--radial','24','--order','8',
                        '--out',joined.parent],check=True)
    if not matches(joined,BASIS):
        raise RuntimeError('Joined cap basis hash mismatch. Use NumPy 2.3.5 and SciPy 1.17.0 with OPENBLAS_NUM_THREADS=1.')
    print('Verified three original fields and the exact R152 joined cap basis.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    recover(p.parse_args().cache)

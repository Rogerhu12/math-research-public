"""Reproduce remaining Ritz convergence checks; large arrays stay outside git.

This file is also the driver used by the second Actions matrix. All reported
candidate equilibria are checked in enlarged spaces, with unchanged geometry.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
A90_ARTIFACT = 15523140543
A90_ZIP_SHA = 'bca5320504152174b3538cc7bc62b2aacbb86b585285b73d3bf10052dcadbefe'


def invoke(script, cache, out, *args):
    cmd = [sys.executable, str(HERE / script), '--cache', str(cache), '--out', str(out), *map(str, args)]
    print('RUN', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def original_a90(cache, out, hold):
    archive = cache / f'{A90_ARTIFACT}.zip'
    if not archive.exists():
        downloader = HERE.parents[1] / 'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable, str(downloader), '--out', str(cache), str(A90_ARTIFACT)], check=True)
    digest = hashlib.file_digest(archive.open('rb'), 'sha256').hexdigest()
    if digest != A90_ZIP_SHA:
        raise RuntimeError('The saved first-run A90 states have the wrong archive SHA-256')
    with ZipFile(archive) as bundle:
        members = [p for p in bundle.namelist() if Path(p).name.startswith(f'q151-{hold}-fine-') and p.endswith('-a90.npz')]
        if len(members) != 1:
            raise RuntimeError(f'Expected one original {hold} A90 state, found {members}')
        payload = bundle.read(members[0])
    target = cache / f'original-A90-{hold}.npz'
    target.write_bytes(payload)
    (out / 'a90-source.json').write_text(json.dumps(dict(source_run=46709564962, artifact=A90_ARTIFACT,
        archive_sha256=digest, member=members[0], state_sha256=hashlib.sha256(payload).hexdigest()), indent=2)+'\n')
    return target


def held(cache, out, width):
    for level, K, M in [('fine', 24, 10), ('extra', 32, 12)]:
        invoke('held_path.py', cache, out, '--level', level, '--basis', f'{K},{M}',
               '--phase-symmetry', '--width', width, '--fix-amplitude', '--angles', '0,30,45,60,90',
               '--hessian-angles', '45,90' if width == .05 else '')
        state, = out.glob(f'*k{K}-m{M}*fullLobe-forward-90.npz')
        invoke('held_peak.py', cache, out/f'peak-K{K}.json', '--width', width, '--source-knots',
               '--grid', '256,96,256', '--inputs', state)
    if width == .05:
        invoke('held_path.py', cache, out, '--level', 'extra', '--basis', '48,14',
               '--phase-symmetry', '--width', width, '--fix-amplitude', '--angles', '0,30,45,60,90',
               '--reverse', '--hessian-angles', '45,90')
        state, = out.glob('*k48-m14*fullLobe-forward-90.npz')
        invoke('held_peak.py', cache, out/'peak-K48.json', '--width', width, '--source-knots',
               '--grid', '256,96,256', '--inputs', state)
    else:
        invoke('held_path.py', cache, out, '--level', 'extra', '--basis', '32,12',
               '--phase-symmetry', '--width', width, '--angles', '0,30,45,55,90', '--hessian-angles', '')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--case', required=True, choices=['held-narrow','held-main','held-wide','angle-only',
        'a90-both','a90-one','a90-free','revolution-enriched','release-medium'])
    args=p.parse_args();cache=args.cache.resolve();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    case=args.case
    if case.startswith('held-'):
        held(cache,out,{'held-narrow':.025,'held-main':.05,'held-wide':.1}[case])
    elif case=='angle-only':
        for level,K,M in [('fine',24,10),('extra',32,12)]:
            invoke('held_path.py',cache,out,'--level',level,'--basis',f'{K},{M}','--phase-symmetry',
                   '--width',.05,'--angles','0,15,30,40,45,50,55,75,90','--reverse','--hessian-angles','30,45')
    elif case.startswith('a90-'):
        hold=case[4:];state=original_a90(cache,out,hold)
        shared=['--hold',hold,'--same-preload','--a90-enrichment','--reference-mode','--angles','90',
                '--resume',state,'--hessian','positive']
        invoke('release_driver.py',cache,out,'--level','fine','--basis','24,10',*shared)
        invoke('release_driver.py',cache,out,'--level','extra','--basis','32,12',
               '--phase-offset',.5,'--seed',881,*shared)
    elif case=='revolution-enriched':
        invoke('release_driver.py',cache,out,'--level','fine','--natural','revolution','--hold','free',
               '--angles','0','--hessian','all')
        low,=out.glob('revolution-free-fine-*-k8-m10-*-a0.npz')
        invoke('release_driver.py',cache,out,'--level','extra','--basis','24,14','--natural','revolution',
               '--hold','free','--angles','0','--symmetric','--resume',low,'--hessian','positive')
        invoke('release_driver.py',cache,out,'--level','fine','--basis','32,14','--natural','revolution',
               '--hold','free','--angles','0','--symmetric','--hessian','positive')
    else:
        for hold in ['both','one','free']:
            invoke('release_driver.py',cache,out,'--level','medium','--hold',hold,'--same-preload',
                   '--angles','15,45,75,90,89.5,90.5','--hessian','positive')


if __name__=='__main__':
    main()

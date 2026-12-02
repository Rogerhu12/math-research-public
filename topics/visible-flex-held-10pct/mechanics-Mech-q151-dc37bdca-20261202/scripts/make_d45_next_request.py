"""Build a single-level D45 continuation request from a verified full Actions archive."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from run_d150_45_refinement import LEVELS
from run_held_ultrafine import tag


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--run-receipt', required=True, type=Path, help='Published results/runs/RUN/held-d150-45/run.json')
    parser.add_argument('--coarse-run-receipt', type=Path, help='Earlier published run.json if its G4 is absent from this archive')
    parser.add_argument('--artifact-metadata', required=True, type=Path, help='Saved GitHub Actions artifact API JSON')
    args = parser.parse_args()
    receipt_data = args.run_receipt.read_bytes()
    receipt = json.loads(receipt_data)
    artifact = json.loads(args.artifact_metadata.read_text())
    run = int(receipt['run_id'])
    source = receipt['source_sha']
    api_run = artifact['workflow_run']
    if (receipt['job'] != 'held-d150-45' or int(api_run['id']) != run or
            api_run['head_sha'] != source or artifact['name'] != f'q151-mechanics-held-d150-45-{run}'):
        raise ValueError('Official numerical receipt and full artifact metadata disagree')
    with args.archive.open('rb') as file:
        checksum = hashlib.file_digest(file,'sha256').hexdigest()
    if 'sha256:' + checksum != artifact['digest']:
        raise ValueError('Archive hash does not match Actions metadata')
    with ZipFile(args.archive) as z:
        def data(name):
            member, = [n for n in z.namelist() if Path(n).name == name]
            payload = z.read(member)
            if hashlib.sha256(payload).hexdigest() != receipt['hashes'][name]:
                raise ValueError(f'Artifact member disagrees with published receipt: {name}')
            return payload

        summary = data('D150-45-adjacent.json')
        levels = json.loads(summary)['levels']
        prior, current = levels[-2:]
        k = current['K']
        if k not in (144,160,176) or prior['K'] != k-16 or not current['stationarityTargetMet']:
            raise ValueError('Expected a stationary K144, K160 or K176 continuation source')
        if not 0 <= current['projectedGradientInf'] <= 2.e-5:
            raise ValueError('Source failed the held stationarity tolerance')
        configurations = {lev[0]:lev for lev in LEVELS}
        name = f'D150-normalized-{tag(configurations[k])}-forward-45.npz'
        state_sha = hashlib.sha256(data(name)).hexdigest()
        names = [f'D150-K{level}-G4.json' for level in (k-16,k)]
        sha, external = {}, {}
        members = {Path(n).name for n in z.namelist()}
        for peak in names:
            if peak in members:
                sha[peak] = hashlib.sha256(data(peak)).hexdigest()
                continue
            if peak != names[0] or args.coarse_run_receipt is None:
                raise ValueError(f'No authenticated source for {peak}')
            prior_data = args.coarse_run_receipt.read_bytes()
            prior_receipt = json.loads(prior_data)
            earlier = (args.coarse_run_receipt.parent / peak).read_bytes()
            sha[peak] = hashlib.sha256(earlier).hexdigest()
            if prior_receipt['job'] != 'held-d150-45' or prior_receipt['hashes'][peak] != sha[peak]:
                raise ValueError(f'Earlier G4 does not match its published receipt: {peak}')
            external[peak] = dict(run=int(prior_receipt['run_id']),source_sha=prior_receipt['source_sha'],
                                  run_receipt_sha256=hashlib.sha256(prior_data).hexdigest())
    result = dict(size='D150', phaseDeg=45, K=k, nextK=k+16, run=run,
                  source_sha=source, run_receipt_sha256=hashlib.sha256(receipt_data).hexdigest(),
                  artifact=artifact['id'], sha256=checksum, state=name, state_sha256=state_sha,
                  summary_sha256=hashlib.sha256(summary).hexdigest(), g4_sha256=sha, published_g4=external, hessianSeed=15137, hessianTolerance=2.e-5,
                  hessian_step_factors=[512,256,128,64,32,16,8,4,2,1,.5,.25,.125],
                  levels=[configurations[k+16]], criteria=dict(projectedGradient=2.e-5,
                          energyAndTorque=.01,signedStrainsAndVonMises=.02,perFaceGlobalAndCollar=.02))
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__ == '__main__':
    main()

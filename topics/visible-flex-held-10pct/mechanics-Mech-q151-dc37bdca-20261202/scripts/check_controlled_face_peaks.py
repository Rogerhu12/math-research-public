"""Compare physical-face area extrema in two saved controlled-shell G4 audits."""
import argparse
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGIONS = {'global': ('strainMin','strainMax','vmMaxMPa'),
           'collar': ('collarStrainMin','collarStrainMax','collarVmMaxMPa')}


def read_peak(path):
    path = path.resolve()
    receipt = json.loads((path.parent/'run.json').read_text())
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != receipt['hashes'][path.name]:
        raise ValueError(f'Peak SHA-256 mismatch: {path.name}')
    label = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    return json.loads(data), dict(path=label.as_posix(), sha256=digest,
                                  run=int(receipt['run_id']), sourceCommit=receipt['source_sha'])


def compare_faces(old, new):
    def relative(prev, current):
        if not math.isfinite(prev) or not math.isfinite(current) or current == 0:
            raise ValueError('A physical-face relative peak requires a finite nonzero fine value')
        return abs(prev-current)/abs(current)

    rows = {}
    for face in ('exterior','interior'):
        c, f = old['byPhysicalFace'][face], new['byPhysicalFace'][face]
        signed = {}
        rows[face] = dict(signedAndVMDeltas=signed)
        for region, (lo, hi, vm) in REGIONS.items():
            for key in (lo,hi,vm):
                signed[key] = relative(c[key], f[key])
            v0 = max(abs(c[lo]), abs(c[hi]))
            v1 = max(abs(f[lo]), abs(f[hi]))
            rows[face][region] = dict(coarseAbsStrain=v0, fineAbsStrain=v1, coarseVMMPa=c[vm],
                                      fineVMMPa=f[vm], relativeAbsStrain=relative(v0,v1),
                                      relativeVM=signed[vm])
    return rows


def compare(coarse, fine):
    a, b = read_peak(coarse), read_peak(fine)
    old, new = a[0], b[0]
    size = new['input'].split('-')[0]
    if size != old['input'].split('-')[0] or new['localElements'] <= old['localElements']:
        raise ValueError('The inputs must have the same size and increasing local refinement')
    for key in ('widthD','bodyDivisions','collarDivisions','azimuths','reintegrationGaussOrder'):
        if old[key] != new[key]:
            raise ValueError(f'Inconsistent G4 settings: {key}')

    rows = compare_faces(old, new)
    return dict(size=size, phaseDeg=90, coarse=old['localElements'], fine=new['localElements'],
                comparison='absolute difference divided by the finer absolute value',
                inputs=[a[1],b[1]], byPhysicalFace=rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('coarse', type=Path)
    p.add_argument('fine', type=Path)
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    result = json.dumps(compare(args.coarse,args.fine), indent=2, allow_nan=False)+'\n'
    if args.out:
        args.out.write_text(result)
    else:
        print(result, end='')

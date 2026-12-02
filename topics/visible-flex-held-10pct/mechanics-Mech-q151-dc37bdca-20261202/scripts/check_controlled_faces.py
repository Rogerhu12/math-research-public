"""Audit each physical-face clamp trace in saved controlled-shell receipts.

This standard-library reader performs no geometry evaluation or equilibrium
solve. It preserves the original envelope decision and independently checks
all 24 signed-strain/VM entries on the two faces and two hemispheres.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path


FIELDS = ('strainMin', 'strainMax', 'vmMaxMPa')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit(path):
    path = path.resolve()
    summary = json.loads(path.read_text())
    receipt_path = path.parent/'run.json'
    receipt = json.loads(receipt_path.read_text())
    if receipt['hashes'][path.name] != sha(path):
        raise ValueError('Summary SHA-256 differs from the original run receipt')
    coarse, fine = summary['levels'][-2:]
    a, b = coarse['oneSidedClampTraces'], fine['oneSidedClampTraces']
    expected = {f'{hemisphere}/{face}/{side}'
                for hemisphere in (1, -1) for face in ('exterior', 'interior')
                for side in ('fixed', 'free')}
    if set(a) != expected or set(b) != expected:
        raise ValueError('Missing face, hemisphere, or fixed/free side')
    rows, failed = {}, []
    for location in sorted(expected):
        for field in FIELDS:
            old, current = a[location][field], b[location][field]
            if not all(math.isfinite(v) for v in (old, current)):
                raise ValueError('Nonfinite clamp trace')
            difference = abs(current-old)
            relative = difference/abs(current) if current and location.endswith('/free') else None
            key = location+'/'+field
            zero_max = max(abs(old), abs(current)) if relative is None else None
            passed = relative <= .02 if relative is not None else zero_max < 1.e-8
            rows[key] = dict(coarse=old, fine=current, absoluteChange=difference,
                             relativeToFiner=relative, zeroTraceMaxAbs=zero_max, accepted=passed)
            if not passed:
                failed.append(key)
    nonzero = [r['relativeToFiner'] for r in rows.values()
               if r['relativeToFiner'] is not None]
    # Retain the original fixed-side von Mises absolute criterion.
    fixed_vm = max(abs(b[name]['vmMaxMPa']) for name in expected if name.endswith('/fixed'))
    traces_passed = not failed and fixed_vm < 1.e-8
    stationary = all(0 <= r['projectedGradientInf'] <= 2.e-5 for r in (coarse, fine))
    return dict(size=summary['size'], phaseDeg=summary['phaseDeg'],
                sourceRun=int(receipt['run_id']), sourceCommit=receipt['source_sha'],
                summarySHA256=sha(path), runReceiptSHA256=sha(receipt_path),
                previousElements=coarse['elements'], elements=fine['elements'],
                originalEnvelopeAndGlobalAccepted=summary['edgeTraceAccepted'],
                maxNonzeroRelative=max(nonzero), failedTraceEntries=failed,
                fixedSideMaxVonMisesMPa=fixed_vm, bothStationary=stationary,
                eachPhysicalFaceTraceAccepted=traces_passed,
                combinedAccepted=bool(summary['edgeTraceAccepted'] and stationary and traces_passed),
                tolerance=dict(nonzeroRelative=.02, absoluteZeroInRecordedUnits=1.e-8,
                               fixedSideVonMisesMPa=1.e-8,
                               projectedGradient=2.e-5),
                entries=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('summary', type=Path, nargs='+')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    result = dict(scope='Read-only physical-face trace checks; no accepted state is recomputed.',
                  cases=[audit(path) for path in args.summary])
    rendered = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+'\n'
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered)
    else:
        print(rendered, end='')

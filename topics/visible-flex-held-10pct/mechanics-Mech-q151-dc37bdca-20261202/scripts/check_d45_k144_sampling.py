"""Reconstruct K128/K144 peak-grid membership from the two original D45 receipts."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from q151_ritz import D, DC, L, partitions

K128_RUN = 46753526125
K144_RUN = 46841947055
TENSOR_SHA = '8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07'
K144_ZIP_SHA = 'ef48c3bc8a1c354e437e78112392ef2b31f0de7cbbcdc4e62c0885ef43dc842f'
TOL = 1.e-13


def sha(data):
    return hashlib.sha256(data).hexdigest()


def node_groups(knots):
    # These are the radial nodes in held_peak.check for the two global spaces.
    lo = DC + L - .1*D - .05*D
    hi = DC + L - .1*D
    breaks = np.unique(np.clip(np.r_[0., L, lo, hi, knots], 0., L))
    half = np.diff(breaks)/2
    g4 = ((breaks[:-1]+half)[:,None] + half[:,None]*np.polynomial.legendre.leggauss(4)[0]).ravel()
    groups = dict(sourceKnots=knots, sourceMidpoints=(knots[:-1]+knots[1:])/2,
                  body256=np.linspace(0,L,257), G4=g4, collar96=np.linspace(lo,hi,97),
                  outsideCollar48=np.linspace(lo-.05*D,lo,49), insideCollar12=np.linspace(hi,L,13))
    for k in (128,144):
        groups[f'native{k}'] = partitions(0,L,k,[lo,hi])[0]
    return groups


def analyze_level(k, peak_bytes, state_bytes, groups):
    peak, = json.loads(peak_bytes)
    row, = json.loads(state_bytes)['records']
    if (peak['bodyDivisions'],peak['collarDivisions'],peak['azimuths'],peak['widthD'],
        peak['includedSourceKnots'],peak['reintegrationGaussOrder'],peak['deg']) != (256,96,256,.05,True,4,45):
        raise ValueError('Unexpected G4 settings')
    hits = {}
    for key in ('faceMin','faceMax','faceVmMax'):
        hit = peak[key]
        q = hit['materialQ']
        members = {name:int(np.argmin(abs(q-v))) for name,v in groups.items()
                   if np.min(abs(q-v)) <= TOL}
        hits[key] = dict(materialQ=q, uDeg=hit['uDeg'], side=hit['side'], face=hit['face'], membership=members)
    u, g4 = row['U'], peak['UNmm']
    return dict(K=k, peakSHA256=sha(peak_bytes), stateReportSHA256=sha(state_bytes),
                nativeEnergyNmm=u, G4EnergyNmm=g4, nativeVsG4RelativeToG4=abs(u-g4)/abs(g4),
                nativeClosestEquatorialMaterialQ=float(groups[f'native{k}'][0]), reportedPeakNodes=hits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True, help='Original tensor and checkpoint ZIP directory')
    parser.add_argument('--k128-directory', type=Path, required=True, help='Published K128 results directory with run.json')
    parser.add_argument('--k144-archive', type=Path, help='Defaults to the original intermediate archive 15589557206.zip under --cache')
    parser.add_argument('--out', type=Path)
    a = parser.parse_args()
    tensor = a.cache/'15391484434/tensor.npz'
    if sha(tensor.read_bytes()) != TENSOR_SHA:
        raise ValueError('Original source tensor checksum mismatch')
    with np.load(tensor) as z:
        groups = node_groups(z['knots'].ravel())
    receipt = json.loads((a.k128_directory/'run.json').read_text())
    if int(receipt['run_id']) != K128_RUN:
        raise ValueError('Unexpected original K128 run')
    def published(name):
        b = (a.k128_directory/name).read_bytes()
        if receipt['hashes'][name] != sha(b):
            raise ValueError(f'Published receipt mismatch for {name}')
        return b

    def report(k, nt, m):
        return f'D150-heldPathPositive-extra-s{k}-u{nt}-k{k}-m{m}-w0.05-centralEven-fullLobe.json'

    old = analyze_level(128,published('D150-K128-G4.json'),published(report(128,288,24)),groups)
    archive = a.k144_archive or a.cache/'15589557206.zip'
    if sha(archive.read_bytes()) != K144_ZIP_SHA:
        raise ValueError('Unexpected K144 checkpoint ZIP checksum')
    with ZipFile(archive) as z:
        def original(name):
            member, = [n for n in z.namelist() if Path(n).name == name]
            return z.read(member)
        new = analyze_level(144,original('D150-K144-G4.json'),original(report(144,320,26)),groups)
    record = dict(sourceRuns=[K128_RUN,K144_RUN],tensorSHA256=TENSOR_SHA,indexBase=0,
                  membershipAbsoluteTolerance=TOL,commonWeightedRadialNodes=len(groups['G4']),
                  commonG4Azimuths=256,levels=[old,new])
    text = json.dumps(record,indent=2,allow_nan=False)+'\n'
    if a.out:
        a.out.write_text(text)
    else:
        print(text,end='')


if __name__ == '__main__':
    main()

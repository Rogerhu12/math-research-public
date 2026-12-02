"""Compare production high-order G4 harmonic tables on five fixed polar rings."""
import argparse
import json
from pathlib import Path
from time import perf_counter
from types import SimpleNamespace

import numpy as np
import scipy

from fixed_b_face_readback import batched_basis
from q151_ritz import Basis


class BatchedHeldPeakBasis(Basis):
    """Retain the class/new/apply contract that held_peak uses for slices."""
    def __init__(self, grid, mask, k, m):
        self.__dict__.update(vars(batched_basis(grid,mask,k,m)))


def check(k,m):
    polar = np.array([.73,1.1,1.5,1.7,2.0])
    grid = SimpleNamespace(q=polar, polar=polar, polq=np.ones_like(polar),
                           polqq=np.zeros_like(polar), u=np.arange(128)*2*np.pi/128)
    mask=(np.ones_like(polar),np.zeros_like(polar),np.zeros_like(polar))
    t = perf_counter()
    original = Basis(grid,mask,k,m)
    t1 = perf_counter()
    batched = BatchedHeldPeakBasis(grid,mask,k,m)
    t2 = perf_counter()
    errors = [float(np.max(np.abs(a-b))) for a,b in zip(original.B, batched.B)]
    finite = all(np.isfinite(a).all() and np.isfinite(b).all() for a,b in zip(original.B,batched.B))
    # The production held_peak selects a ring slice by allocating its Basis
    # without running __init__. Exercise that exact contract here.
    def block(basis):
        obj=type(basis).__new__(type(basis))
        obj.H=basis.H
        obj.B=[v[1:4] for v in basis.B]
        obj.shape=basis.shape
        obj.size=basis.size
        obj.extra=[]
        return obj
    coeff=np.linspace(-.02,.02,original.size)
    jet_error=float(np.max(np.abs(block(original).apply(coeff)-block(batched).apply(coeff))))
    return dict(K=k,M=m,radialMatrixShapes=[list(x.shape) for x in original.B],
                maxAbsDifferences=errors, allRadialMatricesFinite=bool(finite),
                maxAbsDifferenceWindowedBlockJets=jet_error,
                scalarSeconds=t1-t,batchedSeconds=t2-t1,
                identical=bool(finite and all(e == 0 for e in errors) and jet_error == 0))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    results=[check(160,28),check(192,32)]
    record=dict(numpy=np.__version__,scipy=scipy.__version__,
                polarRad=[.73,1.1,1.5,1.7,2.0],azimuthalGrid='2*pi*j/128, j=0,...,127',
                maskValueSlopeSecond=[1,0,0],dPolarDq=1,d2PolarDq2=0,
                blockCheck='Original held_peak allocation and 3-ring slice, all six jets, '
                           'deterministic coefficients equally spaced from -0.02 to 0.02.',
                results=results,
                scope='Five-ring basis only; no equilibrium or full-field readback was computed.')
    a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(results))
    if not all(r['identical'] for r in results):
        raise SystemExit('High-order readback harmonic checks differ')

"""Certify the original full Taylor slabs and save a small characteristic trial.

The cubic low-frequency field is a second dyadic trial used only for foot
integration. Its full value and material first-derivative discrepancies from
the audited Taylor polynomial are recorded slab by slab.
"""
import argparse
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json
import numpy as np

here = Path(__file__).parent
source = here / '2026-12-05-a95a6ced-guarded-strong-slab-check.py'
spec = spec_from_file_location('guarded_strong', source)
strong = module_from_spec(spec)
spec.loader.exec_module(strong)
audit = strong.audit

def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('input')
    parser.add_argument('cpp')
    parser.add_argument('output')
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--stop', type=int, required=True)
    parser.add_argument('--keep', type=int, default=768)
    args = parser.parse_args()
    modes, steps, _, degree, step, _, _, fe, _, clock, raw = audit.read(args.input)
    if not (0 <= args.start < args.stop <= steps and 0 < args.keep <= modes):
        raise ValueError('invalid projected foot slab range')
    intervals = raw[:, 7:].reshape(steps, 4, degree+1, 2)
    center = (intervals[..., 0]+intervals[..., 1])/2
    def guarded(t, h, c, order):
        j = int(round(t/h))
        if h != step or not (0 <= j < steps) or abs(j*h-t) >= h/8 or order > degree:
            raise ValueError('inconsistent guarded generator')
        return center[j, :, :order+1]
    audit.gen.gaussian_jets = guarded

    original = audit.point_majorants
    maxima = np.zeros((2, 3))
    clock1 = audit.W(clock,1)[1]+fe[1]
    taildata = []
    with open(args.output+'.foot64', 'wb') as out:
        def record(poly, *remaining):
            if np.any(poly[:,0].real != 0) or np.any(poly[:,1].imag != 0):
                raise ValueError('non-real spectral convention')
            short = np.stack([poly[:4,0,:args.keep+1].imag,
                              poly[:4,1,:args.keep+1].real])
            np.asarray(short, dtype='<f8').tofile(out)
            remainder = poly.copy()
            remainder[:4,:, :args.keep+1] = 0
            bounds = np.stack([np.sum(audit.W(remainder[:,v],2),
                                       axis=0,dtype=np.longdouble) for v in range(2)])
            bounds[:,2] = bounds[:,2]/.65**2+bounds[:,1]*clock1/.65**3
            bounds[:,1] /= .65
            bounds = np.asarray(audit.up(bounds),float)
            np.maximum(maxima,bounds,out=maxima)
            taildata.append(bounds)
            return original(poly, *remaining)
        audit.point_majorants = record
        args.stride=1
        audit.run(args)
    if len(taildata) != args.stop-args.start:
        raise ValueError('missing characteristic trial')
    np.save(args.output+'.foot-tail.npy',np.array(taildata))
    print(json.dumps(dict(first=args.start,stop=args.stop,keep=args.keep,
                          maximumProjectedGaps=maxima.tolist())))

if __name__ == '__main__':
    main()

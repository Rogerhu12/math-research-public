"""Check the D150 coordinate transformation at nine original shoulder material points."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from q151_ritz import E, NU, T, forms
from refine_reference_clamps import HERE, save
from refine_reference_clamps_radial import read, sha
from run_held_d150 import scale_factor
from solve_reference_d150 import first_seed, physical_state, validate_seed


def density(natural, current):
    a0, b0, _, jac = forms(natural)
    a, b, _, _ = forms(current)
    metric = np.moveaxis(np.array([[a0[0], a0[1]], [a0[1], a0[2]]]), (0,1), (-2,-1))
    inv = np.linalg.inv(metric)
    def quadratic(delta, stiffness):
        v = np.moveaxis(np.array([[delta[0], delta[1]], [delta[1], delta[2]]]), (0,1), (-2,-1))
        strain = inv @ v
        tr = np.trace(strain, axis1=-2, axis2=-1)
        tr2 = np.trace(strain @ strain, axis1=-2, axis2=-1)
        return jac * stiffness * ((1.-NU)*tr2 + NU*tr**2)
    mem = quadratic((np.array(a)-a0)/2, E*T/(2*(1-NU**2)))
    bend = quadratic(np.array(b)-b0, E*T**3/(24*(1-NU**2)))
    return np.array(a0), np.array(b0), jac, mem, bend


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--request', type=Path, default=HERE.parent/'parameters/run_request_d150_reference_clamps.json')
    args = parser.parse_args()
    req = read(args.request)
    seed, origin = first_seed(args.cache, req, None)
    geom, c = scale_factor(args.cache)
    q, u = np.array([.08,.5,1.2]), np.array([.1,.2,.3])
    # One scale calibrates both natural and target jets at each convention.
    scale = 150/geom.height
    natural = np.asarray(geom.jets('shoulder',q,u,side=1,reference='revolution'))*scale
    target = np.asarray(geom.jets('shoulder',q,u,side=1))*scale
    original = density(natural,target)
    physical = density(c*natural,c*target)
    factors = (c*c,c,c*c,c*c,1.)
    labels = ('firstForm','secondForm','areaJacobian','membraneEnergyDensity','bendingEnergyDensity')
    errors = {}
    for name, h, d, factor in zip(labels, original, physical, factors):
        diff = d/factor-h
        maximum = float(np.max(np.abs(diff)))
        normalizer = float(np.max(np.abs(h)))
        errors[name] = dict(maxInverseScaledAbsoluteError=maximum,
                            maximumAbsoluteReferenceValue=normalizer,
                            maxDifferenceDividedByMaxReference=maximum/normalizer)
        if not np.allclose(d/factor, h, rtol=1e-10, atol=1e-11):
            raise ArithmeticError(f'{name} transformation failed')
    # The physical q151/reference pair is nearly isometric. A prescribed
    # positive metric dilation on the same nine points exercises the same
    # transformation with a substantial membrane signal.
    membrane_test = density(natural, 1.01*target)[3]
    scaled_test = density(c*natural, c*(1.01*target))[3]/(c*c)
    dilation_change = float(np.max(np.abs(scaled_test-membrane_test))/np.max(np.abs(membrane_test)))
    if dilation_change > 1e-10:
        raise ArithmeticError('Nonzero membrane energy scaling failed')
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'physical.npz'
        physical_state(seed,path,c)
        validate_seed(path,72,48)
        with np.load(seed,allow_pickle=False) as a, np.load(path,allow_pickle=False) as d:
            identity = dict(phaseAndLobeCoordinatesUnaffected=np.array_equal(a['x'][:2],d['x'][:2]),
                            allCartesianCoefficientsScaled=np.array_equal(c*a['coeff'],d['coeff']),
                            globalOrderAndLocalKnotsUnaffected=bool(int(a['globalK'])==int(d['globalK']) and
                                                               np.array_equal(a['edgeKnotsD'],d['edgeKnotsD'])))
        if not all(identity.values()):
            raise ArithmeticError('NPZ mapping failed')
    row = dict(source=origin, requestSHA256=sha(args.request), ratioD150toH150=c,
               q=q.tolist(), materialAngleRad=u.tolist(), hemisphere=1, pointCount=len(q)*len(u),
               normalizedGeometryHeightMm=150., physicalGeometryHeightMm=c*150, thicknessMm=T,
               inverseScalingErrors=errors, coefficientIdentity=identity,
               auxiliaryOnePercentDilation=dict(maxMembraneDensity=float(np.max(membrane_test)),
                                                maxRelativeResidual=dilation_change),
               scope='Upper shoulder natural B versus q151 at phase zero, pointwise densities per material coordinate area. '
                     'This check verifies size and state transformations; no equilibrium was recomputed.')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    save(args.out,row)
    print(json.dumps(row,indent=2))


if __name__=='__main__':
    main()

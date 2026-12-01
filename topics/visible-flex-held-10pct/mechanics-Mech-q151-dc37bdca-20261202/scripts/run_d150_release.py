"""D150 same-preload release tests in the two natural-curvature scenarios."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import release_driver
from q151_ritz import Ritz
from run_held_d150 import mapped_record, scale_factor
from run_held_ultrafine import write_json


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    geom, c = scale_factor(a.cache)
    natural_heights = {'q151':150*c, 'revolution':150*c*2*geom.reference_pole/geom.height}
    hcache = a.cache / f'D150-stiffness-c{c:.12f}'
    hcache.mkdir(exist_ok=True)

    class PhysicalRitz(Ritz):
        """Optimize with physical D150 energy on the normalized H150 grid."""
        def __init__(self, grid, K, M, held, natural, cache, preload=None):
            super().__init__(grid,K,M,held,natural,hcache,preload)
            self.Cm *= c*c

        def value(self, x, details=False):
            value = super().value(x,details)
            return mapped_record(self,x,value,c) if details else value

    # The original release driver constructs the exact same two-clamp preload,
    # including smooth independent corrections on each newly released pad.
    release_driver.Ritz = PhysicalRitz
    summary = dict(scale=c,diameterMm=150.,heightMm=150*c,physicalThicknessMm=.6,
                   genericDimensionsApplyTo='Starting q151 A shape; only this shape is normalized to nominal D150.',
                   q151InitialNominalDiameterMm=150.,q151InitialHeightMm=150*c,
                   naturalReferenceHeightsMm=natural_heights,
                   certifiedDiameterRangeMm=[149.995432245845,150.00456775415503],
                   diameterConvention='Nominal 150 mm at the midpoint of the R154 source diameter enclosure.',
                   zeroEnergyMeaning='Global minimum allowed when both fundamental forms equal the natural ones.',
                   Astart='Clamped C2-blended F90 (one common preload); no motors after release.',
                   Bstart='Unloaded original q151, with free natural-revolution reference and a phase gauge.',
                   coefficients='Only x[2:2+coeff.size] and coeff use H150 mm. Later released-pad/reference coefficients are dimensionless amplitudes of physical fields scaled by c.',
                   testSpace='A free phase, reference displacement, mirror-even high and independent low m1/m2; B meridian mirror and half-turn invariant.',
                   cases=[])
    for level,nr,nt,K,M in [('fine',28,96,24,10),('extra',40,128,32,12)]:
        for natural,holds in [('q151',('both','one','free')),('revolution',('free',))]:
            for hold in holds:
                seeds=(0,881) if natural=='q151' and K==32 else (0,)
                for seed in seeds:
                    bm=M if natural=='q151' else 14
                    dest=a.out/f'{natural}-{hold}-K{K}-seed{seed}'
                    dest.mkdir(exist_ok=True)
                    args=SimpleNamespace(cache=str(a.cache),out=str(dest),level=level,
                         hold=hold,natural=natural,angles='90' if natural=='q151' else '0',
                         seed=seed,start_lobe=None,width=.05,oversample=2,hessian='positive',
                         grid=f'{nr},{nt}',basis=f'{K},{bm}',maxiter=4800,
                         reference_mode=(natural=='q151'),a90_enrichment=(natural=='q151'),
                         phase_offset=.5 if seed else 0.,symmetric=(natural=='revolution'),
                         resume=None,same_preload=(natural=='q151'))
                    release_driver.run(args)
                    receipt,=dest.glob('*-angles*.json')
                    data=json.loads(receipt.read_text())
                    record,=data['runs']
                    record['naturalAreaMm2']*=c*c
                    data['settings'].update(physicalDiameterMm=150.,physicalHeightMm=150*c,
                        q151InitialNominalDiameterMm=150.,q151InitialHeightMm=150*c,
                        genericDimensionsApplyTo='The initial q151 shape, not an independent rescaling of B.',
                        naturalReferenceHeightMm=natural_heights[natural],
                        thicknessMm=.6,normalizedCartesianToPhysical=c,membraneEnergyFactor=c*c,
                        whitenedCoordinate='Energy derivatives use normalized Cartesian coefficients.')
                    write_json(receipt,data)
                    initial,final=record['initial'],record['final']
                    summary['cases'].append(dict(natural=natural,hold=hold,K=K,M=bm,
                          meridianSpans=nr,azimuths=nt,seed=seed,
                          naturalReferenceHeightMm=natural_heights[natural],
                          seedCartesianCoefficientStdPhysicalMm=.05*c if seed else 0.,
                          seedNormalization='The Gaussian scale applies per Cartesian coefficient, not to point displacement.',
                          initialU=initial['U'],initialR2Mm=initial['equatorR2'],
                          finalU=final['U'],finalR2Mm=final['equatorR2'],
                          finalDistanceToNaturalMm=final['maxDistanceToNaturalMaterialMm'],
                          projectedGradientInf=final['whitenedGradInf'],iterations=final['iterations'],
                          optimizerSuccess=final['converged'],relativeDirectionalGradientCheck=record['fdRelative'],
                          hessian=record.get('hessian'),receipt=str(receipt.relative_to(a.out))))
                    write_json(a.out/'D150-release-summary.json',summary)


if __name__=='__main__':
    main()

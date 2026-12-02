"""Scale the accepted prescribed A clamp-path energies to nominal D150.

This is a standard-library calculation on the frozen H150 energy decomposition.
It does not solve a new equilibrium or scale a maximum surface-strain scalar.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUN = 46720253136
SOURCE = '56b95c3bd1989349f3b7f86a690c35db1058c21a'
HEIGHT_MODEL = 2.463835928967381


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path,
                        default=HERE.parent/'results/held_preload_d150_scaling.json')
    args = parser.parse_args()
    directory = HERE.parent/'results/runs'/str(RUN)/'held-preload'
    receipt = json.loads((directory/'run.json').read_text())
    if int(receipt['run_id']) != RUN or receipt['source_sha'] != SOURCE:
        raise ValueError('Unexpected prescribed-path source receipt')
    names = ('held_preload_phase_audit.json', 'held_preload_phase_sweep.csv')
    hashes = {}
    for name in names:
        hashes[name] = hashlib.sha256((directory/name).read_bytes()).hexdigest()
        if hashes[name] != receipt['hashes'][name]:
            raise ValueError(f'Prescribed-path input hash differs: {name}')
    audit = json.loads((directory/names[0]).read_text())
    c = HEIGHT_MODEL/audit['diameter_model']
    with (directory/names[1]).open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    scaled = []
    input_rounding = 0.
    for row in rows:
        um, ub, total = (float(row[k]) for k in ('membrane_J', 'bending_J', 'total_J'))
        input_rounding = max(input_rounding, abs(um+ub-total))
        scaled.append(dict(level=row['level'], phaseDeg=float(row['alpha_deg']),
                           transitionWidthD=float(row['transition_width_over_D']),
                           H150_energyJ=total, D150_membraneJ=c*c*um,
                           D150_bendingJ=ub, D150_energyJ=c*c*um+ub))
    if input_rounding > 2.e-12:
        raise ValueError('CSV energy decomposition differs beyond its printed precision')
    lookup = {(v['level'], v['phaseDeg'], v['transitionWidthD']):v for v in scaled}
    absolute, relative = [], []
    for row in scaled:
        if row['level'] != 'G4_N512':
            continue
        prior = lookup[('G2_N256', row['phaseDeg'], row['transitionWidthD'])]
        delta = abs(row['D150_energyJ']-prior['D150_energyJ'])
        absolute.append(delta)
        if row['D150_energyJ']:
            relative.append(delta/abs(row['D150_energyJ']))
    summary = []
    for width in audit['summary_by_width']:
        at90 = width['at_90_deg']
        summary.append(dict(transitionWidthD=width['width_over_D'],
                            H150_at90=at90,
                            D150_at90_energyJ=c*c*at90['membrane_J']+at90['bending_J']))
    output = dict(schema='q151-A-prescribed-clamp-size-scaling-v1',
                  sourceRun=RUN, sourceCommit=SOURCE, inputSHA256=hashes,
                  sizeScale=c, q151HeightModel=HEIGHT_MODEL,
                  q151DiameterModel=audit['diameter_model'], thicknessMm=.6,
                  modulusMPa=1300., poissonRatio=.38,
                  rule='D150 energy = c^2 H150 membrane energy + H150 bending energy',
                  scope='The same prescribed C2 path, independently reweighted for size. '
                        'No equilibrium optimization and no D150 surface-strain or stress maximum is inferred.',
                  inputCSVSumRoundingJ=input_rounding,
                  coarseFineD150=dict(maxAbsoluteEnergyJ=max(absolute),
                                      maxRelativeNonzeroEnergy=max(relative)),
                  at90ByWidth=summary, allSampledPhases=scaled)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(dict(out=str(args.out), sizeScale=c,
                          at90ByWidth=summary, coarseFineD150=output['coarseFineD150']), indent=2))


if __name__ == '__main__':
    main()

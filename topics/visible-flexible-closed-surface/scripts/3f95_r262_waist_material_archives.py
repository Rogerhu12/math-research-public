"""Replay original waist position producers and bind six labelled material points to their field and metric."""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

SCIENCE = '8f8b860e7158eb6816fb7bb905f89090819f41d4'
WITNESS = '6e0f8dc8273f41cd27c7b0bca7f596e7acb5f8dd9ebd4997c0d34c822d7fa0f5'
CASES = {
    "R400": (
        "473d3601b054f59c7cdc0849eb063674e51378ceffef0f2566b13892d19acfa2",
        "1dba7f4ec305a2c2077825bef12c3a88af3639e40789701533a8ae6aafd55e68",
        "e72fdcf59f8ea586e27b8cbed8cbf57cc0aea26836d5ce28712d2248724f1dd6",
        "1bcb5c105dd2bca8376c30afb22f0f194cb9bd9685f2298555cfe05f7fd7a554",
        "3.689775"),
    "R406": (
        "db3b24cb6cce4ed17f6fdba837b00c665a73096cb0518b3eb7729a5820bfca7f",
        "0364ef52b1b77d27bf9a25633bb3a5667b70c08bbc5b2cab4459e9fc499ad546",
        "04b6e22d5f6adc4ced49b4ea78287a853db51c8110b6ec6135bda37fa99bef35",
        "9ffae45d034ec2eee66277b259a39e22caf3be4740f3eb4d462f2129c8c4a65a",
        "3.690204"),
    "R410": (
        "1547c2bc7aa3328a95b3c3403225ab8f7a26239bdc0ca9d1e6bd38f3e976c520",
        "6e048c8f3729adfdcf157b21ce75bf2a71aa5db419dc902ddac35173977daef7",
        "796a59edc13bd53d8c6ce5e4697bcf163fa9672021bd8577069ca48911fc0dfe",
        "e00e848a515e89bdf0af9199a6d16f0d1f805c05f2482affd7e9bfffde63fd78",
        "3.690217"),
}
PARENT410 = ('43e52c505d1b115fa9f17b360bccdb7e24accfaed397b5734c4a685e7f89b918',
             '853eef9f400c0f017e58aeec4def50ba036f6b28a3cc3859794d76766e7e83a6')
PRODUCERS = [
    "3f95_short_waist_outer_rotating_solve.py --spans 16 --degree 13 --sample 24 --angles 72 --steps 16 --out @r395-16",
    "3f95_short_waist_outer_rotating_solve.py --spans 32 --degree 13 --sample 36 --angles 84 --steps 12 --warm @r395-16/field.npz --out @r395-32",
    "3f95_short_waist_outer_metric_design.py --spans 32 --degree 16 --sample 42 --angles 90 --warm @r395-32/field.npz --steps 24 --out @waist-design",
    "3f95_short_waist_outer_metric_design.py --spans 64 --degree 19 --sample 66 --angles 108 --warm @waist-design/field.npz --freeze @waist-design/field.npz --steps 20 --out @waist-new-fixed",
    "3f95_short_waist_spectral_strain_positions.py --warm @waist-new-fixed/field.npz --reference @waist-design/field.npz --spans 64 --degree 19 --sample 74 --angles 108 --steps 8 --sites 9 --out @parentpeak",
    "3f95_short_waist_direct_metric_newton.py --equator-c2 --seam-observer --warm @parentpeak/field.npz --reference @waist-design/field.npz --spans 64 --degree 37 --sample 86 --angles 168 --steps 14 --out @angle37",
    "3f95_short_waist_direct_metric_newton.py --equator-c2 --seam-observer --warm @angle37/field.npz --reference @waist-design/field.npz --spans 64 --degree 55 --sample 93 --angles 240 --steps 12 --out @angle55",
    "3f95_short_waist_direct_metric_newton.py --equator-c2 --seam-observer --warm @angle55/field.npz --spans 64 --degree 55 --sample 91 --angles 224 --steps 18 --out @richdesign",
    "3f95_short_waist_direct_metric_newton.py --equator-c2 --seam-observer --warm @richdesign/field.npz --reference @richdesign/field.npz --spans 128 --degree 61 --sample 153 --angles 250 --steps 18 --out @richchild",
    "3f95_short_waist_moving_frame_positions.py @richchild/field.npz @richdesign/field.npz @frame1 --modes 10 --rad 119 --angles 264 --steps 14",
    "3f95_short_waist_moving_frame_quadratic.py @frame1/field.npz @richdesign/field.npz @frame2 --modes 16 --rad 151 --angles 288 --steps 16",
]

def identity(path):
    with np.load(path, allow_pickle=False) as field:
        coefficient = hashlib.sha256(field['c'].tobytes()).hexdigest()
    return coefficient, hashlib.sha256(path.read_bytes()).hexdigest()

def emit(stage, **data):
    print(json.dumps({'stage':stage, **data},allow_nan=False),flush=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--case', choices=CASES)
    p.add_argument('--field', type=Path)
    p.add_argument('--reference', type=Path)
    a = p.parse_args()
    witness = Path(__file__).with_name('3f95_short_waist_material_rigid_witness.py')
    if hashlib.sha256(witness.read_bytes()).hexdigest() != WITNESS:
        raise ValueError('unrecognized six-label consumer')
    spec = importlib.util.spec_from_file_location('marked',witness)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def compare(label, field, ref):
        result = module.compute(field)
        keys = (result['field'],result['archive'],*identity(ref))
        expected = CASES[label]
        matched = keys == expected[:4]
        row = dict(label=label, historical=matched, identities=keys, registration=result)
        if matched:
            lower=Fraction(result['orthogonal_lower'])
            row.update(D_upper=expected[-1], strict_5_percent=(20*lower>Fraction(expected[-1])))
        emit('six material labels', **row)
        return matched

    if a.case:
        if not compare(a.case,a.field,a.reference):
            raise ValueError('field and target do not match original identities')
        return
    a.work.mkdir(parents=True,exist_ok=True)
    def field(name):
        return a.work/name/'field.npz'
    fields=[]
    for it, words in enumerate(PRODUCERS):
        if it==9 and (identity(field('richchild')) != PARENT410 or
                      identity(field('richdesign')) != CASES['R410'][2:4]):
            emit('original R410 parents differ',child=identity(field('richchild')),target=identity(field('richdesign')))
            break
        script, *args = words.split()
        cmd=[sys.executable,'-u',str(a.source/script),*[str(a.work/x[1:]) if x.startswith('@') else x for x in args]]
        emit('original position producer',index=it,science=SCIENCE,argv=cmd)
        log=a.work/f'original-{it:02}.log'
        with log.open('w') as out:
            done=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT)
        if done.returncode:
            print(log.read_text()[-2200:],flush=True)
            raise RuntimeError(f'original position producer {it} failed')
        emit('producer finished',index=it,log_sha=hashlib.sha256(log.read_bytes()).hexdigest())
        case={6:('R400','angle55','waist-design'),8:('R406','richchild','richdesign'),
              10:('R410','frame2','richdesign')}.get(it)
        if case and compare(case[0],field(case[1]),field(case[2])):
            fields.append(case[0])
    emit('exact historical material archives measured',cases=fields)

if __name__=='__main__':
    main()

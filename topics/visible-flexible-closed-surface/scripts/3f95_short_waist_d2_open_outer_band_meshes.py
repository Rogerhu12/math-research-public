"""Emit verified frames for a recorded complete-meridian Cartesian field."""
import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import numpy as np


def module(name):
    spec=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('directory',type=Path)
    parser.add_argument('coefficients',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--field',choices=('54a7','1962'),default='54a7')
    parser.add_argument('--additional-contact',type=Path)
    args=parser.parse_args()
    old=module('3f95_short_waist_d2_later_canonical_meshes')
    mesh=module('3f95_short_waist_d2_marked_meridian_meshes')
    ids=old.BASE+(old.CHILD,'93c5bd81d6bdeef00d20fa51393ddeea207dc27853909b4b16d7bcd99f85766e')
    names=old.NAMES+('cubic-knots-rim','angular17-radial56')
    field=json.loads(args.coefficients.read_text())
    material=json.loads((args.directory/'2352-material.json').read_text())
    coeff=np.asarray(field['coefficients'],dtype='<f8')
    chart=np.asarray(material['coefficients'],dtype='<f8')
    chart_id='235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e'
    physical='54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f'
    if args.field == '1962':
        if field.get('origin') != physical:
            raise ValueError('incorrect 54a7 predecessor')
        physical='196262a58025aae63874672fb92ab19eca7b9931342de49b5e42c44adc7339eb'
    if (field['native']!=ids[0] or field['band']!=ids[1] or field['parents']!=list(ids[3:])
            or field['material']!=chart_id or sha256(chart.tobytes()).hexdigest()!=chart_id
            or field['controls']!=physical or sha256(coeff.tobytes()).hexdigest()!=physical
            or (field['R'],field['M'],len(coeff))!=(28,9,783)
            or not (field['inner'] and field['full_outer'])):
        raise ValueError('different complete input')
    following=()
    frame_id=args.field
    if args.additional_contact:
        extra=json.loads(args.additional_contact.read_text())
        values=np.asarray(extra['coefficients'],dtype='<f8')
        digest='187bcfde4b7a91a702799ee78d67cf340c14ef938fb39ec61e1023f096eea8d8'
        if (physical[:4]!='1962' or extra['origin']!=physical or extra['material']!=chart_id
                or extra['native']!=ids[0] or extra['controls']!=digest
                or sha256(values.tobytes()).hexdigest()!=digest or (extra['R'],extra['M'],len(values))!=(20,7,437)):
            raise ValueError('incorrect full material or additional position')
        following=((20,7,values,True,digest),)
        frame_id='187b'
    mesh.emit(args.directory,args.output,ids,'canonical-rim',names,frame_id,
              full_group=(28,9,coeff,True,physical),material=chart_id,additional_full=following)


if __name__=='__main__':
    main()

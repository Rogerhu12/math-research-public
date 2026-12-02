"""Read two saved, hash-checked D150/45 G4 reports and compare face extrema."""
import argparse
import json
from pathlib import Path
import re

from check_controlled_face_peaks import compare_faces, read_peak

SETTINGS = ('widthD','bodyDivisions','collarDivisions','azimuths',
            'reintegrationGaussOrder','includedSourceKnots','scale','physicalThicknessMm')


def read_level(path):
    return parse_level(*read_peak(path))


def parse_level(records, source):
    path = source['path']
    if not isinstance(records,list) or len(records) != 1 or records[0]['deg'] != 45:
        raise ValueError(f'Expected one 45-degree result in {path}')
    peak = records[0]
    match = re.fullmatch(r'D150-physical-.+-k(\d+)-.+-45\.npz', peak['input'])
    if not match or peak['reintegrationGaussOrder'] != 4 or peak['includedSourceKnots'] is not True:
        raise ValueError(f'Expected a D150 physical state with original-span G4 integration in {path}')
    return int(match.group(1)), peak, source


def compare(coarse, fine):
    return compare_levels(read_level(coarse), read_level(fine))


def compare_levels(coarse, fine):
    old_k, old, old_source = coarse
    new_k, new, new_source = fine
    if new_k <= old_k:
        raise ValueError('Expected increasing K')
    for setting in SETTINGS:
        if old[setting] != new[setting]:
            raise ValueError(f'Incompatible G4 settings for {setting}')
    faces = compare_faces(old,new)
    for name, face in faces.items():
        face['signedAndVMValues'] = {
            key: dict(coarse=old['byPhysicalFace'][name][key], fine=new['byPhysicalFace'][name][key])
            for key in face['signedAndVMDeltas']}
    requested = [face[region][metric] for face in faces.values()
                 for region in ('global','collar') for metric in ('relativeAbsStrain','relativeVM')]
    signed = [v for face in faces.values() for v in face['signedAndVMDeltas'].values()]
    return dict(size='D150',phaseDeg=45,coarseK=old_k,fineK=new_k,
                comparison='absolute difference divided by the finer absolute value', tolerance=.02,
                inputs=[old_source,new_source],settings={k:new[k] for k in SETTINGS},
                byPhysicalFace=faces,maximumRequestedRelative=max(requested),
                maximumSignedRelative=max(signed),requestedPerFaceWithinTwoPercent=max(requested)<=.02,
                allSignedWithinTwoPercent=max(signed)<=.02)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('coarse',type=Path)
    parser.add_argument('fine',type=Path)
    parser.add_argument('--out',type=Path)
    args = parser.parse_args()
    text = json.dumps(compare(args.coarse,args.fine),indent=2,allow_nan=False)+'\n'
    if args.out:
        args.out.write_text(text)
    else:
        print(text,end='')

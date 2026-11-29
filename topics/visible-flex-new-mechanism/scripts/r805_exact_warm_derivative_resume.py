"""Resume the exact native R805 sequence after adapting the original warm two-derivative view."""
import hashlib
import json
import os
from pathlib import Path

import r805_unrestricted_annulus_solver as original


NATIVE='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
FIRST_RUN=46213772494
PENDING='r802_real_warm_S_energy_and_two_U_slopes'
Q='cb534e1813795415fccf64beadeb8fb8a1bd19f4e6d8890c14b0a2b4443ea3b9'


class WarmDerivatives(tuple):
    """Two actual first derivatives, accessible with the same component syntax as a full ndarray.

    The inherited observer reads slots 1 and 2 only. The absent position is
    represented by None. No synthetic position or curvature data is supplied.
    """
    def __getitem__(self,key):
        if isinstance(key,tuple):
            slot,*component=key
            row=super().__getitem__(slot)
            if row is None:raise ValueError('The warm derivative view has no position array.')
            return row[tuple(component)]
        return super().__getitem__(key)


def main():
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('Only the actual public continuation may consume this repair.')
    spec=json.loads(Path(os.environ['R805_EXACT_FIRST_CHECKPOINT']).read_bytes())
    state=Path(os.environ['R805_EXACT_STATE'])
    current=json.loads((state/'input-identity.json').read_bytes())
    sha=lambda b:hashlib.sha256(b).hexdigest()
    if sha(original.engine.plain(current).encode())!=NATIVE or spec['input_identity']!=NATIVE:
        raise ValueError('Different R805 source identity.')
    receipt=json.loads((state/'previous-natural'/str(FIRST_RUN)/'checked-native-restoration.json').read_bytes())
    if (receipt['original_zip_sha256']!=spec['artifact_sha256'] or receipt['failed_unit']['kind']!=PENDING
        or receipt['failed_unit']['key'][-1]['sha256']!=Q or receipt['finished']!=255 or receipt['started']!=256):
        raise ValueError('Missing original completed material receipts or wrong failed frontier.')
    # All original science source hashes and settings stay in their original
    # native identity. This separately bound execution receipt records the
    # adapter that makes the two actual derivatives indexable by the observer.
    runner=Path(__file__);current_run=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    execution=dict(original_native_identity=NATIVE,old_allocation=FIRST_RUN,
                   old_archive_sha256=spec['artifact_sha256'],adapter_sha256=sha(runner.read_bytes()),
                   failed_parent_unit=receipt['failed_unit'],current_allocation=current_run)
    execution['execution_identity']=sha(original.engine.plain(execution).encode())
    original.engine.write_json(state/('r805-warm-input-execution-'+current_run+'.json'),execution)
    source=original.inherited.position;energy=source.energy_and_tilt
    def energy_with_native_derivatives(build,sample,jet):
        if isinstance(jet,tuple) and len(jet)==3 and jet[0] is None:
            shape=(*sample['source']['h'].shape,3)
            if jet[1].shape!=shape or jet[2].shape!=shape:
                raise ValueError('Different warm radial or angular material derivative shape.')
            jet=WarmDerivatives(jet)
        return energy(build,sample,jet)
    source.energy_and_tilt=energy_with_native_derivatives
    try:original.main()
    finally:source.energy_and_tilt=energy


if __name__=='__main__':main()

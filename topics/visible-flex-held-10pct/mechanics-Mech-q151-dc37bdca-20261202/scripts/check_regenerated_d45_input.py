"""Small, no-optimization provenance check using actual archived K144 arrays."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import continue_d45_faces as continuation
from d45_regenerated_seed import staged_local_predecessor


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',required=True,type=Path)
    frozen = continuation.solver.HERE.parent/'parameters/d45_continuations/K144_to_K160.json'
    parser.add_argument('--request',type=Path,default=frozen,help='Frozen K144 to K160 request')
    parser.add_argument('--coarse-g4',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args()
    spec=json.loads(args.request.read_text())
    archive=args.cache/f"{spec['artifact']}.zip"
    checksum=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert checksum(archive)==spec['sha256'] and spec['K']==144
    results={}
    class Ready(Exception):
        pass

    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        seed=base/'seed';seed.mkdir()
        out=base/'out'
        with ZipFile(archive) as z:
            wanted=[spec['state'],'D150-K144-G4.json','D150-45-adjacent.json',
                    'D150-heldPathPositive-extra-s144-u320-k144-m26-w0.05-centralEven-fullLobe.json']
            for name in wanted:
                member,=[n for n in z.namelist() if Path(n).name==name]
                (seed/name).write_bytes(z.read(member))
        old=seed/'D150-K128-G4.json';old.write_bytes(args.coarse_g4.read_bytes())
        state=seed/spec['state']
        with np.load(state) as z:
            arrays={key:z[key] for key in z.files}
        np.savez(state,**arrays)
        assert checksum(state)!=spec['state_sha256']
        called=[]
        def stop(argv):
            assert argv[-4:-2]==['--K','160'] and argv[-2:]==['--previous-directory',str(seed)]
            called.append(True)
            raise Ready()

        argv=['continue_d45_faces.py','--cache',str(args.cache),'--out',str(out),
              '--previous-run',str(args.request),'--regenerated-directory',str(seed)]
        try:
            with patch('sys.argv',argv),patch.object(continuation.solver,'main',stop):
                continuation.main()
        except Ready:
            pass
        assert called==[True]
        ledger=json.loads((out/'D150-local-predecessor.json').read_text())
        expected=ledger['expectedD150ScaleFromOriginalGeometry']
        assert ledger['inputHashes'][state.name]==checksum(state)
        results['sameNumericalArraysDifferentNPZ']=dict(acceptedAsLocal=True,arraysChanged=False,
                originalStateSHA256=spec['state_sha256'],currentStateSHA256=checksum(state),
                officialOptimizationRepeated=False,expectedD150Scale=expected,
                actualStateScale=ledger['stateScale'],actualInputSHA256=ledger['inputHashes'])
        native=seed/wanted[-1]
        original=native.read_bytes()
        obj=json.loads(original)
        obj['records'][0]['projectedGradientInf']*=2
        native.write_text(json.dumps(obj))
        try:
            staged_local_predecessor(seed,old,out,spec,expected)
        except ValueError as exc:
            assert 'stationary' in str(exc)
            results['mismatchedStoredResidual']=dict(accepted=False,exception=str(exc))
        else:
            raise AssertionError('Inconsistent optimizer residual passed')
        native.write_bytes(original)
        for f in (old,seed/'D150-K144-G4.json'):
            data=json.loads(f.read_bytes())
            data[0]['scale']=1.
            f.write_text(json.dumps(data))
        arrays['scale']=np.array(1.);np.savez(state,**arrays)
        try:
            staged_local_predecessor(seed,old,out,spec,expected)
        except ValueError as exc:
            assert 'original geometry D150 scale' in str(exc)
            results['allLocalScaleFieldsChangedToH150']=dict(NPZScale=1.,coarseG4Scale=1.,fineG4Scale=1.,
                    expectedD150Scale=expected,accepted=False,exception=str(exc))
        else:
            raise AssertionError('Consistently wrong H150 scale passed as D150')
    results['scope']='Tests intake of a local recomputation; original arrays were repacked, no new equilibrium was computed.'
    args.out.write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

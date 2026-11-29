"""Read every byte of the naturally completed R836 actual139 diagnostic; zero field evaluations."""
import hashlib
import json
import os
from pathlib import Path
import zipfile
import completed_artifact_prefetch_20261128 as transport

def main():
    transport.require(os.environ.get('GITHUB_ACTIONS')=='true' and
        os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),'public original-byte reader required')
    spec=json.loads(Path('topics/visible-flex-new-mechanism/computations/r836-actual139-complete-diagnostic-provider-20261129.json').read_bytes())
    root=Path(os.environ['RUNNER_TEMP'])/'r836-139-complete-read'
    root.mkdir()
    archive=root/'original-diagnostic.zip'
    receipt=transport.receive(spec,archive)
    allowed={'actual-differential-and-trials.json','selected-original-arrays-receipt.json',
             'complete-r836-paid-native-provider.json'}
    documents={}
    with zipfile.ZipFile(archive) as z:
        members=[v for v in z.infolist() if not v.is_dir()]
        transport.require(len(members)==len(allowed) and {v.filename for v in members}==allowed,
                          'different complete original diagnostic archive')
        for v in members:
            transport.require(v.file_size<=2*1024**2 and not v.flag_bits&1,'unexpected original member')
            raw=z.read(v)
            documents[v.filename]=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
            (root/v.filename).write_bytes(raw)
    name=spec['native']['name']
    transport.require(documents[name]=={k:spec['native'][k] for k in ('bytes','sha256')},
                      'different exact full diagnostic bytes')
    raw=(root/name).read_bytes()
    data=json.loads(raw)
    transport.require(data['identity']==spec['source_original']['identity'] and
        data['retained_new_units']==14309 and data['accepted']==0 and
        data['extra_field_evaluations']==0 and data['extra_factored_matrices']==0,
        'different original physical attribution or charges')
    report=dict(original=spec,transport=receipt,all_original_members=documents,
                original_diagnostic_seconds=data['diagnostic_seconds'],
                new_field_evaluations=0,new_factored_matrices=0,old_log_reads=0)
    (root/'complete-original-read-receipt.json').write_text(transport.plain(report)+'\n',encoding='utf8')
    print('R836_139_FULL_NATIVE_RECEIPT',transport.plain(report),flush=True)
    print('R836_139_LITERAL_NATIVE_JSON',raw.decode('utf8'),flush=True)

if __name__=='__main__':
    main()

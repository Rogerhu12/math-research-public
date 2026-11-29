"""Authenticate the actual R765-123 administrative failure and audit its four frozen local code loaders."""
import argparse
import ast
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

import r850_verified_transitive_material_source_bindings as original
from completed_artifact_prefetch_20261128 import receive, require


ORIGINAL = Path('topics/visible-flex-new-mechanism/computations/request-r765-seventy-six-accepted-self-contained-original-resume-20261129.json')
SOURCE = dict(run_id=46281692193, job_id=141405094834,
    head_sha='4d658b7079d2ac9fa897a99f52a496091ead9760', naturally_completed_at='2026-11-29T16:02:26Z',
    expected_conclusion='failure', artifact_id=15318019305, artifact_bytes=352,
    artifact_sha256='7439c4326d27da500d18640181295db79971482b86d85386c1893454ec2be6a1')
PINS = {
    "r732_compensated_pulses": "8df0b12620daf51978873d29319da4b05028088803de570c0995ad98448c7f11",
    "r732_closed_ring": "58c04599e8d24b0aee8204426491fb0d0132922900b2014fdcbab0f4b1a578e0",
    "r732_physical_disk": "752165ed2eac07e18c9993ede8218a15de16a8820d42210f1cf801d346d10369",
    "r732_disk_fields": "c403b3d979273760fe5ccfd68ba5f7c929f56a28d9113df4770e5a346a109d71",
    "r732_disk_qualification": "08feb20d441a5695b6d07e531d71ad3569afe7f874637ef8926a23041855a033",
    "r732_disk_solver": "ed1dd8910eaf8dba190308d7717a4ec9053302f62e1181d10b446f9b24257472",
    "r740_weak_material_disk": "0dbb3fb63f941f733f62350b9e3063c773df1f07b210d51f29ff4adc16ec96cb",
    "r740_material_rotation_space": "6121a9463ce13505177387b40e59a6fd2ea5d983d4f12d2b856592768bd66a94",
    "r743_early_material_disk": "9513d8fb67459f4338bf494be0d88a07b848ed6da98cd9975fbac523b5d9ca0c",
    "r743_native_disk_solver": "a83c42cdbeded98836e539fdb98664475b2798e4919511a39f9d78328e766f18",
    "r750_annulus_solver": "7a5a66ca2d539700966b819e78b3bcc1863933ec0f4dd0d1a90dd56fef23e9c9",
    "r760_two_boundary_solver": "8bf849192c64341332fb032d294f210ee1729ff8ea35bc6c2c6855be24d8dfa3",
    "r850_verified_transitive_material_source_bindings": "59b79ca8f5bd52ff942c5bf55c12d2c3dc508313cfbcead4cb4c3896bdb1662c"
}
# Every caller and its exact primitive are fixed, including the filename and alias at R760:440.
SITES = {
    'r740_weak_material_disk': (32, 'importlib.util.spec_from_file_location(label,HERE/name)',
        ('r732_compensated_pulses','r732_closed_ring','r732_physical_disk','r732_disk_fields',
         'r732_disk_qualification','r732_disk_solver')),
    'r743_early_material_disk': (28, 'importlib.util.spec_from_file_location("_r743_"+path.stem,path)',
        ('r740_weak_material_disk','r740_material_rotation_space')),
    'r750_annulus_solver': (208, 'importlib.util.spec_from_file_location("_r750_paid_driver",HERE/"r743_native_disk_solver.py")',
        ('r743_native_disk_solver',)),
    'r760_two_boundary_solver': (440, 'importlib.util.spec_from_file_location("_r760_pipeline",HERE/"r750_annulus_solver.py")',
        ('r750_annulus_solver',)),
}
PRIMITIVES = {'__import__','import_module','spec_from_file_location','run_path','SourceFileLoader'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save(path,value):
    path.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n',encoding='utf-8')


def receive_failure(out):
    archive=out/'whole-original-123-administration.zip'
    transfer=receive(SOURCE,archive)
    save(out/'original-123-official-transfer.json',transfer)
    with ZipFile(archive) as z:
        files=[f for f in z.infolist() if not f.is_dir()]
        require(len(files)==1 and PurePosixPath(files[0].filename).name=='step-outcomes-and-storage.json',
                'different failed administrative artifact layout')
        raw=z.read(files[0])
    steps=json.loads(raw)
    for key in ('RESTORE_OUTCOME','MOUNT_OUTCOME','SCIENCE_OUTCOME','SEAL_OUTCOME','UPLOAD_OUTCOME',
                'COVERAGE_OUTCOME','REREAD_OUTCOME'):
        require(steps[key]=='skipped','different original step outcome '+key)
    require(not steps['whole_official_capsule_verified'] and not steps['fallback_is_complete_capsule'] and
            not steps['OUTGOING_ARTIFACT'],'different failed allocation')
    (out/'original-123-step-outcomes-and-storage.json').write_bytes(raw)
    return dict(complete_artifact=SOURCE,member=files[0].filename,bytes=len(raw),sha256=sha(raw),scientific_units=0)


def audited_closure(req):
    modules=original.bindings(req)
    for name,digest in PINS.items():
        require(modules[name][0]==digest,'changed audited source '+name)
    found={}
    for owner,(_,tree) in modules.items():
        for call in (n for n in ast.walk(tree) if isinstance(n,ast.Call)):
            name=getattr(call.func,'attr',getattr(call.func,'id',''))
            if name not in PRIMITIVES:continue
            require(owner in SITES and owner not in found,'undeclared or duplicate local loader in '+owner)
            line,expression,targets=SITES[owner]
            expected=ast.parse(expression,mode='eval').body
            require(call.lineno==line and ast.dump(call)==ast.dump(expected),'changed loader '+owner)
            require(all(modules[t][0]==PINS[t] for t in targets),'changed source of reviewed local target')
            found[owner]=dict(line=line,expression=expression,targets={t:PINS[t] for t in targets})
    require(set(found)==set(SITES),'a reviewed local loader is absent')
    old=original.DYNAMIC
    original.DYNAMIC={owner:(PINS[owner],site[2]) for owner,site in SITES.items()}
    try:
        report=original.verify(req)
    finally:
        original.DYNAMIC=old
    report['exact_local_call_sites']=found
    return report


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    raw=ORIGINAL.read_bytes()
    require(len(raw)==27145 and sha(raw)=='b18e1bb6cd1b0d9383388a055efc4ad22c0645b4a50827ab3b595d4cdb78ae2b',
            'different original 123-bound request')
    prior=json.loads(raw);req=json.loads(args.request.read_bytes())
    require(len(prior['source_sha256'])==123 and all(req['source_sha256'].get(k)==v for k,v in
            prior['source_sha256'].items()) and req['source_sha256'][ORIGINAL.as_posix()]==sha(raw) and
            all(req[k]==prior[k] for k in ('entry_point','runtime','common_parameters','lanes')),
            'different original source binding, runtime or scientific entry')
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    (out/'original-123-request.json').write_bytes(raw);save(out/'original-123-failure.json',receive_failure(out))
    require(req['runtime']['packages']=={'numpy':'2.3.5','scipy':'1.17.0'},'different scientific runtime')
    req['runtime']['packages']=dict(req['runtime']['packages'],fuse='fusepy==3.0.1')
    report=audited_closure(req);save(out/'source-closure.json',report)
    print('R765_STATIC_EXACT_FOUR_SOURCE_CLOSURE',len(report['python_sources']),len(report['local_imports']),
          len(report['named_local_files']),len(report['pinned_dynamic_sites']),flush=True)


if __name__=='__main__':main()

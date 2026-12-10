"""Read retained H020 original ZIP bytes at the exact old consumers, without solving."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np

BASE=Path(__file__).resolve().parents[1]
OUTPUT='preserved_registered_original_archive_byte_chunks.json'
PATHS={15931550500:'parent_geometry/completed512/15931550500.zip',
       15941265722:'parent_geometry/completed1024/15941265722.zip',
       15976309106:'actual_15976309106.zip',
       15989447311:'actual_15989447311.zip',
       16002903015:'original_282_completed.zip'}
FIXED={
    "15931550500": {
        "run_id": 47509241740,
        "job_id": 145640499000,
        "source_commit": "a67ad02019847a91f1c1b1a1f20c3a6f91aff99d",
        "archive_id": 15931550500,
        "archive_name": "q151-extension-47509241740-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931",
        "archive_bytes": 948300,
        "archive_sha256": "f37729f91e043a794bc441f04d689f41a60016918d51ac5e8bb73d83a0b90db3",
        "observed_expires_at": "2026-12-10T11:48:16Z",
        "producer_receipt": [
            "results/runs/47509241740/extension-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931/run.json",
            "c7c4e4e745f05e1f5aa5c2597c07ae1b1527566e41beea1e63d5484504516fef"
        ]
    },
    "15941265722": {
        "run_id": 47519050884,
        "job_id": 145671083282,
        "source_commit": "9dfe329dc7a713071ec1ed713ea8ab3ea035b4ad",
        "archive_id": 15941265722,
        "archive_name": "q151-extension-47519050884-1-contact-H020-soft-free-out295-1931-membrane-windows-512-to-1024",
        "archive_bytes": 165840,
        "archive_sha256": "3da574f114f27503fb8a20262bfa286cf76848675d2e8fafced7d487720441b8",
        "observed_expires_at": "2026-12-10T16:03:14Z",
        "producer_receipt": [
            "results/runs/47519050884/extension-1-contact-H020-soft-free-out295-1931-membrane-windows-512-to-1024/run.json",
            "84dd261a5801e7ece8e518bc41ba5c031262d3e0de47b38b08187eda29980972"
        ]
    },
    "15955431059": {
        "run_id": 47546457202,
        "job_id": 145756078263,
        "source_commit": "53e5c95ba355985caaa9d2fdabb09c7e46a70b81",
        "archive_id": 15955431059,
        "archive_name": "q151-extension-47546457202-1-contact-H020-soft-free-out295-1931-from-measured-G5-2048",
        "archive_bytes": 107736,
        "archive_sha256": "3e7a1b07daf92b1456643957a4ab83db35ac403e58bab987c8ad29377b70d105",
        "observed_expires_at": "2026-12-10T21:52:12Z",
        "producer_receipt": [
            "results/runs/47546457202/extension-1-contact-H020-soft-free-out295-1931-from-measured-G5-2048/run.json",
            "3a4e10cd086865cfca912f9dcee890b7752c1feb7fb01b392aa2d848e2c5402c"
        ]
    },
    "15976309106": {
        "archive_id": 15976309106,
        "archive_name": "q151-extension-47600992866-1-contact-H020-soft-free-295-1931-finish-independent4096-from-terminal-arrays",
        "archive_bytes": 146358,
        "archive_sha256": "e196d0263fa15e3db740f3f7dd0936d58a0affb04c98658fd5558ebccfcc3854",
        "run_id": 47600992866,
        "source_commit": "dbd298dc41d2d578792275c73f1f95ddd4fd1dca",
        "job_id": 145931187411,
        "observed_expires_at": "2026-12-11T07:49:07Z",
        "producer_receipt": [
            "results/runs/47600992866/extension-1-contact-H020-soft-free-295-1931-finish-independent4096-from-terminal-arrays/run.json",
            "56ef6387d48cb65df900be288d08139e00c9725308b50b08b51f5f577965f458"
        ]
    },
    "15989447311": {
        "archive_id": 15989447311,
        "archive_name": "q151-extension-47629205235-1-contact-H020-soft-free295-replay-four-signed-windows-for-4096-correction",
        "archive_bytes": 47914,
        "archive_sha256": "f76a0e59e81b31d07d1166067ff83bd8154180f91cb554cae5ff48a6e9b70c2c",
        "run_id": 47629205235,
        "source_commit": "750e74b4e5dbf36703d163022539a9afca8475a7",
        "job_id": 146017615480,
        "observed_expires_at": "2026-12-11T13:19:39Z",
        "producer_receipt": [
            "results/runs/47629205235/extension-1-contact-H020-soft-free295-replay-four-signed-windows-for-4096-correction/run.json",
            "29c9e9ab9a85621e89965046724bab749dca64cce228cd11cbf9448f8d359e14"
        ]
    },
    "16002903015": {
        "archive_id": 16002903015,
        "archive_name": "q151-extension-47658027162-1-contact-H020-soft-free295-resume-signed-4096-trials-and-small-material-sums",
        "archive_bytes": 146063,
        "archive_sha256": "16934799de6aed080fca77fc90e32d3681078318f884952d9b787875364f319a",
        "run_id": 47658027162,
        "job_id": 146108934859,
        "source_commit": "54eb91b43150048909e56580cd024906ce1f4a91",
        "observed_expires_at": "2026-12-11T18:33:12Z",
        "registered_trial_request": [
            "parameters/contact_H020_soft_free295_from_actual_4096_trial_tile_cursor_4f20805d.json",
            "d96bde061613ff09977ec8a60c5613d865624fc4bf4b999d273c28da7ebc39ba"
        ]
    }
}
SOURCES=[
    [
        [
            "parameters/preserve_H020_295_original_1931_archives_512_1024_2048_4f20805d.json",
            "c2d139ed88f430092ebd6b3461ffbabbd6054e718258a76fbe35c892a8e5cb24"
        ],
        [
            "parameters/preserve_H020_295_original_1931_archives_512_1024_2048_4f20805d_job.json",
            "e1a806eae07d73c2b1a85eb240ad5b300900d07a441507e11c4ddaa029382cd7"
        ]
    ],
    [
        [
            "parameters/preserve_H020_original_material_and_actual_trial_inputs_at_4096_4f20805d.json",
            "f66484a8d218f5bb1176c4135b3d184abf567b0ffbfb8c5f8b44d680bed0e9ed"
        ],
        [
            "parameters/preserve_H020_original_material_and_actual_trial_inputs_at_4096_4f20805d_job.json",
            "ad11f1fd887f8b21ac645451eddffb8afaf4d5939c1ddd2e142cd4418d5d13da"
        ]
    ]
]

def check(ok,msg):
    if not ok: raise ValueError(msg)


def sig(data):
    return sha256(data).hexdigest()


def load(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and path.is_file() and path.stat().st_size<100000,'Invalid H020 receipt path')
    data=path.read_bytes()
    check(sig(data)==ref[1],'Different H020 registered evidence '+ref[0])
    return json.loads(data)


def preserved_record(bind,source):
    plan,job=source
    check(bind['plan']==plan and bind['job']==job,'Different preservation request')
    p,j=load(plan),load(job)
    arc=bind['archive']
    check(arc['archive_name']=='q151-extension-%d-%d-%s'%(arc['run_id'],bind['attempt'],j['name']) and
          j['script']==Path(p['entry'][0]).name and j['args'][:4]==['--plan','{task}/'+plan[0],'--plan-sha256',plan[1]],
          'Different physical job or archive')
    r=load(bind['report'])
    check(r['schema']=='q151-registered-original-zips-preserved-in-byte-chunks-v1' and
          r['request']==plan and r['entry']==p['entry'] and r['all_preserved'] is True and
          r['chunk_bytes']==p['chunk_bytes']==4000000 and
          [x['original'] for x in r['archives']]==p['archives'],'Different original ZIP group')
    return r

def install(a,bindings,storage):
    if len(bindings)!=len(SOURCES):
        raise ValueError('Missing preserved original group')
    observed=[]
    base=a.grid_dir.resolve()
    for bind,src in zip(bindings,SOURCES,strict=True):
        rec=preserved_record(bind,src)
        path=storage.archive_to(bind,base/'retained_H020_original_sources')
        with ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())) and z.getinfo(OUTPUT).file_size<100000 and
                  z.read(OUTPUT)==(BASE/bind['report'][0]).read_bytes(),'Original archive proof not in container')
            for row in rec['archives']:
                spec=row['original']
                key=spec['archive_id']
                check(FIXED[str(key)]==spec and row['status']=='preserved' and row['phase']=='complete' and
                      row['byte_exact_roundtrip'] is True and row['chunk_count']==len(row['chunks'])==1 and
                      row['reconstructed_bytes']==spec['archive_bytes']<4000000 and
                      row['reconstructed_sha256']==spec['archive_sha256'],'Different historical H020 ZIP')
                chunk,=row['chunks']
                name='original_archive_%d_part_0000.npz'%key
                check(name==chunk['file'] and z.getinfo(name).file_size==chunk['bytes']<5000000 and
                      chunk['offset']==chunk['chunk_index']==0 and chunk['chunk_count']==1 and
                      chunk['array']=='archive_bytes' and chunk['dtype']=='uint8' and
                      chunk['shape']==[spec['archive_bytes']] and chunk['byte_exact_roundtrip'] is True and
                      chunk['payload_sha256']==spec['archive_sha256'],'Different original H020 member')
                data=z.read(name)
                check(sig(data)==chunk['sha256'],'Different original NPZ')
                with np.load(BytesIO(data),allow_pickle=False) as f:
                    expected=dict(schema='q151-signed-native-zip-byte-chunk-v1',original=spec,
                                  array='archive_bytes',chunk_index=0,chunk_count=1,offset=0,
                                  bytes=spec['archive_bytes'],payload_sha256=spec['archive_sha256'])
                    check(sorted(f.files)==['archive_bytes','metadata'] and
                          json.loads(f['metadata'].item())==expected,'Different registered storage metadata')
                    arr=f['archive_bytes']
                    check(arr.dtype==np.dtype('uint8') and arr.shape==(spec['archive_bytes'],),
                          'Different byte layout')
                    data=arr.tobytes()
                check(len(data)==spec['archive_bytes'] and sig(data)==spec['archive_sha256'],
                      'Stored payload differs from original archive')
                target=PATHS.get(key)
                if target is not None:
                    dest=base/target
                    check(dest.resolve().is_relative_to(base) and not dest.is_symlink(),'Unexpected ZIP location')
                    dest.parent.mkdir(exist_ok=True,parents=True)
                    if not dest.exists():
                        with dest.open('xb') as stream:
                            check(stream.write(data)==len(data),'Incomplete archived byte write')
                    check(dest.read_bytes()==data,'Different existing original ZIP')
                observed.append(dict(archive_id=key,sha256=sig(data),bytes=len(data),target=target))
    check(sorted(v['archive_id'] for v in observed)==sorted(map(int,FIXED)),'Wrong set of original byte streams')
    return observed

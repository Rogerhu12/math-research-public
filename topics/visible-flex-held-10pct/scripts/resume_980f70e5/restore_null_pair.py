"""Authenticate an earned full original ring and shoulder, and reread their actual physical spectrum before native continuation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tarfile

HERE = Path(__file__).resolve().parent
SCRIPTS = Path(os.environ.get('HELD10_TOPIC_SCRIPTS',HERE.parent))
STD = SCRIPTS/'resume_980f70e5'
sys.path.insert(0,str(STD))
from fresh_joint_return import center, original_trace
from e459_feedback import current_field, digest, read, write
from shoulder_only_dn import source_identity
from null_actual_spectrum import measure
from null_target_return import CASES

PAID={
    'keep': ('15598802538','15597824242','1772aa8babfacbb01eee7e1789eaa278b2c13e859fb3242147cd9ba2de9c8c43',
             '7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c','c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'),
    'floor2990': ('15600475652','15599842890','15680bfdc4bc62224aa8cab882a0d91e9f742939d9068a0de34e1b569015b3e8',
             '6bec01dfa15ffd2f1a8a431538f79c678c2f4e4481ae1e0caed366b01f5276de','df9b287962528fcf62cea1abab770abb2e58962fdce76a2bc7992b66513a701b')
}


def regular(tar):
    content=tar.getmembers()
    assert all(member.isfile() or member.isdir() for member in content)
    assert all(not Path(member.name).is_absolute() and '..' not in Path(member.name).parts for member in content)
    return content


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',choices=PAID,required=True)
    p.add_argument('--center',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument('--shoulder-download',type=Path,help='The published old shoulder artifact containing its full annulus')
    source.add_argument('--snapshot',type=Path,help='Already verified unpacked shoulder snapshot for local original-row checks')
    p.add_argument('--ring-download',type=Path,help='The separate same-job ring artifact, required with an Actions shoulder download')
    a=p.parse_args();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    assert not (out/'earned-null-pair.json').exists()
    ring_art,sh_art,sh_tar,expected_field,expected_metric=PAID[a.case]
    if a.shoulder_download:
        assert a.ring_download
        source_archive=a.shoulder_download/'checkpoint-shoulder.tgz'
        assert digest(source_archive)==sh_tar
        with tarfile.open(source_archive,'r:gz') as tf:tf.extractall(out,members=regular(tf),filter='data')
    else:
        src=a.snapshot.resolve()
        assert src!=out
        for path in src.iterdir():
            assert not path.is_symlink()
            dest=out/path.name
            if path.is_dir():shutil.copytree(path,dest)
            else:shutil.copy2(path,dest)
    manifest=read(out/'checkpoint-shoulder.json')
    th=CASES[a.case]['target'];target=STD/'parameters'/('cloud-null-'+a.case+'-target.json')
    assert manifest['case']==a.case and manifest['phase']=='shoulder' and manifest['target']==th==digest(target)
    assert manifest['design']==CASES[a.case]['design'] and manifest['parent_center_artifact']=='15589554169'
    for key,token in manifest['small_receipts'].items():
        path=out/key
        assert path.resolve().is_relative_to(out) and digest(path)==token, key
    old,receipt,cut,old_sh=center(a.center.resolve(),target)
    row,field,geo=current_field(out/'annulus',target)
    assert row['fraction']==1 and digest(field)==expected_field and row['metric']==expected_metric
    assert row['anchor_field_sha256']==receipt['field'] and row['native_boundary_sha256']==receipt['true_cut']
    ring_file=None
    if a.ring_download:
        package=a.ring_download/'checkpoint-ring.tgz'; ring_file=digest(package)
        with tarfile.open(package,'r:gz') as tf:
            regular(tf)
            ring_manifest=json.load(tf.extractfile('checkpoint-ring.json'))
            assert ring_manifest['target']==th and ring_manifest['case']==a.case and ring_manifest['phase']=='ring'
            for key in ('annulus/history.json','annulus/final.json','annulus/'+row['field'],'annulus/'+row['geometry'],'quartic.jsonl'):
                with tf.extractfile(key) as handle:assert hashlib.file_digest(handle,'sha256').hexdigest()==digest(out/key)
    trace,actual=original_trace(field,geo,cut,old.field,receipt)
    assert actual['actual_original_rows']<2e-9 and actual['actual_domain']>0
    sh=out/'shoulder/dirichlet-001';H,solver,ids=source_identity(field,geo,sh)
    measured=read(out/'measured.json');assert measured['field']==expected_field and measured['metric']==expected_metric
    assert measured['target']==th and measured['raw']==ids['state'] and measured['physical']==ids['physical']
    assert solver['fixed'] and solver['solver_success'] and solver['parent']==receipt['actual_shoulder']
    for key in ('peak','turn_caps','meridian_length'):assert solver[key]==old_sh[key]
    baseline=measure(old.field,old.geometry);fresh=measure(field,geo)
    outspec=out/'actual-spectra.json'
    write(outspec,dict(origin=baseline,actual=fresh,ratios={str(n):{key:fresh['angles'][n][key]/baseline['angles'][n][key]
         for key in baseline['angles'][n]} for n in (264,1024)},source=digest(HERE/'null_actual_spectrum.py'),
         scope='The actual accepted field is evaluated independently of the previous affine prediction at all 3905 fixed radial samples.'))
    rec=dict(case=a.case,target=th,field=expected_field,metric=expected_metric,geometry=digest(geo),
             accepted_field=row['field'],source_run=46873892344,source_ring_artifact=ring_art,
             source_shoulder_artifact=sh_art,expected_original_shoulder_tar=sh_tar,
             verified_original_shoulder_tar=sh_tar if a.shoulder_download else None,
             separate_ring_archive=ring_file,source_checkpoint=digest(out/'checkpoint-shoulder.json'),
             recomputed_original=actual,actual_shoulder=ids,measured=digest(out/'measured.json'),
             actual_spectra=digest(outspec),verified_references=len(manifest['small_receipts']))
    write(out/'earned-null-pair.json',rec)
    write(out/'source-identity.json',dict(source=digest(Path(__file__)),readback=digest(HERE/'null_actual_spectrum.py'),
        accepted=digest(out/'earned-null-pair.json'),target=th,source_FJ='pending at the new field'))
    print('VERIFIED_EARNED_NULL_ROOT_AND_SHOULDER',a.case,expected_field,actual['actual_original_rows'],rec['actual_spectra'],flush=True)

if __name__=='__main__':main()

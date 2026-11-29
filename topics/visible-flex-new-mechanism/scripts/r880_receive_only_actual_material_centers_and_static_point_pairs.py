"""Receive the exact marked R860 shell and R862 center documents from one official completed archive."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, require, verified_metadata
from r754_ranged_zip import RangedArchive


SOURCE=dict(run_id=46251612943,job_id=141310871173,head_sha='c3d651a861b9a9eb05a7eff060ceb411bde044e7',
    naturally_completed_at='2026-11-29T10:21:03Z',expected_conclusion='success',
    artifact_id=15305784705,artifact_bytes=540576915,
    artifact_sha256='37efece62cb7db9f8590728e5c89c55ffdc90c665db0d6dbd354b8b2649c895c')
FINAL=dict(bytes=48626,sha256='f6e664025d885b2498925b4beee596fa5b6f73991e2cbec836aaa34dcb74be92')
R860=dict(bytes=11743,sha256='060791a1f2ca6f98397c36f07e9910b5dfd20f642f24b1a9f280ff2c9cb2cc68')
GEOM='r860_complete_two_material_meshes_and_all_geometric_queries'


def plain(doc):
    return json.dumps(doc,sort_keys=True,separators=(',',':'),allow_nan=False)


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'registered original material transport required')
    dest=a.out.with_name(a.out.name+'.receiving')
    require(not dest.exists() and not a.out.exists(),'ambiguous original material directory');dest.mkdir(parents=True)
    official=verified_metadata(SOURCE);got={}
    ranges=[]
    with RangedArchive(SOURCE,authenticated=True,on_transfer=lambda lo,hi,tag:ranges.append([lo,hi])) as source:
        with ZipFile(source) as archive:
            ns=archive.namelist();unique=set(ns)
            require(len(ns)==len(unique),'duplicate original ZIP path')
            tail='original-r860-compact/complete-r860-natural-provider.json'
            roots=[n[:-len(tail)] for n in ns if n.endswith(tail) and n[:-len(tail)]+'final.json' in unique]
            require(len(roots)==1,'ambiguous original R862 science root');root=roots[0]
            def copy(path,name,pin,as_json=True):
                info=archive.getinfo(root+path);require(info.file_size==pin['bytes'],'wrong length '+path)
                h=hashlib.sha256();target=dest/name
                with archive.open(info) as reader,target.open('xb') as writer:
                    for b in iter(lambda:reader.read(2**20),b''):
                        writer.write(b);h.update(b)
                require(h.hexdigest()==pin['sha256'],'different original material member '+path)
                got[name]=dict(path=root+path,bytes=info.file_size,sha256=h.hexdigest(),crc32=info.CRC)
                if as_json:return json.loads(target.read_bytes())
            native=copy('final.json','r862-final.json',FINAL)
            pre='original-r860-compact/'
            prov=copy(tail,'r860-provider.json',R860)
            old=copy(pre+'final.json','r860-final.json',prov['native_final'])
            selected=copy(pre+'selected-original-units.json','r860-selected.json',prov['selected-original-units.json'])
            require(native['paid_total']==3884 and native['error'] is None and native['next'] is None and
                    native['actual']['accepted']==0 and native['actual']['frozen'] is None and
                    len(native['actual']['history'])==3,'different actual R862 center history')
            require(old['identity']==prov['input_fingerprint'] and old['paid_total']==3904 and
                    old['actual']['accepted']==14 and old['actual']['fixed_design'] is None and
                    old['material_selected'] is None and prov['paid_total']==3904 and
                    native['original_R860']['q']==prov['actual_q'],'different received R860 geometry or design')
            geom={}
            for rel,item in sorted(selected.items()):
                if item['kind']!=GEOM:continue
                require(rel.startswith('units/') and Path(rel).as_posix()==rel and len(Path(rel).parts)==2,
                        'unsafe selected geometry path')
                out='geometry-'+str(len(geom))+'.npz'
                copy(pre+rel,out,item,False);geom[out]=item
            require(len(geom)==2 and prov['previous_33']['events']['saved']==33,
                    'missing original stationary pair or true cut')
        receipt=dict(official=official,source=SOURCE,strong_etag=source.etag,ranges=ranges,
            actual_range_bytes=source.bytes_received,whole_local_rehash=False,members=got,geometries=geom,
            old_860=prov['paid_total'],old_862=native['paid_total'],old_855=33,scientific_evaluations=0,
            original_columns_evaluated=0,old_log_reads=0)
    (dest/'receipt.json').write_text(plain(receipt)+'\n')
    dest.rename(a.out)
    print('R880_COMPLETE_MATERIAL_ORIGINALS',plain(receipt),flush=True)


if __name__=='__main__':main()

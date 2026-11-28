"""R780 byte-only transport of the four naturally completed kernel/material original archives."""
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import stat
import time
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import receive,require,plain
from r771_original_bytes_prepare import PARENTS,SELECTED,COPIES,TOPIC

EXTRA=[
 dict(run_id=46174255201,job_id=141069279288,head_sha='a319f91b17bdd347e627e92184c482023f3f9128',
      naturally_completed_at='2026-11-28T18:31:50Z',expected_conclusion='success',artifact_id=15275353756,
      artifact_bytes=136888055,artifact_sha256='655bf0f756684dda5f257c4d468105767a8f9401bb23c373deac9c11090c9bdd'),
 dict(run_id=46193428193,job_id=141129171868,head_sha='4f564537b6747b1715dd59d2d4aec585418055dc',
      naturally_completed_at='2026-11-28T21:54:51Z',expected_conclusion='success',artifact_id=15282174045,
      artifact_bytes=109915731,artifact_sha256='f0dd202c8585b701ae34133c4e50e576748ec6be357e2428d0d364a8c6734640')]
MEMBERS=[list(SELECTED[0]),list(SELECTED[1])+[
 ('r738/r734-original-final.json','r734-original-final.json',144011,'a220b21fab92536d5a50bedc6d69b43c301b2eeda9827bdacadf663b2313134c'),
 ('r735-central.jsonl','r735-central.jsonl',28837685,'82cff0ff51929dfc604951198655b268267bd795513f6cd5296bff3e8563f894'),
 ('r735-final.json','r735-final.json',15187,'4de0d3e4487d963923d9bc5ee557ba33271ee0139137115fe312484048f8bf22')],
 [('directed.jsonl','r745-directed.jsonl',770060451,'b36cf17f8af6b3d6ea4affb8ef48c424ff77e382452e963ccae8a791b90a7b84')],
 [('units.jsonl','r771-units.jsonl',330413354,'335731205986052319c44c3017f4b50d8b3e00abb5aac04b711ab901120f0b8f'),
 ('final.json','r771-final.json',56426,'3cdcd65a0858f977d3325fb562c04f34c38abd2817f8cffabbee9d0da7acc295')]]


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public','Public Actions required.')
    folder=Path('r780-sources');folder.mkdir();out=Path(os.environ['RUNNER_TEMP'])/'r780-paid';out.mkdir(exist_ok=True)
    tm=time.monotonic();record=dict(complete=False,original_archives=[],members={},original_logs=0,scientific_evaluations=0)
    try:
        for spec,rows in zip(PARENTS+EXTRA,MEMBERS):
            path=Path(os.environ['RUNNER_TEMP'])/('r780-'+str(spec['artifact_id'])+'.zip')
            record['original_archives'].append(receive(spec,path))
            with ZipFile(path) as zipf:
                use=zipf.infolist();names={k.filename for k in use}
                require(len(names)==len(use),'Duplicate archive member.')
                for item in use:
                    k=PurePosixPath(item.filename)
                    require(not k.is_absolute() and '..' not in k.parts and '\\' not in item.filename and
                            stat.S_IFMT(item.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),'Unsupported archive object.')
                for src,dst,size,sha in rows:
                    hits=[k for k in names if k==src or k.endswith('/'+src)]
                    require(len(hits)==1 and zipf.getinfo(hits[0]).file_size==size,'Wrong named original member '+src)
                    hd=hashlib.sha256()
                    with zipf.open(hits[0]) as f,(folder/dst).open('xb') as g:
                        while block:=f.read(1<<20):hd.update(block);g.write(block)
                    require(hd.hexdigest()==sha,'Wrong original member digest '+src)
                    record['members'][dst]=[size,sha]
            path.unlink()
        for src,dst,size,sha in COPIES:
            data=(TOPIC/'computations'/src).read_bytes()
            require(len(data)==size and hashlib.sha256(data).hexdigest()==sha,'Wrong old scientific literal.')
            (folder/dst).write_bytes(data);record['members'][dst]=[size,sha]
        record['complete']=True
    finally:
        record['io_seconds']=time.monotonic()-tm
        (out/'original-byte-transport.json').write_text(plain(record)+'\n')
        print('R780_ORIGINAL_INPUT_TRANSPORT '+plain(record),flush=True)


if __name__=='__main__':main()

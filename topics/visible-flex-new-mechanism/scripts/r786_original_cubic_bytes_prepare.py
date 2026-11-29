"""Pure byte receive for the independently reconstructed cubic continuation."""
import json
import os
from pathlib import Path,PurePosixPath
import time
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import receive,require,plain
from r771_original_bytes_prepare import PARENTS
from r780_original_bytes_prepare import EXTRA,MEMBERS
from r793_original_bytes_prepare import ORIGINAL as R780,members,copy


R793_ID=15286472715
INDEX=(830385,'bd413b3c5620bcf0924b26df4ae44d55d46b89d8e41161eff72842552ba57c2f')


def one(z,infos,src,dst):
    hits=[m for m in infos if m.filename==src or m.filename.endswith('/'+src)]
    require(len(hits)==1,'Ambiguous or absent original: '+src)
    return copy(z,hits[0],dst)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public','Public Actions required.')
    req=json.loads(Path(os.environ['R786_REQUEST']).read_bytes());spec=req['completed_sources']['r793']
    require((spec['artifact_id'],spec['run_id'],spec['job_id'],spec['head_sha'],spec['artifact_bytes'],spec['artifact_sha256'])==
            (R793_ID,46203318774,141160223819,'45764e51eb6a99b95b4021e76e7bab24fd4c46ba',72863572,
             '64418bee5832b2182e0602b88e4b3b99ee48cb47f0f64a38eb6ed1d05a6a9b55'),'Incorrect R793 artifact.')
    folder=Path('r786-sources');folder.mkdir();six=folder/'six';six.mkdir()
    temp=Path(os.environ['RUNNER_TEMP']);out=temp/'r786-paid';out.mkdir(exist_ok=True)
    tm=time.monotonic();hist=dict(complete=False,archives=[],members={},old_logs=0,new_science=0)
    needed={'r734-original-tail.jsonl','r735-central.jsonl','r738-negative-and-deep.jsonl','r745-directed.jsonl'}
    cases=[(PARENTS[1],[q for q in MEMBERS[1] if q[1] in needed]),(EXTRA[0],MEMBERS[2]),
        (R780,[('final.json','r780-final.json',31286,'f2e6bd3ab5162ca953a2a9ddc7717f73513dad609f6e5a13c2d854ac3862985a'),
               ('units.jsonl','r780-units.jsonl',320283461,'31b748dbdbd67753f05310072bb664021c9a5c52ba5664f7cf97c62e19505420')]),
        (spec,[('six-members.json','six-members.json',*INDEX),('units.jsonl','r793-units.jsonl',None,None),
               ('final.json','r793-final.json',27905,'695be50e711187dcf037740618951af8377721bd0189366f3c42863a4e92e958')])]
    try:
        for provider,items in cases:
            dest=temp/('r786-source-'+str(provider['artifact_id'])+'.zip')
            hist['archives'].append(receive(provider,dest))
            with ZipFile(dest) as z:
                infos=members(z)
                for src,dst,n,sha in items:
                    val=one(z,infos,src,folder/dst)
                    require(n is None or val==[n,sha],'Original member mismatches: '+src)
                    hist['members'][dst]=val
                if provider==spec:
                    rows=json.loads((folder/'six-members.json').read_bytes())
                    table={PurePosixPath(m.filename).name:m for m in infos if m.filename.endswith('.json.gz')}
                    require(len(table)==len(rows)==7684 and len(table)==sum(m.filename.endswith('.json.gz') for m in infos),
                            'Wrong original physical member count.')
                    for tag,n,sha in rows:
                        key=tag+'.json.gz'
                        require(PurePosixPath(key).name==key and key in table,'Unknown true six-jet member.')
                        require(copy(z,table.pop(key),six/key)==[n,sha],'Original physical six failed its own index.')
                    hist['six_index']=dict(sha256=INDEX[1],bytes=INDEX[0],members=len(rows))
            dest.unlink()
        if req.get('resume_r786_artifact'):
            dest=temp/'r786-paid-resume.zip'
            hist['resumed_archive']=receive(req['resume_r786_artifact'],dest)
            with ZipFile(dest) as z:
                hist['restored_scientific_journal']=one(z,members(z),'units.jsonl',out/'units.jsonl')
            dest.unlink()
        hist['complete']=True
    finally:
        hist['io_seconds']=time.monotonic()-tm
        (out/'original-byte-transport.json').write_text(plain(hist)+'\n')
        print('R786_ORIGINAL_INPUT_TRANSPORT '+plain(hist),flush=True)


if __name__=='__main__':main()

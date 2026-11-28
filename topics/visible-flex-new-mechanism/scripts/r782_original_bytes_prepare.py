"""Pure administrative transport for the completed failed R772 derivative gate and its small ray donor."""
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import stat
import time
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import receive,require,plain


def unique_member(z,leaf):
    out=[k for k in z.namelist() if k==leaf or k.endswith('/'+leaf)]
    require(len(out)==1,'Ambiguous original member '+leaf)
    return out[0]


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only the public R782 scientific run may prepare its two archived inputs.')
    req=json.loads(Path(os.environ['R782_REQUEST']).read_bytes())['completed_sources']
    root=Path(os.environ['RUNNER_TEMP']);out=root/'r782-paid';out.mkdir(exist_ok=True)
    old=Path(req['r745_exact_member_manifest']);members=json.loads(old.read_bytes())['completed_sources']['files']
    start=time.monotonic();report=dict(inputs=[],verified_members={},complete=False,old_logs=0,new_science=0)
    try:
        for name,sub in (('r745_receiver','r772-input'),('r772_original','r782-original')):
            spec=req[name];dest=root/(name+'.zip');target=root/sub;target.mkdir()
            report['inputs'].append(receive(spec,dest))
            with ZipFile(dest) as z:
                items=z.infolist();names={i.filename for i in items}
                require(len(names)==len(items),'Repeated original archive member.')
                for obj in items:
                    n=PurePosixPath(obj.filename)
                    require(not n.is_absolute() and '..' not in n.parts and '\\' not in obj.filename
                            and stat.S_IFMT(obj.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                            'Unsupported original object path or type.')
                if name=='r745_receiver':
                    selected={k:[v['bytes'],v['sha256']] for k,v in members.items()}
                else:
                    raw=z.read(unique_member(z,'ledger.json'))
                    require(len(raw)==31471 and hashlib.sha256(raw).hexdigest()==
                            '5fc4efb97395234f17646972533de7c5ab265bc42b84268f07f0b0d77ab86abd','Wrong R772 original ledger.')
                    ledger=json.loads(raw)
                    require(len(ledger['kept'])==137,'Incomplete original R772 typed state.')
                    selected={k+'.npz':v for k,v in ledger['kept'].items()}
                    selected['ledger.json']=[len(raw),hashlib.sha256(raw).hexdigest()]
                    # The complete verified ZIP binds this original journal, whose own
                    # original fingerprint and exact row count are rechecked by R782.
                    k='canonical-rays.jsonl';m=z.getinfo(unique_member(z,k));selected[k]=[m.file_size,None]
                for k,(size,sha) in selected.items():
                    path=target/k;path.parent.mkdir(parents=True,exist_ok=True)
                    actual=unique_member(z,k);info=z.getinfo(actual)
                    require(info.file_size==size,'Incorrect original member length: '+k)
                    dig=hashlib.sha256()
                    with z.open(info) as f,path.open('xb') as g:
                        while chunk:=f.read(1<<20):dig.update(chunk);g.write(chunk)
                    actual_sha=dig.hexdigest()
                    require(sha is None or actual_sha==sha,'Incorrect original member digest: '+k)
                    report['verified_members'][name+'/'+k]=[size,actual_sha]
            dest.unlink()
        report['complete']=True
    finally:
        report['administrative_seconds']=time.monotonic()-start
        (out/'original-byte-transport.json').write_text(plain(report)+'\n')
        print('R782_ORIGINAL_INPUT_TRANSPORT '+plain({k:v for k,v in report.items() if k!='verified_members'}),flush=True)


if __name__=='__main__':main()

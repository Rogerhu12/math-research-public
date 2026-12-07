"""Publish the registered 3023-direction terminal material and face observations."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]
LIMIT=100000


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def signed(ref):
    raw=(BASE/ref[0]).read_bytes()
    check(len(raw)<LIMIT and digest(raw)==ref[1],'Different registered source '+ref[0])
    return json.loads(raw)


def write(folder,name,body):
    check(len(body)<LIMIT,'Oversized derived scientific group '+name)
    (folder/name).write_bytes(body)
    return dict(member=name,bytes=len(body),sha256=digest(body))


def encoded(obj):
    return (json.dumps(obj,allow_nan=False,separators=(',',':'))+'\n').encode()


class ObjectReader:
    """Read JSON properties at their original boundaries from an oversized member."""
    def __init__(self,stream):
        self.stream=stream
        self.buf=''
        self.eof=False
        self.decoder=json.JSONDecoder()

    def more(self):
        part=self.stream.read(4096)
        self.buf+=part
        self.eof=not part

    def peek(self):
        self.buf=self.buf.lstrip()
        while not self.buf and not self.eof:
            self.more()
            self.buf=self.buf.lstrip()
        return self.buf[:1]

    def take(self,char):
        check(self.peek()==char,'Unexpected JSON object boundary')
        self.buf=self.buf[1:]

    def value(self):
        self.peek()
        while True:
            try:
                val,end=self.decoder.raw_decode(self.buf)
                if end<len(self.buf) or self.eof:
                    self.buf=self.buf[end:]
                    return val
            except json.JSONDecodeError:
                if self.eof:
                    raise
            check(len(self.buf)<LIMIT,'Oversized individual material observation')
            self.more()

    def keys(self):
        self.take('{')
        seen=set()
        if self.peek()!='}':
            while True:
                key=self.value()
                check(isinstance(key,str) and key not in seen,'Duplicate scientific field')
                seen.add(key)
                self.take(':')
                yield key
                if self.peek()=='}':
                    break
                self.take(',')
        self.take('}')


def receive(a):
    cfg=signed([str(a.plan),a.plan_sha256])
    reg=cfg['archive'];job=signed(cfg['producer_job']);plan=signed(cfg['producer_request'])
    check(reg['archive_name']==f"q151-extension-{reg['run_id']}-1-{job['name']}" and
          cfg['producer'][0]=='scripts/'+job['script'] and
          digest((BASE/cfg['producer'][0]).read_bytes())==cfg['producer'][1] and
          job['args'][:4]==['--plan','{task}/'+cfg['producer_request'][0],'--plan-sha256',cfg['producer_request'][1]],
          'Different original 340 job or material request')
    proof=signed(plan['receipt'])
    cur=proof['last_current']
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    member=cfg['member']
    with TemporaryDirectory(dir=a.grid_dir) as scratch:
        path=Path(scratch)/'terminal-source.zip'
        transport.archive_download(reg,path)
        with path.open('rb') as f:
            check(path.stat().st_size==reg['archive_bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==reg['archive_sha256'],
                  'Different official terminal archive')
        with ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())),'Duplicate terminal source member')
            size=z.getinfo(member).file_size
            groups={}
            if size<LIMIT:
                body=z.read(member)
                doc=json.loads(body)
                original=digest(body)
            else:
                with z.open(member) as stream:
                    original=hashlib.file_digest(stream,'sha256').hexdigest()
                doc={}
                with z.open(member) as raw, io.TextIOWrapper(raw,encoding='utf-8') as stream:
                    reader=ObjectReader(stream)
                    for key in reader.keys():
                        if key in ('independent_sources','face_grids'):
                            doc[key]={}
                            for label in reader.keys():
                                obj=reader.value()
                                check(label in {'g3t4096','g5t2048','48x512','96x512','48x1024'},
                                      'Unexpected material or surface name')
                                doc[key][label]=obj
                        else:
                            doc[key]=reader.value()
                    check(reader.peek()=='','Trailing material text')
            check(doc['endpoint']==cur['state_sha256'] and doc['x']==cur['x'] and doc['d']==cur['d'] and
                  doc['operator']==proof['terminal']['final']['operator_identity'] and doc['archive']==proof['archive'] and
                  doc['primary']==proof['terminal']['final'] and doc['primary_force_arrays']==proof['terminal']['gradient_arrays']
                  and doc['coordinates']==[3027,3021,2] and doc['new_equilibria']==0,
                  'Different terminal, operator or source field')
            if size<LIMIT:
                groups['original']=write(a.out,member,body)
            else:
                for section in ('independent_sources','face_grids'):
                    groups[section]={}
                    for label,obj in doc[section].items():
                        name='measured_3023_'+section+'_'+label+'.json'
                        groups[section][label]=write(a.out,name,encoded(obj))
                remaining={key:val for key,val in doc.items() if key not in ('independent_sources','face_grids')}
                groups['terminal']=write(a.out,'measured_3023_terminal_and_original_space_comparison.json',encoded(remaining))
            write(a.out,'original_340_terminal_material_document_source.json',encoded(dict(
                archive=reg,producer=cfg['producer'],request=cfg['producer_request'],job=cfg['producer_job'],
                original=dict(member=member,bytes=size,sha256=original),copied_original=size<LIMIT,files=groups,
                x=cur['x'],d=cur['d'],endpoint=cur['state_sha256'],new_integrations=0,new_equilibria=0)))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--plan',type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--grid-dir',type=Path,required=True)
    cli.add_argument('--out',type=Path,required=True)
    receive(cli.parse_args())

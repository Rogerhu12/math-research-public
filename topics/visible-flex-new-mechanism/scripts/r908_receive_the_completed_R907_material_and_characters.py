"""Receive the complete R907 original and index every true material, old sector and hard-rim operand."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
from zipfile import ZipFile
import numpy as np

from completed_artifact_prefetch_20261128 import REPO,receive,require
from r885_complete_named_scientific_operands import put,raw,sha,unpack

KIND='R907_integrated_material_radius_and_all_radial_coefficients'


def full_file(path):
    with path.open('rb') as f:return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def receive_r907(config,request,endpoint,folder):
    pins=json.loads(config.read_bytes())
    require(not folder.exists() and not folder.with_name(folder.name+'.receiving').exists(),'ambiguous receiving root')
    work=folder.with_name(folder.name+'.receiving');work.mkdir(parents=True,exist_ok=False)
    put(work/'started.json',pins)
    original=request.read_bytes()
    require(full_file(request)==pins['actual_request'] and full_file(endpoint)==pins['complete_native_literal'],
            'different R907 request or native endpoint')
    rq=json.loads(original);opt_path=Path(rq['common_parameters']['config'])
    require(len(rq['source_sha256'])==16 and full_file(opt_path)['sha256']==rq['source_sha256'][str(opt_path)],
            'different original source count or two-material schedule')
    opt=json.loads(opt_path.read_bytes());ident=sha(raw([rq['source_sha256'],opt]))
    transport=receive(pins['scientific_source'],work/'original.zip')
    body=work/'state';body.mkdir()
    inventory={}
    with ZipFile(work/'original.zip') as z:
        names=z.namelist()
        if len(set(names))!=len(names):raise ValueError('duplicate R907 ZIP members')
        candidates=[p[:-len('final.json')] for p in names if PurePosixPath(p).name=='final.json' and
                       p[:-len('final.json')]+'checkpoint.json' in names and p[:-len('final.json')]+'cost.jsonl' in names]
        prefix,=candidates
        for e in z.infolist():
            path=PurePosixPath(e.filename)
            if (path.is_absolute() or '..' in path.parts or e.flag_bits&1 or stat.S_ISLNK(e.external_attr>>16)):
                raise ValueError('unsafe R907 native path')
            if e.is_dir():continue
            if not e.filename.startswith(prefix):
                with z.open(e) as source:measure=hashlib.file_digest(source,'sha256').hexdigest()
            else:
                dst=body/e.filename[len(prefix):];dst.parent.mkdir(exist_ok=True,parents=True)
                h=hashlib.sha256()
                with z.open(e) as source,dst.open('xb') as out:
                    for chunk in iter(lambda:source.read(1<<20),b''):
                        out.write(chunk);h.update(chunk)
                if dst.stat().st_size!=e.file_size:raise ValueError('incomplete R907 source member')
                measure=h.hexdigest()
            inventory[e.filename]={'bytes':e.file_size,'sha256':measure,'crc32':e.CRC}
    end_raw=(body/'final.json').read_bytes()
    if not end_raw.endswith(b'\n') or end_raw!=endpoint.read_bytes():
        raise ValueError('R907 archive and complete published literal differ')
    end=json.loads(end_raw);ck=json.loads((body/'checkpoint.json').read_bytes())
    ledger=(body/'cost.jsonl').read_bytes() if (body/'cost.jsonl').is_file() else b''
    fees=[json.loads(line) for line in ledger.splitlines()]
    if (ck['identity']!=ident or end['identity']!=ident or end['issued_operands']!=len(fees) or
            end['ledger_sha256']!=sha(ledger) or sum(v[2] for v in fees)!=end['whole_scientific_ns']):
        raise ValueError('R907 checkpoint, scientific identity or complete original journal differs')
    saved={}
    for token,kind,cost,failed in fees:
        if token in saved:raise ValueError('duplicate original scientific fee')
        path=body/'units'/(token+'.npz')
        with np.load(path,allow_pickle=False) as archive:
            meta=json.loads(archive['meta'].tobytes())
            if (meta['kind']!=kind or meta['identity']!=ident or meta['id']!=token or
                    sha(raw([ident,kind,meta['key']]))!=token or meta['scientific_ns']!=cost or meta.get('failure')!=failed):
                raise ValueError('changed source operator, controls, fee or failure')
            for name in archive.files:
                archive[name]
        saved[token]=dict(kind=kind,key=meta['key'],failed=failed)
    if set(saved)!={p.stem for p in (body/'units').glob('*.npz')}:
        raise ValueError('original paid directory differs from its complete fee rows')
    for desc in ck['finished'].values():
        if full_file(body/desc['rim_file'])['sha256']!=desc['rim_file_sha256']:
            raise ValueError('changed saved periodic R907 boundary observation')
    put(work/'member-sha256.json',inventory);put(work/'original-unit-index.json',saved)
    put(work/'received.json',dict(source=pins,transport=transport,identity=ident,
        original_fee_count=len(fees),original_scientific_ns=end['whole_scientific_ns'],
        original_exact_frontier=end['current_named_operand'],old_scientific_evaluations=0))
    (work/'actual-original-request.json').write_bytes(original)
    work.rename(folder)


class MaterialDonor:
    def __init__(self,folder):
        self.folder=folder
        self.received=json.loads((folder/'received.json').read_bytes())
        self.index=json.loads((folder/'original-unit-index.json').read_bytes())

    def table(self,book,material,bins,compute):
        key=[material,bins]
        token=sha(raw([self.received['identity'],KIND,key]))
        row=self.index.get(token)
        if row is None:
            return book.unit('R908_previously_unpaid_exact_R907_material_table',
                             [self.received['identity'],token,key],compute),False
        if row['failed']:raise ValueError(row['failed'])
        with np.load(self.folder/'state'/'units'/(token+'.npz'),allow_pickle=False) as archive:
            meta=json.loads(archive['meta'].tobytes())
            if meta['id']!=token or meta['key']!=key or meta['kind']!=KIND:raise ValueError('wrong prior material')
            return unpack(meta['value'],archive),True


if __name__=='__main__':
    require(os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower() and os.environ.get('GITHUB_ACTIONS')=='true',
            'official allocation required')
    p=argparse.ArgumentParser()
    for key in ('provider','request','endpoint','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();receive_r907(a.provider,a.request,a.endpoint,a.out)

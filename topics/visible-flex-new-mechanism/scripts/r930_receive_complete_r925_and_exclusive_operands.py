"""Receive the whole natural R925 result and reuse only byte-identified R925 geometric operands."""
import argparse,hashlib,io,json,os,zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,pack,put,raw,sha,unpack
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT
from r925_receive_real_complete_r912_search_for_new_spatial_bridge import get,unique

PURE={'R925_full_physical_source_six_at_exact_quadrature_labels',
      'R925_clamped_cartesian_six_variation_without_material_substitution'}
ERROR=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def received(req):
    sc=req['scope'];pins=sc['r925_complete'];parent=Path(sc['r925_work_order'])
    if sha(parent.read_bytes())!=req['source_sha256'][str(parent)]:
        raise ValueError('wrong whole R925 request')
    old=json.loads(parent.read_bytes());conf=Path(old['common_parameters']['config'])
    if sha(conf.read_bytes())!=old['source_sha256'][str(conf)]:raise ValueError('wrong R925 config')
    expected=sha(raw([IDENT,json.loads(conf.read_bytes()),old['source_sha256'],old['scope']['r912_complete']]))
    if expected!=pins['identity'] or old['scope']['r912_complete']!=sc['r912_complete']:
        raise ValueError('original scientific identity or R912 ancestry differs')
    root=Path('r930-complete-state/originals');root.mkdir(parents=True,exist_ok=True)
    path=root/'r925.zip';get(path,pins,req['repository'])
    with zipfile.ZipFile(path) as z:
        members=z.namelist()
        if len(set(members))!=len(members):raise ValueError('duplicate parent ZIP member')
        finalname=unique(members,'final.json');pref=finalname[:-len('final.json')]
        full=json.loads(z.read(finalname));st=full['current']
        original=z.read(pref+'cost.jsonl');ledger=[json.loads(v) for v in original.splitlines()]
        fees={row[0]:row for row in ledger}
        index={s[len(pref+'units/'):-4] for s in members if s.startswith(pref+'units/') and s.endswith('.npz')}
        if (full['identity']!=expected or json.loads(z.read(pref+'checkpoint.json'))!=st or
            len(st['q'])!=len(st['labels']) or len(set(map(tuple,st['labels'])))!=len(st['q']) or
            len(ledger)!=len(fees) or set(fees)!=index or len(fees)!=pins['new_units'] or
            sum(row[2] for row in ledger)!=pins['exclusive_ns'] or
            full['new_units']!=len(fees) or full['exclusive_scientific_ns']!=pins['exclusive_ns']):
            raise ValueError('different original full state, columns, unit inventory or costs')
        compact=dict(full);compact['current']={k:v for k,v in st.items()
            if k not in ('operators','trials','seed_observations','accepted')}
        compact['accepted_count']=len(st['accepted'])
        native=Path(pins['native_path']);literal=native.read_bytes()
        if (literal not in (raw(compact),raw(compact)+b'\n') or
            sha(literal)!=req['source_sha256'][str(native)]):
            raise ValueError('official R925 terminal and ancestor checkpoint disagree')
        earlier=sc['r912_complete'];digest=hashlib.sha256();nbytes=0
        with z.open(pref+'originals/r912.zip') as ancestor:
            for chunk in iter(lambda:ancestor.read(4<<20),b''):
                digest.update(chunk);nbytes+=len(chunk)
        receipt=json.loads(z.read(pref+'originals/r912-receipt.json'))
        if (receipt['pins']!=earlier or digest.hexdigest()!=earlier['sha256'] or nbytes!=earlier['size'] or
            sha(z.read(pref+'originals/r912-cost.jsonl'))!=receipt['original_ledger_sha256'] or full['parent']!=earlier):
            raise ValueError('incomplete real nested R912/R896/R892 archive or ledger')
        pure=0
        for token,fee in fees.items():
            member=z.read(pref+'units/'+token+'.npz')
            with np.load(io.BytesIO(member),allow_pickle=False) as f:
                m=json.loads(f['meta'].tobytes())
                if (m['identity']!=expected or m['id']!=token or sha(raw([expected,m['kind'],m['key']]))!=token or
                    [token,m['kind'],m['scientific_ns'],m.get('failure')]!=fee):
                    raise ValueError('different original unit semantic identity or charge')
                pure+=int(m['kind'] in PURE)
        (root/'r925-cost.jsonl').write_bytes(original)
        put(root/'r925-final.json',full)
        put(root/'r925-receipt.json',dict(pins=pins,certified_archive_hash=pins['sha256'],prefix=pref,
                original_ledger_sha256=sha(original),original_units=len(fees),original_exclusive_ns=pins['exclusive_ns'],
                predecessor_receipt=receipt,original_frozen=st['frozen'],original_accepted=len(st['accepted']),
                original_next=full['exact_next_operand'],original_failure=full['checked_error'],
                pure_readable_units=pure,original_q=st['q'],original_labels=st['labels'],recomputed_ancestor_units=0))


class Ledger(Book):
    def __init__(self,root,identity,seconds,receipt):
        super().__init__(root,identity,seconds)
        self.stack=[];self.borrowed=0;self.partial_ns=0
        self.pins=receipt['pins'];self.prefix=receipt['prefix']
        self.archive=zipfile.ZipFile(root/'originals/r925.zip')
        self.members=set(self.archive.namelist())

    def close(self):self.archive.close()

    def unit(self,kind,key,call):
        start=monotonic_ns()
        try:
            return self._read(kind,key,call)
        finally:
            # The caller's scientific clock excludes all child execution, including
            # physical archive I/O, cache hits, recoverable failures and budget stops.
            if self.stack:self.stack[-1]+=monotonic_ns()-start

    def _read(self,kind,key,call):
        start=monotonic_ns();token=sha(raw([self.identity,kind,key]));path=self.units/(token+'.npz')
        if path.exists():
            return super().unit(kind,key,call)
        if kind in PURE:
            orig=sha(raw([self.pins['identity'],kind,key]))
            member=self.prefix+'units/'+orig+'.npz'
            if member in self.members:
                with np.load(io.BytesIO(self.archive.read(member)),allow_pickle=False) as f:
                    m=json.loads(f['meta'].tobytes())
                    if m['id']!=orig or m['kind']!=kind or raw(m['key'])!=raw(key):
                        raise ValueError('different ancestor operand')
                    failed=m.get('failure');value=None if failed else unpack(m['value'],f)
                self.borrowed+=1;self.io+=monotonic_ns()-start
                if failed:raise ValueError(failed)
                return value
        self.next=[kind,key]
        if monotonic_ns()>=self.end:raise Pause
        timer=monotonic_ns();self.stack.append(0);err=None
        try:
            try:value=call()
            except ERROR as exc:err=type(exc).__name__+': '+str(exc);value=None
        except Pause:
            partial=max(0,monotonic_ns()-timer-self.stack[-1]);self.partial_ns+=partial
            with (self.root/'partial-cost.jsonl').open('ab') as fp:fp.write(raw([token,kind,key,partial])+b'\n')
            raise
        finally:
            sub=self.stack.pop()
        elapsed=max(0,monotonic_ns()-timer-sub)
        self.ns+=elapsed;self.new+=1;stamp=monotonic_ns()
        arrays={};meta=dict(identity=self.identity,id=token,kind=kind,key=key,scientific_ns=elapsed)
        if err:meta['failure']=err
        else:meta['value']=pack(value,arrays)
        arrays['meta']=np.frombuffer(raw(meta),dtype='u1')
        tmp=path.with_suffix('.partial')
        with tmp.open('wb') as fp:np.savez_compressed(fp,**arrays)
        os.replace(tmp,path)
        with self.fees.open('ab') as fp:fp.write(raw([token,kind,elapsed,err])+b'\n')
        self.io+=monotonic_ns()-stamp;self.next=None
        if err:raise ValueError(err)
        return value


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--request',type=Path,required=True)
    received(json.loads(parser.parse_args().request.read_bytes()))

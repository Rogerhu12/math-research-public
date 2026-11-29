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
    root=Path('r932-complete-state/originals');root.mkdir(parents=True,exist_ok=True)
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
        if (literal!=raw(compact)+b'\n' or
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
            with zipfile.ZipFile(io.BytesIO(member)) as inner:
                if inner.testzip() is not None:raise ValueError('invalid original inner NPZ payload')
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
            except Pause:raise
            except Exception as exc:err=type(exc).__name__+': '+str(exc);value=None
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



def receive_certificate(req):
    scope=req['scope'];pins=scope['r932_source_certificate']
    root=Path('r932-complete-state/originals')
    path=root/'r932-original-exact-certificate.zip'
    get(path,pins,req['repository'])
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(set(names))!=len(names) or z.testzip() is not None:raise ValueError('invalid exact certificate archive')
        end=unique(names,'final.json');base=end[:-len('final.json')]
        donor=Path(scope['r932_certificate_request'])
        order_bytes=donor.read_bytes()
        order=json.loads(order_bytes);parameters=Path(order['common_parameters']['config'])
        if (sha(order_bytes)!=req['source_sha256'][str(donor)] or
            order_bytes!=z.read(base+'actual-request.json') or
            sha(parameters.read_bytes())!=order['source_sha256'][str(parameters)] or
            json.loads(parameters.read_bytes())!=json.loads(z.read(base+'parameters.json')) or
            sha(raw([json.loads(parameters.read_bytes()),order['source_sha256']]))!=pins['identity']):
            raise ValueError('different original twelve-input request, parameter table or identity')
        native=z.read(end);state=json.loads(native)
        expected=Path(pins['native_path']).read_bytes()
        if (expected!=native or sha(expected)!=req['source_sha256'][pins['native_path']] or
            state['identity']!=pins['identity'] or state['ordered_pairs']!=676 or
            state['complete'] is not True or state.get('error') or state['full_common_metric_established']):
            raise ValueError('different actual R932 source certificate')
        table=z.read(base+'all-ordered-slice-bounds.json')
        result=z.read(base+'all-exact-geometry-and-inertia.json')
        if state['table_sha256']!=sha(table) or state['result_sha256']!=sha(result):
            raise ValueError('wrong original slice or inertia certificate')
        result=json.loads(result)
        if json.loads(table)!=result['reference']['slice_bounds']:
            raise ValueError('changed original geometric operand')
        cost=z.read(base+'cost.jsonl');events=[json.loads(v) for v in cost.splitlines()]
        if len(events)!=1 or len(events)!=state['new_units'] or events[0][2]!=state['exclusive_scientific_ns'] or events[0][3]:
            raise ValueError('different exact source charge')
        with np.load(io.BytesIO(z.read(base+'units/'+events[0][0]+'.npz')),allow_pickle=False) as npz:
            meta=json.loads(npz['meta'].tobytes())
            if (meta['identity']!=state['identity'] or meta['scientific_ns']!=events[0][2] or
                meta['value']!=result or sha(raw([meta['identity'],meta['kind'],meta['key']]))!=events[0][0]):
                raise ValueError('different native exact source unit')
        (root/'r932-source-cost.jsonl').write_bytes(cost)
        (root/'r932-source-terminal.json').write_bytes(native)
        put(root/'r932-source-certificate-receipt.json',dict(pins=pins,selected=state['selected'],
            original_input=state['identity'],read_original_count=len(events),old_science_repeated=0))


class MaterialBook(Ledger):
    def retained(self,kind,key):
        started=monotonic_ns()
        try:
            old_id=self.pins['identity'];token=sha(raw([old_id,kind,key]))
            name=self.prefix+'units/'+token+'.npz'
            if name not in self.members:raise ValueError('missing original R925 semantic key '+str(key))
            with np.load(io.BytesIO(self.archive.read(name)),allow_pickle=False) as f:
                meta=json.loads(f['meta'].tobytes())
                if meta['id']!=token or meta['identity']!=old_id or meta['kind']!=kind or raw(meta['key'])!=raw(key):
                    raise ValueError('different paid R925 native identity')
                if meta.get('failure'):raise ValueError(meta['failure'])
                self.borrowed+=1
                return unpack(meta['value'],f)
        finally:
            ns=monotonic_ns()-started;self.io+=ns
            if self.stack:self.stack[-1]+=ns

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--request',type=Path,required=True)
    req=json.loads(parser.parse_args().request.read_bytes())
    received(req)
    receive_certificate(req)

"""Read exact original R861 and R864 operands from their separate, retained native ledgers."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,plain,rebuild,sha


class Original:
    def __init__(self,root,case):
        self.root=Path(root);self.bin=self.root/'units';self.case=case
        history=next((self.root/'previous-natural').iterdir())
        self.provider=json.loads((history/'original-provider.json').read_bytes())
        cp=json.loads((self.root/'checkpoint.json').read_bytes())
        self.identity=self.provider['identity'];self.q=np.asarray(cp['q'],dtype='<f8')
        self.saved={};self.failed={};self.factors={};self.used=set()
        if self.identity!=cp['identity'] or self.provider['current']!=aid(self.q) or len(self.q)!=346:
            raise ValueError('different restored geometry checkpoint')
        with (self.root/'cost.jsonl').open('rb') as records:
            for line in records:
                row=json.loads(line)
                if row['event']=='failed':self.failed[row['file']]=row
                if row['event']!='saved':continue
                name=row['file'];self.saved[name]=row
                if row['kind']=='R864_one_complete_physical_stiffness_and_three_actual_solutions':
                    prefix=plain(row['key'][:-1])
                    if prefix in self.factors:raise ValueError('ambiguous stiffness at the same measured shape and grid')
                    self.factors[prefix]=row['key']
        if len(self.saved)!=self.provider['native_units']:raise ValueError('incomplete scientific donor ledger')
        self.hashes=json.loads((history/'all-original-file-hashes.json').read_bytes())

    def fetch(self,kind,key):
        name=kind+'-'+sha(plain([self.identity,kind,key]).encode())+'.npz'
        row=self.saved.get(name)
        if row is None:
            if name in self.failed:raise ValueError('retained original domain failure: '+self.failed[name]['error'])
            return None
        if row['kind']!=kind or plain(row['key'])!=plain(key):raise ValueError('different original unit label')
        expected=self.hashes[self.provider['native_root']+'units/'+name]
        path=self.bin/name
        with path.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=expected['sha256']:
                raise ValueError('changed previously verified geometry operand '+name)
        with np.load(path,allow_pickle=False) as data:
            m=json.loads(data['meta'].tobytes())
            if (m['id'],m['kind'],plain(m['key']))!=(self.identity,kind,plain(key)):
                raise ValueError('different physical source namespace')
            self.used.add(name)
            return rebuild(m['data'],data)


class GeometryBook:
    def __init__(self,fresh,originals,older):
        self.fresh=fresh;self.originals=originals;self.older=older
        self.material_points={};self.reads=Counter()

    def unit(self,kind,key,make):
        # Only raw spatial operands and original geometry use a previous namespace.
        # The old angular chart inverse, all old target observations and spectra are excluded.
        if kind.startswith('R859_') or kind=='R864_cartesian_metric_source_and_true_spatial_directions':
            for donor in self.originals:
                v=donor.fetch(kind,key)
                if v is not None:
                    self.reads[donor.case]+=1
                    return v
            if kind.startswith('R859_'):
                v=self.older.get(kind,key)
                if v is not None:return v
        return self.fresh.unit(kind,key,make)

    def __getattr__(self,name):return getattr(self.fresh,name)

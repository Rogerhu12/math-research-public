"""Use immutable, paid R775 fields, scalar columns and original material rows at the same coordinates."""
import hashlib
import io
import json
from pathlib import Path
import shutil
import zipfile

import numpy as np

import r732_disk_solver as engine
import r775_two_metric_solver as original
import r779_same_nested_position as position


SAME=frozenset(('r775_fixed_representation_knots','r775_actual_evaluation_labels','r775_fixed_physical_material',
    'r775_actual_prescribed_reference_and_speed_gap','r775_same_radial_primitive_derivatives',
    'r775_same_angular_primitive_derivatives'))


class Donor:
    def __init__(self,archive,spec,root,level):
        self.root=Path(root)
        self.spec=json.loads(Path(spec).read_bytes())
        self.identity=self.spec['input_identity']
        if Path(archive).stat().st_size!=self.spec['artifact_bytes'] or original.hash_file(archive)!=self.spec['artifact_sha256']:
            raise ValueError('different original R775 full archive')
        self.z=zipfile.ZipFile(archive);self.names=set(self.z.namelist())
        if len(self.names)!=len(self.z.infolist()):
            raise ValueError('duplicate original R775 object')
        ident=json.loads(self.z.read('input-identity.json'))
        term=self.z.read('terminal.json')
        self.state=json.loads(self.z.read('continuation.json'))
        self.term=json.loads(term)
        want=set(engine.FILES)|set(original.BASE)|set(original.NEW)
        if (engine.digest(engine.plain(ident).encode())!=self.identity or set(ident['sha256'])!=want
                or any(original.hash_file(Path(__file__).parent/n)!=d for n,d in ident['sha256'].items())
                or hashlib.sha256(term).hexdigest()!=self.spec['expected_artifact_terminal_sha256']
                or self.term['input_identity']!=self.identity or self.term['run']!=str(self.spec['run_id'])+'-1'
                or ident['settings']['level']!=level or ident['phases']!=list(original.PHASES)
                or ident['settings']['material_receipt_sha256']!=original.hash_file(self.root/'original-material'/'material-receipt.json')):
            raise ValueError('incompatible original R775 source, settings, schedule, physical data or terminal')
        self.inputs=ident
        self.loaded=set()

    def member(self,kind,key):
        name='paid/'+kind+'-'+engine.digest(engine.plain([self.identity,kind,key]).encode())+'.npz'
        return name if name in self.names else None

    def get(self,kind,key):
        name=self.member(kind,key)
        if name is None:
            raise ValueError('missing original R775 paid member '+kind)
        b=self.z.read(name)
        with np.load(io.BytesIO(b),allow_pickle=False) as rec:
            hdr=json.loads(rec['meta'].tobytes())
            if hdr['semantic']!=json.loads(engine.plain([self.identity,kind,key])):
                raise ValueError('different original R775 semantic key')
            val=engine.Pack.decode(hdr['tree'],rec)
        if name not in self.loaded:
            with (self.root/'r779-original-objects.jsonl').open('a') as f:
                f.write(engine.plain(dict(member=name,sha256=engine.digest(b),original_input=self.identity))+'\n')
            self.loaded.add(name)
        return val

    def compatible(self,kind,key):
        return kind in SAME and self.member(kind,key) is not None

    def matrix(self,key,oldn,m,left,right):
        k=key+[m,oldn,6,left,right]
        if self.member('r775_true_column_batch',k) is None:
            return None
        info=self.get('r775_true_column_batch',k)
        name=info['file']
        if name not in self.names or not name.startswith('jacobians/') or Path(name).name!=name[10:]:
            raise ValueError('invalid R775 column-member path')
        path=self.root.parent/'r779-original-column-cache'/info['sha256']
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            tmp=path.with_suffix('.part')
            with self.z.open(name) as src,tmp.open('wb') as out:
                shutil.copyfileobj(src,out,length=2**20)
            if tmp.stat().st_size!=info['size'] or original.hash_file(tmp)!=info['sha256']:
                raise ValueError('original R775 matrix bytes changed')
            tmp.replace(path)
        value=np.load(path,mmap_mode='r',allow_pickle=False)
        if value.shape!=(m,right-left):
            raise ValueError('different complete original column batch')
        return value

    def warm(self,phase,deg):
        records=list(self.state['records'])
        now=self.state.get('current')
        if now and self.state.get('q') is not None:
            current=np.asarray(self.state['q'])
            if engine.array_id(current)==now['q']:
                records.append({**now,'q_values':current.tolist()})
        for r in reversed(records):
            if r['phase']!=phase or r['degree']>deg or 'q_values' not in r:
                continue
            q=np.asarray(r['q_values'],float)
            if engine.array_id(q)!=r['q']:
                raise ValueError('different original R775 warm controls')
            if deg==5 and len(q)==216:q=np.r_[q,np.zeros(864)]
            return np.insert(q,position.FIRST,[0.,0.])
        return None

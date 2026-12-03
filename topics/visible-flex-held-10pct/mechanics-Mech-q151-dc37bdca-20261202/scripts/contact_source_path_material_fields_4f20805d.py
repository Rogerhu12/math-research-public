"""Store exact material energy and gradient for accepted fields of one signed shell model and quadrature."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_history_4f20805d import History,encoded,put,recover as recover_history
from contact_source_predict_correct_4f20805d import ShellRule


class RecordedMaterialRule(ShellRule):
    def attach(self,history):
        self.history=history
        self.persisted_reads=0

    def __call__(self,x):
        key=raw(x)
        bank=getattr(self,'history',None)
        if bank is not None and key not in self.values:
            slot=bank.doc.get('same_field_material',{}).get(self.name,{}).get(key)
            if slot:
                with np.load(BytesIO(bank.bytes(slot)),allow_pickle=False) as data:
                    head=json.loads(data['metadata'].item());g=data['gradient'].copy()
                check(head['rule']==self.name and head['model']==bank.model and head['x_sha256']==key
                      and head['gradient_sha256']==raw(g) and head['shape']==list(x.shape),
                      'Registered material value differs from this field, model or quadrature')
                self.bind_signed(x,head['energy_N_mm'],g,head['details'])
                self.persisted_reads+=1
        return super().__call__(x)

    def remember_current(self,x):
        """Persist already evaluated data only. Loading contact terms are recomputed under their current controls."""
        key=raw(x)
        if key not in self.values:return
        bank=self.history
        slots=bank.doc.setdefault('same_field_material',{}).setdefault(self.name,{})
        if key in slots:return
        u,g,details=self.values[key]
        check(g.shape==x.shape and np.isfinite(g).all() and np.isfinite(u),'Invalid computed material contribution')
        header=dict(model=bank.model,rule=self.name,x_sha256=key,shape=list(x.shape),
                    energy_N_mm=float(u),gradient_sha256=raw(g),details=details)
        buf=BytesIO()
        np.savez_compressed(buf,gradient=g,metadata=np.asarray(encoded(header).decode('utf-8')))
        slots[key]=bank.obj(buf.getvalue(),'.npz')


class MaterialHistory(History):
    def attach(self,rules):
        self.material_rules=rules
        for rule in rules:rule.attach(self)

    def finish(self,i,name,x,d,entry):
        obs=entry['actual']
        if obs['proper_pose'] and obs['constraint_residual']<1.e-7 and obs['projected_inf']<=2.e-5:
            for rule in self.material_rules:rule.remember_current(x)
        # The bank and its accepted state share a single atomic pointer.
        super().finish(i,name,x,d,entry)


def recover(out,grid,artifact,zipsha,pointer_sha):
    recover_history(out,grid,artifact,zipsha,pointer_sha)
    pointer=(out/'source_path_progress.json').read_bytes()
    check(sha256(pointer).hexdigest()==pointer_sha,'Different recovered material pointer')
    slots=json.loads(pointer).get('same_field_material',{})
    members={member for table in slots.values() for member in table.values()}
    if not members:return
    with ZipFile(grid/'source-path-restart'/(str(artifact)+'.zip')) as archive:
        for member in members:
            stem=member.removesuffix('.npz')
            check(len(stem)==64 and all(c in '0123456789abcdef' for c in stem)
                  and member==stem+'.npz' and Path(member).name==member,'Invalid saved material member')
            data=archive.read('path_objects/'+member)
            check(sha256(data).hexdigest()==stem,'Changed material object in the signed partial archive')
            put(out/'path_objects'/member,data)

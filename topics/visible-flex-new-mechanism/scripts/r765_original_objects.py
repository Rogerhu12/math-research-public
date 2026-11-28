"""Consume exact objects from a naturally finished 31-source R760 occurrence-aware allocation."""
import json
from pathlib import Path
import platform
import time
import zipfile

import numpy as np
import scipy
import r760_original_annulus as prior

RECOVERED='9f3f7d1a434e6e48878bb6e87983d04513229409f409824b0a626cab37ce593f'
HERE=Path(__file__).resolve().parent

EXACT=frozenset(('native_nodes','native_frame','r760_actual_full_terminal_moments',
    'r760_meridian_phase_parameter','r760_three_period_label_batch','r750_actual_release_probe',
    'r750_ray_rule','r750_true_ray_kernel','r760_relative_value','r760_relative_J',
    'r760_full_native_seed_jets','r760_independent_true_seed_period','r760_curl_rows',
    'r760_all_periods','r760_signed_seed_period_check','nine_angular_derivatives',
    'r750_complete_curl_csr','full_sparse_jacobian'))


class Ancestor(prior.Parent):
    def __init__(self,engine,receipt,archive):
        self.engine=engine;self.spec=json.loads(Path(receipt).read_text());s=self.spec
        self.bytes_sha={};self.remote=None;self.prefix=''
        if (s['input_identity']!=RECOVERED or not str(s['run_id']).isdigit() or
                not str(s['job_id']).isdigit() or not str(s['artifact_id']).isdigit()
                or not s.get('naturally_completed_at') or len(s['head_sha'])!=40):
            raise ValueError('R765 requires a naturally finished, explicitly identified occurrence-aware R760 job')
        if Path(archive).stat().st_size!=s['artifact_bytes'] or prior.stream_digest(archive)!=s['artifact_sha256']:
            raise ValueError('mismatched complete R760 ancestor archive')
        self.zip=zipfile.ZipFile(archive);self.names=set(self.zip.namelist())
        if len(self.names)!=s['member_count'] or len(self.names)!=len(self.zip.infolist()):
            raise ValueError('ambiguous R760 ancestor object paths')
        self.meta=self.document('input-identity.json',s['selected_documents']['input-identity']['sha256'])
        self.ident=engine.digest(engine.plain(self.meta).encode())
        if self.ident!=RECOVERED or len(self.meta['sha256'])!=31:
            raise ValueError('different R760 equations, recovered Gauss transfer or original instruments')
        for name,digest in self.meta['sha256'].items():
            if Path(name).name!=name or prior.stream_digest(HERE/name)!=digest:
                raise ValueError('changed original R760 source '+name)
        if (self.meta['python'],self.meta['numpy'],self.meta['scipy'])!=(platform.python_version(),np.__version__,scipy.__version__):
            raise ValueError('restore the R760 original scientific versions')
        self.level=int(self.meta['settings']['level'])
        self.terminal=self.document('terminal.json',s['terminal_sha256'])
        self.state=self.document('continuation.json',s['continuation_sha256'])
        self.source_id=self.document('source-identity.json',s['source_identity_sha256'])
        self.records=self.state['records']
        if (self.terminal['input_identity']!=RECOVERED or self.terminal['run'].split('-')[0]!=str(s['run_id'])
                or self.terminal['finished_phase_records']!=len(self.records)):
            raise ValueError('different R760 terminal and paired trajectories')
        self.angle_batches={}
        self.householders={}
        with self.zip.open('cost.jsonl') as cost:
            for line in cost:
                item=json.loads(line)
                if item['event']!='saved':continue
                kind,key=item['kind'],item['key']
                if kind=='r760_three_period_label_batch':
                    for x in key[1]:self.angle_batches[key[0],float(x)]=key
                if kind in ('tsqr_leaf','tsqr_merge','r754_transported_householder'):
                    if len(key)<6:raise ValueError('incomplete previous Householder interval label')
                    self.householders.setdefault(engine.plain(key[:4]),[]).append((kind,key[4:]))

    def warm(self,phase):
        values=[(row['degree'],row['q_values'],row['q']) for row in self.records if row['phase']==phase]
        current=self.state.get('current',{})
        if current.get('phase')==phase:values.append((current['degree'],self.state['current_q'],current['q']))
        if not values:return None
        import r760_angular_shoulders as physical
        deg,qs,key=values[-1];q=np.asarray(qs,float)
        if self.engine.array_id(q)!=key or len(q)!=3*len(physical.tags(deg)):
            raise ValueError('original R760 paired control dimensions or bytes differ')
        return deg,q


def bound_paid(engine,original,spec,source):
    class Inherited(original):
        def __init__(self,directory,seconds,settings):
            at=time.monotonic();self.r760=Ancestor(engine,spec,source)
            old_settings=self.r760.meta['settings']
            if any(old_settings[k]!=settings.get(k) for k in ('level','R750_parent')):
                raise ValueError('different R750 donor, original native level or R760 iteration schedule')
            super().__init__(directory,seconds,{**settings,'paired_R760_donor':self.r760.spec})
            interval=self.start-at;self.start=at;self.end-=interval;self.deadline-=interval;self.io+=interval
            engine.write_json(self.root/'r765-source-ancestor.json',dict(parent=self.r760.spec,
                original_input=self.r760.ident,original_terminal=self.r760.terminal,
                numerical_physics='R765 shares material, parent R760 rotations and complete relative endpoint rows'))

        def filename(self,kind,key):
            native=super().filename(kind,key)
            if native.is_file() or kind not in EXACT or not self.r760.has(kind,key):return native
            # A real stored member. Its data are decoded and verified by get(),
            # while the inherited callers only test is_file()/exists() here.
            return zipfile.Path(self.r760.zip,at=self.r760.key(kind,key)[0])

        def import_r760(self,kind,key):
            begin=time.monotonic();value=self.r760.receipt(kind,key);elapsed=time.monotonic()-begin
            self.io+=elapsed
            if getattr(self,'current',None) is not None and hasattr(self,'import_time'):self.import_time+=elapsed
            self.now['borrowed_actual_R760_'+kind]+=1;name=self.r760.key(kind,key)[0]
            self.append('r765-R760-member-imports.jsonl',dict(kind=kind,key=key,member=name,source=self.r760.ident,
                        sha256=self.r760.bytes_sha[name],archive_seconds=elapsed))
            return value

        def get(self,kind,key,fn):
            if kind in EXACT and not super().filename(kind,key).is_file() and self.r760.has(kind,key):
                return self.import_r760(kind,key)
            return super().get(kind,key,fn)
    return Inherited

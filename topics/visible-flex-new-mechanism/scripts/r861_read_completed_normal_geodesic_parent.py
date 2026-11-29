"""Original R859 paid-state transport and a read-through book for identical scientific operands."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import zipfile

from completed_artifact_prefetch_20261128 import receive,require
from r858_receive_the_completed_Enneper_compact import safe,digest


def extract(req):
    pin=req['scope']['completed_r859_artifact']
    dest=Path('completed-r859-for-normal-geodesics')
    tmp=dest.with_name(dest.name+'.receiving')
    require(not dest.exists() and not tmp.exists(),'ambiguous R859 donor directory')
    tmp.mkdir();archive=tmp/'original.zip';transfer=receive(pin,archive)
    with zipfile.ZipFile(archive) as z:
        names={safe(u):u for u in z.infolist()}
        require(len(names)==len(z.infolist()),'duplicate R859 ZIP member')
        ledgers=[n for n in names if n=='cost.jsonl' or n.endswith('/cost.jsonl')]
        require(len(ledgers)==1,'one original R859 ledger required')
        prefix=ledgers[0][:-len('cost.jsonl')]
        documents={}
        for name in ('cost.jsonl','input-identity.json','checkpoint.json','partial-readout.json','final.json',
                     'verified-python-source-bindings.json'):
            if prefix+name not in names:continue
            data=z.read(prefix+name);(tmp/name).write_bytes(data)
            documents[name]=dict(bytes=len(data),sha256=digest(data))
        require({'cost.jsonl','input-identity.json','checkpoint.json'}<=documents.keys(),'incomplete paid R859 input')
        rows=[json.loads(row) for row in (tmp/'cost.jsonl').read_bytes().splitlines()]
        selected={};events=Counter();seconds=Counter()
        included=('R859_exact_positive_seven_interval_slope_controls',
                  'R859_numerical_image_of_all_exact_shared_source_jets',
                  'R859_missing_structural_target_constants','R859_missing_donor_endpoint_mode',
                  'R859_individual_physical_penalty_derivatives','R859_directed_concave_full_static_bend_mass',
                  'R859_exact_repair_of_one_true_stationary_ball_in_native_columns',
                  'R859_shared_exact_axial_parent_and_terminal_rounding',
                  'R859_primary_continuum_metric_at_real_material_labels',
                  'R859_raw_closed_world_at_one_complete_ring',
                  'R859_static_marked_cap_and_core_with_initial_active_vertices',
                  'R859_changed_shoulder_on_identical_closed_shell','R859_closed_shell_pair_block',
                  'R859_analytical_relative_phase_mixed_balls_at_radial_nodes',
                  'R859_current_full_shell_gates_and_physical_labels','R859_selected_physical_operands',
                  'R859_all_selected_extrinsic_values','R859_selected_raw_geometric_shape_columns')
        for row in rows:
            event=row['event'];events[event]+=1
            if event in ('saved','failed'):seconds[event]+=row['seconds']
            if event!='saved':continue
            f=row['file'];member='units/'+f
            require(bool(f) and Path(f).name==f and chr(92) not in f and prefix+member in names,
                    'R859 ledger does not have its original physical file')
            if (row['kind'] not in included and not any(k in row['kind'] for k in
                       ('valley','bottom','bidirectional','ordered','extrinsic','normal','static_half'))):continue
            if member in selected:continue
            p=tmp/member;p.parent.mkdir(exist_ok=True)
            data=z.read(prefix+member);p.write_bytes(data)
            selected[member]=dict(kind=row['kind'],key=row['key'],bytes=len(data),sha256=digest(data))
    (tmp/'normal-geodesic-original-receipt.json').write_text(json.dumps(dict(
        archive=pin,transfer=transfer,documents=documents,selected=selected,all_events=dict(events),
        all_exclusive_seconds=dict(seconds),original_logs_requested=0,scientific_evaluations=0),
        sort_keys=True,allow_nan=False))
    archive.unlink();tmp.rename(dest)


def extract_r858(req):
    """Read the same small completed original once and retain the pointwise target tables too."""
    pin=req['scope']['completed_r858_artifact'];dest=Path('completed-r858-shared-Enneper-input')
    tmp=dest.with_name(dest.name+'.receiving');require(not tmp.exists() and not dest.exists(),'ambiguous R858 donor')
    tmp.mkdir();archive=tmp/'original.zip';transfer=receive(pin,archive)
    kinds={'R858_exact_shared_fourier_mode','R858_missing_structural_constants_of_original_frozen_g',
           'R858_every_original_knot_and_full_spatial_change_budget','R858_actual_positive_material_piece_and_integral',
           'R858_true_static_half_meridian_integral','R858_exact_primary_target_minus_all_retained_actual_source_metric_rows'}
    with zipfile.ZipFile(archive) as z:
        entries={safe(v):v for v in z.infolist()}
        require(len(entries)==len(z.infolist()),'duplicate completed R858 ZIP member')
        led=[n for n in entries if n=='cost.jsonl' or n.endswith('/cost.jsonl')]
        require(len(led)==1,'unique R858 ledger');prefix=led[0][:-len('cost.jsonl')]
        docs={};selected={}
        for n in ('cost.jsonl','input-identity.json','partial-readout.json','final.json','verified-python-source-bindings.json'):
            if prefix+n not in entries:continue
            data=z.read(prefix+n);(tmp/n).write_bytes(data);docs[n]=dict(bytes=len(data),sha256=digest(data))
        require({'cost.jsonl','input-identity.json'}<=docs.keys(),'missing R858 ledger/physics')
        rows=[json.loads(r) for r in (tmp/'cost.jsonl').read_bytes().splitlines()]
        for row in rows:
            if row['event']!='saved' or row['kind'] not in kinds:continue
            f=row['file'];member='units/'+f
            require(bool(f) and f==Path(f).name and chr(92) not in f and prefix+member in entries,'bad R858 original address')
            if member in selected:continue
            data=z.read(prefix+member);p=tmp/member;p.parent.mkdir(exist_ok=True);p.write_bytes(data)
            selected[member]=dict(kind=row['kind'],key=row['key'],bytes=len(data),sha256=digest(data))
    (tmp/'r859-administrative-receipt.json').write_text(json.dumps(dict(archive=pin,transport=transfer,
        documents=docs,donor_units=selected,complete_events=len(rows),scientific_evaluations=0,original_logs_requested=0),
        sort_keys=True,allow_nan=False))
    archive.unlink();tmp.rename(dest)


class Inherited:
    """Original keys are usable only on the exact R859 spatial/metric source and full node data."""
    def __init__(self,root,pin,original_q,expected,ancestor):
        import numpy as np
        from r851_native_paid_book import aid,plain,sha
        self.root=Path(root);self.receipt=json.loads((self.root/'normal-geodesic-original-receipt.json').read_bytes())
        if self.receipt['archive']!=pin:raise ValueError('changed R859 parent')
        for key,item in self.receipt['documents'].items():
            data=(self.root/key).read_bytes()
            if len(data)!=item['bytes'] or digest(data)!=item['sha256']:raise ValueError('changed original R859 document')
        old=json.loads((self.root/'input-identity.json').read_bytes());self.id=sha(plain(old).encode())
        if (old['bindings']!=expected or old['q']!=aid(original_q) or old['frozen']!=ancestor['frozen_g']):
            raise ValueError('different R859 science or frozen material')
        self.current=json.loads((self.root/'checkpoint.json').read_bytes())
        self.q=np.asarray(self.current['q'],dtype='<f8')
        if (self.current['identity']!=self.id or aid(self.q)!=self.current['q_identity'] or
            self.q.shape!=original_q.shape or not np.array_equal(self.q[-10:],original_q[-10:])):
            raise ValueError('inconsistent realized R859 checkpoint physics')
        self.by_key={(v['kind'],plain(v['key'])):(k,v) for k,v in self.receipt['selected'].items()}
        self.used=set()
        self.terminal={}
        for name in ('final.json','partial-readout.json'):
            if name in self.receipt['documents']:
                self.terminal=json.loads((self.root/name).read_bytes());break
        self.account=dict(archive=pin,identity=self.id,original_events=self.receipt['all_events'],
            original_new_seconds=self.receipt['all_exclusive_seconds'],original_q_identity=aid(self.q),
            original_files=self.receipt['documents'],original_checkpoint_next=self.current.get('next'),
            accepted=len(self.current.get('accepted',[])),original_cost_and_all_operator_files_retained=True)
    def get(self,kind,key):
        from r851_native_paid_book import plain,rebuild
        import numpy as np
        item=self.by_key.get((kind,plain(key)))
        if not item:return None
        name,meta=item;p=self.root/name
        from r858_book_and_completed_donor import digest_file
        if p.stat().st_size!=meta['bytes'] or digest_file(p)!=meta['sha256']:raise ValueError('changed original physical operand')
        with np.load(p,allow_pickle=False) as obj:
            m=json.loads(bytes(obj['meta']).decode())
            if (m['id'],m['kind'],plain(m['key']))!=(self.id,kind,plain(key)):
                raise ValueError('different R859 operand key')
            self.used.add(name)
            return rebuild(m['data'],obj)


class Overlay:
    def __init__(self,new,old):self.new=new;self.old=old;self.material_points={}
    def adopt_metric_points(self,source,world,original,q0):
        from fractions import Fraction
        from r851_native_paid_book import aid
        import numpy as np
        for record in source.transport['donor_units'].values():
            if record['kind']!='R858_exact_primary_target_minus_all_retained_actual_source_metric_rows':continue
            rows=source.get(record['kind'],record['key'])
            for r in rows:
                key=float(Fraction(int(r['t'][0]),int(r['t'][1]))).hex()
                self.material_points[key]=r['explicit_targets']['binary_source_lift']['enclosures']
        for level in original['levels']:
            native=np.unique(np.r_[0.,1.,world.knots,original['hard_strip'],1-original['hard_strip'],
                 [.025,.63,.74,.78,world.cut,.7870063867460947,.7884615384615384],
                 1-(1-world.cut)*.5**np.arange(0,original['source_tail_rings']+1)])
            if level.get('refine_clock_radial'):
                native=np.unique(np.r_[native,(native[1:]+native[:-1])/2])
            work=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,world.cut,np.linspace(0.,1.,level['work_r'])])
            fine=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,world.cut,
                                  (np.arange(level['validation_r'])+.31)/level['validation_r']])
            gt=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,world.cut,np.linspace(0.,1.,level['shell_r'])])
            times=np.unique(np.r_[native,work,fine,gt])
            content=self.old.get('R859_primary_continuum_metric_at_real_material_labels',[aid(q0[-10:]),aid(times)])
            if content is None:continue
            if content.shape!=(len(times),2,2):raise ValueError('incomplete saved R859 material rows')
            for v,row in zip(times,content,strict=True):self.material_points[float(v).hex()]=row
        return len(self.material_points)
    def unit(self,kind,key,fn):
        if kind.startswith('R859_'):
            value=self.old.get(kind,key)
            if value is not None:return value
        return self.new.unit(kind,key,fn)
    def __getattr__(self,name):return getattr(self.new,name)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--request',required=True,type=Path)
    args=parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true','natural donor receipt belongs on public Actions')
    req=json.loads(args.request.read_bytes());extract_r858(req);extract(req)

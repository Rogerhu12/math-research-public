"""Select three actual whole-family steps, then bound their complete initial diameter."""
import argparse
import json
import os
import numpy as np
from pathlib import Path
import threading
from importlib.util import module_from_spec,spec_from_file_location


def module(name):
    spec=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    value=module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


P=module('3f95_root_projective_direct_run')


class Run(P.Run):
    def publish(self,title,summary):
        print(json.dumps(dict(stage='r262-fitted-geometry-stage',title=title,summary=summary)),flush=True)

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        fields=self.directory/'fitted-native'
        fields.mkdir(exist_ok=True)
        exterior=fields/'actual16.npz'
        ref=fields/'actual-reference.json'
        def run(label,name,*argv):
            self.execute(label,[self.python,'-u',str(self.source/name),*map(str,argv)],report=False)
        run('actual-exterior-16','3f95_short_waist_cooriented_full_xyz.py','--spans',16,
            '--degree',13,'--steps',8,'--rad',33,'--angles',74,'--out',exterior)
        run('actual-r447-reference','3f95_root_r447_complete_family.py','--parent',exterior,'--reference-out',ref)
        run('actual-r447-six','3f95_root_r447_complete_family.py','--parent',exterior,'--fixture-reference',ref)
        factory=self.source/'3f95_root_r447_complete_family.py'
        out=fields/'discover12'
        candidate=out/'field.npz'
        solve='3f95_r262_corotating_registered.py'
        run('actual-discovery-12-three-step',solve,'--parent',exterior,'--reference',ref,
            '--family-factory',factory,'--family-inputs',exterior,ref,'--basis-rotation-rate',1,
            '--compact-edge','--normal-pose','--material-witness','triangle','--material-floor',.1846,
            '--material-headroom',.00003,'--diameter-search',3.6875,'--curvature-search',2.7118,
            '--discover-common-metric','--feasibility-restoration','--spans',12,'--modes',9,
            '--time-degree',2,'--radial',18,'--angles',97,'--phases',7,'--steps',3,'--out',out)
        events=[]
        for line in (self.directory/'actual-discovery-12-three-step.log').read_text().splitlines():
            try:record=json.loads(line)
            except ValueError:continue
            if record.get('stage') in ('accepted-complete-registered-family-spacetime-step',
                                       'accepted-complete-feasibility-restoration-step'):
                events.append(record)
        if not events or not candidate.is_file():raise ArithmeticError('no optimized complete candidate')
        print(json.dumps(dict(stage='actual-complete-position-selected',accepted=len(events),
                              field_archive=P.B.digest(candidate))),flush=True)
        self.clean_cache(out)
        args=['--factory',factory,'--exterior',exterior,'--reference',ref,'--candidate',candidate]
        frozen=module('3f95_r262_r447_candidate_diameter').load_field(factory,exterior,ref,candidate)
        cf=frozen.original.definition['full_c_sha256']
        prior=(P.B.digest(candidate)=='bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90'
            and cf=='6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b'
            and frozen.physical=='56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'
            and frozen.original.metric_id=='03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'
            and P.B.digest(ref)=='2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea')
        if prior:
            rank=dict(field=cf,discovery_archive=P.B.digest(candidate),native_physical=frozen.space.parent.physical,
                native_coefficient=frozen.space.parent.identity['outer'],native_archive=P.B.digest(exterior),
                frozen_metric=frozen.original.metric_id,initial_form_positive=True,all_six_charts=True,
                provenance='46607881990/142505202147, 8359e7fba3e033bd1a17a9ab8f88574d383152e5d8398fe233de27a08e0b7297')
            print(json.dumps(dict(stage='same-actual-ranked-position',rank=rank,diameter_upper='3.6685086914405443')),flush=True)
        else:
            run('actual-correlated-initial-diameter','3f95_r262_r447_candidate_diameter.py',*args,'--cap','3.67')
            run('actual-full-frozen-initial-rank','3f95_r262_frozen_waist_metric_rank.py',*args)
            rank=None
            for line in (self.directory/'actual-full-frozen-initial-rank.log').read_text().splitlines():
                try:row=json.loads(line)
                except ValueError:continue
                if isinstance(row,dict) and row.get('initial_form_positive'):rank=row
            if rank is None:raise ArithmeticError('missing alternate candidate rank')
        run('actual-six-label-material','3f95_r262_r447_candidate_material.py','--exterior',exterior,'--candidate',candidate)
        bound=fields/'rank.json';bound.write_text(json.dumps(rank))
        data=fields/'correction.json'
        with np.load(candidate,allow_pickle=False) as z:
            data.write_text(json.dumps(dict(archive=P.B.digest(candidate),spans=int(z['spans']),
                modes=int(z['modes']),time_degree=int(z['time_degree']),phase_end=float(z['phase_end']),
                rotation_rate=float(z['basis_rotation_rate']),root_outer=float(z['roots'][0]),
                coefficients=z['c'].ravel().tolist()),allow_nan=False))
        request=fields/'requests.json';packets=fields/'r452-native.jsonl'
        req=[dict(j=j,x=[v,v],n=1024,half=h,indices=[0,256,512]) for j,v in
             [(0,'12/25'),(1,'1/2'),(4,'1/2'),(5,'13/25')] for h in (0,1)]
        request.write_text(json.dumps(req))
        run('actual-native-three-step-boxes','3f95_r262_r452_active_native_six.py',
            '--exterior',exterior,'--requests',request,'--output',packets)
        self.execute('actual-bin128-predicates',['node',str(self.source/'3f95_r262_r447_candidate_local_predicates.cjs'),
            str(data),str(bound),str(packets)],report=False)
        run('actual-complete-normal-tube','3f95_r262_r447_candidate_normal_tube.py',
            *args,'--rad',1000,'--angles',192,'--time',4,'--arc',16000,'--levels',5)
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    opt=p.parse_args()
    job=Run(opt.source,opt.out)
    try:job.main()
    finally:job.stop.set()

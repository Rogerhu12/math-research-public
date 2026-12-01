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
        run('actual-full-phase-frozen-initial-comparison','3f95_r262_frozen_native_angular_oscillation.py',
            *args,'--rad',256,'--angles',192,'--arc',4096,'--norm-angles',256)
        prior=None
        # These two temporary runner inputs carry the physical controls. Their
        # identifiers and the resulting small conclusions are the only outputs.
        row=prior
        logfile=self.directory/'actual-full-phase-frozen-initial-comparison.log'
        for line in ([] if row is not None else logfile.read_text().splitlines()):
            try:
                item=json.loads(line)
            except ValueError:
                continue
            if isinstance(item,dict) and 'fixed_target_error_upper' in item:
                row=item
        if row is None:
            raise ArithmeticError('missing authenticated whole first form')
        bound=fields/'local-rank.json'
        bound.write_text(json.dumps(row['rank'],sort_keys=True))
        data=fields/'local-correction.json'
        with np.load(candidate,allow_pickle=False) as archive:
            controls=archive['c']
            data.write_text(json.dumps(dict(archive=row['rank']['discovery_archive'],
                spans=int(archive['spans']),modes=int(archive['modes']),time_degree=int(archive['time_degree']),
                phase_end=float(archive['phase_end']),rotation_rate=float(archive['basis_rotation_rate']),
                root_outer=float(archive['roots'][0]),coefficients=controls.ravel().tolist()),allow_nan=False))
        self.execute('actual-original-four-mark-persistence',
            ['node',str(self.source/'3f95_root_r447_mark_persistence.cjs'),str(data),str(bound)],
            report=False)
        run('actual-correlated-discovery-initial-diameter','3f95_r262_r447_candidate_diameter.py',
            *args,'--cap','3.67','--rad',1000,'--angles',192,'--arc',16000,'--levels',6)
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    opt=p.parse_args()
    job=Run(opt.source,opt.out)
    try:job.main()
    finally:job.stop.set()

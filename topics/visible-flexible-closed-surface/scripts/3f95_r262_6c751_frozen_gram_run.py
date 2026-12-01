"""Replay the source-bound R453 field and compare it with its frozen initial metric."""
import argparse
import json
import os
import sys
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
    def clone(self,repo,remote):
        if os.environ.get('R453_PROFILE_REEXEC')=='1':
            if not (repo/'.git').is_dir() or self.git(repo,'remote','get-url','origin').stdout.strip()!=remote:
                raise RuntimeError('different worktree in bounded replay')
            return
        super().clone(repo,remote)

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
        # A second hosted-CPU family produces a different genuine exterior in five seconds.
        # Reject it before spending several minutes solving for the three registered updates.
        native_archive=P.B.digest(exterior)
        print(json.dumps(dict(stage='R453-native-before-three-steps',archive=native_archive)),flush=True)
        if native_archive!='ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0':
            if os.environ.get('R453_PROFILE_REEXEC')=='1':
                raise ValueError('the selected environment did not reproduce its checked exterior')
            choice=module('3f95_r262_r447_replay_platform').choose(self.source,self.directory/'native-profiles')
            print(json.dumps(dict(stage='selected-source-bound-replay-environment',**choice)),flush=True)
            self.stop.set()
            env=dict(os.environ,R453_PROFILE_REEXEC='1',**choice['settings'])
            os.execve(sys.executable,[sys.executable,*sys.argv],env)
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
        frozen=module('3f95_r262_r447_candidate_diameter').load_field(factory,exterior,ref,candidate)
        cf=frozen.original.definition['full_c_sha256']
        prior=(P.B.digest(candidate)=='bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90'
            and cf=='6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b'
            and frozen.physical=='56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'
            and frozen.original.metric_id=='03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'
            and P.B.digest(ref)=='2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea')
        if not prior:
            raise ValueError('this comparison consumes only the certified complete R453 field')
        self.after_replay(fields,exterior,ref,factory,candidate,run)
        self.stop.set()

    def after_replay(self,fields,exterior,ref,factory,candidate,run):
        args=['--factory',factory,'--exterior',exterior,'--reference',ref,'--candidate',candidate]
        gram='3f95_r262_6c751_frozen_gram.py'
        run('actual-two-fixed-physical-tensors-fixture','3f95_r262_fixed_waist_gram_fixture.py',
            '--factory',factory,'--exterior',exterior,'--reference',ref,'--discovery',candidate,
            '--fixed',fields/'not-an-optimization-step.npz')
        run('actual-local-rank-space-time-frozen-gram',gram,*args,'--self-rank','--rad',256,'--nt',48,
            '--angles',288,'--arc',16000,'--levels',5,'--goal','.00465')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    opt=p.parse_args()
    job=Run(opt.source,opt.out)
    try:job.main()
    finally:job.stop.set()

"""Exercise the directed initial-form comparison on a real rebuilt R447 exterior."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
import threading

import importlib.util
import numpy as np


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def test_candidate(source,exterior,reference,candidate):
    driver=module('3f95_root_registered_family_spacetime')
    C=driver.module('3f95_root_complete_spacetime_curvature_contacts')
    factory=source/'3f95_root_r447_complete_family.py'
    native=driver.load(factory).load_family(exterior,reference)
    driver.install(C.R,reference,exterior,factory,[exterior,reference],native)
    sliced=SimpleNamespace(Grid=object)
    module('3f95_r262_corotating_spacetime').install(C,SimpleNamespace(CompleteNormal=object),sliced)
    module('3f95_r262_corotating_rate').install(C,sliced,1.)
    module('3f95_r262_discover_common_metric').install(C,sliced)
    space=C.R.Space(reference,exterior,12,3,2)
    c=np.random.default_rng(1201260419).normal(size=space.shape)*1e-6
    field=hashlib.sha256(c.tobytes()).hexdigest()
    if field!='0585aa8e399edcc8187a3129a253f7be41d7d4de219ca338f08727ba259e11cf':
        raise ArithmeticError('physical rank fixture control identity changed')
    saved=C.R.save(candidate,space,c)
    print(json.dumps(dict(stage='actual-nonzero-initial-phase-rank-fixture-input',
        native_parent=native.physical,original_exterior=native.identity['outer'],
        candidate_archive=saved,field=field,optimized_steps=0)),flush=True)


P=module('3f95_root_projective_direct_run')


class Run(P.Run):
    def publish(self,title,summary):
        print(json.dumps(dict(stage='r262-initial-form-rank-work',title=title,summary=summary),
                         ensure_ascii=False),flush=True)

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        fields=self.directory/'rank-rebuild'
        fields.mkdir(exist_ok=True)
        ext=fields/'actual16.npz'
        ref=fields/'original.json'
        candidate=fields/'nonzero.npz'
        factory=self.source/'3f95_root_r447_complete_family.py'
        def run(label,name,*argv):
            self.execute(label,[self.python,'-u',str(self.source/name),*map(str,argv)],report=False)
        run('actual-exterior-16','3f95_short_waist_cooriented_full_xyz.py','--spans',16,
            '--degree',13,'--steps',8,'--rad',33,'--angles',74,'--out',ext)
        run('actual-r447-reference',factory.name,'--parent',ext,'--reference-out',ref)
        test_candidate(self.source,ext,ref,candidate)
        run('actual-full-phase-frozen-initial-comparison','3f95_r262_frozen_native_angular_oscillation.py',
            '--factory',factory,'--exterior',ext,'--reference',ref,'--candidate',candidate,
            '--rad',256,'--angles',192,'--arc',4096,'--norm-angles',256)
        # These two temporary runner inputs carry the physical controls. Their
        # identifiers and the resulting small conclusions are the only outputs.
        row=None
        logfile=self.directory/'actual-full-phase-frozen-initial-comparison.log'
        for line in logfile.read_text().splitlines():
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
        self.execute('actual-native-frozen-sylvester',
            ['node',str(self.source/'3f95_r262_r447_native_frozen_sylvester.cjs'),str(data),str(bound)],
            report=False)
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    opt=p.parse_args()
    runner=Run(opt.source,opt.out)
    try:runner.main()
    finally:runner.stop.set()

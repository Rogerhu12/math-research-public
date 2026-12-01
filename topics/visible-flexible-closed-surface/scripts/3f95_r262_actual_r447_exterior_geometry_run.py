"""Rebuild a physical optimized R447 exterior, then verify its own whole geometry."""
import argparse
import json
import os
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
        run('fitted-native-geometry','3f95_r262_actual_r447_exterior_geometry.py','--exterior',exterior,
            '--rad',1000,'--angles',192,'--arc',16000,'--levels',5)
        self.stop.set()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    opt=p.parse_args()
    job=Run(opt.source,opt.out)
    try:job.main()
    finally:job.stop.set()

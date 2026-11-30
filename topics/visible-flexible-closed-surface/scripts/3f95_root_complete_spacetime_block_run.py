"""Run the actual complete-J block experiment with literal dual rule pulls."""
import argparse
import importlib.util
from pathlib import Path
import sys
import threading


def module(path):
    spec=importlib.util.spec_from_file_location('actual_curvature_run',path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


p=argparse.ArgumentParser()
p.add_argument('--source',required=True,type=Path)
p.add_argument('--out',required=True,type=Path)
o=p.parse_args()
D=module(o.source/'3f95_root_rolled_curvature_run.py')
worker=D.Run(o.source,o.out)
try:
    worker.clone(worker.pub,'https://github.com/Rogerhu12/math-research-public.git')
    worker.clone(worker.priv,'https://github.com/Rogerhu12/math-research.git')
    worker.refresh()
    threading.Thread(target=worker.watch,daemon=True).start()
    worker.execute('actual-complete-normal-block-fixture',
                   [sys.executable,'-u',str(o.source/'3f95_root_complete_spacetime_block_preconditioner.py'),
                    '--fixture','--out',str(o.out/'actual-block-fixture')])
finally:
    worker.stop.set()

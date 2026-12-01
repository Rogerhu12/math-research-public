"""Run one source-bound R453 affine minimax and continuous comparison."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def base():
    path=Path(__file__).with_name('3f95_r262_6c751_frozen_gram_run.py')
    spec=spec_from_file_location('r453_replay',path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Run


class Run(base()):
    def after_replay(self, fields, exterior, reference, factory, discovery, run):
        core=['--factory',factory,'--exterior',exterior,'--reference',reference,
              '--discovery',discovery]
        archive=fields/'affine-physical.npz'
        run('actual-affine-position', '3f95_r262_r453_affine_response.py', *core,
            '--out',archive,'--correlated-shape','--degree',4,'--iterations',12)
        run('actual-affine-complete-Gram', '3f95_r262_r453_affine_full_gram.py', *core,
            '--affine',archive,'--arc',16000,'--nt',48,'--radial',256,
            '--angles',576,'--levels',5,'--goal','.003901')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    job=Run(args.source,args.out)
    try:
        job.main()
    finally:
        job.stop.set()

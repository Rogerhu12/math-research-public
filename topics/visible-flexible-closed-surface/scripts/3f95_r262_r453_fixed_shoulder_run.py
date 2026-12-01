"""Continue from the exact R453 field with real upper and lower shoulder curvature rays."""
import argparse
from fractions import Fraction
from importlib.util import module_from_spec,spec_from_file_location
from math import ceil
from pathlib import Path


def load(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    value=module_from_spec(spec);spec.loader.exec_module(value);return value


class Run(load('3f95_r262_r453_fixed_run').Run):
    grids=[(24,15,3,22,117,9,4),(48,21,4,27,141,11,5)]
    extra_solver=('--fixed-r453-shoulders',)

    def tube_radius(self,physical,archive,run):
        name='selected-fixed-initial-directional-diameter'
        run(name,'3f95_r262_fixed_waist_directional_diameter.py',*physical,'--fixed',archive,
            '--cap','3.65','--force-upper','--radial',96,'--angles',128,'--mesh',8,'--levels',3)
        rec=self.result(name,lambda x:x.get('stage')=='actual-fixed-initial-point-pair-diameter')
        if rec['fixed_archive']!=load('3f95_r262_fixed_waist_exact_sum').digest(archive):
            raise ValueError('directional size archive mismatch')
        # The independent radius-origin proof below still verifies D<=3.67
        # on this archive. Both bounds concern only its true initial shape.
        d=min(Fraction(367,100),Fraction(rec['measurement']['initial_diameter_upper']))
        return str(Fraction(ceil(1000*d),10000))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    job=Run(a.source,a.out)
    try:job.main()
    finally:job.stop.set()

"""Resume the original R852 material computation at its verified first unpaid operation."""
import argparse
import sys
from pathlib import Path
import numpy as np
import r811_r850_stage_immutable_ancestors_and_run_original as shared
import r852_transverse_phase_return_and_one_material_surface as rings
import r852_resume_the_original_displacement_return as predecessor
import r852_actual_holonomy_closed_material_annulus_solver as original
from r827_r850_r852_restore_verified_complete_operands import guard

def main():
    marker1='    actual=rings.Rings.values\n'
    marker2='    rings.Rings.values=corrected\n'
    def repair(path):
        src=Path(path).read_text()
        start=src.index(marker1)
        return src[start:src.index(marker2,start)+len(marker2)]
    from r852_complete_natural242_three_native_material_returns import require
    require(repair(predecessor.__file__)==repair(__file__), 'Different original displacement extraction.')
    actual=rings.Rings.values
    def corrected(self,ph,d,ref,q,ir,cols):
        value=actual(self,ph,d,ref,q,ir,cols)
        if isinstance(value,dict):
            require(set(value)=={'displacement','arc_phase','world_angle'} and
                    isinstance(value['displacement'],np.ndarray),'different new physical ring record')
            return value['displacement']
        return value
    rings.Rings.values=corrected
    return guard('852',original.store,original.main)


def serve():
    p=argparse.ArgumentParser();p.add_argument('--scientific-request',type=Path,required=True)
    a=p.parse_args(sys.argv[2:]);a.case='r850';a.source_run=46290924747
    a.lane='R852-complete-transverse-phase';shared.CURRENT['r850']='r852-paid-state'
    shared.serve(a)


if __name__=='__main__':
    if sys.argv[1:2]==['serve']:serve()
    else:main()

"""Evaluate an analytic-polar source candidate on the archived common F5 grid."""
import argparse
import json
import resource
from pathlib import Path

import contact_dense_space_correction_4f20805d as model
import numpy as np
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum,audit_source


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--rank',action='store_true')
    opts=parser.parse_args()
    planpath=model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json'
    plan=json.loads(planpath.read_text())
    for folder,table in ((model.HERE,plan['script_sha256']),(model.HERE.parents[1]/'scripts',plan['upstream_geometry_imports_sha256']),(opts.cache,plan['input_sha256'])):
        for name,h in table.items():
            model.check(model.sha(folder/name)==h,'Source mismatch '+name)
    old=model.FreeShell(opts.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=opts.grid_dir)
    geometry=model.Q151Geometry.from_cache(opts.cache)
    spectrum=AnalyticCapSpectrum(geometry,model.components)
    mat,area=model.fit_factor(old,spectrum)
    n=len(old.basis.extra)
    extension=model.Completion(mat[:,:n],mat[:,n:],spectrum,24,1.e-7)
    out=dict(script_sha256=model.sha(__file__),plan_sha256=model.sha(planpath),source_code_sha256={n:model.sha(model.HERE/n) for n in (
            'contact_dense_space_correction_4f20805d.py','contact_phase_analytic_source_4f20805d.py','contact_phase_cap_spectrum_4f20805d.py','contact_phase_source_subspace_stream_4f20805d.py')},
            analytic_polar_source=audit_source(spectrum,plan,model.R),area_ratio=area,old_dof=old.size,added_dof=extension.r,old_source_unchanged=True,physical_states_optimized=0,
            common_integral=extension.train_error,material=[model.material_check(old,extension,plan,model.L,model.R,b) for b in (False,True)])
    model.save(opts.out,out)
    if opts.rank:
        out['native256']=model.native_check(old,extension,model.ORD,4)
    out['peak_rss_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    model.save(opts.out,out)


if __name__=='__main__':
    main()


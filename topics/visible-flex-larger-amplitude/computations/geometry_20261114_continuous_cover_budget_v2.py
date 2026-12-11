# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/geometry_20261114_continuous_cover_budget_v3.py','3362fc35c09b98a8feb10706f2b126c9bc45e7d45a4294c928b4b72e59d2c7a1','65badab8ef602fa74afaee3e6ebb4aa62e0af89d0a36536f6482bf555e7cafab',[[1, 2, '"""Apply the R37/R241 cover with diagonal paths and prefix normal cones.\n'], [5, 9, 'The original v1 remains unchanged. This version uses sharper paths and a\ncontinuous normal-cone exclusion at actually evaluated prefix centers.\n'], [61, 62, ''], [66, 67, '    if min(K, args.radial_stride, args.angular_stride,args.normal_batch) <= 0 or min(eta,w_bound,position_error,args.radius_lipschitz_upper,args.normal_angle_error) < 0:\n'], [172, 185, ''], [199, 203, ''], [216, 232, '            for coordinate,value in zip(ss,normals):\n                prefix_normals[float(coordinate)] = value\n'], [239, 243, ''], [245, 248, ''], [286, 288, ''], [385, 438, ''], [451, 452, ''], [465, 468, "                         and (args.disable_normal_cones or normal_info['maximum_existing_angle_difference'] <= args.normal_angle_error))\n    result = dict(schema='R37-R241-actual-closed-spatial-cover-budget-v2',finished=True,\n"], [501, 505, ''], [513, 514, ''], [517, 528, '']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

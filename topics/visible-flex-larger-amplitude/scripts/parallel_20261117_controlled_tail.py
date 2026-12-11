# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/parallel_20261117_controlled_tail_v1.py','066749f53e88ca259b110d7a00be5a0e6c8deac285888c3fb032c257700668ae','af1e7628859f8285379fa19e43e0e6edccc39d7d6594c82e303271515d76bfe9',[[35, 36, '    def from_background(cls,bg,count,support_mode="cell"):\n'], [40, 42, "            radial=[row['r'] for row in bg.rows if row['cell']==cell and (support_mode=='cell' or row['segment']==4)]\n            lo=bg.data['bridge']['r1'] if cell==0 and support_mode=='cell' else min(radial)\n"], [48, 49, '            definitions.append(dict(cell=cell,support_mode=support_mode,degree=degree,lo=lo,hi=hi,\n'], [117, 118, "    controls=Controls.from_background(bg,q.M,a.support_mode);targetp=a.scale*np.array(trace['P_sin_coefficients'][:q.M])\n"], [199, 200, "    p.add_argument('--support-mode',choices=['cell','valley'],default='cell');p.add_argument('--parameter-bound',type=float,default=5.);p.add_argument('--reference-curvature-limit',type=float,default=7.)\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

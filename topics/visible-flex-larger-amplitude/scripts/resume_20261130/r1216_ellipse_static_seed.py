# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/resume_20261130/r1220_tall_ellipse_static_seed.py','be302a070c7363498552eebc9676060fcb1b558b4a01a2d6be4f9ebfef584f01','6131ae57e420b02cd7806262aa2c9cedc77e49a3080f84ac6721b74b3e47c905',[[1, 3, '"""Run154: one complete C2 ellipse-waist sphere and its static annular field.\n'], [14, 16, 'A,B,R,EDGE,H=2.0,1.0,0.48,0.002,0.20\nFLAT=0.05\n'], [19, 20, ''], [116, 135, ''], [136, 137, '    """A positive fixed-form starting profile; the co-design adds compact splines."""\n'], [139, 146, '    q=np.maximum(0,w-H-LARC)\n    sm=smooth(q/PLANE_BLEND)\n    aa=1-sm[0];ap=-sm[1]/PLANE_BLEND\n    r=.5-q\n    g=np.where(w<=H+LARC,(R0-a)**2,\n               (r+aa*(R0-AEND-.5))**2)\n    e=np.where(w<=H+LARC,1.,\n               (1-ap*(R0-AEND-.5))**2)\n'], [171, 172, '    sm=smooth(v/PLANE_BLEND)\n    aa=1-sm[0];aa1=-sm[1]/PLANE_BLEND;aa2=-sm[2]/PLANE_BLEND**2\n'], [173, 174, '    h=np.where(planar,.5-v+aa*(hin-.5),h0-a)\n'], [175, 176, '    rho=np.where(planar,.5-v+aa*(rin-.5),rho0-a)\n'], [177, 178, '    hw=np.where(planar,-1+aa1*(hin-.5),-ap)\n'], [179, 181, '    rhow=np.where(planar,-1+aa1*(rin-.5),-ap)\n    hww=np.where(planar,aa2*(hin-.5),-app)\n'], [247, 249, ' "plane_return_length":PLANE_LENGTH,"cap_radius":CAP_R,\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

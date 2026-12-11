# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'computations/199e704e_normal_vector.py','46f12e040f2cb06931ca7106f61fe670a1fe1df9e957bf097464149ac62425a4','9ac439989488be545bbeb7634d17aa3c0d7e3cd98c30e9028f13178f170db17f',[[0, 4, '"""Full Cartesian shoulder basis and exact first/second-form derivatives.\n'], [5, 6, 'This standalone module uses only NumPy and SciPy. The width scales are fixed\nbasis normalization, not fitted geometric data. Three clamped coefficients\nat each boundary enforce a vanishing spatial two-jet for every correction.\n"""\nimport sys\n'], [9, 9, 'ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))\n'], [10, 14, 'def dot(x,y):\n    return np.sum(x*y,axis=-1)\n'], [15, 21, 'def congruence(matrix,W):\n    return W.swapaxes(-1,-2)@matrix@W\n'], [22, 57, 'def symmetric_components(a,b,c):\n    return np.stack((a,b,b,c),axis=-1).reshape(a.shape+(2,2))\n'], [131, 142, ''], [143, 143, 'class SurfaceBasis(VectorSplines):\n def __init__(self,modes,refine):\n  super().__init__(modes,refine)\n  self.cuts=np.r_[0.,self.cuts,1.];knots=np.r_[np.zeros(3),self.cuts,np.ones(3)];self.spline=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False);self.radials=self.spline.c.shape[1];self.size=3*self.radials*modes;self.scale=np.repeat(np.minimum(1,(knots[7:-3]-knots[3:-7])/.15),modes)\n'], [144, 279, 'v=sys.modules[__name__]\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

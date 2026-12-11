# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1834-actual-common-metric-film.py','bf9822c1854dd0d8ab0988aaadab98c36d2fe94b98c0607f17aabe3fc0cc2737','24b1d351786322e0640c5352c9d83347ac832fca107a06ccd74888906814fb8c',[[0, 3, '"""Continue the two coarse joint movies using a physical trust region.\nRead the verified original source and coefficient array in ../joint.\nNo old iteration is replayed.\n'], [5, 6, 'import hashlib,os\n'], [8, 22, 'exec(raw.decode().split("\\ntest_derivative()\\n")[0])\np=Path("../joint/joint-intrinsic-film.npz")\n'], [23, 25, '"29e6aa0ad209e164a92f7184b0b83a3b5cbb7e8209afcc050092a35f359c7ee8",\n"8fe22239793bc6f10c57e6f6dac945c3c121d46054f2ece4ab0ddc94acdd39eb"][letter]\n'], [28, 28, 'knots=seed["knots"];tkn=seed["tknots"]\nsp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False);tsp=BSpline(tkn,np.eye(nt),3)\nW=tsp(clock)\nfit=Coupled(rows(3),44)\n'], [29, 40, ''], [51, 52, 'lam=.002\n'], [56, 57, '    for trial in range(16):\n'], [67, 68, '        if rate>1.e-4:\n'], [69, 70, '            history.append(row)\n'], [71, 72, '            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))\n'], [81, 82, 'file="physical-step-film.npz"\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

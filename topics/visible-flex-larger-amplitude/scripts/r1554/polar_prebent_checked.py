# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1554/polar_prebent_original.py','7860504b5d467e3a7910b87ad7e69e2d6361e98b71c3faf10ec2c475cdab1033','13b004474277d79a2b807f55a0d820100fb87acfbdb6c2901297e9a8c0b284bf',[[97, 98, '        U=np.exp(1j*q)[None,:]+cumulative_simpson(ur.real,x=r,axis=0,initial=0.)+1j*cumulative_simpson(ur.imag,x=r,axis=0,initial=0.)\n'], [134, 135, '        else:\n            if min(tr.residual(eta,c)[1].min(),held.residual(eta,c)[1].min())<2e-8:\n                c=np.zeros_like(c)\n            c,steps=solve(tr,eta,c,9)\n'], [137, 137, '        if eta in (0.,1.) and (not diag.get(\'admissible\') or diag[\'known_endpoint_xyz\']>4e-4 or diag[\'true_three_Gram\']>4e-3):\n            raise ArithmeticError("Known exact endpoint horizontal development failed: "+str(diag))\n        row[\'coefficients\']=c.tolist()\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1592/initial_chords.py','de427a5a5cb7916061cdc11a7dbaff51b09c1ebdebf4fed74288e679fbed4062','4c160ff500282d9eb3ff0b2ca666852044e646d3cdca7e90b3ec44b7961e11e7',[[25, 26, '        for l in range(99):\n'], [29, 31, '        assert sum(abs(y)*(2**j) for j,y in enumerate(q))<N*N*100*101\n        er=arb(M)/(2**100)\n'], [32, 33, '        pv=N*(sum(k*y for k,y in enumerate(P))+arb(0,102*er))\n'], [43, 45, '        for k in range(3):\n            t=arb(2*k+1)/6\n'], [47, 48, '            vals.append(2*(1+(L*Y)*(L*Y)).sqrt()/V)\n'], [52, 54, '        return 2*(w*w+(L*Y)*(L*Y)).sqrt()/G\n    vals.extend(row(arb(2*j+1)/192) for j in range(96))\n    vals.append(2*L*(y+u/B)/(g+d/B))\n    assert all(a.is_finite() and a>0 for a in vals),[j for j,a in enumerate(vals) if not a.is_finite()]\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

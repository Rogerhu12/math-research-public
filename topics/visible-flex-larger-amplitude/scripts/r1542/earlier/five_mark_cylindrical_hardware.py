# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1542/earlier/original-91135469/five_mark_cylindrical_hardware.py','e224e13e861a82c851917e62cfdeae6fb9f80173a101d99ac5c2ac1d5c999639','278347ea44985564325aaf39e3ce402a0aef1318925c062d442d0ffaa9681d3b',[[52, 53, '    try:\n        Y,Yn,lowerEstimate,tip=low(w,de,psi,n+2,m,bl)\n    except ValueError as exc:\n        if str(exc)!="invalid support radii":raise\n        return "invalidReceiver",None\n'], [125, 125, "    expected=[[1.9983176656346768,1.069703189637512,0.3749477064050734,0.3413717564987019,0.08239349386561662,3.090512931948643,1.8085299168527127,0.09038475006818772,-0.058574808239936826,1],[2.129442437514663,1.0983623404055833,0.3788858382450417,0.5007499767839909,0.013143997425213456,1.1656163243928708,1.8036314789019525,0.15702352136373518,0.05293018221855164,1],[2.041417148159817,1.1182794087938963,0.3680285494262353,0.445594814424403,0.0751491060219705,0.446973254664451,1.7707347487844527,-0.056295301914215085,0.08417800337076187,1]]\n    assert len(first['allCoarsePassed'])==195 and len(first['allFine'])==12\n    kept=[z for z in first['allFine'] if z['tag']=='pass']\n    assert len(kept)==6 and [r['o'] for r in sorted(kept,key=lambda r:-r['score'])[:3]]==expected\n    json.dump(first,open('five_standard_checkpoint.json','w'))\n"], [127, 127, "    json.dump(second,open('five_narrow_checkpoint.json','w'))\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

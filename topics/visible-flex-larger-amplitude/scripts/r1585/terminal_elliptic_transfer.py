# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1585/regular_join_trial.py','d810923bb1c6b5a6a8e50d9f56fd7a4be6919022e0173a2dd47b9e59272298f6','1d6d0e19f39573f16bf475461638afc95c8db1175df379ef1b1d888cf3dfed90',[[8, 9, 'BE=0.097\n'], [53, 56, "word=int(os.environ['ELLIPSE_FREE'])\nu0,eta,k0=[(.42,.031,1.7406),(.42,.012,1.738),\n    (.455,.023,1.74),(.375,.035,1.74),(.49,.027,1.78),(.355,.016,1.72)][word]\n"], [142, 143, '        F[-1,0]=F[self.redundant,J+1]\n'], [157, 158, '        M[-1,0]=M[self.redundant,J+1]\n'], [163, 164, '        for it in range(26):\n'], [179, 179, '        # The terminal regular-singular element bears the redundant rows.\n        a=sum(charts.ns[:-1])\n        self.rows[0,self.J+1:]=True\n        self.rows[a,self.J+1:]=False\n        self.redundant=a\n'], [191, 192, '        M[L+self.redundant]=0;M[L+self.redundant,L]=1\n'], [224, 225, 'for ns0,J in [([8,13,9,24],10),([11,17,12,32],17),([13,22,14,42],22)]:\n'], [227, 229, '    v=g.linear(.063,k0);old=None\n    for iw,W in enumerate([.063,.098,.143,.195,.25,.305,.36,.415,.47,.525,.58,.635,.69,.745,.80,.855,.91,.965]):\n']])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

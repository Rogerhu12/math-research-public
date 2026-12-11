# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/parallel_20261117_core_sensitivity.py','ed64ff65c8378d637956aa6c45b6ac7160a538a0bc6864518858ded8a777611e','ab9a301c6ab1e22f39a8d6504c3d162e6c874d413a848e90fe3db8340490f9e3',[[1, 2, '"""Actual full collocation responses to the a specified number of fixed core coefficients.\n'], [3, 4, 'One complete separated QR factor is reused for every specified boundary RHS.\n'], [22, 23, "    if not d.get('success'):raise ValueError('Need an accepted prefix')\n    K=a.controls\n    if K<d['fixed_modes'] or K>d['M']:raise ValueError('Only replace additional terminal rows by fixed core controls')\n"], [27, 28, "    L=np.asarray(d['terminal_boundary']['rows'])[K-d['fixed_modes']:];nl=2*M+K+2\n"], [29, 32, '    BA[1:K+1,1:K+1]=np.eye(K)\n    for j in range(M):BA[K+1+j,1+j]=q.freq[j+1];BA[K+1+j,M+1+j]=1\n    BA[K+1+M:K+1+M+M+1,2*M+1:]=np.eye(M+1);BB[nl:]=L\n'], [43, 44, '    for j in range(K):\n'], [60, 61, '        for j in range(K):\n'], [75, 76, '                         proposed_fixed_core=(core[:K]+controls).tolist(),\n'], [80, 81, "                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),M=M,N=q.N,controls=K,replaced_terminal_rows=K-d['fixed_modes'],\n"], [94, 94, "    p.add_argument('--controls',type=int,default=6)\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())

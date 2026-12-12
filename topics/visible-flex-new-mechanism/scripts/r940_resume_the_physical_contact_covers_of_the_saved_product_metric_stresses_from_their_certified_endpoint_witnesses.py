"""Resume the pending geometry of the exact stored physical proposals."""
import json
from pathlib import Path
import saved_whole_product_stresses as mode

RUN=48958214466
HASH='65a1fd34d4db596234065cf6527a7f737304e51eae8614c982bdd8c3cc190842'
if __name__=='__main__':
    root=Path('previous')
    report=json.loads((root/mode.OUT).read_text())
    if not report['trials'] or not any(x.get('actual') and x.get('endpoint',{}).get('valid') for x in report['trials']):raise ValueError('missing physical endpoint or returned actual tensor')
    print('retained physical banks and previously priced candidates',report['bank_sha256'],[(x['bank'],x['gain'],x.get('actual',{}).get('peak')) for x in report['trials']],flush=True)
    mode.main((mode.OUT,mode.BANK))

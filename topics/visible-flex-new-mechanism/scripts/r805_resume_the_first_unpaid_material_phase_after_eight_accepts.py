"""Guard the first newly charged phase-.85 operand before calling the unchanged R805 solver."""
import hashlib
import json
import os
from pathlib import Path

from completed_artifact_prefetch_20261128 import plain,require
import r805_exact_warm_derivative_resume as warm
from r805_eight_accepted_whole_phase_change_native_metadata import PROVIDER,fname
from r805_restore_and_seal_eight_accepted_material_phases import HIST


def main():
    state=Path(os.environ['R805_EXACT_STATE'])
    hist=state/HIST
    provider=json.loads((hist/'receipt'/PROVIDER).read_bytes())
    saved=set(json.loads((hist/'receipt'/'all-paid-native-headers.json').read_bytes()))
    target=provider['exact_next'];expected=fname(target['kind'],target['key'])
    st=json.loads((state/'continuation.json').read_bytes());term=json.loads((state/'terminal.json').read_bytes())
    require(st['accepted']==8 and st['index']==1 and not st['warm'] and st['current'] is term['current'] is None
            and st['records']==term['records'] and st['records'][0]['q']==provider['previous_phase_q']!=target['key'][3]
            and term['active_operation']==target and len(saved)==40045 and expected not in saved
            and not (state/expected).exists(),'different accepted material phase or unpaid original odd product')
    journal=state/'cost.jsonl';prior=provider['native_roots']['cost.jsonl']
    with journal.open('rb') as f:
        require(journal.stat().st_size==prior['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==prior['sha256'],
                'different previous complete fee journal')
    base=warm.original.engine.Paid;append=base.append;first=None
    def checked(self,filename,row):
        nonlocal first
        if filename=='cost.jsonl' and row.get('event')=='start':
            n=fname(row['kind'],row['key'])
            require(self.identity==warm.NATIVE and n not in saved,'attempt to recharge '+n)
            if first is None:
                require(plain([row['kind'],row['key']])==plain([target['kind'],target['key']]),
                        'different first phase-.85 product')
                first=row
                with (hist/'first-new-scientific-transaction.json').open('x') as f:f.write(plain(row)+'\n')
        return append(self,filename,row)
    base.append=checked
    try:return warm.main()
    finally:
        base.append=append


if __name__=='__main__':main()

"""Authenticate the first resumed scientific transaction and delegate to the frozen R805 entry."""

import hashlib
import json
import os
from pathlib import Path

import r805_exact_warm_derivative_resume as warm
from completed_artifact_prefetch_20261128 import plain, require


def main():
    state=Path(os.environ['R805_EXACT_STATE'])
    history=state/'previous-natural'/'46275592216'/'receipt'
    provider=json.loads((history/'complete-r805-seven-accepted-independent-provider.json').read_bytes())
    saved=set(json.loads((history/'all-paid-native-headers.json').read_bytes()))
    original=provider['exact_next']
    semantic=plain([original['kind'],original['key']])
    expected_name='paid/'+original['kind']+'-'+hashlib.sha256(
        plain([warm.NATIVE,original['kind'],original['key']]).encode()).hexdigest()+'.npz'
    require(len(saved)==39175 and provider['accepted']==7 and set(provider['retained_pair'])<=saved
            and all((state/n).is_file() for n in provider['retained_pair']),
            'Different original native count or unexpected staged residue')
    require(expected_name not in saved and not (state/expected_name).exists(),
            'The known first merge already exists')
    logged=False
    paid=warm.original.engine.Paid
    old_append=paid.append

    def checked_append(self,filename,row):
        nonlocal logged
        if filename=='cost.jsonl' and row.get('event')=='start':
            kind,key=row['kind'],row['key']
            name='paid/'+kind+'-'+hashlib.sha256(plain([self.identity,kind,key]).encode()).hexdigest()+'.npz'
            require(self.identity==warm.NATIVE and name not in saved,'A retained result would be charged again: '+name)
            if not logged:
                require(plain([kind,key])==semantic,'Different first unpaid seven-accepted merge')
                record=state/'r805-first-seven-accepted-science-transaction.json'
                with record.open('x',encoding='utf8') as handle:handle.write(plain(row)+'\n')
                logged=True
        return old_append(self,filename,row)

    paid.append=checked_append
    try:return warm.main()
    finally:
        paid.append=old_append


if __name__=='__main__':main()

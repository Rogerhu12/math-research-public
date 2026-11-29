"""Continue the accepted R827 control state with the original full ring-column operator."""
import argparse
import hashlib
import json
from pathlib import Path

import r827_physical_fixed_speed_annulus_continuation as original
import r827_verify_strong_etag_and_read_all_148_accepted_controls_and_unpaid_ring as audit


def measured(path):
    with path.open('rb') as f:
        return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def main():
    parser=argparse.ArgumentParser(add_help=False);parser.add_argument('--state',type=Path,default=Path('r827-paid-state'))
    a,_=parser.parse_known_args();root=a.state
    hist=root/'previous-natural'/str(audit.SPEC['run_id'])
    meta=hist/'complete-accepted-original-metadata'/'metadata'
    report=audit.read(meta/'complete-r827-148-original-provider.json');received=audit.read(hist/'source-receipt.json')
    check=audit.check;plain=audit.plain;current=received['accepted_q']
    checkpoint=audit.read(root/'continuation.json');next_key=received['exact_next']
    check(received['original_input']==checkpoint['identity']==audit.IDENTITY and received['accepted']==checkpoint['accepted']==1
          and received['preserved_scientific_units']==60689 and audit.signature(checkpoint['q'])==current==report['actual']['accepted_step']['accepted']
          and current['sha256']==audit.CURRENT and checkpoint['current']['q']==current
          and plain(audit.read(root/'terminal.json')['next'])==plain(next_key)==plain(report['actual']['exact_next'])
          and measured(Path(original.__file__))['sha256']=='adacf2106b96aca3f301f82f1a1bc4108204c29806718206a2d3116955afbeb3',
          'different complete scientific checkpoint or physical implementation')
    for name,pin in report['native_roots'].items():
        check(measured(root/name)==measured(hist/name)==pin,'different original document '+name)
    saved=set(audit.read(meta/'all-native-paid-headers.json'))
    check(len(saved)==60689,'different old paid namespace')
    reentry=[[item['original']['kind'],item['original']['key']] for item in reversed(received['parent_deferred_inner_to_outer'])]
    pending=reentry+[[next_key['kind'],next_key['key']]]
    seen=[];journal=root/'cost.jsonl';prior=report['native_roots']['cost.jsonl']
    original_append=original.store.Paid.append
    def checked_append(self,name,record):
        if name=='cost.jsonl' and record.get('event')=='start':
            kind,key=record['kind'],record['key']
            member='paid/'+kind+'-'+audit.digest(plain([audit.IDENTITY,kind,key]).encode())+'.npz'
            check(self.identity==audit.IDENTITY and member not in saved,'attempted duplicate or different scientific charge '+member)
            if len(seen)<len(pending):
                audit.dump(hist/'observed-unpaid-transaction-entry.json',dict(expected=pending,prior_starts=seen,attempt=record))
                check(plain([kind,key])==plain(pending[len(seen)]),'different first new material operation')
                seen.append(record)
        return original_append(self,name,record)
    original.store.Paid.append=checked_append
    try:
        return original.main()
    finally:
        audit.prefix_equal(hist/'cost.jsonl',journal)
        audit.dump(hist/'new-cost-boundary.json',dict(original=prior,accepted_before=1,current=current,
            original_unpaid=next_key,original_deferred_outer_to_inner=reentry,first_starts=seen,
            file_bytes_after=journal.stat().st_size))


if __name__=='__main__':main()

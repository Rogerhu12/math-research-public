"""Run the original R765 continuation after checking each new charge against both paid identities."""
import json
from pathlib import Path
from r765_receive_complete_natural_paid76 import ID, NEXT
from r827_r829_complete_natural_records import digest, plain
import r765_unpaired_rows_continuation as original


def main():
    folder=Path('r765-seventy-six-administration/administrative-input')
    previous=set(json.loads((folder/'paid-semantic-sha256.json').read_bytes()))
    if len(previous)!=39455:raise ValueError('different original allocation fee dictionary')
    prior=original.backed_paid
    def audited(engine,base,first):
        backed=prior(engine,base,first)
        class Paid(backed):
            def append(self,filename,record):
                if filename=='cost.jsonl' and record.get('event')=='start':
                    key=plain([record['kind'],record['key']])
                    if self.identity!=ID or digest(key.encode()) in previous:
                        raise ValueError('attempt to recharge a historical scientific operation')
                    if not getattr(self,'original_first_new_charge_checked',False):
                        if key!=plain([NEXT['kind'],NEXT['key']]):
                            raise ValueError('different first unpaid native operation '+key)
                        self.original_first_new_charge_checked=True
                return super().append(filename,record)
        return Paid
    original.backed_paid=audited
    try:original.main()
    finally:original.backed_paid=prior


if __name__=='__main__':main()

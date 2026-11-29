"""Enter the original R856 material station at the exact first uncharged physical pair."""
import json
from pathlib import Path

from r856_complete_natural_238_native_state import IDENTITY, plain, sha
from r856_restore_complete_2608_shell_pair_checkpoint import FRONTIER, PREVIOUS
import r856_resume_the_original_true_source_station as recovered


class ResumePaid(recovered.original.store.Paid):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        if self.identity!=IDENTITY:
            raise ValueError('Different original R856 scientific identity.')
        hist=self.root/PREVIOUS
        self.previous_saved=set(json.loads((hist/'original-saved-unit-names.json').read_bytes()))
        if len(self.previous_saved)!=2608 or (self.root/'cost.jsonl').read_bytes()!=(hist/'cost.jsonl').read_bytes():
            raise ValueError('Original complete R856 ledger was not restored before science.')
        self.first_unpaid=True

    def append(self,name,row):
        if name=='cost.jsonl' and row['event']=='start':
            semantic=[self.identity,row['kind'],row['key']]
            file='paid/'+row['kind']+'-'+sha(plain(semantic).encode())+'.npz'
            if file in self.previous_saved:
                raise ValueError('Refusing a second debit for a recovered R856 native operand.')
            if self.first_unpaid:
                if plain(semantic[1:])!=plain([FRONTIER['kind'],FRONTIER['key']]):
                    raise ValueError('First new R856 operation differs from the saved ordered shell pair.')
                self.first_unpaid=False
        return super().append(name,row)


if __name__=='__main__':
    if sha(Path(recovered.__file__).read_bytes())!='27039714b60c04249d7373739d7affad30cbc58b31ab6cc53d047c935726324a' or sha(Path(recovered.frozen.__file__).read_bytes())!='6fe7df8abe3cfcd7f363237d04a0d19f5f48dc10ab67dfa03ff0bbefb6c03e89':
        raise ValueError('Different original R856 controller or physical implementation.')
    recovered.original.step.Rings=recovered.RecoveredRings
    recovered.original.store.Paid=ResumePaid
    recovered.original.main()

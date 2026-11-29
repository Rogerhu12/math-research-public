"""Continue the verified R852 validation block without altering its original ring interpretation."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path

import numpy as np
import r852_actual_holonomy_closed_material_annulus_solver as original
import r852_transverse_phase_return_and_one_material_surface as rings
import r852_resume_the_original_displacement_return as predecessor
from r852_complete_natural242_three_native_material_returns import CURRENT, DOCS, IDENT, NEXT, RUN, plain, require, write


def main():
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--state',type=Path,default=Path('r852-paid-state'))
    args,_=parser.parse_known_args()
    state=args.state
    hist=state/'previous-natural'/RUN
    saved=set(json.loads((hist/'completed-original-paid-names.json').read_bytes()))
    received=json.loads((hist/'verified-scientific-restart.json').read_bytes())
    cost=state/'cost.jsonl'
    prior=received['full_cost']
    require(len(saved)==187384 and received['original_input']==IDENT
            and plain(received['next'])==plain(NEXT) and received['current']==CURRENT
            and cost.stat().st_size==prior['bytes'] and predecessor.prefix(cost,prior['bytes'])==prior['sha256'],
            'The exact original scientific endpoint and costs are required.')
    for name in DOCS:
        require(predecessor.file_sha(state/name)==predecessor.file_sha(hist/name)==received['native_root'][name][1],
                'Changed original checkpoint document '+name)
    require(predecessor.file_sha(Path(original.__file__))=='a5844e91af4b5ff3104cb10e16ff987e8ca9e461fe21887799b1c0c0371b232a'
            and predecessor.file_sha(Path(rings.__file__))=='9d4f7aa66683161df8d0b8fc2924c7808eef427278a8ffff1355891fbac948df',
            'Original scientific input changed.')
    marker1='    actual=rings.Rings.values\n'
    marker2='    rings.Rings.values=corrected\n'
    def repair(path):
        src=Path(path).read_text()
        start=src.index(marker1)
        return src[start:src.index(marker2,start)+len(marker2)]
    require(repair(predecessor.__file__)==repair(__file__), 'Different first-evaluation ring correction.')
    actual=rings.Rings.values
    def corrected(self,ph,d,ref,q,ir,cols):
        value=actual(self,ph,d,ref,q,ir,cols)
        if isinstance(value,dict):
            require(set(value)=={'displacement','arc_phase','world_angle'} and
                    isinstance(value['displacement'],np.ndarray),'different new physical ring record')
            return value['displacement']
        return value
    rings.Rings.values=corrected
    pending=[part[1:] for part in received['pending_outer']]+[[NEXT['kind'],NEXT['key']]]
    first=[]
    append=original.store.Paid.append
    def guarded(self,filename,event):
        if filename=='cost.jsonl' and event.get('event')=='start':
            name='paid/'+event['kind']+'-'+sha256(plain([IDENT,event['kind'],event['key']]).encode()).hexdigest()+'.npz'
            require(name not in saved and self.identity==IDENT,'New charge on an existing scientific result '+name)
            if len(first)<len(pending):
                require(plain([event['kind'],event['key']])==plain(pending[len(first)]),
                        'New scientific operation differs from the exact unfinished validator stack.')
                first.append(event)
                write(hist/'first-new-native-transaction.json',first[0])
                write(hist/'ordered-native-transaction-reentry.json',first)
        return append(self,filename,event)
    original.store.Paid.append=guarded
    try:
        return original.main()
    finally:
        require(predecessor.prefix(cost,prior['bytes'])==prior['sha256'],'Original science costs changed.')
        write(hist/'new-cost-boundary.json',dict(old_cost=prior,identity=IDENT,next_from_parent=NEXT,
            exact_first_start=first[0] if first else None,entered=len(first),expected=len(pending),current_run=os.environ.get('GITHUB_RUN_ID')))


if __name__=='__main__':main()

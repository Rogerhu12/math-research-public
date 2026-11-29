"""Continue the exact R876-135 stage after capturing its registered column direction."""
import argparse
import inspect
import json
import os
import textwrap
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r876_actual_protected_r889_material_and_all_smooth_clock_trials as host
from r876_whole_anchored_material_world import World, REAL, aid, primitive, target
from r889_protected_material_and_full_closed_physical_reads import World as ProtectedWorld
from r851_native_paid_book import plain, save_json, sha

ORIGINAL_RUN = '46273120371-1'
SOURCE_SHA = '989d768f277566c32773e08cfa6a976e1f79204650052e258d9a7198700fe865'


def correction_derivative(self,q,v):
    key=[self.key,aid(q),aid(v)]
    def make(v=v):
        qp=np.asarray(q,dtype=REAL);v=np.asarray(v,dtype=REAL)
        prep,_=self.prepare(q)
        G=self.chart_base;Q=self.quad_base
        dF=np.zeros_like(G.base[[0,1,3]],dtype=REAL)
        nd=self.stage['design']+1
        for i in np.flatnonzero(v[:-2*nd]):
            dF+=v[i]*G.linear(self.tags[i])[[0,1,3]]
        vp=v[-2*nd:-nd]
        m,_,md=target(G,qp,qp,REAL(1))
        lm=np.asarray(G.dt,dtype=REAL)@vp
        dm=m.lo*lm
        dmd=md.lo*lm+m.lo*(np.asarray(G.dlog,dtype=REAL)@vp)
        mr,_,_=target(Q,qp,qp,REAL(1))
        dmr=mr.lo*(np.asarray(Q.dt,dtype=REAL)@vp)
        zv=np.zeros_like(dmr)
        dell=primitive(self,SimpleNamespace(lo=zv,hi=zv,d=dmr)).d
        return prep.derivative(dF,dm,dmd,dell)
    return self.book.unit('r876_entire_implicit_clock_direction',key,make)


def install():
    original = Path(inspect.getfile(World))
    assert sha(original.read_bytes()) == SOURCE_SHA
    old = textwrap.dedent(inspect.getsource(World.correction_derivative))
    patched = textwrap.dedent(inspect.getsource(correction_derivative))
    assert old.count('    def make():') == 1 and old.replace('    def make():', '    def make(v=v):') == patched
    assert ProtectedWorld.correction_derivative is World.correction_derivative
    # Inspect only the deferred callback. These synthetic values never enter a real material or paid computation.
    fake = SimpleNamespace(key=['direction-capture-administrative-check'],
                           book=SimpleNamespace(unit=lambda kind, key, make: (kind, key, make)))
    for dtype in (np.float32, np.float64):
        q = np.array([1.0, 0.0, -0.5], dtype=dtype)
        for v in (np.zeros_like(q), -q, q[::-1]):
            v.setflags(write=False)
            name, key, callback = correction_derivative(fake, q, v)
            assert name == 'r876_entire_implicit_clock_direction' and key == [fake.key, aid(q), aid(v)]
            assert callback.__defaults__[0] is v
    World.correction_derivative = correction_derivative
    assert ProtectedWorld.correction_derivative is correction_derivative


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--state', type=Path, required=True)
    args, _ = parser.parse_known_args()
    root = args.state
    hist = root / 'previous-natural' / ORIGINAL_RUN
    receipt = json.loads((hist / 'complete-135-transfer.json').read_bytes())
    original = (hist / 'cost.jsonl').read_bytes()
    original_cost = receipt['control']['cost.jsonl']
    log = root / 'cost.jsonl'
    if len(original) != original_cost['bytes'] or sha(original) != original_cost['sha256'] or not log.read_bytes().startswith(original):
        raise ValueError('different original failed expense prefix')
    original_saved = {r['file'] for r in map(json.loads, original.splitlines()) if r['event'] == 'saved'}
    frontier = receipt['source_failure_stack']
    original_state = json.loads((hist / 'continuation.json').read_bytes())
    if len(original_saved) != 17 or receipt['q'] != aid(original_state['q']) or len(frontier) != 2:
        raise ValueError('incomplete original current stage')
    for row in frontier:
        if row['file'] in original_saved:
            raise ValueError('paid array listed at the original failure')
    install()
    current = root / 'continuation.json'
    prior = log.read_bytes()[len(original):]
    if not prior and current.read_bytes() != (hist / 'continuation.json').read_bytes():
        raise ValueError('different initial state at the first corrected direction')
    def validate_start(row, expected):
        for item in ('kind', 'key', 'file'):
            if plain(row[item]) != plain(expected[item]):
                raise ValueError('unexpected scientific operand before first corrected direction')
    def start_history(raw):
        starts = [row for row in map(json.loads, raw.splitlines()) if row['event'] == 'start']
        position = 0
        for row in starts:
            if row['file'] in original_saved:
                raise ValueError('a prior paid object was started again')
            if position == 1 and row['file'] == frontier[0]['file']:
                validate_start(row, frontier[0])
                continue
            if position < len(frontier):
                validate_start(row, frontier[position])
                position += 1
        return position
    reached = start_history(prior)
    class ResumeJournal(host.Journal):
        def log(self, row):
            nonlocal reached
            if row['event'] == 'start':
                if row['file'] in original_saved:
                    raise ValueError('cannot restart already paid original object')
                if reached == 1 and row['file'] == frontier[0]['file']:
                    validate_start(row, frontier[0])
                elif reached < len(frontier):
                    validate_start(row, frontier[reached])
                    reached += 1
            return super().log(row)
    host.Journal = ResumeJournal
    try:
        host.main()
    finally:
        content = log.read_bytes()
        if not content.startswith(original):
            raise ValueError('the historical cost prefix changed')
        tail = content[len(original):]
        actual = [json.loads(line) for line in tail.splitlines()]
        newly_saved = [r for r in actual if r['event'] == 'saved']
        touched = {r['file'] for r in actual}
        if touched & original_saved or len(newly_saved) != len({r['file'] for r in newly_saved}):
            raise ValueError('previously charged or duplicated recovered file')
        report = dict(original_run=ORIGINAL_RUN, original_identity=receipt['identity'], original_cost=original_cost,
                  original_saved=len(original_saved), original_failed=receipt['original_failed'], original_published_next=None,
                  actual_resumed_q=receipt['q'], actual_source_failure_keys=frontier,
                  confirmed_original_starts=start_history(tail), new_successes_after_original=len(newly_saved),
                  new_events_after_original=len(actual), cumulative_distinct_paid=len(original_saved)+len(newly_saved),
                  old_normalized_columns_used=0, archive_receipt_sha=sha((hist/'complete-135-transfer.json').read_bytes()))
        save_json(root / 'administration' / (os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']) / 'expense-continuity.json', report)
        print('R876_ORIGINAL_135_AND_NEW_DIRECTION_EXPENSE', plain(report), flush=True)


if __name__ == '__main__':
    main()

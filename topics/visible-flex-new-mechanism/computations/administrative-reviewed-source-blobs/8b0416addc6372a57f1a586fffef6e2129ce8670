"""Resume each of the two measured H84 octic bodies with two full material-dependent temporal numerators."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_carry_three_paid_oblique_endpoint_displacements_into_a_different_meridian import Transfer
from r935_continue_both_true_projective_ends_by_the_finite_cayley_coframe import run as continue_numerators
from r935_directed_full_rational_time_endpoints_on_the_octic_closed_sphere import OcticEndpoint


class OcticWorld:
    def __init__(self,receipt,donor):
        self.original=receipt
        self.descriptor=receipt['descriptor']
        self.digest=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        self.model=self.descriptor['profile'];self.axis=np.asarray(self.descriptor['axes'],float)
        self.modes=[tuple(m) for m in receipt['mode_labels']]
        self.fields=[{int(k):[Jacobi(p['alpha'],p['co']) for p in rows] for k,rows in f.items()} for f in receipt['selected_polar_fields']]
        self.transfer=Transfer(donor)
        self.dimension=1+3*len(self.modes)+9*(len(self.fields)+self.transfer.n)
        self.available=[i for i,b in enumerate(receipt['branches']) if 'endpoint' in b and 'at_full_upper' in b]
        if (self.digest!=receipt['fixed_metric_sha256'] or self.available!=[0,1] or self.transfer.n!=3):
            raise ValueError('incomplete frozen octic geometry or donor endpoint fields')
    def powers(self,i):
        p=np.asarray(self.original['branches'][i]['power_controls'],float)
        if p.shape!=(8,self.dimension) or not np.isfinite(p).all() or np.any(p[0]):
            raise ValueError('invalid returned full spatial control matrix')
        return p.copy()
    def chart(self,rule):
        return self.transfer.charts(self.model,self.axis,self.modes,self.fields,tuple(rule))


def run(cfg,src,prev,out):
    out.mkdir(parents=True,exist_ok=True)
    before=json.loads(src.read_text());donor=json.loads(prev.read_text())
    now=time.monotonic_ns()
    ledger=dict(input=cfg['source'],oblique=cfg['oblique'],common_costs={})
    def charged(k,fn):
        t=time.monotonic_ns()
        try:return fn()
        finally:ledger['common_costs'][k]=time.monotonic_ns()-t
    def save():
        f=out/'restore.tmp';f.write_text(json.dumps(ledger,separators=(',',':'))+'\n');f.replace(out/'restore.json')
    try:
        if (before['exclusive_science_ns']!=cfg['source']['cost_ns'] or before['source_cost_ns']!=donor['exclusive_science_ns']
            or donor['exclusive_science_ns']!=cfg['oblique']['cost_ns'] or before['source']['metric']!=donor['fixed_metric_sha256']
            or before['source']['artifact']!=cfg['oblique']['artifact']
            or [v['accepted'] for v in before['branches']]!=cfg['source']['branch_updates']):
            raise ValueError('wrong native shape and donor lineage')
        w=charged('restore the frozen octic and all three marked donor displacement fields',lambda:OcticWorld(before,donor))
        gs=[charged('same native octic and conjugate physical chart '+str(j),lambda g=g:w.chart(g)) for j,g in enumerate(cfg['grids'])]
        if w.digest!=cfg['source']['metric']:raise ValueError('incorrect static octic')
        ledger.update(status='both real six-update families restored',fixed_metric_sha256=w.digest,
            original_counts=[x['accepted'] for x in before['branches']],original_fee=before['exclusive_science_ns'],
            original_held_max_eta=[max(r['eta'] for r in x['held']['phases']) for x in before['branches']],
            original_full_diameter=[x['endpoint']['diameter_upper'] for x in before['branches']])
        ledger['new_restore_science_ns']=time.monotonic_ns()-now;save()
        def endpoint(world,A,B):return OcticEndpoint(world,A,B,w.transfer)
        continue_numerators(w,gs,cfg,out,endpoint_type=endpoint)
    except Exception as e:
        ledger.update(status='interrupted during preparation or new shaping',reason=repr(e));raise
    finally:
        ledger.setdefault('new_restore_science_ns',time.monotonic_ns()-now);save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('config','source','oblique','output'):p.add_argument('--'+name,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.source,v.oblique,v.output)

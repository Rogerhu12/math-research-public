"""Run two distinct physical position searches on one restoration of the measured projective sphere."""
import argparse
import json
import signal
import time
from pathlib import Path
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_continue_both_true_projective_ends_by_the_finite_cayley_coframe import run as cayley
from r940b_continue_the_selected_non_even_projective_middle_with_two_jacobi_axes_and_true_endpoints import run as two_axes,GRIDS


def main(cfg,inputs,out):
    out.mkdir(parents=True,exist_ok=True)
    with inputs.open() as fh:original=json.load(fh)
    source=cfg['source']
    ledger=dict(source=source,common_work={},families={},status='restoring')
    def write():
        p=out/'shared.tmp';p.write_text(json.dumps(ledger,sort_keys=True,allow_nan=False,indent=2)+'\n')
        p.replace(out/'shared.json')
    def charged(name,method):
        now=time.monotonic_ns()
        try:return method()
        finally:ledger['common_work'][name]=time.monotonic_ns()-now
    def timed_out(signum,frame):
        raise TimeoutError('the family reached its share of this public job')
    write()
    try:
        world=charged('one descriptor and actual polynomial restoration',lambda:ProjectiveWorld(original))
        if (world.digest!=source['metric'] or original['exclusive_science_ns']<source['last_return_cost_ns']
            or [b.get('accepted',0) for b in original['branches']]!=source['branch_updates']):
            raise ValueError('the measured H88 input differs from the recorded official parent')
        billed=sum(row[1] for row in original['costs'].values())
        actual=original['exclusive_science_ns']
        if any(count<0 or dt<0 for count,dt in original['costs'].values()) or billed>actual:
            raise ValueError('the restored H88 charge table is inconsistent')
        ledger['inherited_H88_accounting']=dict(exclusive_science_ns=actual,itemized_ns=billed,closing_clock_ns=actual-billed)
        print('ARCHIVED_H88_FINAL_SCIENCE_NS',actual,'ITEMIZED',billed,'CLOSING_CLOCK',actual-billed,flush=True)
        rules=[tuple(g) for g in cfg['grids']]
        if rules!=list(GRIDS):
            raise ValueError('both position programs must use identical actual material grids')
        grids=[charged('one complete projective polar and Cartesian chart pair '+str(i),
                       lambda r=r:world.chart(r)) for i,r in enumerate(rules)]
        ledger.update(status='restored',underlying_metric=world.digest,available_branches=world.available,
                      inherited_science_ns=original['exclusive_science_ns'],shared_science_ns=sum(ledger['common_work'].values()))
        write()
        jobs=[('free-cayley',lambda:cayley(world,grids,cfg,out/'free-cayley')),
              ('two-axes',lambda:two_axes(inputs,out/'two-axes',source['run'],source['sha256'],shared=world))]
        errors=[]
        for name,fn in jobs:
            rec=ledger['families'][name]=dict(status='running');write()
            signal.signal(signal.SIGALRM,timed_out)
            signal.alarm(int(cfg['family_wall_seconds']))
            try:fn();rec['status']='returned'
            except Exception as err:
                rec.update(status='interrupted',error=repr(err));errors.append((name,repr(err)))
            finally:signal.alarm(0)
            p=out/name/'summary.json'
            if p.is_file():
                with p.open() as fh:doc=json.load(fh)
                rec['new_science_ns']=doc.get('exclusive_science_ns',doc.get('new_exclusive_ns'))
            write()
        ledger['status']='completed' if not errors else 'both attempted with errors'
        write()
        if errors:raise RuntimeError(str(errors))
    except Exception as err:
        ledger['error']=repr(err);ledger['shared_science_ns']=sum(ledger['common_work'].values());write();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--config',required=True,type=Path)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--output',required=True,type=Path)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.inputs,a.output)

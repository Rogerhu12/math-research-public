#!/usr/bin/env python3
"""Resume the registered R262 nonlinear lineage from its actual prepared inputs.

Complete stages are reused only after field, grid, source query and parent
bindings match. Each newly accepted stage updates the local digest ledger.
The expensive G12 source stream may run concurrently with the first three
nonlinear stages. It must be complete before the fourth stage starts.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def field(result):
    return Path(str(result)+'.field.npz')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--bounded-final',action='store_true')
    p.add_argument('--single-band',action='store_true',
        help='Use the verified bounded derivative-block solver at all four original stages')
    p.add_argument('--historical-only',action='store_true',
        help='Stop on the first exact field SHA mismatch before using it as a historical parent')
    p.add_argument('--through',type=int,choices=range(1,5),default=4)
    p.add_argument('--wait-for-g12-source',action='store_true',
        help='Wait at stage four when a separate live job is still building its query report')
    a=p.parse_args()
    s,w=a.scripts.resolve(),a.work.resolve()
    stages=[w/n for n in ('h2-cold-cache-01','h2-c2-02','h2-c2-m48-03','h2-c2-m48-g12-04r1')]
    b=w/'h487-base'
    inputs=[b/'entire-half-grid.json',*[d/'grid.json' for d in stages[1:]]]
    reports=[b/'entire-half-exact-tail-queries.json']*3+[stages[-1]/'exact-tail-queries.json']
    final='3f95_r262_bounded_lm.py' if a.bounded_final else '2ecf-m12-h2-inplace-cached-lm.py'
    solvers=['2ecf-m12-h2-cached-direct-lm.py','2ecf-m12-h2-cached-direct-lm-v2.py',
             '2ecf-m12-h2-cached-direct-lm-v2.py',final]
    prior_path=s/'2ecf-r262-four-field-reconstruction.py'
    spec=importlib.util.spec_from_file_location('r262_lineage',prior_path)
    prior=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    prefix=w/'m12-prefix-data.npz.gz'
    if sha(prefix)!=prior.PREFIX_SHA:
        raise ValueError('Wrong original prefix')
    if a.single_band:
        solvers=['3f95_r262_stream_linear.py']*4
    common=['--scripts',s,'--data',prefix]
    def run(name,*args):
        print('STAGE',name,flush=True)
        subprocess.run([sys.executable,'-u',str(s/name),*map(str,args)],check=True)
    old=w/'zero-binding.json'
    zero=read(old)
    if zero['field_sha256']!=sha(field(old)) or zero['grid_sha256']!=sha(inputs[0]):
        raise ValueError('Invalid initial zero binding')
    import numpy as np
    mesh=read(inputs[0])['unit_mesh']
    with np.load(field(old),allow_pickle=False) as z:
        if (z['coefficients'].shape!=(486,98) or np.any(z['coefficients']) or
                not np.array_equal(z['unit_knots'],[0.]*6+mesh[1:-1]+[1.]*6) or
                not np.array_equal(z['planar_modes'],np.arange(-32,33)*3+1) or
                not np.array_equal(z['vertical_modes'],np.arange(33)*3)):
            raise ValueError('Initial data are not the declared R262 zero field')
    receipts=[]
    for i,(d,grid,report,solver) in enumerate(zip(stages,inputs,reports,solvers)):
        if i>=a.through:break
        while not report.is_file():
            if i!=3 or not a.wait_for_g12_source:
                raise FileNotFoundError(report)
            time.sleep(10)
        cache=Path(str(report)+'.npz')
        if read(report)['endpoint_cache_sha256']!=sha(cache):
            raise ValueError('Wrong source cache')
        transfer=d/'warm-transfer.json'
        initial=field(old)
        extra=[]
        if i:
            old_bounds=stages[i-1]/'correction-bounds.json'
            if not transfer.exists():
                run('6a65-m12-exact-radial-angular-warm-transfer.py','--scripts',s,
                    '--old-grid',inputs[i-1],'--old-field',field(old),'--old-result',old,
                    '--old-correction-bounds',old_bounds,'--new-grid',grid,'--out',transfer)
            # The frozen C2 consumer revalidates nested knots, full rows, and the
            # input/output data digests before consuming the transfer receipt.
            initial=field(transfer)
            tr=read(transfer)
            for key,path in [('old_field_sha256',field(old)),('old_grid_sha256',inputs[i-1]),
                             ('old_result_sha256',old),('new_grid_sha256',grid),
                             ('transferred_field_sha256',initial)]:
                if tr[key]!=sha(path):
                    raise ValueError('Wrong nested transfer: '+key)
            extra=['--transfer-receipt',transfer]
        result=d/'result.json'
        if not result.exists():
            run(solver,*common,'--grid',grid,'--query-report',report,'--query-cache',cache,
                '--initial-field',initial,'--initial-result',old,*extra,
                '--lambda-step','1e-12' if i==0 else '1e-13','--steps',1,
                '--hessian-step-cap','.05','--out',result)
        record=read(result)
        for key,path in [('field_sha256',field(result)),('grid_sha256',grid),
                         ('query_report_sha256',report),('query_cache_sha256',cache),
                         ('actual_initial_field_sha256',initial)]:
            if record[key]!=sha(path):
                raise ValueError('Wrong bound input: '+key)
        if record['accepted_steps_this_refinement']!=1:
            raise ArithmeticError('This stage did not accept its actual nonlinear step')
        if not i and record['actual_initial_result_sha256']!=sha(old):
            raise ValueError('Invalid cold parent result')
        if i:
            # The C2 wrapper's direct core sees the explicit binding, which
            # itself includes the true prior solver result and transfer hash.
            bind=Path(str(result)+'.initial-binding.json')
            binding=read(bind)
            if (binding['actual_old_result_sha256']!=sha(old) or
                    binding['actual_transfer_receipt_sha256']!=sha(transfer) or
                    binding['field_sha256']!=sha(initial)):
                raise ValueError('Invalid initial C2 warm binding')
        actual=record['field_sha256']
        row={'stage':d.name,'field':str(field(result)),'field_sha256':actual,
             'historical_sha256':prior.FIELD_DIGESTS[i],
             'historical_bytes_matched':actual==prior.FIELD_DIGESTS[i],
             'accepted_steps':record['accepted_steps_this_refinement'],
             'independent_observer_after':record['independent_observer_after'],
             'solver_source_sha256':record['script_sha256'],'record_sha256':sha(result)}
        if a.historical_only and actual!=prior.FIELD_DIGESTS[i]:
            raise ArithmeticError(f'Stage {i+1} actual SHA {actual} differs from historical {prior.FIELD_DIGESTS[i]}')
        receipts.append(row)
        tmp=w/'regenerated-fields.json.pending'
        tmp.write_text(json.dumps(receipts,indent=2,allow_nan=False)+'\n')
        os.replace(tmp,w/'regenerated-fields.json')
        print('ACTUAL_FIELD',json.dumps(row),flush=True)
        out=d/'correction-bounds.json'
        if not out.exists():
            run('6a65-m12-entire-half-continuous-correction-bounds.py',*common,
                '--grid',grid,'--field',field(result),'--result',result,'--out',out)
        old=result


if __name__=='__main__':
    main()

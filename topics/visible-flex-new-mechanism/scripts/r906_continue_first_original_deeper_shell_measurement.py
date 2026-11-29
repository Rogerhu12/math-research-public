"""Resume the original 177 scientific identity at the verified first unpaid chart."""
import argparse
import ast
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from completed_artifact_prefetch_20261128 import require
from r851_native_paid_book import plain, save_json
from r858_book_and_completed_donor import Paid, digest_file
from r906_actual_R895_fields_on_the_new_stationary_body import run
from r906_receive_all_9713_deeper_shell_units_and_original_checkpoint import ADMIN, FP, PARENT, REQUEST_PIN, SOURCE, pin, read

ROOT=Path('r906-r895-paid-state')
DOMAIN_ERRORS={cls.__name__:cls for cls in (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError)}


def domain_failure(row):
    expr=ast.parse(row['error'],mode='eval').body
    if (not isinstance(expr,ast.Call) or not isinstance(expr.func,ast.Name) or expr.keywords or
        expr.func.id not in DOMAIN_ERRORS):
        return None
    try:args=[ast.literal_eval(a) for a in expr.args]
    except (ValueError,SyntaxError):return None
    return DOMAIN_ERRORS[expr.func.id](*args)


def main(request,config):
    require(pin(request.read_bytes())==REQUEST_PIN,'original 177 request differs')
    req=read(request);opt=read(config)
    require(digest_file(config)==req['source_sha256'][str(config)] and opt['science_seconds']==2400,
            'original full clock and schedule differ')
    report=read(ADMIN/'complete-177-provider.json')
    budget=report['scientific_cost'];ledger=ROOT/'cost.jsonl'
    require(ledger.stat().st_size==budget['bytes'] and digest_file(ledger)==budget['sha256'] and
            (ROOT/'checkpoint.json').read_bytes()==(PARENT/'checkpoint.json').read_bytes(),
            'not the original charged ledger and live checkpoint')
    saved=read(ADMIN/'all-original-paid-names-and-hashes.json')
    old_failures={plain([x['kind'],x['key']]):x for x in report['failed']}
    first=[]
    native_log=Paid.log;native_unit=Paid.unit
    def checked_log(book,row):
        if row['event']=='start':
            if row['file'] in saved:
                raise RuntimeError('attempt to recharge a saved original result')
            if not first:
                new=[row['kind'],row['key']]
                if book.id!=FP or plain(new)!=plain(report['exact_next']):
                    raise RuntimeError('first unpaid unit differs: '+plain(new))
                first.append(row)
                save_json(ROOT/'verified-first-177-continuation-start.json',row)
        return native_log(book,row)
    def checked_unit(book,kind,key,make):
        token=plain([kind,key]);failure=old_failures.get(token)
        if failure is not None and failure['file'] not in saved:
            error=domain_failure(failure)
            if error is not None:raise error
        return native_unit(book,kind,key,make)
    with patch.object(Paid,'log',checked_log), patch.object(Paid,'unit',checked_unit):
        out=run(req,opt,ROOT)
    save_json(ROOT/'final.json',out)
    with ledger.open('rb') as f:
        left=budget['bytes']
        import hashlib
        cost_hash=hashlib.sha256()
        while left:
            piece=f.read(min(left,2**20));require(piece,'truncated original cost prefix')
            left-=len(piece);cost_hash.update(piece)
        require(cost_hash.hexdigest()==budget['sha256'],'original cost prefix was changed')
        new_saved=0;new_cost=0.;starts=0
        for raw in f:
            row=json.loads(raw)
            require(row['file'] not in saved,'duplicate original fee')
            if row['event']=='start':starts+=1
            elif row['event'] in ('saved','failed'):
                new_saved+=int(row['event']=='saved');new_cost+=row['seconds']
    require(new_saved==out['new_units'] and new_cost==out['new_exclusive_seconds'] and
            (bool(first)==bool(starts)),'new allocation totals differ from the charged ledger')
    summ=dict(original=SOURCE,identity=FP,prior_units=9713,prior_seconds=report['exclusive_seconds'],
              new_units=new_saved,new_exclusive_seconds=new_cost,total_saved_units=9713+new_saved,
              first_new=first[0] if first else None,actual_native_final=out)
    save_json(ROOT/'complete-177-continuation.json',summ)
    print('R906_CONTINUATION '+plain(summ),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--request-path',type=Path,required=True)
    cli.add_argument('--config',type=Path,required=True)
    a=cli.parse_args()
    main(a.request_path,a.config)

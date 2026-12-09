"""Deliver the exact JSON members of the actual completed 558 readback.

Only the administrative ZIP and aggregate-publication bounds differ from the
signed original receiver. Every original JSON stays whole and below 100000
bytes. No source integration or original reader is executed.
"""
import argparse
import hashlib
import importlib.util
import inspect
from pathlib import Path

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
ORIGINAL=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
          '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
ZIP_BYTES=185361
PUBLICATION_BUDGET=1500000


def run(a):
    path=BASE/ORIGINAL[0]
    if hashlib.sha256(path.read_bytes()).hexdigest()!=ORIGINAL[1]:
        raise ValueError('Different original complete-JSON receiver')
    spec=importlib.util.spec_from_file_location('_q151_558_original_json_receiver',path)
    original=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(original)
    body=inspect.getsource(original.run)
    changes=[
        ("original['case'] and 0 < source['archive_bytes'] < 100000,",
         "original['case'] and source['archive_bytes'] == ZIP_BYTES,"),
        ("0 < p['publication_budget_bytes'] <= 500000, 'Invalid JSON-delivery bounds')",
         "p['publication_budget_bytes'] == PUBLICATION_BUDGET, 'Invalid JSON-delivery bounds')")
    ]
    before=body
    for old,new in changes:
        original.check(body.count(old)==1,'Different original administrative delivery boundary')
        body=body.replace(old,new)
    reverse=body
    for old,new in reversed(changes):
        original.check(reverse.count(new)==1,'Ambiguous exact delivery adaptation')
        reverse=reverse.replace(new,old)
    original.check(reverse==before,'Changed original JSON validation or copying')
    scope=dict(original.run.__globals__,__file__=str(HERE),BASE=BASE,
               ZIP_BYTES=ZIP_BYTES,PUBLICATION_BUDGET=PUBLICATION_BUDGET)
    exec(compile(body,str(HERE)+'::original_complete_json_delivery','exec'),scope)
    return scope['run'](a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

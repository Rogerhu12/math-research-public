"""Reopen the embedded R893, R884 and R879 donors and stage the first R906 checkpoint."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace
from unittest.mock import patch

from completed_artifact_prefetch_20261128 import require
from r851_native_paid_book import save_json
import r895_reopen_complete_R893_and_embedded_R884_originals as parent
from r906_receive_all_9713_deeper_shell_units_and_original_checkpoint import (
    ADMIN, ARCHIVE, FP, NATIVE, PARENT, SOURCE, get_original, read)


def prepare(request,endpoint,target,same):
    report=get_original(request,endpoint)
    req=read(request);scope=req['scope']
    previous=scope['actual_r893']
    old=PARENT/'previous-natural'/str(previous['run_id'])
    def use_embedded(spec,path):
        require(spec==previous and not path.exists(),'embedded source request differs')
        os.link(old/'complete-R893-original.zip',path)
        return read(old/'whole-transfer.json')
    original_receivers=SimpleNamespace(
        provider=Path(scope['original_R893_provider']),endpoint=Path(scope['original_R893_final']),
        request=Path(scope['original_R893_request']),out=Path('r906-177-reopened-ancestors'))
    with patch.object(parent,'receive',use_embedded):
        parent.restore(original_receivers)
    require((Path('r895-parent-r893')/'complete-R893-receipt.json').read_bytes()==
            (old/'complete-R893-receipt.json').read_bytes(),'reopened embedded original inventory differs')
    destination=target/'previous-natural'/str(SOURCE['run_id'])
    destination.mkdir(parents=True,exist_ok=False)
    os.link(ARCHIVE,destination/'complete-R906-177-original.zip')
    for item in ADMIN.iterdir():
        if item.is_file():os.link(item,destination/item.name)
    target.mkdir(exist_ok=True)
    if same:
        units=target/'units';units.mkdir(exist_ok=False)
        for item in (PARENT/'units').iterdir():
            require(item.is_file() and not item.is_symlink(),'unexpected native operand path')
            os.link(item,units/item.name)
        for name in NATIVE:
            require(not (target/name).exists(),'native state already installed '+name)
            shutil.copyfile(PARENT/name,target/name)
        for item in PARENT.glob('*.json'):
            if item.name in NATIVE or item.name in ('native-upload-bootstrap.json','verified-python-source-bindings.json'):
                continue
            require(not (target/item.name).exists(),'different native scientific root '+item.name)
            shutil.copyfile(item,target/item.name)
    save_json(destination/'original-restoration.json',dict(original=SOURCE,identity=FP,
        current_checkpoint_installed=same,original_arrays=report['paid'],past_new_science=0,
        original_fee_journal=report['scientific_cost'],original_unpaid=report['exact_next']))


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    cli=argparse.ArgumentParser()
    for name in ('request','endpoint','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--same',action='store_true')
    args=cli.parse_args()
    prepare(args.request,args.endpoint,args.out,args.same)

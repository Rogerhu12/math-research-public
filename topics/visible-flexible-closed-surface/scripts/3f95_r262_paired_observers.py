"""Evaluate the two complete independent observers using one immutable physical background per block."""
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import zipfile
import numpy as np

HERE=Path(__file__).resolve().parent
BACKWARD='b992377b93e4b3441f9587b878c0a26627a674968bae8f019912803ae7403e96'
EXTERNAL='8c3dafd83b57dd7a523b454c355e7a35979641ed445b948ba0955455af5d836c'


def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def mapped_tail(cls,report,cache):
    record=json.loads(Path(report).read_text())
    digest=sha(cache)
    if record['endpoint_cache_sha256']!=digest:raise ValueError('Wrong tail query source')
    folder=Path(os.environ['R262_MAPPED_SOURCE'])/digest
    folder.mkdir(parents=True,exist_ok=True)
    target=folder/'coefficients.npy'
    receipt=folder/'coefficient-file.json'
    with (folder/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if receipt.is_file():
            row=json.loads(receipt.read_text())
            if row['source']!=digest or not target.is_file() or sha(target)!=row['npy_sha256']:
                raise ValueError('Corrupted mapped physical array')
        else:
            with zipfile.ZipFile(cache) as z:
                info=z.getinfo('coefficients.npy')
                temp=folder/'incoming.npy'
                with z.open(info) as stream,temp.open('wb') as out:
                    shutil.copyfileobj(stream,out,1<<17)
                if temp.stat().st_size!=info.file_size:raise EOFError('Incomplete native NPY')
            os.replace(temp,target)
            row=dict(source=digest,npy_sha256=sha(target))
            pending=receipt.with_suffix('.pending')
            pending.write_text(json.dumps(row)+'\n')
            os.replace(pending,receipt)
    obj=cls.__new__(cls)
    obj.coefficients=np.load(target,allow_pickle=False,mmap_mode='r')
    with np.load(cache,allow_pickle=False) as z:
        obj.pm=z['planar_modes'].copy();obj.hm=z['height_modes'].copy()
        obj.lookup={str(k):j for j,k in enumerate(z['query_fraction'])}
    obj.record=record;obj.cache_path=Path(cache)
    return obj


def paired(stream,basis,nodes,weights,source,left,right,angles,block):
    path=HERE/'3f95_r262_external_training.py'
    if sha(path)!=EXTERNAL:raise ValueError('Different original observer record')
    spec=importlib.util.spec_from_file_location('physical_observer_binding',path)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    inputs=(left,right)
    ids=[old.ident(basis,nodes,weights,source,x,angles,block) for x in inputs]
    dirs=[Path(os.environ['R262_FRONTAL_WORK'])/('observe-'+binding) for binding in ids]
    for loc in dirs:loc.mkdir(parents=True,exist_ok=True)
    totals=[None,None]
    for j,sl in enumerate(stream.chunks(len(nodes),block)):
        rows=[None,None];missing=[]
        pending=[folder/f'row-{j:04d}.json' for folder in dirs]
        for k,p in enumerate(pending):
            if p.is_file():
                rec=json.loads(p.read_text())
                if rec['binding']!=ids[k] or rec['j']!=j:raise ValueError('Different observer row')
                rows[k]=rec['stat']
            else:missing.append(k)
        if missing:
            base,bb=source(nodes[sl],angles)
            matrices=basis.matrices(nodes[sl])
            for q,k in enumerate(missing):
                actual=base if q==len(missing)-1 else base.copy()
                actual+=stream.packet(basis,matrices,inputs[k],angles)
                rows[k]=stream.bvp.statistics(actual,bb,weights[sl])
                p=pending[k];temp=p.with_suffix('.pending')
                temp.write_text(json.dumps(dict(binding=ids[k],j=j,stat=rows[k]),allow_nan=False)+'\n')
                os.replace(temp,p)
                del actual
            del base,bb,matrices
        for k in range(2):totals[k]=stream.merge_statistics(totals[k],rows[k],sl.start)
        if j%24==0:print(json.dumps(dict(stage='original-paired-independent',block=j,rows=sl.stop,total=len(nodes))),flush=True)
    return totals


def install(base_source):
    before='before_obs=stream.observe(basis,oz,ow,position,initial,ON,args.block)'
    after='after_obs=stream.observe(basis,oz,ow,position,coeff,ON,args.block)'
    additions=("    replace("+repr(before)+','+repr('before_obs,after_obs=technical_pair(stream,basis,oz,ow,position,initial,coeff,ON,args.block)')+")\n"+
               "    replace("+repr(after)+','+repr('# Both independent fields already observed')+")\n"+
               "    replace('tail=core.TailQueries(args.query_report,args.query_cache)',"+
               "'tail=technical_tail(core.TailQueries,args.query_report,args.query_cache)')\n"+
               "    env=vars(core)\n    env.update(technical_pair=paired,technical_tail=mapped_tail)")
    if base_source.count('    env=vars(core)')!=1:raise ValueError('Different original instrumentation')
    return base_source.replace('    env=vars(core)',additions)


def main():
    path=HERE/'3f95_r262_checkpoint_backward.py'
    if sha(path)!=BACKWARD:raise ValueError('Different reverse solve')
    src=path.read_text()
    old="exec(compile(source.replace(old,'original=resumable(front,globals())'),str(base),'exec'),env)"
    new="env.update(paired=paired,mapped_tail=mapped_tail)\n    exec(compile(install(source).replace(old,'original=resumable(front,globals())'),str(base),'exec'),env)"
    if src.count(old)!=1:raise ValueError('Different original checkpoint hook')
    env=dict(__name__='__main__',__file__=str(path),paired=paired,mapped_tail=mapped_tail,install=install)
    exec(compile(src.replace(old,new),str(path),'exec'),env)

if __name__=='__main__':main()

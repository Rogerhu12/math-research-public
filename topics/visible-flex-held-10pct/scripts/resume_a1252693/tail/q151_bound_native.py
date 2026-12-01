"""Recover a verified physical batch from its immutable source template and a saved all-node state."""
import argparse
import hashlib
import json
import struct
import subprocess
import sys
from pathlib import Path
import numpy as np
from q151_binary_shooting import Batch, file_sha, read, zipped
from q151_deep_qr import solve_graph


def bound_batch(work, out, wire):
    root=work/'native-fields'; first=root/'0001-jac-input.bin'
    record=next(v for v in map(json.loads,(root/'events.jsonl').read_text().splitlines())
                if v['event']=='batch_start' and v['call']==1 and v['withJac'])
    assert file_sha(first)==record['input']['sha256']
    b=Batch.__new__(Batch); b.work=work; b.out=out; b.wire=wire; b.count=0; b.graph_qr=True
    b.raw=(root/'static-template.bin').read_bytes(); cfg=read(work/'runtime.json')
    meta=zipped(root/'static-metadata.json.gz'); stages=meta['stages']; b.n=len(stages)
    b.off=[s['initialOffset'] for s in stages];b.ratio=np.asarray([s['portRatio'] for s in stages])
    bind=read(work/'binding.json'); b.zero=read(work/'ready.json')['cut']['radius']
    b.q=np.asarray(bind['computational_H'])/b.zero**4; b.m=len(b.q)
    assert b.n==144*cfg['depth'] and b.m==cfg['modes'] in (24,32,40,42,44,48)
    b.graph=read(work/'graph.json');b.g=np.asarray(b.graph['graphs'][-1])
    b.scale=np.empty(b.n+1);b.scale[0]=max(1e-250,max(abs(b.q)))
    gains=np.asarray(b.graph['gains'])
    for i in range(b.n):b.scale[i+1]=b.scale[i]/abs(gains[i,0])
    return b


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','root','state','wire','blocks'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--expected-input-sha',required=True)
    p.add_argument('--partial',type=Path)
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--span',type=int,default=24)
    a=p.parse_args(); w=a.work.resolve();out=a.root.resolve();wire=a.wire.resolve();wire.mkdir(exist_ok=True,parents=True)
    b=bound_batch(w,out,wire);Y=np.load(a.state)['states']
    assert Y.shape==(b.n+1,2*b.m) and np.isfinite(Y).all()
    buf=bytearray(b.raw);struct.pack_into('<i',buf,40,1)
    for i,off in enumerate(b.off):buf[off:off+16*b.m]=np.asarray(Y[i+1],'<f8').tobytes()
    t=hashlib.sha256(buf[:44]);t.update(memoryview(buf)[108:]);token=t.hexdigest();buf[44:108]=token.encode()
    assert hashlib.sha256(buf).hexdigest()==a.expected_input_sha
    inp=wire/'004.input';dest=wire/'004.output'
    if not inp.exists():inp.write_bytes(buf)
    assert file_sha(inp)==a.expected_input_sha
    del buf
    if not dest.with_suffix('.output.parallel.json').exists():
        cmd=[sys.executable,Path(__file__).with_name('q151_resume_batch.py'),'--work',w,'--input',inp,'--output',dest,'--blocks',a.blocks,'--workers',str(a.workers),'--span',str(a.span)]
        if a.partial:cmd+=['--partial',a.partial]
        subprocess.run(cmd,check=True)
    source=read(dest.with_suffix('.output.parallel.json'))
    assert source['success'] and source['all_original_stage_payloads_verified'] and source['with_jacobian'] and source['native_cli']['sha256']==file_sha(w/'batch')
    b.first_output=dest;b.record=dict(payload_token=token,input={'sha256':a.expected_input_sha},output=source['complete_output'])
    ev=b.run(Y,True,True);assert ev['norm']==max(ev['blocks'].values())<1e-9 and min(ev['A'],ev['D'])>0
    row={k:v for k,v in ev.items() if k not in ('r','cut','end','J')};row.update(fresh_jacobian=True,accepted_node_state=file_sha(a.state),native_recovery_source=file_sha(dest.with_suffix('.output.parallel.json')))
    (out/'verified-root-residual.json').write_text(json.dumps(row,indent=2)+'\n');print(row,flush=True)
    del b.raw
    graph,err=solve_graph(b,ev['J'],ev,tangent=True,save_full_tangent=True)
    tmp=out/'verified-state.partial'
    with tmp.open('wb') as f:np.savez_compressed(f,states=Y,graph=graph,physical_computational_H=b.q*b.zero**4,linear_backward_error=err)
    history=read(out/'history.json');history=[v for v in history if v['input_fingerprint']!=token]+[row]
    (out/'history.json').write_text(json.dumps(history,indent=2)+'\n');tmp.replace(out/'verified-state.npz');print('all-node backward error',err,flush=True)

if __name__=='__main__':main()

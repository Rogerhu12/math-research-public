"""Partition one genuine native F/J input and reconstruct every original row without evaluating a second root."""
import argparse
import concurrent.futures
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import struct
import subprocess
import sys

import numpy as np


def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def read(p):return json.loads(p.read_bytes())


def write(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')


def native_wire(model):
    p=model/'native-source-template/parallel_native_batch.py'
    spec=importlib.util.spec_from_file_location('published_original_wire_parser',p)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod,p


def bind(work,original,final,steps=1024):
    note=read(original/'accepted-final-input.json')
    assert (note['steps'],note['rows'])==(steps,1153*64)
    binding=read(work/'binding.json');registered=read(original.parent/'prior.json');row=note['raw_state_only']
    assert registered['steps']==steps and registered['field']==note['field']==binding['annulus_sha256']
    assert registered['metric']==note['metric']==binding['annulus_geometry']
    assert registered['binding']==note['binding']==digest(work/'binding.json') and note['original_cli']==digest(work/'batch')
    assert not row['fresh_jacobian'] and row['norm']==max(row['blocks'].values())<1e-9 and row['blocks']['cut']==0 and min(row['A'],row['D'])>0
    assert note['state_sha256']==digest(original/note['state'])
    fmt,p=native_wire(work);assert digest(p)==note['parent_parallel_source']
    inp=final/'004.input';assert digest(inp)==note['original_input']
    data=inp.read_bytes();shape=fmt.split_wire(data)
    assert (shape['count'],shape['modes'],shape['jac'])==(1152,32,1) and shape['token'].decode()==note['original_token']
    check=hashlib.sha256(data[:44]);check.update(memoryview(data)[108:]);assert check.hexdigest()==note['original_token']
    with np.load(original/note['state']) as z:
        y=z['states'];assert y.shape==(1153,64) and np.isfinite(y).all()
        for i,(start,end) in enumerate(shape['spans']):
            assert data[start+8:start+520]==np.ascontiguousarray(y[i+1],dtype='<f8').tobytes()
    return note,fmt,data,shape


def group_input(data,shape,indices):
    h=bytearray(shape['header']);struct.pack_into('<i',h,36,len(indices));h[44:108]=b'0'*64
    for i in indices:
        start,end=shape['spans'][i];h.extend(memoryview(data)[start:end])
    tok=hashlib.sha256(h).hexdigest();h[44:108]=tok.encode()
    return h,tok


def records(blob,indices,key,m,step_counts):
    width=8+(2*m+2)*(1+2*m)*8+64
    assert blob[:88]==b'VFN4OUT1'+struct.pack('<4i',1,m,len(indices),1)+key.encode()
    assert len(blob)==88+len(indices)*width
    for local,i in enumerate(indices):
        rec=memoryview(blob)[88+local*width:88+(local+1)*width]
        assert struct.unpack_from('<2i',rec)==(local,0)
        assert np.isfinite(np.frombuffer(rec,'<f8',(2*m+2)*(1+2*m),8)).all()
        stats=struct.unpack_from('<3Q5d',rec,len(rec)-64)
        assert stats[0]==4*step_counts[i] and np.isfinite(stats[3:]).all() and stats[6]>0
        yield i,bytes(rec[4:])


def run(a):
    r=a.root.resolve();steps=a.steps;stage=r/f'fine-science/steps-{steps}';w=r/f'working-{steps}/native';original=stage/'original-root';final=stage/'wire/final'
    receipt,fmt,data,shape=bind(w,original,final,steps);n=shape['count'];m=shape['modes']
    step_counts=[struct.unpack_from('<i',data,start)[0] for start,_ in shape['spans']]
    span=12;pieces=a.pieces;groups=[list(range(lo,min(lo+span,n))) for lo in range(0,n,span)]
    def identity():return dict(original_input=receipt['original_input'],original_token=receipt['original_token'],state_sha256=receipt['state_sha256'],
                               original_cli=receipt['original_cli'],source=digest(Path(__file__)),original_wire_parser=receipt['parent_parallel_source'],
                               pieces=pieces,span=span,stages=n,modes=m)
    folder=r/f'rk{steps}-shards'
    if a.phase=='part':
        idx=a.index;assert 0<=idx<pieces;out=folder/f'part-{idx}';out.mkdir(exist_ok=True,parents=True)
        def evaluate(pair):
            group,ids=pair;payload,tok=group_input(data,shape,ids);ip=out/f'{group:03d}.input';op=out/f'{group:03d}.output'
            tmp=op.with_suffix('.in-progress')
            side=op.with_suffix('.json')
            if op.exists() and side.exists() and read(side).get('original_input')==receipt['original_input']:
                # Only a file with an accompanying original execution receipt can be reused.
                preceding=read(op.with_suffix('.json'))
                assert preceding['token']==tok and preceding['original_input']==receipt['original_input']
                assert preceding['input_sha256']==hashlib.sha256(payload).hexdigest() and preceding['output_sha256']==digest(op)
                assert preceding['original_cli']==receipt['original_cli']
            else:
                ip.write_bytes(payload);subprocess.run([w/'batch',ip,tmp],check=True);os.replace(tmp,op);ip.unlink()
            for _ in records(op.read_bytes(),ids,tok,m,step_counts):pass
            item=dict(group=group,stages=ids,token=tok,original_input=receipt['original_input'],original_cli=receipt['original_cli'],
                      input_sha256=hashlib.sha256(payload).hexdigest(),output_sha256=digest(op))
            write(op.with_suffix('.json'),item);return item
        assigned=[(i,g) for i,g in enumerate(groups) if i%pieces==idx]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            computed=list(pool.map(evaluate,assigned))
        write(out/'return.json',dict(**identity(),index=idx,groups=computed))
        return
    all_parts=[read(folder/f'part-{i}/return.json') for i in range(pieces)];owned={}
    for i,part in enumerate(all_parts):
        assert part['index']==i and all(part[k]==v for k,v in identity().items())
        assert [x['group'] for x in part['groups']]==list(range(i,len(groups),pieces))
        for row in part['groups']:
            group=row['group'];assert group not in owned and row['stages']==groups[group]
            owned[group]=(i,row)
    assert set(owned)==set(range(len(groups)))
    out=final/'004.output';tmp=out.with_suffix('.assembled');emitted=0
    with tmp.open('wb') as dest:
        dest.write(b'VFN4OUT1'+struct.pack('<4i',1,m,n,1)+shape['token'])
        for group,ids in enumerate(groups):
            i,row=owned[group];payload,tok=group_input(data,shape,ids);p=folder/f'part-{i}/{group:03d}.output'
            assert row==read(p.with_suffix('.json')) and row['token']==tok and row['input_sha256']==hashlib.sha256(payload).hexdigest()
            assert row['original_input']==receipt['original_input'] and row['original_cli']==receipt['original_cli'] and row['output_sha256']==digest(p)
            for j,body in records(p.read_bytes(),ids,tok,m,step_counts):
                assert j==emitted;dest.write(struct.pack('<i',j));dest.write(body);emitted+=1
    assert emitted==n;os.replace(tmp,out)
    fmt,path=native_wire(w)
    packet=dict(success=True,parent_returncode=0,with_jacobian=True,all_original_stage_payloads_verified=True,
                original_input=fmt.reference(final/'004.input'),complete_output=fmt.reference(out),
                native_cli=fmt.reference(w/'batch'),source=fmt.reference(Path(__file__)),parent_parallel_source=fmt.reference(path),
                stages=n,modes=m,completed_original_records=n,computed_additional_records=0,
                disjoint_shard_receipts=[digest(folder/f'part-{i}/return.json') for i in range(pieces)])
    write(out.with_suffix('.output.parallel.json'),packet)
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'resume_a1252693/tail'))
    from q151_step_refine import authentic_jacobian,residual_word_receipt
    from q151_bound_native import bound_batch
    from q151_deep_qr import solve_graph
    from q151_affine_deep_warm import public_row
    batch=bound_batch(w,original,stage/'wire')
    with np.load(original/receipt['state']) as z:y=z['states']
    assert y[0,:batch.m].tobytes()==batch.q.tobytes() and batch.n==1152 and batch.m==32
    grids=read(original/'step-grids.json')
    assert grids['previous_FJ']==read(stage/'prior.json')['prior_final_FJ'] and grids['original_cusp_interval_starts_strictly_nested'] and grids['fine_only_points']>0
    f=authentic_jacobian(batch,y,final,4,span);earlier=receipt['raw_state_only']
    residuals=residual_word_receipt(f);assert residuals==receipt['raw_residual_words']
    assert [residuals[k]['shape'] for k in ('r','cut','end')]==[[1152,64],[32],[32]]
    assert f['blocks']==earlier['blocks'] and (f['A'],f['D'])==(earlier['A'],earlier['D']) and min(f['A'],f['D'])>0 and f['norm']<1e-9
    assert f['input_fingerprint']==receipt['original_token'] and f['output_sha256']==digest(out)
    history=read(original/'history.json');assert history[-1]==earlier
    last=public_row(f);last.update(fresh_jacobian=True,accepted_node_state=receipt['state_sha256']);history[-1]=last
    G,error=solve_graph(batch,f['J'],f,tangent=True,save_full_tangent=True)
    np.savez_compressed(original/'verified-state.npz',states=y,graph=G,physical_computational_H=batch.q*batch.zero**4,linear_backward_error=error)
    write(original/'history.json',history)
    write(original/'return.json',dict(verified=True,nonlinear_steps=steps,field=receipt['field'],metric=receipt['metric'],
          root=digest(original/'verified-state.npz'),all_node_tangents=digest(original/'node-tangents.npz'),fine_original_blocks=f['blocks'],
          final_input=digest(final/'004.input'),final_output=digest(out),final_stage_receipt=digest(out.with_suffix('.output.parallel.json')),
          frozen_state=receipt['state_sha256'],all_73792_original_residual_words=residuals,disjoint_shard_receipts=packet['disjoint_shard_receipts']))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    p.add_argument('--phase',choices=('part','finish'),required=True);p.add_argument('--index',type=int,choices=range(8))
    p.add_argument('--steps',type=int,choices=(1024,2048),default=1024);p.add_argument('--pieces',type=int,choices=(4,8),default=4)
    run(p.parse_args())

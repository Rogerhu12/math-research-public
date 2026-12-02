"""Read an already completed original state-only angular lift at every physical stage, with no second flow evaluation."""
import argparse
import gzip
import hashlib
import importlib.util
import json
import mmap
from pathlib import Path
import struct

import numpy as np


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def words(values):return np.ascontiguousarray(values,dtype='<f8').tobytes()


def scan(native,inp,out,low):
    reg=read(native.parent/'fixed-input.json');orig=read(native/'initial-export.json')
    assert reg['first']==orig and reg['binding']==sha(native/'binding.json')
    source=read(native/'binding.json');radius=read(native/'ready.json')['cut']['radius'];m=reg['output_modes'];k=2*m;n=1152
    assert m in (40,48) and reg['input_modes']==32 and native.parent==inp.parents[2]
    packet=read(out.with_suffix('.output.parallel.json'))
    assert packet['success'] and not packet['with_jacobian'] and packet['modes']==m and packet['stages']==n
    assert packet['all_original_stage_payloads_verified'] and packet['original_input']['sha256']==sha(inp) and packet['complete_output']['sha256']==sha(out)
    assert packet['native_cli']['sha256']==sha(native/'batch')
    p=native/'native-source-template/parallel_native_batch.py';spec=importlib.util.spec_from_file_location('actual_raw_wire',p)
    fmt=importlib.util.module_from_spec(spec);spec.loader.exec_module(fmt)
    assert sha(p)==packet['parent_parallel_source']['sha256']
    meta=native/'native-fields/static-metadata.json.gz';assert sha(meta)==orig['original_static']['native-fields/static-metadata.json.gz']
    stages=json.loads(gzip.decompress(meta.read_bytes()))['stages'];rho=np.array([v['portRatio'] for v in stages]);graph=read(native/'graph.json')
    q=np.array(source['computational_H'])/radius**4
    scales=np.empty(n+1);scales[0]=max(1e-250,max(abs(q)));g=np.array(graph['graphs'][-1]);gain=np.array(graph['gains'])[:,0]
    for i in range(n):scales[i+1]=scales[i]/abs(gain[i])
    y=np.zeros((n+1,k));y[0,:m]=q
    with inp.open('rb') as stream,mmap.mmap(stream.fileno(),0,access=mmap.ACCESS_READ) as raw:
        s=fmt.split_wire(raw);assert s['modes']==m and not s['jac'] and s['count']==n;token=s['token']
        h=hashlib.sha256(raw[:44]);h.update(memoryview(raw)[108:]);assert h.hexdigest().encode()==token
        for i,(off,end) in enumerate(s['spans']):y[i+1]=np.frombuffer(raw[off+8:off+8+k*8],'<f8')
    assert not np.any(y[:,32:m]) and not np.any(y[:,m+32:])
    if low is not None:
        assert sha(low)==reg['lower_root']
        with np.load(low) as z:Y=z['states']
        assert Y.shape==(n+1,64) and words(y[1:,:32])==words(Y[1:,:32]) and words(y[1:,m:m+32])==words(Y[1:,32:]) and words(q[:32])==words(Y[0,:32])
        y[0,m:m+32]=Y[0,32:]
    stride=8+(k+2)*8+64;res=np.empty((n,k));A=D=float('inf')
    with out.open('rb') as f:
        assert f.read(88)==b'VFN4OUT1'+struct.pack('<4i',1,m,n,0)+token
        for i in range(n):
            row=f.read(stride);assert len(row)==stride and struct.unpack_from('<2i',row)==(i,0)
            v=np.frombuffer(row,'<f8',k+2,8)[:k].copy();v[m:]/=rho[i];assert np.isfinite(v).all()
            res[i]=(v-y[i])/scales[i];stats=struct.unpack_from('<3Q5d',row,stride-64);A=min(A,stats[3]);D=min(D,stats[4])
        assert not f.read(1) and min(A,D)>0
    def peak(first,last,start=0):
        v=res[start:,first:last];i,j=np.unravel_index(np.argmax(abs(v)),v.shape);x=float(v[i,j])
        return dict(absolute=abs(x),signed_hex=x.hex(),stage=int(i+start),mode=2*(1+(first+int(j))%m))
    d=dict(field=reg['fixed_reference_field'],metric=reg['fixed_metric'],modes=m,depth=8,original_stages=n,registered_native_first_input=orig['authenticated_original_first_input'],fixed_input=sha(native.parent/'fixed-input.json'),
           original_probe_input=sha(inp),input_fingerprint=token.decode(),original_probe_output=sha(out),original_parallel_receipt=sha(out.with_suffix('.output.parallel.json')),
           added_height=peak(32,m),added_momentum=peak(m+32,k),retained_height=peak(0,32),retained_momentum_starting_at_stage_one=peak(m,m+32,1),
           guard_A=A,guard_D=D,cut=0.,far=float(np.max(abs(y[-1,m:]-g*y[-1,:m]))/scales[-1]))
    if low is not None:
        d.update(lower_full_root=sha(low),lower_state_zero_sha=hashlib.sha256(Y[0].astype('<f8').tobytes()).hexdigest(),
                 lifted_node_zero_sha=hashlib.sha256(y[0].astype('<f8').tobytes()).hexdigest(),
                 stage_zero_retained_height=float(np.max(abs(res[0,:32]))),stage_zero_added_height=float(np.max(abs(res[0,32:m]))),
                 stage_zero_retained_momentum=float(np.max(abs(res[0,m:m+32]))),stage_zero_added_momentum=float(np.max(abs(res[0,m+32:]))),
                 retained_momentum=peak(m,m+32),shooting=float(np.max(abs(res))))
    return d


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('native','input','output','report'):p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--lower-root',type=Path);a=p.parse_args()
    d=scan(a.native.resolve(),a.input.resolve(),a.output.resolve(),a.lower_root)
    a.report.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d),flush=True)

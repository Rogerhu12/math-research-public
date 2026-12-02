"""Read only the accepted original high angular runs, the lower center, and its order-independent physical ratios."""
import argparse
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module


def main(a):
    root=a.lower;anchor=load('anchor_replay',a.anchor);parse=load('paid_wire',a.parser)
    digest=anchor.digest;read=anchor.read;n=1152
    low_static=root/'native/native-fields/static-metadata.json.gz'
    assert digest(low_static)==read(root/'native/initial-export.json')['original_static']['native-fields/static-metadata.json.gz']
    metadata=json.loads(gzip.decompress(low_static.read_bytes()));st=metadata['stages']
    rho=np.array([s['portRatio'] for s in st]);gains=np.array(read(root/'native/graph.json')['gains'])[:,0]
    assert metadata['scope']['M']==32 and np.array_equal(np.flatnonzero(rho!=1),np.arange(0,n,144))
    with np.load(root/'root-quad/verified-state.npz') as ar:low_y=ar['states']
    assert digest(root/'root-quad/verified-state.npz')==read(root/'root-quad/return.json')['root']
    low_q=np.array(read(root/'native/binding.json')['computational_H'])/read(root/'native/ready.json')['cut']['radius']**4
    assert anchor.binary64_words(low_y[0,:32])==anchor.binary64_words(low_q)
    fixed_scales=np.empty(n+1);fixed_scales[0]=max(1e-250,max(abs(low_q)))
    for i in range(n):fixed_scales[i+1]=fixed_scales[i]/abs(gains[i])
    states=[(32,low_y)];levels=[]
    for m in (40,48):
        src=a.original/str(m);native=src/'native';raw=src/'original-root';wire=src/'wire/final/004.output';inp=wire.with_suffix('.input')
        packet=read(wire.with_suffix('.output.parallel.json'));rr=read(raw/'return.json');hi=read(raw/'history.json')[-1]
        assert packet['success'] and packet['all_original_stage_payloads_verified'] and packet['with_jacobian'] and packet['stages']==n and packet['modes']==m
        assert digest(a.parser)==packet['parent_parallel_source']['sha256'] and rr['root']==digest(raw/'verified-state.npz')
        assert rr['final_original_input']==digest(inp)==packet['original_input']['sha256']
        assert rr['final_original_output']==digest(wire)==packet['complete_output']['sha256']
        fixed=read(src/'fixed-input.json');ready=read(native/'ready.json');binding=read(native/'binding.json')
        assert fixed['graph']==digest(native/'graph.json') and fixed['binding']==digest(native/'binding.json')
        assert ready['parameters']['a']==metadata['physicalParameters']['a'] and rr['source_root']==read(root/'root-quad/return.json')['root']
        # The original fixed family has the same radius, all coefficient words, physical grid, and ratio at each angular order.
        full_template=read(native/'initial-export.json')['original_static']['native-fields/static-template.bin']
        identity=read(a.templates/f'template-{m}.json')
        assert identity['reconstructed_static']==full_template
        graph=read(native/'graph.json');assert np.array_equal(np.array(graph['gains'])[:,0],gains)
        q=np.array(binding['computational_H'])/ready['cut']['radius']**4;g=np.array(graph['graphs'][-1])
        scales=np.empty(n+1);scales[0]=max(1e-250,max(abs(q)))
        for i in range(n):scales[i+1]=scales[i]/abs(gains[i])
        assert anchor.binary64_words(q[:32])==anchor.binary64_words(low_q) and not np.any(q[32:])
        assert anchor.binary64_words(scales)==anchor.binary64_words(fixed_scales)
        with np.load(raw/'verified-state.npz') as ar:y=ar['states'];h=ar['physical_computational_H']
        assert anchor.binary64_words(h)==anchor.binary64_words(q*ready['cut']['radius']**4)
        orig,A,D=anchor.stream_original_rows(m,inp,wire,parse,st,rho,q,scales,g,y,hi)
        can=y.copy();can[0,:m]=q;new={**hi,'blocks':{**orig,'cut':0.}}
        after,A2,D2=anchor.stream_original_rows(m,inp,wire,parse,st,rho,q,scales,g,can,new)
        assert (A,D)==(A2,D2)
        states.append((m,can));levels.append(dict(m=m,root=rr['root'],F=rr['final_original_output'],input=rr['final_original_input'],
            template=full_template,raw_scaled_blocks=orig,canonical_scaled_blocks=after,guards=[A,D],
            max_absolute_projection=float(max(abs(y[0,:m]-q))),nonidentical_words=int(np.count_nonzero(y[0,:m].view('<u8')!=q.view('<u8')))))
    def diff(sm,lg):
        m,y=sm;h,v=lg
        arrays=dict(shared_Q=v[:,:m]-y[:,:m],shared_pi=v[:,h:h+m]-y[:,m:],new_Q=v[:,m:h],new_pi=v[:,h+m:])
        peaks={}
        for name,array in arrays.items():
            z=np.abs(array/fixed_scales[:,None]);j,k=np.unravel_index(np.argmax(z),z.shape)
            peaks[name]=dict(value=float(z[j,k]),node=int(j),mode=int(2*(k+1+(m if name.startswith('new') else 0))))
        return dict(orders=[m,h],peaks=peaks)
    report=dict(original_RK=16,nodes=n+1,lower_root=read(root/'root-quad/return.json')['root'],geometry=rr['metric'],field=rr['field'],
              common_scale_sha256=hashlib.sha256(anchor.binary64_words(fixed_scales)).hexdigest(),common_q32_sha256=hashlib.sha256(anchor.binary64_words(low_q)).hexdigest(),lower_metadata=digest(low_static),parser=digest(a.parser),source_helpers=digest(a.anchor),accepted=levels,
              norm='Original h_i state scale; only cut heights replaced by the prescribed values after every original stage input was verified.',
              canonical_comparison=[diff(states[0],states[1]),diff(states[1],states[2]),diff(states[0],states[2])])
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('lower','original','templates','parser','anchor','output'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())

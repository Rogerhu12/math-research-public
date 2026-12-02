"""Restore an already accepted high angular native root and original F/J to a matching newly rebuilt static factory."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import struct

import numpy as np


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def words(a):return np.ascontiguousarray(a,dtype='<f8').tobytes()


def write(path,value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')


def finalize(a):
    stage=a.stage; report=read(stage/'recovery-binding.json'); chart=read(stage/'chart/return.json')
    complete=read(stage/'complete.json')
    assert complete['verified'] and complete['new_original_root']==chart['source_root']==report['canonical_root']==sha(stage/'original-root/verified-state.npz')
    assert complete['new_original_FJ']==chart['final_original_output']==report['original_FJ']
    assert chart['final_original_input']==report['original_input'] and chart['original_blocks']==report['canonical_blocks']
    assert chart['reference_stage_metadata']==report['reconstructed_metadata']
    complete.update(paid_unprojected_original_root=report['original_root'],node0_projection=sha(stage/'recovery-binding.json'))
    write(stage/'complete.json',complete)


def run(a):
    stage=a.stage.resolve();src=a.original.resolve();m=a.modes;n=1152
    new=stage/'native';old=src/'native';raw=src/'original-root';wire=src/'wire/final';lower=a.lower.resolve();root=read(raw/'return.json')
    pre=read(old/'initial-export.json');current=read(new/'initial-export.json');reg=read(src/'fixed-input.json');fresh=read(stage/'fixed-input.json')
    assert root['verified'] and (root['modes'],root['stages'],root['rows'])==(m,n,2*m*(n+1))
    assert pre==reg['first'] and current==fresh['first']
    assert {k:v for k,v in reg.items() if k!='first'}=={k:v for k,v in fresh.items() if k!='first'}
    for k in ('field','metric','physical_depth','stages','authenticated_original_first_input','token','binding'):
        assert current[k]==pre[k],k
    assert pre['original_static']['native-fields/static-template.bin']==current['original_static']['native-fields/static-template.bin']==sha(new/'native-fields/static-template.bin')
    assert sha(new/'native-fields/0001-jac-input.bin')==pre['authenticated_original_first_input']
    assert sha(new/'binding.json')==sha(old/'binding.json')==reg['binding'] and sha(new/'graph.json')==sha(old/'graph.json')==reg['graph']
    assert read(old/'ready.json')['cut']==read(new/'ready.json')['cut']
    rt=read(old/'runtime.json');rt2=read(new/'runtime.json')
    for d in (rt,rt2):d.pop('traceFile',None)
    assert rt==rt2 and rt['modes']==m and rt['depth']==8 and rt['steps']==16
    lo=read(lower/'root-quad/return.json')
    assert reg['lower_root']==root['source_root']==lo['root']==sha(lower/'root-quad/verified-state.npz')
    f=wire/'004.output';inp=wire/'004.input';pack=f.with_suffix('.output.parallel.json');pkt=read(pack);hist=read(raw/'history.json')[-1]
    inp_sha=sha(inp);out_sha=sha(f);packet_sha=sha(pack)
    paid={40:('be208fe79927cc629b28c2449f6662c635fb6fd5f8e03b4fa74e3ec68f4640b3','287eda719a5d7a2a9dd1988956ad9948dd714ca92fe2f20687d873492561a2ff'),
          48:('bee657e38ac55f3065a5de4c06d2975ed5623e1c9c424105f079f8fee522c927','b55fa26803c42368b793fb93ff4821b02bc0d43b359b7e2aaca16395ca4f1935')}
    assert (root['root'],out_sha)==paid[m]
    assert pkt['success'] and pkt['parent_returncode']==0 and pkt['all_original_stage_payloads_verified'] and pkt['with_jacobian']
    assert pkt['stages']==n and pkt['modes']==m and pkt['original_input']['sha256']==root['final_original_input']==inp_sha
    assert pkt['complete_output']['sha256']==root['final_original_output']==hist['output_sha256']==out_sha and root['final_original_FJ_receipt']==packet_sha
    assert sha(raw/'verified-state.npz')==root['root'] and sha(raw/'node-tangents.npz')==root['stored_full_tangents']
    assert hist['fresh_jacobian'] and hist['blocks']==root['original_blocks'] and hist['norm']==max(hist['blocks'].values())<1e-9 and min(hist['A'],hist['D'])>0
    assert pkt['native_cli']['sha256']==read(old/'native/native-manifest.json')['native_files']['executable']['sha256']
    with np.load(raw/'verified-state.npz') as z:
        assert set(z.files)=={'states','graph','physical_computational_H','linear_backward_error'}
        payload={k:z[k] for k in z.files}
    y=payload['states'];stored_H=payload['physical_computational_H']
    q=np.array(read(new/'binding.json')['computational_H'])/read(new/'ready.json')['cut']['radius']**4
    assert words(stored_H)==words(q*read(new/'ready.json')['cut']['radius']**4)
    assert y.shape==(n+1,2*m) and np.isfinite(y).all()
    metadata=new/'native-fields/static-metadata.json.gz'
    assert sha(metadata)==current['original_static']['native-fields/static-metadata.json.gz']
    stage_meta=json.loads(gzip.decompress(metadata.read_bytes()))
    assert stage_meta['scope']['M']==m and stage_meta['scope']['stageCount']==n
    st=stage_meta['stages'];rho=np.array([v['portRatio'] for v in st])
    assert np.array_equal([v['stage'] for v in st],np.arange(n))
    assert np.array_equal(np.flatnonzero(rho!=1),np.arange(0,n,144)) and len(set(rho[::144]))==1 and rho[0]>0
    graph=read(new/'graph.json');gains=np.array(graph['gains'])[:,0];far=np.array(graph['graphs'][-1])
    scales=np.empty(n+1);scales[0]=max(1e-250,max(abs(q)))
    for i in range(n):scales[i+1]=scales[i]/abs(gains[i])
    assert np.isfinite(scales).all() and min(scales)>0 and far.shape==(m,)
    with inp.open('rb') as fin:
        h=fin.read(300+8*256*(2*m+1));tok=h[44:108];assert tok.decode()==hist['input_fingerprint']
        assert h[:8]==b'VFN4LD01' and struct.unpack_from('<9i',h,8)==(1,m,512,2,256,30,20,n,1)
        check=hashlib.sha256(h[:44]);check.update(h[108:])
        for i in range(n):
            head=fin.read(8);steps,pts=struct.unpack('<2i',head);assert (steps,pts)==(st[i]['nsteps'],st[i]['npoints'])
            state=fin.read(16*m);assert state==words(y[i+1])
            rest=fin.read(16+8*pts*(m+12)+36*steps);assert len(rest)==16+8*pts*(m+12)+36*steps
            check.update(head);check.update(state);check.update(rest)
        assert not fin.read(1) and check.hexdigest().encode()==tok
    values=np.empty((n,2*m));A=D=float('inf')
    with f.open('rb') as fo:
        assert fo.read(88)==b'VFN4OUT1'+struct.pack('<4i',1,m,n,1)+tok
        stride=8*(2*m+2)*(1+2*m)+64
        for i in range(n):
            assert struct.unpack('<2i',fo.read(8))==(i,0)
            body=fo.read(stride);assert len(body)==stride
            data=np.frombuffer(body,'<f8',(2*m+2)*(1+2*m));assert np.isfinite(data).all()
            values[i]=data[:2*m]
            stats=struct.unpack_from('<3Q5d',body,stride-64);A=min(A,stats[3]);D=min(D,stats[4])
        assert not fo.read(1)
    values[:,m:]/=rho[:,None]
    assert (A,D)==(hist['A'],hist['D']) and min(A,D)>0
    def residuals(states):
        return dict(shooting=float(np.max(abs(values-states[:-1])/scales[:-1,None])),
                    cut=float(np.max(abs(q-states[0,:m]))/scales[0]),
                    far=float(np.max(abs(states[-1,m:]-far*states[-1,:m]))/scales[-1]))
    before=residuals(y);assert before==hist['blocks']
    canonical=y.copy();canonical[0,:m]=q
    assert words(canonical[1:])==words(y[1:]) and words(canonical[0,m:])==words(y[0,m:]) and words(canonical[0,:m])==words(q)
    after=residuals(canonical);assert max(after.values())<1e-9 and after['cut']==0 and after['far']==before['far']
    altered=np.flatnonzero(np.ascontiguousarray(y[0,:m]).view('<u8')!=np.ascontiguousarray(q).view('<u8'))
    dmax=float(np.max(abs(q-y[0,:m])))
    assert len(altered)>0 and dmax/scales[0]==before['cut']
    change=dict(cut_scale=float(scales[0]),max_absolute=dmax,max_scaled=before['cut'],
                altered_words=[dict(mode=2*int(i+1),archived=float(y[0,i]).hex(),fixed=float(q[i]).hex()) for i in altered],
                all_1152_native_inputs_byte_identical=True,all_other_nodal_state_words_identical=True,
                derivative_rows_unchanged='Each stage reads Y[i+1] alone and subtracts Y[i] linearly. Cut and far equations are affine.')
    projected=stage/'original-root';projected.mkdir()
    np.savez_compressed(projected/'verified-state.npz',**{**payload,'states':canonical})
    with np.load(projected/'verified-state.npz') as result:
        for k in payload:assert result[k].tobytes()==(canonical if k=='states' else payload[k]).tobytes()
    (projected/'node-tangents.npz').symlink_to(raw/'node-tangents.npz')
    history=read(raw/'history.json');history[-1]={**hist,'blocks':after,'norm':max(after.values()),'affine_cut_height_projection':change}
    write(projected/'history.json',history)
    canonical_sha=sha(projected/'verified-state.npz')
    write(projected/'return.json',{**root,'root':canonical_sha,'original_blocks':after,'paid_unprojected_root':root['root'],
                                   'affine_cut_height_projection':change})
    report=dict(original_fixed_input=sha(src/'fixed-input.json'),reconstructed_fixed_input=sha(stage/'fixed-input.json'),
                original_native_manifest=sha(old/'native/native-manifest.json'),reconstructed_native_manifest=sha(new/'native/native-manifest.json'),
                original_static_template=pre['original_static']['native-fields/static-template.bin'],reconstructed_static_template=sha(new/'native-fields/static-template.bin'),
                original_first=pre['authenticated_original_first_input'],reconstructed_first=sha(new/'native-fields/0001-jac-input.bin'),
                original_metadata=pre['original_static']['native-fields/static-metadata.json.gz'],reconstructed_metadata=sha(new/'native-fields/static-metadata.json.gz'),
                original_root=root['root'],original_FJ=out_sha,original_input=inp_sha,packet=packet_sha,original_rows=2*m*(n+1),original_nodes=1153,
                original_QR_tangents=root['stored_full_tangents'],original_history=sha(raw/'history.json'),original_receipt=sha(raw/'return.json'),
                canonical_root=canonical_sha,canonical_history=sha(projected/'history.json'),canonical_receipt=sha(projected/'return.json'),
                archived_blocks=before,canonical_blocks=after,guards=[A,D],projection=change)
    (stage/'reconstructed-fixed-input.json').write_bytes((stage/'fixed-input.json').read_bytes())
    shutil.copyfile(src/'fixed-input.json',stage/'fixed-input.json')
    (stage/'paid-original-root').symlink_to(raw,target_is_directory=True);(stage/'wire').symlink_to(src/'wire',target_is_directory=True)
    (stage/'recovery-binding.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('stage','original','lower'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--modes',required=True,type=int,choices=(40,48));p.add_argument('--phase',choices=('bind','finalize'),default='bind')
    a=p.parse_args();(run if a.phase=='bind' else finalize)(a)

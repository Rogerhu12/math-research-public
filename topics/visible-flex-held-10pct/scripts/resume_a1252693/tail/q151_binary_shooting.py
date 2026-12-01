"""Resume the 1152-span q151 original batch and all-node Newton equations in binary64.

Uses the immutable wire geometry/frozen C++ batch, validates input fingerprints,
reconstructs the same local Jacobians and does not materialize their decimal JSON.
"""
import argparse,gzip,hashlib,json,struct,subprocess,sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu


def sha(b):return hashlib.sha256(b).hexdigest()
def file_sha(p):
    with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def zipped(p):return json.loads(gzip.decompress(p.read_bytes()))

class Batch:
    def __init__(self,work,out,first_output=None,wire_dir=None):
        self.work=work;self.out=out;self.count=0;self.wire=wire_dir or out;self.wire.mkdir(exist_ok=True,parents=True)
        root=work/'native-fields';self.raw=(root/'static-template.bin').read_bytes();meta=zipped(root/'static-metadata.json.gz')
        self.n=len(meta['stages']);self.off=[s['initialOffset'] for s in meta['stages']];self.ratio=np.array([s['portRatio'] for s in meta['stages']]);assert self.n==144*read(work/'runtime.json')['depth'] and self.n<=144*32
        self.graph=read(work/'graph.json');self.zero=read(work/'ready.json')['cut']['radius'];self.first_output=first_output
        if first_output is None:
            self.record=read(root/'0001-jac-record.json');self.init=zipped(work/'events/newton-001-000/packet.json.gz')
        else:
            # The original worker can exit after it deposits the authentic input.
            # Recover that input from the original initial(target) recurrence and
            # require its source-recorded fingerprint, full bytes and native output.
            original=next(v for v in map(json.loads,(root/'events.jsonl').read_text().splitlines()) if v['event']=='batch_start' and v['call']==1 and v['withJac'])
            run=read(first_output.with_suffix(first_output.suffix+'.parallel.json'));assert run['success'] and run['parent_returncode']==0 and run['with_jacobian'] and run['stages']==self.n and run['original_input']['sha256']==original['input']['sha256']
            assert run['complete_output']['sha256']==file_sha(first_output) and run['native_cli']['sha256']==file_sha(work/'batch')
            parent=file_sha(work/'native-source-template/parallel_native_batch.py')
            if run['source']['sha256']!=parent:
                assert run['source']['sha256']==file_sha(Path(__file__).with_name('q151_resume_batch.py'))
                assert run['parent_parallel_source']['sha256']==parent and run['all_original_stage_payloads_verified'] is True
                assert run['completed_original_records']+run['computed_additional_records']==self.n
            assert file_sha(root/'0001-jac-input.bin')==original['input']['sha256']
            self.record=dict(payload_token=original['token'],input=original['input'],output={'sha256':file_sha(first_output)});self.init={'request':{'height':read(work/'binding.json')['computational_H']}}
        self.q=np.asarray(self.init['request']['height'],float)/self.zero**4
        N=self.n;self.m=len(self.q);assert self.m in (24,32,40,42,44,48) and self.m==read(work/'runtime.json')['modes'];assert len(self.graph['graphs'])==N+1 and len(self.graph['gains'])==N
        self.g=np.asarray(self.graph['graphs'][-1]);self.scale=np.ones(N+1);self.scale[0]=max(1e-250,max(abs(self.q)));gains=np.asarray(self.graph['gains'])[:,0]
        for n in range(N):self.scale[n+1]=self.scale[n]/abs(gains[n])
        if first_output is not None:
            Y=np.zeros((N+1,2*self.m));Y[0,:self.m]=self.q;G=np.asarray(self.graph['graphs']);gains=np.asarray(self.graph['gains']);Y[0,self.m:]=G[0]*self.q
            for j in range(N):Y[j+1,:self.m]=Y[j,:self.m]/gains[j];Y[j+1,self.m:]=G[j+1]*Y[j+1,:self.m]
            self.init['checkpoint']={'states':Y}

    def run(self,Y,jac,recover=False):
        N=self.n;M=self.m;K=2*M;b=bytearray(self.raw);struct.pack_into('<i',b,40,int(jac))
        for i,off in enumerate(self.off):b[off:off+8*K]=np.asarray(Y[i+1],'<f8').tobytes()
        token=hashlib.sha256(b[:44]);token.update(memoryview(b)[108:]);t=token.hexdigest();b[44:108]=t.encode();self.count+=1
        if recover:
            assert jac and self.record['payload_token']==t and self.record['input']['sha256']==sha(b)
            fn=self.first_output if self.first_output is not None else self.work/'native-fields/0001-jac-output.bin';assert file_sha(fn)==self.record['output']['sha256']
        else:
            name=self.wire/f'{self.count:03d}';inp=name.with_suffix('.input');fn=name.with_suffix('.output');inp.write_bytes(b)
            cmd=[sys.executable,self.work/'native-source-template/parallel_native_batch.py',inp,fn,'--plan',self.work/'native/native-parallel-plan.json'];subprocess.run(cmd,check=True)
        del b
        outputs=np.empty((N,K));js=np.empty((N,K,K)) if jac else None;mina=mind=np.inf
        stride=8+8*(K+2)+(8*K*(K+2) if jac else 0)+64
        with fn.open('rb') as src:
            header=src.read(88);out_hash=hashlib.sha256(header)
            assert header[:8]==b'VFN4OUT1' and struct.unpack_from('<4i',header,8)==(1,M,N,int(jac)) and header[24:88].decode()==t
            for i in range(N):
                raw=src.read(stride);assert len(raw)==stride
                out_hash.update(raw);assert struct.unpack_from('<2i',raw)==(i,0)
                vals=np.frombuffer(raw,'<f8',K+2,8);outputs[i]=vals[:K];outputs[i,M:]/=self.ratio[i]
                if jac:
                    js[i]=np.frombuffer(raw,'<f8',(K+2)*K,8+8*(K+2)).reshape(K+2,K)[:K];js[i,M:]/=self.ratio[i]
                stats=struct.unpack_from('<3Q5d',raw,stride-64);mina=min(mina,stats[3]);mind=min(mind,stats[4])
            assert not src.read(1)
        assert np.isfinite(outputs).all() and (not jac or np.isfinite(js).all())
        r=outputs-Y[:-1];end=Y[-1,M:]-self.g*Y[-1,:M];cut=self.q-Y[0,:M]
        blocks=dict(shooting=float(np.max(abs(r)/self.scale[:-1,None])),cut=float(max(abs(cut))/self.scale[0]),far=float(max(abs(end))/self.scale[-1]));
        return dict(r=r,end=end,cut=cut,blocks=blocks,norm=max(blocks.values()),J=js,A=mina,D=mind,input_fingerprint=t,output_sha256=out_hash.hexdigest())
    def linear(self,base,ev,tangent=False,save_full_tangent=False):
        # Matrix columns are all 1,153 nodes. Never propagate a long monodromy product.
        if getattr(self,'graph_qr',False):
            from q151_deep_qr import solve_graph
            return solve_graph(self,base,ev,tangent=tangent,save_full_tangent=save_full_tangent)
        N=self.n;M=self.m;K=2*M;n=(N+1)*K;left=np.arange(N*K,dtype=np.int32);m=np.arange(M,dtype=np.int32)
        rows=np.r_[left,np.repeat(left,K),N*K+m,N*K+M+m,N*K+M+m]
        cols=np.r_[left,((np.arange(N,dtype=np.int32)[:,None,None]+1)*K+np.broadcast_to(np.arange(K,dtype=np.int32),(N,K,K))).ravel(),m,N*K+M+m,N*K+m]
        rr=self.scale[1:]/self.scale[:-1];vals=np.r_[np.ones(N*K),(-rr[:,None,None]*base).ravel(),np.ones(2*M),-self.g]
        J=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsc();J.eliminate_zeros();del rows,cols,vals
        if tangent:
            b=np.zeros((n,M));b[N*K:N*K+M]=np.eye(M)/self.scale[0]
        else:b=np.r_[(ev['r']/self.scale[:-1,None]).ravel(),ev['cut']/self.scale[0],-ev['end']/self.scale[-1]][:,None]
        lu=splu(J,permc_spec='COLAMD',diag_pivot_thresh=1.,options={'Equil':True});z=lu.solve(b)
        def residual(v):
            y=v.astype(np.longdouble).reshape(N+1,K,-1);res=b.astype(np.longdouble);
            for i in range(N):res[i*K:(i+1)*K]-=y[i]-np.longdouble(rr[i])*(np.asarray(base[i],np.longdouble)@y[i+1])
            res[N*K:N*K+M]-=y[0,:M];res[N*K+M:]-=y[-1,M:]-self.g[:,None]*y[-1,:M];return res
        err=residual(z)
        for i in range(2):
            tryz=z+lu.solve(np.asarray(err,float));new=residual(tryz)
            if np.max(abs(new))>=np.max(abs(err)):break
            z,err=tryz,new
        bw=float(np.max(abs(err)))/max(1e-300,float(np.max(abs(J).sum(axis=1)))*float(np.max(abs(z)))+float(np.max(abs(b))));assert bw<1e-11
        if tangent and save_full_tangent:
            all_rows=z.reshape(N+1,K,M)*self.scale[:,None,None];assert np.isfinite(all_rows).all();np.savez_compressed(self.out/'node-tangents.npz',state_tangent=all_rows,input_fingerprint=ev['input_fingerprint'],computational_radius=self.zero,columns='cut_height_divided_by_working_radius_fourth_power')
        return ((z[M:K]*self.scale[0]) if tangent else z[:,0].reshape(N+1,K)*self.scale[:,None]),bw

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--work',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--graph-qr',action='store_true',help='Solve every original node by low-memory orthogonal propagation of the far subspace');p.add_argument('--wire-dir',type=Path,help='Separate storage for reproducible wire inputs/outputs and transient native shards');p.add_argument('--first-output',type=Path,help='Complete authentic native first output matching the original saved wire input if its Node driver exited');p.add_argument('--all-tangents',action='store_true',help='Save complete actual all-node transfer for later same-metric continuation');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    batch=Batch(a.work.resolve(),a.out.resolve(),a.first_output,a.wire_dir);batch.graph_qr=a.graph_qr or batch.m>=32;Y=np.asarray(batch.init['checkpoint']['states'],float);assert Y.shape==(batch.n+1,2*batch.m) and np.isfinite(Y).all()
    ev=batch.run(Y,True,True)
    if a.first_output is None:assert ev['norm']==batch.init['row']['norm']
    base=ev['J'];used=0
    history=[]
    for step in range(12):
        if ev['J'] is None and (ev['norm']<1e-9 or used>=3):ev=batch.run(Y,True);base=ev['J'];used=0
        row={k:v for k,v in ev.items() if k not in ('r','cut','end','J')};row['fresh_jacobian']=ev['J'] is not None;history.append(row)
        (a.out/'history.json').write_text(json.dumps(history,indent=2)+'\n');print('ORIGINAL-THREE-BLOCKS',row,flush=True)
        if ev['norm']<1e-9:
            assert row['fresh_jacobian'] and min(row['A'],row['D'])>0
            graph,err=batch.linear(base,ev,True,a.all_tangents);np.savez_compressed(a.out/'verified-state.npz',states=Y,graph=graph,physical_computational_H=batch.q*batch.zero**4,linear_backward_error=err)
            return
        dx,err=batch.linear(base,ev);used+=1;row['backward_error']=err
        for j in range(10):
            Ynew=Y+2.**(-j)*dx;next_ev=batch.run(Ynew,False)
            if next_ev['norm']<ev['norm']:
                ev=next_ev;Y=Ynew;np.savez_compressed(a.out/f'accepted-{step:02d}.npz',states=Y);row['step']=2.**(-j);break
        else:raise ArithmeticError('No original state-only line-search descent')
    raise ArithmeticError('Original 12-iteration budget exhausted')

if __name__=='__main__':main()

"""Resume the 1152-span q151 original batch and all-node Newton equations in binary64.

Uses the immutable wire geometry/frozen C++ batch, validates input fingerprints,
reconstructs the same local Jacobians and does not materialize their decimal JSON.
"""
import argparse,gzip,hashlib,json,struct,subprocess,sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

M=24;K=2*M;N=1152

def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def zipped(p):return json.loads(gzip.decompress(p.read_bytes()))

class Batch:
    def __init__(self,work,out):
        self.work=work;self.out=out;self.count=0
        root=work/'native-fields';self.raw=(root/'static-template.bin').read_bytes();meta=zipped(root/'static-metadata.json.gz')
        self.metadata=meta;self.n=len(meta['stages']);self.off=[s['initialOffset'] for s in meta['stages']];self.ratio=np.array([s['portRatio'] for s in meta['stages']]);assert self.n==144*read(work/'runtime.json')['depth'] and self.n<=144*32
        self.record=read(root/'0001-jac-record.json');self.graph=read(work/'graph.json');self.zero=read(work/'ready.json')['cut']['radius']
        self.init=zipped(work/'events/newton-001-000/packet.json.gz');self.q=np.asarray(self.init['request']['height'],float)/self.zero**4
        N=self.n;assert len(self.graph['graphs'])==N+1 and len(self.graph['gains'])==N
        self.g=np.asarray(self.graph['graphs'][-1]);self.scale=np.ones(N+1);self.scale[0]=max(1e-250,max(abs(self.q)));gains=np.asarray(self.graph['gains'])[:,0]
        for n in range(N):self.scale[n+1]=self.scale[n]/abs(gains[n])
    def run(self,Y,jac,recover=False):
        N=self.n;b=bytearray(self.raw);struct.pack_into('<i',b,40,int(jac))
        for i,off in enumerate(self.off):b[off:off+8*K]=np.asarray(Y[i+1],'<f8').tobytes()
        token=hashlib.sha256(b[:44]);token.update(memoryview(b)[108:]);t=token.hexdigest();b[44:108]=t.encode();self.count+=1
        if recover:
            assert jac and self.record['payload_token']==t and self.record['input']['sha256']==sha(b)
            fn=self.work/'native-fields/0001-jac-output.bin';assert sha(fn.read_bytes())==self.record['output']['sha256']
        else:
            name=self.out/f'{self.count:03d}';inp=name.with_suffix('.input');fn=name.with_suffix('.output');inp.write_bytes(b)
            cmd=[sys.executable,self.work/'native-source-template/parallel_native_batch.py',inp,fn,'--plan',self.work/'native/native-parallel-plan.json'];subprocess.run(cmd,check=True)
        raw=fn.read_bytes();assert raw[:8]==b'VFN4OUT1' and struct.unpack_from('<4i',raw,8)==(1,M,N,int(jac)) and raw[24:88].decode()==t
        outputs=np.empty((N,K));js=np.empty((N,K,K)) if jac else None;off=88;mina=mind=np.inf
        for i in range(N):
            stage,status=struct.unpack_from('<2i',raw,off);assert stage==i and status==0;off+=8
            v=np.frombuffer(raw,'<f8',K+2,off);off+=8*(K+2);outputs[i]=v[:K];outputs[i,M:]/=self.ratio[i]
            if jac:
                js[i]=np.frombuffer(raw,'<f8',(K+2)*K,off).reshape(K+2,K)[:K];js[i,M:]/=self.ratio[i];off+=(K+2)*K*8
            stats=struct.unpack_from('<3Q5d',raw,off);off+=64;mina=min(mina,stats[3]);mind=min(mind,stats[4]);
        assert off==len(raw) and np.isfinite(outputs).all() and (not jac or np.isfinite(js).all())
        r=outputs-Y[:-1];end=Y[-1,M:]-self.g*Y[-1,:M];cut=self.q-Y[0,:M]
        blocks=dict(shooting=float(np.max(abs(r)/self.scale[:-1,None])),cut=float(max(abs(cut))/self.scale[0]),far=float(max(abs(end))/self.scale[-1]));
        return dict(r=r,end=end,cut=cut,blocks=blocks,norm=max(blocks.values()),J=js,A=mina,D=mind,input_fingerprint=t,output_sha256=sha(raw))
    def linear(self,base,ev,tangent=False):
        # Matrix columns are all 1,153 nodes. Never propagate a long monodromy product.
        N=self.n;n=(N+1)*K;left=np.arange(N*K,dtype=np.int32);m=np.arange(M,dtype=np.int32)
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
        return ((z[M:K]*self.scale[0]) if tangent else z[:,0].reshape(N+1,K)*self.scale[:,None]),bw

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--work',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    batch=Batch(a.work.resolve(),a.out.resolve());Y=np.asarray(batch.init['checkpoint']['states'],float);assert Y.shape==(batch.n+1,K) and np.isfinite(Y).all()
    ev=batch.run(Y,True,True);assert ev['norm']==batch.init['row']['norm'];base=ev['J'];used=0
    history=[]
    for step in range(12):
        if ev['J'] is None and (ev['norm']<1e-9 or used>=3):ev=batch.run(Y,True);base=ev['J'];used=0
        row={k:v for k,v in ev.items() if k not in ('r','cut','end','J')};row['fresh_jacobian']=ev['J'] is not None;history.append(row)
        (a.out/'history.json').write_text(json.dumps(history,indent=2)+'\n');print('ORIGINAL-THREE-BLOCKS',row,flush=True)
        if ev['norm']<1e-9:
            assert row['fresh_jacobian'] and min(row['A'],row['D'])>0
            graph,err=batch.linear(base,ev,True);np.savez_compressed(a.out/'verified-state.npz',states=Y,graph=graph,physical_computational_H=batch.q*batch.zero**4,linear_backward_error=err)
            return
        dx,err=batch.linear(base,ev);used+=1;row['backward_error']=err
        for j in range(10):
            Ynew=Y+2.**(-j)*dx;next_ev=batch.run(Ynew,False)
            if next_ev['norm']<ev['norm']:
                ev=next_ev;Y=Ynew;np.savez_compressed(a.out/f'accepted-{step:02d}.npz',states=Y);row['step']=2.**(-j);break
        else:raise ArithmeticError('No original state-only line-search descent')
    raise ArithmeticError('Original 12-iteration budget exhausted')

if __name__=='__main__':main()

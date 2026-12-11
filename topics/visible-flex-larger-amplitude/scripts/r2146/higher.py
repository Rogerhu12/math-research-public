from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2142/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10642]
print(prefix+r'''
def saved():
    aid,sha,count,inner=[16564689306,"a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a",86,"49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4"]
    raw=get_file(aid,sha).read("coupled-state.npz")
    assert hashlib.sha256(raw).hexdigest()==inner
    with np.load(io.BytesIO(raw)) as f:
        cfg=f['cfg'].tolist()
        assert cfg==[59,57,32,133,94,98,96] and not f['U'][0].any()
        return interp(f['t'],f['U'])
oldZ=saved()
Lprev=position_space(59,57,32)
def higher(grid,L,D,K):
    O=operators(grid,L,D,K)
    U=Operator(*grid,Lprev,59,32)
    base=O.baseline
    O.baseline=lambda t:base(t)+U.real(oldZ(t))
    return O
def trajectory(O,t):
    B=O.baseline(t);A=B.copy()
    z=np.zeros(O.N);states=[]
    if t==0:return np.array([z,z,z]),[O.inspect(B,B)]*4
    stats=[O.inspect(B,B)]
    steps=[(2,1.,3.e-12),(3,.72,2.e-13),(5,.38,2.e-13),(8,.21,3.e-13)]
    for it,(power,step,mu) in enumerate(steps):
        r,M0=O.residual(A,True)
        norm=dot(r,r);scale=norm.mean()+1.e-21
        beta=(norm/scale+1.)**(.5*power-1)
        M0*=np.sqrt(beta)[:,:,None,None,None]
        g=O.adj(np.einsum('ijr,ijrhl->ijhl',r*np.sqrt(beta)[:,:,None],M0))
        H=O.form(M0)
        # Only lower blocks between coordinate groups were accumulated.
        for f in range(3):
            for h in range(f):H[O.col[h],O.col[f]]=H[O.col[f],O.col[h]].T
        dia=np.maximum(H.diagonal(),1.e-9)
        H.flat[::O.N+1]+=mu*dia
        R=H.T
        h=cho_factor(R,lower=True,check_finite=False,overwrite_a=True)
        y,u=cho_solve(h,np.stack([-g,O.b],axis=1),check_finite=False).T
        def project(v):return v-u*((O.b@v)/(O.b@u))
        y=project(y)
        S=O.real(y)
        q=O.residual(A+S)-r-np.einsum('ijrhl,ijlh->ijr',M0,S[:,:,1:3])/np.sqrt(beta)[:,:,None]
        g2=O.adj(np.einsum('ijr,ijrhl->ijhl',q*np.sqrt(beta)[:,:,None],M0))
        u2=project(cho_solve(h,-g2,check_finite=False))
        del h,R
        Z=O.real(u2)
        del H
        z+=step*y+step**2*u2
        A=B+O.real(z)
        if it in [0,1,3]:states.append(z.copy());stats.append(O.inspect(A,B))
    return np.array(states),stats

def main():
    section=int(os.environ['SECTION'])
    # Sections solve distinct time nodes in each level, with one common solve rule.
    slot=section
    cfg=(74,71,40,168,109,121,128)
    D,M,K,nx,ny,nq,n=cfg
    L=position_space(D,M,K)
    O=higher(grids(nx,ny,nq),L,D,K)
    Z=[];data=[];start=time.monotonic()
    idx=np.arange(slot,n+1,7)
    ts=.5*(1.-np.cos(np.pi*idx/n))
    print('FIXED_FAMILY',section,cfg,idx.tolist(),flush=True)
    for i,t in zip(idx,ts):
        z,r=trajectory(O,t)
        Z.append(z);data.append(r)
        assert np.max(abs(z@O.b))<1.e-10
        print('TIME_SECTION',i,float(t),[v['peak'] for v in r],[v['K'] for v in r],time.monotonic()-start,flush=True)
        np.savez_compressed("coupled-state.npz",cfg=cfg,Z=np.array(Z),idx=idx[:len(Z)],t=ts[:len(Z)])
        Path('coupled-progress.json').write_text(json.dumps(data)+'\n')
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    print('FINISHED_COUPLED',len(data),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()''',end="")

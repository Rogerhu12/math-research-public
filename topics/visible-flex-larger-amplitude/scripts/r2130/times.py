from pathlib import Path
base=Path(__file__).resolve().parents[1]/"r2122/fixed.py"
print(base.read_text()[:9475]+r'''def trajectory(O,t):
    B=basejet(*O.grid,t);A=B.copy()
    z=np.zeros(O.N);states=[]
    if t==0:return np.array([z,z,z]),[]
    steps=[(2,1.,3.e-10),(2,1.,1.e-11),(2,1.,8.e-13),(3,.55,5.e-13),(4,.37,5.e-13),(6,.22,5.e-13)]
    for it,(power,step,mu) in enumerate(steps):
        r,M0=O.residual(A,True)
        norm=dot(r,r);scale=norm.mean()+9.e-18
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
        if it in [0,2,5]:states.append(z.copy())
    return np.array(states),O.inspect(A,B)

def main():
    section=int(os.environ['SECTION'])
    # Sections solve distinct time nodes in each level, with one common solve rule.
    group,slot=[(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(2,3)][section]
    levels=[(29,27,15,66,46,47,32),(39,37,20,88,60,65,64),(52,51,28,118,82,85,96)]
    cfg=levels[group];D,M,K,nx,ny,nq,n=cfg
    L=position_space(D,M,K)
    O=Operator(*grids(nx,ny,nq),L,D,K)
    Z=[];data=[];start=time.monotonic()
    idx=np.arange(slot,n+1,2**group)
    ts=.5*(1.-np.cos(np.pi*idx/n))
    print('FIXED_FAMILY',section,cfg,idx.tolist(),flush=True)
    for i,t in zip(idx,ts):
        z,r=trajectory(O,t)
        Z.append(z);data.append(r)
        assert np.max(abs(z@O.b))<1.e-10
        print('TIME_SECTION',i,float(t),r['peak'] if r else 0.,r['K'] if r else 0.,time.monotonic()-start,flush=True)
        np.savez_compressed("coupled-state.npz",cfg=cfg,Z=np.array(Z),idx=idx[:len(Z)],t=ts[:len(Z)])
        Path('coupled-progress.json').write_text(json.dumps(data)+'\n')
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    print('FINISHED_COUPLED',len(data),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()''',end="")

from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:19087]
print(prefix+r'''    def solve(self,V,mu,lock):
        H=self.form(V)
        from scipy.linalg.blas import dsbmv
        y=np.random.default_rng(842).standard_normal(self.n)
        field=self.real(y)
        w=np.einsum('ijrhl,ijlh->ijr',V,field[:,:,1:3])
        e=self.adj(np.einsum('ijr,ijrhl->ijhl',w,V))
        h=dsbmv(H.shape[0]-1,1.,H,y,lower=1)
        rel=np.linalg.norm(h-e)/np.linalg.norm(e)
        print("ASSEMBLY_ERROR",rel,flush=True)
        assert rel<1.e-10
        diag=np.maximum(H[0],1.e-6)
        H[0]+=mu*diag
        chol=cholesky_banded(H,lower=True,overwrite_ab=True,check_finite=False)
        def inv(z):return cho_solve_banded((chol,True),z,check_finite=False)
        s=inv(self.b)
        def project(x):return x-s*((self.b@x)/(self.b@s)) if lock else x
        return lambda r:project(inv(-self.adj(np.einsum('ijr,ijrhl->ijhl',r,V))))

def stats(r):
    a,b,c=r.transpose(2,0,1)
    z=.5*(abs(a+c)+np.hypot(a-c,np.sqrt(2)*b))
    ix=np.unravel_index(z.argmax(),z.shape)
    return [float(z.max()),float(np.sqrt(np.mean(dot(r,r)))),int(ix[0]),int(ix[1])]
def train(A,B,lock,itmax=6):
    O=A.O
    steps=[(2,1.,3e-12),(2,1.,3.e-13),(3,.8,2e-13),(4,.6,3e-13),(6,.4,7e-13),(9,.22,1.e-12)]
    z=np.zeros(A.n);U=B;Z=[z.copy()];hist=[];start=time.monotonic()
    print('BEFORE_TRAIN',stats(O.residual(B)),flush=True)
    for i,(p,h,mu) in enumerate(steps[:itmax]):
        r,J=O.residual(U,True)
        w=dot(r,r);s=w.mean()+1.e-24
        beta=np.minimum(5.e3,(1.+w/s)**(.25*p-.5))
        W=J*beta[:,:,None,None,None]
        solve=A.solve(W,mu,lock)
        y=solve(r*beta[:,:,None])
        d=A.real(y)
        linear=np.einsum('ijrhl,ijlh->ijr',J,d[:,:,1:3])
        q=O.residual(U+d)-r-linear
        u=solve(q*beta[:,:,None])
        del solve
        z+=h*y+h*h*u
        Z.append(z.copy())
        U=B+A.real(z)
        hist.append([p,h,mu,stats(r+linear),stats(O.residual(U)),float(abs(z@A.b))])
        assert not lock or abs(z@A.b)<1.e-11
        print('TRAINED',i,hist[-1],time.monotonic()-start,flush=True)
        np.savez_compressed('coupled-state.npz',Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(hist)+'\n')
    return Z,hist
def one(cfg,t,already):
    print("FREE_BAND",cfg,t,flush=True)
    A=Band(cfg,new_grid(*cfg,4,.5))
    B=A.O.baseline(t)
    del A.O.baseline
    Z,hist=train(A,B,False)
    if not already:
        Y,old=train(A,B,True)
    else:
        aid,sha=already
        raw=get_file(aid,sha).read('coupled-state.npz')
        with np.load(io.BytesIO(raw)) as f:
            assert np.array_equal(f['cfg'],cfg) and float(f['t'])==t
            Y=f['Z'].copy()
        assert len(Y)==7
        old=[]
    del B,A
    T=Band(cfg,new_grid(*cfg,6,.237))
    ref=T.O.baseline(t)
    del T.O.baseline
    records=[]
    for i,(y,z) in enumerate(zip(Y,Z)):
        pack=[]
        for v in (y,z):
            u=T.O.inspect(ref+T.real(v,True),ref)
            u['shift']=float(v@T.b)
            pack.append(u)
        print('RELEASE_AUDIT',i,json.dumps(pack),flush=True)
        records.append(pack)
    data=dict(cfg=cfg,t=t,hist=hist,old=old,audit=records)
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,t=t,Z=Z,Y=Y)
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest())
if __name__=="__main__":
    j=int(os.environ["SECTION"])
    cfg=[(140,96,51),(214,144,70)][j%2]
    t=[.015225383132953851,.51953125,5/256,1.][j//2]
    prior=[[16573797707,"8d91c6f4178fdb55c260a74febe3d68af2db1d9e1203ddd8c5bef3776513faf7"],[16573737921,"95a1b914386d2edc2b44257bc362d1251afa988a192986bcac197e5c158ac673"],[16574573999,"c28a97d8ab355a190e0d1c95cb14e876bfb19f2c570a6034b6f310c58627ec85"],[16573038427,"044a742d043c474d1565206a5de5177c4cc76f2775d74cc85e24b624f2e47693"]]
    one(cfg,t,prior[j] if j<4 else None)
''',end="")

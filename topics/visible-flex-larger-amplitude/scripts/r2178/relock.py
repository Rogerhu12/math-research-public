from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:20141]
print(prefix+r'''cases=[[16574851964,"1ca4cccdc781db7060fd8ca2783ff22c1cb8480937ecc9c508bd00a86c86b4bb",4,"fd2c8756fd29b2be69a90cbfdd6780c039f277279dc086d5014fa6211fb88aeb"],[16575400136,"e03588b1c52e67df6cc6b78a943a3dd26a3db2848a12fccbcdf6ef4ef93f70ae",4,"d6c3de0c20713f85d04d4554d765bcc8c049298c74ec57352b4be6d6da8bb099"],[16573603678,"8e2fc45c19daabed6fc067da2dac77f56812129f83918a9dacd2bd95cce45921",4,"d4f871611bb489aba0f9de52870436fa7452fac295e601dc99eba0baf2b03797"],[16575201148,"5dfce921d293992ce93752ef342d76e118743d66d6dd00e12f09d69c2f6c93a0",4,"3085c404813d99d808e4b1888cf441f8a18fd66767720283b436bd3dfc296cd9"],[16575263050,"bdeb05c6000c54934f3439da948af9c846114cfc59063acb9cbeb8cf56d755cc",4,"21bf5f7865b98cf9bb49bb384f3dae79bbf336e424f7a77f2fe735df900f63d6"],[16575720859,"e464f59dc73fdfa2f7ca4c6ec2b070d1fab1749b58112ce8b67625cae4089d89",4,"d2fddb3620ec3b293eb95f0cd1bfe16575b14550600941b55d2c1fdc9fd82353"]]
choices=[2,4]
def take(design):
    aid,sha,count,inside=cases[design]
    raw=get_file(aid,sha).read('coupled-state.npz')
    assert hashlib.sha256(raw).hexdigest()==inside
    with np.load(io.BytesIO(raw)) as f:
        assert int(f['paid'])==count and count>0
        D,M,K=[int(z) for z in f['ini']]
        L=corrected([f['m%d'%i] for i in range(M+1)],D,K)
        z0=f['z0'].copy()
        t=f['ts'].copy()
    return D,K,L,z0,t
def create(cfg,initial,p,shift):
    D,K,L,z0,ts=initial
    grid=new_grid(*cfg,p,shift)
    A=Band(cfg,grid);O=A.O
    F=Operator(*grid,L,D,K)
    shift0=F.real(z0)
    O.ref=togram(O.baseline(0.)+shift0)
    E,J,G=np.moveaxis(O.ref,-1,0)
    O.c=J/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-J*O.c)
    return A,shift0
def fit(A,B):
    z=np.zeros(A.n);O=A.O;hist=[];start=time.monotonic()
    for i,(p,h,mu) in enumerate([(2,1.,4.e-12),(2,1.,1.4e-13),(2,1.,3.e-14),(3,.8,9.e-14),(4,.55,2.e-13),(6,.4,4.e-13),(9,.22,8.e-13)]):
        U=B+A.real(z)
        r,J=O.residual(U,True)
        w=dot(r,r);s=w.mean()+1.e-26
        beta=np.minimum(4.e3,(1.+w/s)**(.25*p-.5))
        solve=A.solve(J*beta[:,:,None,None,None],mu)
        y=solve(r*beta[:,:,None])
        d=A.real(y)
        linear=np.einsum('ijrhl,ijlh->ijr',J,d[:,:,1:3])
        u=solve((O.residual(U+d)-r-linear)*beta[:,:,None])
        del solve
        for j in range(8):
            new=z+h*y+h*h*u
            q=O.residual(B+A.real(new))
            ratio=np.linalg.norm(q*beta[:,:,None])/np.linalg.norm(r*beta[:,:,None])
            if ratio<=1.001:break
            h*=.5
        else:
            h=0.;new=z;q=r
        z=new
        hist.append([p,h,mu,stats(r),stats(r+linear),stats(q),float(z@A.b)])
        print('FIT',i,hist[-1],time.monotonic()-start,flush=True)
    return z,hist
def probe(cfg,design,times):
    initial=take(design);ts=initial[-1]
    A,S=create(cfg,initial,4,.5)
    Z=[];H=[]
    print('LOCKED',cfg,design,times,ts,flush=True)
    for j,t in enumerate(times):
        z,h=fit(A,A.O.baseline(t)+S)
        Z.append(z);H.append(h)
        np.savez_compressed('coupled-state.npz',cfg=cfg,design=design,ts=times,Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(H)+'\n')
    del A,S
    T,Q=create(cfg,initial,6,.271)
    data=[]
    for t,z in zip([0.]+times,[np.zeros(T.n)]+Z):
        b=T.O.baseline(t)
        note=T.O.inspect(b+Q+T.real(z,True),b)
        note.update(t=float(t),trained=bool(t in ts),anchor=float(z@T.b))
        print("RELOCKED",json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=H,audit=data))+'\n')
    print('FINISHED_COUPLED',len(Z),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    j=int(os.environ['SECTION'])
    cfg=[(118,79,44),(180,120,64)][(j//3)%2]
    ts=[[.015225383132953851,.047,.3164,.791],[.51953125,.106,.421,.926],[5/256,.247,.644,1.]][j%3]
    probe(cfg,choices[j//6],ts)
''',end="")

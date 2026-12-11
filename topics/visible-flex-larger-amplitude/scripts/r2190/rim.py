from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:20141]
print(prefix+r'''cases=[[16578576871,"c83a944c76b15c367a92554a7048cbde44cdf614c783160d46a9ed3419b64a00",6,"edeb49df99be62c72f58f319dcfc95cbad7aa6daf950fd66414d731af4f29923"],[16578082942,"8559471cd317653dff8ff2210e06b27f6b8921fa95552b2eaf45fb4a15e4b0c5",6,"8efc8a0b4381088c3d6ea976a11767f7d8dd58fd0337c6da308d3816ddc8b587"],[16578658741,"a6edd3a1d4adb3bb30380a8710c725a0a812563e809351245cbf5a880c00aab1",6,"6e8807896a3b2ac5c9d95b3ef4027674dd3348f09691f936729a65a0bc3dd18a"],[16580035587,"4a5885cd1c4ffbf14ef61893a79b88bf76b97bf5ae20ef669970f36d6fd98d5f",6,"cce3db155a9bf24490662773b7582821fe20afade7e8b3eb5131f3020c43d30b"]]
def given(i):
    aid,sha,count,inside=cases[i]
    raw=get_file(aid,sha).read('coupled-state.npz')
    assert hashlib.sha256(raw).hexdigest()==inside
    with np.load(io.BytesIO(raw)) as f:
        assert int(f['paid'])==count
        D,M,K=[int(z) for z in f['ini']]
        L=corrected([f['m%d'%m] for m in range(M+1)],D,K)
        z0=f['z0'].copy();ts=f['ts'].copy();Z=f['Z'].copy()
        cfg=[int(z) for z in f['cfg']]
    return cfg,D,K,L,z0,ts,Z
oldknots=geom_knots
def lock(cfg,initial,peak,p,shift):
    global geom_knots
    init,D,K,L,z0,ts,Z=initial
    def knots(n,R):
        s=np.arange(n+1)/n
        x=(s-peak*np.sin(2*np.pi*s)/(2*np.pi))*R
        x[[0,-1]]=0.,R
        return x
    geom_knots=knots
    grid=new_grid(*cfg,p,shift)
    A=Band(cfg,grid);O=A.O
    geom_knots=oldknots
    F=Operator(*grid,L,D,K)
    g=F.real(z0)
    del F
    O.ref=togram(O.baseline(0.)+g)
    E,J,G=np.moveaxis(O.ref,-1,0)
    O.c=J/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-J*O.c)
    P=Band(init,grid)
    del P.O
    # Piecewise degree-three interpolating predictor through actual solved fields.
    from scipy.interpolate import CubicSpline
    blend=CubicSpline(np.r_[0.,ts],np.eye(len(ts)+1),axis=0)
    def predict(t):
        w=blend(t)
        return O.baseline(t)+w[0]*g+P.real(w[1:]@Z,True)
    return A,predict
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
def probe(cfg,peak,design,idx):
    initial=given(design);ts=initial[-2]
    times=[[.015225383132953851,.106,.247],[.51953125,.421,.644],[1.,.3164,.926]][idx]
    print("PROBE",cfg,peak,design,times,flush=True)
    A,base=lock(cfg,initial,peak,5,.5)
    Z=[];H=[]
    for t in times:
        z,h=fit(A,base(t))
        Z.append(z);H.append(h)
        np.savez_compressed('coupled-state.npz',cfg=cfg,peak=peak,design=design,ts=times,Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(H)+'\n')
    del A,base
    T,base=lock(cfg,initial,peak,7,.183)
    data=[]
    for t,z in zip([0.]+times,[np.zeros(T.n)]+Z):
        b=T.O.baseline(t)
        old=base(t)
        note=T.O.inspect(old+T.real(z,True),b)
        note.update(t=float(t),trained=bool(t in ts),anchor=float(z@T.b),start=T.O.inspect(old,b)['peak'])
        print("RELOCKED",json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=H,audit=data))+'\n')
    print('FINISHED_COUPLED',len(Z),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    j=int(os.environ["SECTION"])
    cfg,peak=[((163,111,60),.42),((223,155,73),.78)][(j//3)%2]
    probe(cfg,peak,2+j//6,j%3)
''',end="")

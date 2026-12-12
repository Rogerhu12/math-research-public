from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2262/graph.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:28442]
print(prefix+r'''def profile(c):
    family,j,aid,sha,count,inside=c
    raw=get_file(aid,sha).read("coupled-state.npz")
    assert hashlib.sha256(raw).hexdigest()==inside
    with np.load(io.BytesIO(raw)) as q:
        f={k:q[k].copy() for k in q.files}
    assert int(f['paid'])==count
    if family=="Curb":f['peak']=[.38,.60,.7,.58,.54,.65][j]
    else:assert int(f['part'])==j
    return family,f
def new_base(cfg,setup,pitch,p,shift):
    global peak
    family,f=setup
    peak=pitch
    grid=new_grid(*cfg,p,shift)
    A=Band(cfg,grid);O=A.O
    orig=O.baseline
    peak=float(f['peak'])
    P=Band(f['cfg'],grid);del P.O
    ini=f['ini']
    if family=="Tile":
        D=Band(ini,grid)
        g=D.real(f["z0"],True)
        del D
    else:
        D,M,K=map(int,ini if family=="Curb" else f['deg'])
        L=corrected([f["m%d"%m] for m in range(M+1)],D,K)
        Eop=Operator(*grid,L,D,K)
        if family=="Curb":
            g=Eop.real(f['z0'])
        else:
            alpha=Scalar(grid,ini,False).real(f['z0'])
    peak=pitch
    from scipy.interpolate import CubicSpline
    ts=f["ts"]
    weights=CubicSpline(np.r_[0.,ts],np.eye(len(ts)+1),axis=0)
    def predict(t):
        w=weights(t)
        if family=="GraphFix":
            init=prod(alpha,normalize(Eop.real(w@f['a'])))
        else:
            init=g*w[0]
        return orig(t)+init+P.real(w[1:]@f['Z'],True)
    O.ref=togram(predict(0.))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    return A,predict
def fullk(A,B,ref):
    E,F,G=np.moveaxis(togram(B),-1,0)
    D=E*G-F**2
    u=np.cross(B[:,:,1],B[:,:,2])/np.sqrt(D)[:,:,None]
    l,m,n=[dot(u,B[:,:,i]) for i in (3,4,5)]
    t=(l*G-2*m*F+n*E)/(2*D)
    k=abs(t)+np.sqrt(np.maximum(0,t*t-(l*n-m*m)/D))
    i,j=np.unravel_index(k.argmax(),k.shape)
    x,y,q=A.grid
    return [float(k[i,j]),int(i<len(x)),float(np.r_[x,y][i]),float(q[j])]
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
def check(cfg,peak,design,part):
    setup=profile(cases[design])
    ts=times[part]
    print("WARM",cfg,peak,design,part,ts,flush=True)
    A,base=new_base(cfg,setup,peak,5,.5)
    Z=[];H=[]
    for t in ts:
        z,h=fit(A,base(t))
        Z.append(z);H.append(h)
        np.savez_compressed('coupled-state.npz',cfg=cfg,peak=peak,design=design,ts=ts,Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(H)+'\n')
    del A,base
    T,base=new_base(cfg,setup,peak,7,.215)
    data=[]
    for t,z in zip([0.]+ts,[np.zeros(T.n)]+Z):
        b=T.O.baseline(t)
        old=base(t);u=old+T.real(z,True)
        note=T.O.inspect(u,b)
        note.update(t=float(t),anchor=float(z@T.b),start=T.O.inspect(old,b)['peak'],Kpoint=fullk(T,u,b))
        print("RELOCKED",json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=H,audit=data))+'\n')
    print('FINISHED_COUPLED',len(Z),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
cases=[["Curb",0,16588290079,"a501debab7d03e19ce7742c6497379f8440ea02ebda28f893fdd1921961f0a66",6,"a02582441466f23b9560d0d9d1b6b5b0c27d040e7b501362791da4ed7b33b5d0"]]
times=[[0.015225383132953851,0.051,0.109375,0.202],[0.247,0.31640625,0.421,0.515625],[0.622,0.703125,0.814,0.8809],[0.926,0.9703,0.995,1]]
levels=[[[148,103,53],0.42],[[202,140,68],0.66],[[268,179,80],0.82]]

if __name__=="__main__":
    j=int(os.environ["SECTION"])
    design,job=divmod(j,len(times)*len(levels))
    lvl,part=divmod(job,len(times))
    cfg,pitch=levels[lvl]
    check(cfg,pitch,design,part)
''',end="")

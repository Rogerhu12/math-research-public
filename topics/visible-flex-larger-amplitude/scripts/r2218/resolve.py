from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2198/reproject.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:27733]
print(prefix+r'''higher_designs={3:[16583336146,"61f7374a9ba6919acc809435437380e16d04be95b2f2e78ac0f8d7a1591adf81",6,"4f7a311488c65fc14efb48dfabb66433befdfe759443136f67be8ee76f878066"]}
which=[3,3]
def more(i):
    aid,sha,count,inside=higher_designs[i]
    raw=get_file(aid,sha).read('coupled-state.npz')
    assert hashlib.sha256(raw).hexdigest()==inside
    with np.load(io.BytesIO(raw)) as f:
        assert int(f['paid'])==count and int(f['part'])==i
        D,M,K=[int(z) for z in f['ini']]
        L=corrected([f['m%d'%m] for m in range(M+1)],D,K)
        z0=f['z0'].copy();ts=f['ts'].copy();Z=f['Z'].copy()
        cfg=[int(z) for z in f['cfg']]
        peak=float(f['peak'])
    initial=given([3,4,5,3,4,5][i])
    return initial,(cfg,D,K,L,z0,ts,Z,peak)
def variable_knots(peak):
    def knots(n,R):
        s=np.arange(n+1)/n
        x=(s-peak*np.sin(2*np.pi*s)/(2*np.pi))*R
        x[[0,-1]]=0.,R
        return x
    return knots
def two(cfg,old,peak,p,shift):
    global geom_knots
    initial,(init,D,K,L,z0,ts,Z,oldpeak)=old
    A,predict=lock(cfg,initial,peak,p,shift)
    O=A.O
    grid=A.grid
    F=Operator(*grid,L,D,K)
    g=F.real(z0)
    del F
    O.ref=togram(predict(0.)+g)
    E,J,G=np.moveaxis(O.ref,-1,0)
    O.c=J/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-J*O.c)
    geom_knots=variable_knots(oldpeak)
    P=Band(init,grid)
    del P.O
    geom_knots=oldknots
    from scipy.interpolate import CubicSpline
    blend=CubicSpline(np.r_[0.,ts],np.eye(len(ts)+1),axis=0)
    def second(t):
        w=blend(t)
        return predict(t)+w[0]*g+P.real(w[1:]@Z,True)
    return A,second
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
    setup=more(design)
    ts=[[.015225383132953851,.051,.109375,.202],[.247,.31640625,.421,.515625],
        [.622,.703125,.814,.8809],[.926,.99475,.995,1.]][part]
    print("WARM",cfg,peak,design,part,ts,flush=True)
    A,base=two(cfg,setup,peak,5,.5)
    Z=[];H=[]
    for t in ts:
        z,h=fit(A,base(t))
        Z.append(z);H.append(h)
        np.savez_compressed('coupled-state.npz',cfg=cfg,peak=peak,design=design,ts=ts,Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(H)+'\n')
    del A,base
    T,base=two(cfg,setup,peak,7,.215)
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
if __name__=="__main__":
    j=int(os.environ["SECTION"])
    cfg,peak=[((170,118,59),.63),((233,161,76),.79),((310,205,80),.918)][j//4]
    check(cfg,peak,3,j%4)
''',end="")

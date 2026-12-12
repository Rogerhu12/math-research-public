from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2266/sections.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:29515]
print(prefix+r'''    choose=np.arange(len(f["ts"]))
    if pLevel<2:
        keep=choose%2==0
        if pLevel:keep|=choose%4==1
        keep[-1]=True
        choose=choose[keep]
    ts=f["ts"][choose];moving=f["Z"][choose]
    weights=CubicSpline(np.r_[0.,ts],np.eye(len(ts)+1),axis=0)
    def predict(t):
        w=weights(t)
        if family=="GraphFix":
            init=prod(alpha,normalize(Eop.real(w@f['a'])))
        else:
            init=g*w[0]
        return orig(t)+init+P.real(w[1:]@moving,True)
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
        # The only step selection is a continuous exponential average of signed nonlinear costs.
        e=A.real(u)
        E=lin(J,e)+qres(O,d)
        F=qres(O,d+e)-qres(O,d)-qres(O,e)
        G=qres(O,e)
        rr=np.stack([r.ravel(),linear.ravel(),E.ravel(),F.ravel(),G.ravel()])*np.tile(beta.ravel(),(3,1)).T.ravel()
        cost=rr@rr.T
        trial=h*np.r_[2.**(-np.arange(8)),0.]
        phi=trial[:,None]**np.arange(5)
        val=np.einsum('ki,ij,kj->k',phi,cost,phi)
        alpha=np.exp(-(val-val.min())/(.003*(cost[0,0]+1.e-29)))
        h=float(alpha@trial/alpha.sum())
        z=z+h*y+h*h*u
        q=O.residual(B+A.real(z))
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
cases=[["Tile",3,16587483860,"4853291a58d2857793a65d10c609cb7e33f385aa0a736aeffdd17fba72ee40a7",8,"8f0eab75b8df97c87651d8598174ea452b25ffbe88698ddf347588cfa2e829ff"]]
times=[[0.015225383132953851,0.051,0.109375,0.202,0.26,0.31640625],[0.421,0.519,0.622,0.703125,0.776,0.814],[0.8809,0.926,0.9703,0.989,0.995,1]]
levels=[[[146,98,53],0.58],[[193,134,65],0.74],[[256,174,79],0.844]]

if __name__=="__main__":
    j=int(os.environ["SECTION"])
    design,job=divmod(j,len(times)*len(levels))
    lvl,part=divmod(job,len(times))
    pLevel=lvl
    cfg,pitch=levels[lvl]
    check(cfg,pitch,design,part)
''',end="")

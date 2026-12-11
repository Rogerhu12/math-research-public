from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:20141]
print(prefix+r'''def change(A,z,W):
    f=A.real(z)
    return np.einsum("ijrhl,ijlh->ijr",W,f[:,:,1:3])
def second(O,f):
    u=O.a[:,:,None]*f[:,:,1]
    v=O.d[:,:,None]*(f[:,:,2]-O.c[:,:,None]*f[:,:,1])
    return np.stack((dot(u,u),np.sqrt(2.)*dot(u,v),dot(v,v)),axis=-1)
def compress(A,systems,r,n,scale):
    # solve sum_i w_i P_i m = sum_i w_i P_i r_i by CG
    def project(i,y):
        W,solve=systems[i]
        return y+change(A,solve(y),W)
    def op(y):
        a=np.zeros_like(y)
        for i,wt in enumerate(scale):
            a+=wt*project(i,y)
        return a
    g=np.zeros_like(r[0])
    ref=np.zeros_like(g)
    for i,wt in enumerate(scale):
        g+=wt*project(i,r[i])
        ref+=wt*r[i]
    x=ref.copy()
    e=g-op(x)
    p=e.copy();norm=float(np.sum(g*g))
    h=float(np.sum(e*e))
    trace=[np.sqrt(h/norm)]
    start=time.monotonic()
    for k in range(n):
        q=op(p);s=float(np.sum(p*q))
        if s<=0:break
        alpha=h/s
        x+=alpha*p;e-=alpha*q
        u=float(np.sum(e*e))
        trace.append(np.sqrt(u/norm))
        if u<norm*1.e-15:break
        p=e+(u/h)*p;h=u
        if k%10==9:print('SCHUR',k,trace[-1],time.monotonic()-start,flush=True)
    Y=[];vals=[]
    for i,(W,solve) in enumerate(systems):
        y=solve(r[i]-x)
        Y.append(y)
        vals.append(stats(r[i]-x+change(A,y,W)))
    print("PROJECTION",len(trace)-1,trace[0],trace[-1],max(v[0] for v in vals),np.std(x),flush=True)
    return np.stack(Y),trace
def allfit(cfg,ts,depth,budget):
    start=time.monotonic()
    grid=new_grid(*cfg,4,.5)
    A=Band(cfg,grid);O=A.O
    B=[O.baseline(t) for t in ts]
    del O.baseline
    Z=np.zeros((len(ts),A.n));hist=[]
    scale=np.ones(len(ts));scale[0]=3.;scale/=scale.sum()
    def evaluate(Z,beta):
        res=[O.residual(b+A.real(z)) for b,z in zip(B,Z)]
        avg=sum(w*r for w,r in zip(scale,res))
        cost=0.;maxr=0.;dev=np.zeros(avg.shape[:2])
        for w,r in zip(scale,res):
            d=r-avg
            dev+=w*dot(d,d)
            maxr=max(maxr,stats(r-res[0])[0])
        cost=np.sqrt(np.mean(dev*beta**2))
        return [float(cost),float(maxr)],dev
    print("METRIC",cfg,ts.tolist(),A.n,depth,flush=True)
    beta=np.ones(O.ref.shape[:2])
    for it in range(budget):
        mu=[6.e-12,4.e-13,5.e-14,2.e-14,4.e-14,5.e-14][it]
        p=[2,2,2,2.6,3.2,4.5][it]
        before,dev=evaluate(Z,1.)
        beta=np.minimum(500.,(1.+dev/(dev.mean()+1.e-27))**(.25*p-.5))
        weighted,_=evaluate(Z,beta)
        print("OBJ",it,mu,p,before,weighted,flush=True)
        means=[];systems=[]
        for j,(b,z) in enumerate(zip(B,Z)):
            r,W=O.residual(b+A.real(z),True)
            W*=beta[:,:,None,None,None]
            means.append(r*beta[:,:,None])
            systems.append((W,A.solve(W,mu)))
            print("FACTOR",it,j,time.monotonic()-start,flush=True)
        Y,cg=compress(A,systems,means,depth,scale)
        Q=[second(O,A.real(y))*beta[:,:,None] for y in Y]
        T,cg2=compress(A,systems,Q,max(4,depth//3),scale)
        del systems,means,Q
        trials=[]
        for h in (1.,.7,.45,.3,.2,.125,.0625,.03125,.015625):
            ZZ=Z+h*Y+h*h*T
            cost,_=evaluate(ZZ,beta)
            trials.append([h,*cost])
            if cost[0]<weighted[0]*.99999:break
        print("MEAN_STEP",it,trials,time.monotonic()-start,flush=True)
        if cost[0]>=weighted[0]:break
        Z=ZZ
        hist.append(dict(before=before,weighted=weighted,cg=cg,cg2=cg2,trials=trials))
        np.savez_compressed('coupled-state.npz',cfg=cfg,ts=ts,Z=Z,paid=len(hist))
        Path('coupled-progress.json').write_text(json.dumps(hist)+'\n')
    assert np.max(abs(Z@A.b))<1.e-10
    del A,O,B
    U=Band(cfg,new_grid(*cfg,6,.271));O=U.O
    O.ref=togram(O.baseline(0.)+U.real(Z[0],True))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    data=[]
    for t,z in zip(ts,Z):
        b=O.baseline(t)
        note=O.inspect(b+U.real(z,True),b)
        print("JOINT_PHYSICAL",float(t),json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=hist,audit=data))+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,ts=ts,Z=Z,paid=len(hist))
    print('FINISHED_COUPLED',len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    part=int(os.environ["SECTION"])
    cfg,n,depth,budget=[
        ((86,55,35),10,16,5),
        ((112,72,43),14,25,5),
        ((139,91,51),12,22,5),
        ((154,100,55),14,20,5),
        ((120,80,46),20,20,5),
        ((174,117,61),10,20,5)][part]
    ts=[0.,.015225383132953851,5/256,.51953125,1.]
    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-3)/(n-3))))
    allfit(cfg,np.array(sorted(ts)),depth,budget)
''',end="")

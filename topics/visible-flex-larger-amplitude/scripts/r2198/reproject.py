from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2186/normal.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:25503]
print(prefix+r'''cases=[[16578576871,"c83a944c76b15c367a92554a7048cbde44cdf614c783160d46a9ed3419b64a00",6,"edeb49df99be62c72f58f319dcfc95cbad7aa6daf950fd66414d731af4f29923"],[16578082942,"8559471cd317653dff8ff2210e06b27f6b8921fa95552b2eaf45fb4a15e4b0c5",6,"8efc8a0b4381088c3d6ea976a11767f7d8dd58fd0337c6da308d3816ddc8b587"],[16578658741,"a6edd3a1d4adb3bb30380a8710c725a0a812563e809351245cbf5a880c00aab1",6,"6e8807896a3b2ac5c9d95b3ef4027674dd3348f09691f936729a65a0bc3dd18a"],[16580035587,"4a5885cd1c4ffbf14ef61893a79b88bf76b97bf5ae20ef669970f36d6fd98d5f",6,"cce3db155a9bf24490662773b7582821fe20afade7e8b3eb5131f3020c43d30b"],[16580810138,"435e24e33e85b61b0942687fb69c5919179eabb64e85de5d5bdd4b11ea0dc9e3",6,"bfdc11d68fef2e20f20063155402aec9e1c9dfa21470c92ef24e6bb1504ce51f"],[16577864714,"3ec0a7c7184f928758018a39ec80b92943c224a2801f6b6bccac29b01b35ed88",6,"6e9da07cf0dccd08c0c1cc3b3f6bf824a73d44a1651287ffa73ce4819d6b16c8"]]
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

def lift_design(cfg,ini,ts,budget,part,initial,peak):
    start=time.monotonic()
    A,predict=lock(cfg,initial,peak,4,.5);O=A.O
    D,M,K=ini
    U=Operator(*A.grid,position_space(D,M,K),D,K)
    archive={f'm{i}':L for i,L in enumerate(U.L)}
    bases=[predict(t) for t in np.r_[0.,ts]]
    del predict,O.baseline
    z0=np.zeros(U.N);Z=np.zeros((len(ts),A.n))
    T=normal_space(U,ini)
    records=[]
    print("SHARED_BAND",cfg,ini,ts.tolist(),U.N,A.n,time.monotonic()-start,flush=True)
    def getDof(z0,Z,weights=None):
        base=O.residual(bases[0]+U.real(z0))
        res=[];weighted=[]
        for i,(b,z) in enumerate(zip(bases[1:],Z)):
            q=O.residual(b+A.real(z))-base
            res.append(stats(q))
            if weights is not None:weighted.append(np.linalg.norm(q*weights[i][:,:,None]))
        vals=np.array(res)
        return [float(np.linalg.norm(vals[:,1])),float(vals[:,0].max()),res,float(np.linalg.norm(weighted))]
    previous=getDof(z0,Z)
    print('START',previous[:2],flush=True)
    for it in range(budget):
        mu=[8.e-12,2.e-13,2.e-14,9.e-15,8.e-15,1.e-14][it]
        floor=[1.e-9,1.e-11,5.e-14,8.e-15,6.e-15,5.e-15][it]
        p=[2,2,2,2,2.65,3.2][it]
        r0,J0=O.residual(bases[0]+U.real(z0),True)
        V0=normal_basis(U,J0,T)
        D0=V0.reshape(-1,T.shape[1])
        diag=np.einsum('ji,ji->i',D0,D0)
        H=np.diag(len(ts)*floor*np.maximum(diag,1.e-5))
        scale=(previous[0]**2)/len(ts)
        g=np.zeros(len(H));systems=[];independent=[];weights=[]
        for idx,(b,z) in enumerate(zip(bases[1:],Z)):
            r,W=O.residual(b+A.real(z),True);r-=r0
            beta=np.minimum(200.,(1.+dot(r,r)/(scale+1.e-26))**(.25*p-.5))
            weights.append(beta)
            W*=beta[:,:,None,None,None];r*=beta[:,:,None]
            C,e,x,link,save=assemble(A,V0.copy(),W,r,mu,beta,idx)
            H+=C
            g+=e
            independent.append(stats((r+lin(W,A.real(x)))/beta[:,:,None]))
            systems.append((x,link,save,r,W,beta))
            print('COMPRESSED',it,idx,independent[-1][:2],time.monotonic()-start,flush=True)
        H=(H+H.T)/2
        R=cho_factor(H,lower=True,check_finite=False)
        def common(rhs):return cho_solve(R,rhs,check_finite=False)
        v=common(g)
        Y=np.array([row[0]+row[1]@v for row in systems])
        # High order defect iterations with the same moving and shape factors.
        def project_step(a,Y):
            Q0=qres(O,U.real(T@a));small=np.zeros_like(g);E=[]
            for k,(_,link,save,r,W,beta) in enumerate(systems):
                d=A.real(Y[k]);q=beta[:,:,None]*(qres(O,d)-Q0)
                rhs=A.adj(np.einsum('ijr,ijrhl->ijhl',q,W))
                name,anchor=save
                L=np.load(name,mmap_mode="r")
                t=cho_solve_banded((L,True),-rhs,check_finite=False)
                t-=anchor*(A.b@t)
                del L
                small+=D0.T@(q*beta[:,:,None]).ravel()-link.T@rhs
                E.append(t)
            w=common(small)
            return w,np.array([z+sys0[1]@w for z,sys0 in zip(E,systems)])
        tests=[]
        before=getDof(z0,Z,weights)
        best=before;v0=z0;V2=Z
        def offer(h,j,u,B):
            nonlocal best,v0,V2
            cur=z0+T@u
            mov=Z+B
            val=getDof(cur,mov,weights)
            tests.append([h,j,*val[:2],val[-1]])
            if val[-1]<best[-1]:
                v0=cur;V2=mov;best=val
            return val[-1]
        a,E=project_step(v,Y)
        for h in (1.,.56,.3,.16,.08,.04,.02):
            u=h*v+h*h*a
            B=h*Y+h*h*E
            last=offer(h,2,u,B)
            if last<before[-1]*4.:
                for j in range(3,7):
                    w,F=project_step(u,B)
                    u=h*v+w
                    B=h*Y+F
                    new=offer(h,j,u,B)
                    if new>last*.998:break
                    last=new
            if best[-1]<before[-1]*.998:break
        for row in systems:Path(row[2][0]).unlink()
        del row,systems,link,r,W,D0,V0
        print("REPROJECTED",it,mu,floor,before[:2],tests,time.monotonic()-start,flush=True)
        if best[-1]>=before[-1]:break
        z0=v0;Z=V2;previous=best
        records.append(dict(independent=independent,tests=tests,actual=best))
        np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),peak=peak,part=part,**archive)
        Path('coupled-progress.json').write_text(json.dumps(records)+'\n')
    assert np.max(abs(Z@A.b))<1.e-10 and abs(U.b@z0)<1.e-10
    del A,O,U,bases
    A,predict=lock(cfg,initial,peak,7,.169)
    O=A.O;U=Operator(*A.grid,corrected(list(archive.values()),D,K),D,K)
    O.ref=togram(predict(0.)+U.real(z0))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    data=[]
    for i,t in enumerate(np.r_[0.,ts]):
        b=predict(t);Zf=A.real(Z[i-1],True) if i else U.real(z0)
        note=O.inspect(b+Zf,b)
        print("JOINT_PHYSICAL",float(t),json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=records,audit=data))+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),peak=peak,part=part,**archive)
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    part=int(os.environ["SECTION"])
    design,cfg,peak,ini,n,steps=[
        (3,(109,76,44),.67,(17,15,9),17,6),
        (4,(131,88,48),.66,(21,19,11),16,6),
        (5,(140,94,51),.68,(20,17,11),16,6),
        (3,(144,99,53),.73,(21,19,12),18,6),
        (4,(138,92,50),.61,(18,17,10),22,6),
        (5,(152,106,54),.74,(22,21,12),16,6)][part]
    ts=[.015225383132953851,5/256,.51953125,1.,.106,.3164,.644]
    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-6)/(n-6))))
    lift_design(cfg,ini,np.array(sorted(ts)),steps,part,given(design),peak)
''',end="")

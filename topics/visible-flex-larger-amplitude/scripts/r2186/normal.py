from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2166/joint.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:22287]
print(prefix+r'''def normal_space(U0,ini):
    D,M,K=ini
    grid=grids(2*D+5,2*K+M+6,M+6)
    J=Operator(*grid,U0.L,D,K)
    F=higher(grid,L0,d,k).baseline(0.)
    n=np.cross(F[:,:,1],F[:,:,2])
    n/=np.linalg.norm(n,axis=-1,keepdims=True)
    nx,ny,nq=[len(z) for z in grid]
    w=np.r_[np.full(nx,1./nx),np.full(ny,.52/ny)]
    mass=np.zeros((J.N,J.N))
    B=np.zeros((len(n),nq,J.N))
    for h,c in enumerate(J.col):
        z=np.einsum('mrd,mq->rqmd',J.B[h][0],J.Q[h][0]).reshape(len(n),nq,-1)
        z*=np.sqrt(w[:,None,None]/nq)
        a=z.reshape(-1,c.stop-c.start)
        mass[c,c]=a.T@a
        B[:,:,c]=z*n[:,:,h,None]
    Q=null_space(U0.b[None,:])
    V=B.reshape(-1,J.N)@Q
    from scipy.linalg import eigh
    a,M=eigh(V.T@V,Q.T@mass@Q)
    W=Q@M[:,a>.69]
    W/=np.linalg.norm(W,axis=0)
    print("NORMAL_DOF",J.N,W.shape[1],a[0],a[-1],np.linalg.norm(U0.b@W),flush=True)
    return W
def normal_basis(U,B,T):
    # T maps scalar design coordinates into the frozen physical position space.
    nr,nq=B.shape[:2]
    m=T.shape[1]
    V=np.zeros((nr,nq,3,m))
    for h,c in enumerate(U.col):
        E=T[c].reshape(U.B[h].shape[1],U.B[h].shape[-1],m)
        for b in range(2):
            D=U.B[h][b+1]
            Q=U.Q[h][b+1].T
            for j in range(0,nr,32):
                part=slice(j,j+32)
                f=Q@(D[:,part]@E).transpose(1,0,2)
                for u in range(3):
                    V[part,:,u]+=f*B[part,:,u,h,b,None]
    return V
def assemble(A,V,W,r,mu,beta,index):
    S=A.form(W)
    penalty=np.maximum(S[0],1.e-6)*mu
    S[0]+=penalty
    L=cholesky_banded(S,lower=True,overwrite_ab=True,check_finite=False)
    for j in range(0,len(V),48):
        V[j:j+48]*=beta[j:j+48,:,None,None]
    C=couple(A,W,V)
    rhs=-A.adj(np.einsum('ijr,ijrhl->ijhl',r,W))
    B=np.column_stack([rhs,A.b,C])
    R=triangular(L,B,3*A.L)
    check=cho_solve_banded((L,True),B[:,0],check_finite=False)
    error=np.linalg.norm(R[:,0]-check)/(np.linalg.norm(check)+1.e-35)
    assert error<2.e-3
    anchor=R[:,1]/(A.b@R[:,1])
    R-=anchor[:,None]*(A.b@R)[None,:]
    Y=np.ascontiguousarray(R[:,2:])
    x=R[:,0].copy()
    del B,R
    name='tri_%03d.npy'%index
    np.save(name,L)
    del L,S
    a=V[:,:,:,0].copy()
    ca=A.adj(np.einsum('ijr,ijrhl->ijhl',a,W))
    xb=Y[:,0]
    ray=lin(W,A.real(xb))
    err0=np.max(abs(ca-C[:,0]))
    err1=abs(np.linalg.norm(a)**2-C[:,0]@xb-np.sum((a-ray)**2)-penalty@(xb**2))/(np.linalg.norm(a)**2)
    assert err0<2.e-6 and err1<2.e-5
    # Overwrite V with the projected derivative, in panels.
    for j in range(0,Y.shape[1],24):
        s=slice(j,j+24)
        V[:,:,:,s]-=lifted(A,W,Y[:,s])
    assert np.max(abs(ray+V[:,:,:,0]-a))<2.e-6
    print('CHECK',error,err0,err1,flush=True)
    G=Y.T@(penalty[:,None]*Y)
    h=np.zeros(len(G))
    for j in range(0,len(V),32):
        ll=V[j:j+32].reshape(-1,Y.shape[1])
        G+=ll.T@ll
        h+=ll.T@r[j:j+32].ravel()
    return G,h,x,Y,(name,anchor)
def lin(J,field):
    return np.einsum('ijrhl,ijlh->ijr',J,field[:,:,1:3])
def qres(O,field):
    u=O.a[:,:,None]*field[:,:,1]
    v=O.d[:,:,None]*(field[:,:,2]-O.c[:,:,None]*field[:,:,1])
    return np.stack((dot(u,u),np.sqrt(2.)*dot(u,v),dot(v,v)),axis=-1)
def design(cfg,ini,ts,budget,part):
    start=time.monotonic()
    grid=new_grid(*cfg,4,.5)
    A=Band(cfg,grid);O=A.O
    D,M,K=ini
    U=Operator(*grid,position_space(D,M,K),D,K)
    archive={f'm{i}':L for i,L in enumerate(U.L)}
    bases=[O.baseline(t) for t in np.r_[0.,ts]]
    del O.baseline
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
        mu=[1.e-11,5.e-13,4.e-14,2.e-14,2.e-14,6.e-14][it]
        floor=[5.e-10,1.e-11,1.e-13,1.e-14,1.e-14,1.e-14][it]
        p=[2,2,2,2.8,3.5,4.5][it]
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
        d0=U.real(T@v);V1=lin(J0,d0);Q0=qres(O,d0)
        print("NORMAL_LINEAR_ERROR",np.max(abs((D0@v).reshape(V1.shape)-V1)),flush=True)
        qg=np.zeros_like(g);Y=[];E=[];joint=[]
        for x,link,save,r,W,beta in systems:
            y=x+link@v
            b=beta[:,:,None]
            d=A.real(y);rr=(r+lin(W,d))/b-V1
            joint.append(stats(rr))
            q=b*(qres(O,d)-Q0)
            rhs=A.adj(np.einsum('ijr,ijrhl->ijhl',q,W))
            name,anchor=save
            L=np.load(name)
            t=cho_solve_banded((L,True),-rhs,check_finite=False)
            t-=anchor*(A.b@t)
            del L
            Path(name).unlink()
            qg+=D0.T@(q*b).ravel()-link.T@rhs
            Y.append(y);E.append(t)
        a=common(qg)
        E=np.array([z+sys0[1]@a for z,sys0 in zip(E,systems)])
        Y=np.array(Y)
        del C,x,link,r,W,systems,D0,V0
        tests=[]
        before=getDof(z0,Z,weights)
        for h in (1.,.6,.35,.2,.1,.05,.025,.01):
            v0=z0+T@(h*v+h*h*a)
            V2=Z+h*Y+h*h*E
            val=getDof(v0,V2,weights)
            tests.append([h,*val[:2],val[-1]])
            if val[-1]<before[-1]*.99999:break
        print("ACTUAL_BAND",it,mu,floor,max(s[0] for s in independent),max(s[0] for s in joint),tests,flush=True)
        if val[-1]>=before[-1]:break
        z0=v0;Z=V2;previous=val
        records.append(dict(independent=independent,joint=joint,tests=tests,actual=val))
        np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),**archive)
        Path('coupled-progress.json').write_text(json.dumps(records)+'\n')
    assert np.max(abs(Z@A.b))<1.e-10 and abs(U.b@z0)<1.e-10
    del A,O,U,bases
    grid=new_grid(*cfg,6,.271)
    A=Band(cfg,grid);O=A.O;U=Operator(*grid,corrected(list(archive.values()),D,K),D,K)
    O.ref=togram(O.baseline(0.)+U.real(z0))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    data=[]
    for i,t in enumerate(np.r_[0.,ts]):
        b=O.baseline(t);Zf=A.real(Z[i-1],True) if i else U.real(z0)
        note=O.inspect(b+Zf,b)
        print("JOINT_PHYSICAL",float(t),json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=records,audit=data))+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),**archive)
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    part=int(os.environ["SECTION"])
    cfg,ini,n,steps=[
        ((112,72,44),(21,19,11),8,6),
        ((140,95,52),(24,23,14),10,6),
        ((171,115,61),(22,19,12),10,6),
        ((125,84,48),(23,23,14),18,6),
        ((151,99,54),(27,25,15),14,6),
        ((173,115,63),(26,23,14),12,6)][part]
    ts=[.015225383132953851,5/256,.51953125,1.]
    if n>4:ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-3)/(n-3))))
    design(cfg,ini,np.array(sorted(ts)),steps,part)
''',end="")

from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2154/band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:19708]
print(prefix+r'''
def triangular(L,B,block):
    # Block sweeps in LAPACK lower-band storage. Distinct column offsets have stride ld-1.
    N=len(B);ld=L.shape[0]
    assert L.flags.f_contiguous and N%block==0
    X=np.ascontiguousarray(B.copy())
    for reverse in (False,True):
        for j in (range(N-block,-1,-block) if reverse else range(0,N,block)):
            m=min(ld+block-1,N-j)
            view=np.lib.stride_tricks.as_strided(L[:,j:],shape=(m,block),strides=(8,8*(ld-1)),writeable=False)
            R=view[:block]
            s=j+block;sl=slice(j,s)
            P=view[block:].copy()
            if len(P)>ld-block:
                P[ld-block:]=np.triu(P[ld-block:],1)
            if reverse:
                X[sl]-=P.T@X[s:j+m]
                X[sl]=solve_triangular(R,X[sl],lower=True,trans=1,check_finite=False)
            else:
                X[sl]=solve_triangular(R,X[sl],lower=True,check_finite=False)
                X[s:j+m]-=P@X[sl]
    return X
def basis0(A,O,W):
    # common initial position Jacobian
    n,p=W.shape[:2]
    data=np.zeros((n,p,3,O.N))
    for h,c in enumerate(O.col):
        for b in range(2):
            T=O.B[h][b+1];Q=O.Q[h][b+1]
            for j in range(0,n,64):
                part=slice(j,j+64)
                V=np.einsum('mrd,mq->rqmd',T[:,part],Q).reshape(-1,p,c.stop-c.start)
                data[part,:,:,c]+=V[:,:,None,:]*W[part,:,:,h,b,None]
    return data
def couple(A,W,V):
    nx,nq,_,P=V.shape
    M=np.zeros((A.N,3,A.L,P))
    for h in range(3):
        for b in range(2):
            slab=M[:,h].reshape(A.N,-1)
            Z=np.empty((nx,A.L,P))
            for start in range(0,nx,80):
                s=slice(start,start+80)
                G=np.einsum('ija,ijak->ijk',W[s,:,:,h,b],V[s])
                Z[s]=A.Q[h][b]@G
            M[:,h]+=(A.D[b].T@Z.reshape(nx,-1)).reshape(A.N,A.L,P)
    R=M.reshape(A.n,P)
    out=np.zeros_like(R)
    # The only collisions are within three boundary blocks at either end.
    d=9*A.L
    out[d:-d]=R[d:-d]
    for i in list(range(d))+list(range(A.n-d,A.n)):
        out[A.loc[i]]+=R[i]*A.mult[i]
    return out
def assemble(A,V,W,r,mu):
    S=A.form(W)
    S[0]+=np.maximum(S[0],1.e-6)*mu
    L=cholesky_banded(S,lower=True,overwrite_ab=True,check_finite=False)
    C=couple(A,W,V)
    def rhs(r):return -A.adj(np.einsum('ijr,ijrhl->ijhl',r,W))
    B=np.column_stack([rhs(r),A.b,C])
    R=triangular(L,B,3*A.L)
    check=cho_solve_banded((L,True),B[:,0],check_finite=False)
    error=np.linalg.norm(R[:,0]-check)/(np.linalg.norm(check)+1.e-35)
    print("BLOCK_ERROR",error,flush=True)
    assert error<2.e-3
    anchor=R[:,1]/(A.b@R[:,1])
    R-=anchor[:,None]*(A.b@R)[None,:]
    def inv(z):
        y=cho_solve_banded((L,True),rhs(z),check_finite=False)
        return y-anchor*(A.b@y)
    return C,R[:,0],np.ascontiguousarray(R[:,2:]),inv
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
    bases=[O.baseline(t) for t in np.r_[0.,ts]]
    del O.baseline
    z0=np.zeros(U.N);Z=np.zeros((len(ts),A.n))
    records=[]
    print("SHARED_BAND",cfg,ini,ts.tolist(),U.N,A.n,time.monotonic()-start,flush=True)
    def getDof(z0,Z):
        base=O.residual(bases[0]+U.real(z0))
        res=[]
        for b,z in zip(bases[1:],Z):
            q=O.residual(b+A.real(z))-base
            res.append(stats(q))
        vals=np.array(res)
        return [float(np.linalg.norm(vals[:,1])),float(vals[:,0].max()),res]
    previous=getDof(z0,Z)
    print('START',previous[:2],flush=True)
    for it in range(budget):
        mu=[5.e-11,1.e-11,2.e-12,1.e-12][it]
        floor=[2.e-9,7.e-11,2.e-12,2.e-13][it]
        r0,J0=O.residual(bases[0]+U.real(z0),True)
        V=basis0(A,U,J0);flat=V.reshape(-1,U.N)
        D0=flat.T@flat
        H=len(ts)*D0;H.flat[::U.N+1]+=len(ts)*floor*np.maximum(np.diag(D0),1.e-5)
        g=np.zeros(U.N);systems=[];independent=[]
        for idx,(b,z) in enumerate(zip(bases[1:],Z)):
            r,W=O.residual(b+A.real(z),True);r-=r0
            C,x,link,inv=assemble(A,V,W,r,mu)
            H-=C.T@link
            g+=flat.T@r.ravel()+C.T@x
            independent.append(stats(r+lin(W,A.real(x))))
            systems.append((C,x,link,inv,r,W))
            print('COMPRESSED',it,idx,independent[-1][:2],time.monotonic()-start,flush=True)
        H=(H+H.T)/2
        R=cho_factor(H,lower=True,check_finite=False)
        w=cho_solve(R,U.b,check_finite=False)
        def common(rhs):
            a=cho_solve(R,rhs,check_finite=False)
            return a-w*((U.b@a)/(U.b@w))
        v=common(g)
        d0=U.real(v);V0=lin(J0,d0);Q0=qres(O,d0)
        qg=np.zeros_like(g);Y=[];T=[];joint=[]
        for C,x,link,inv,r,W in systems:
            y=x+link@v
            d=A.real(y);rr=r+lin(W,d)-V0
            joint.append(stats(rr))
            q=qres(O,d)-Q0
            t=inv(q)
            qg+=flat.T@q.ravel()+C.T@t
            Y.append(y);T.append(t)
        a=common(qg)
        T=np.array([z+sys0[2]@a for z,sys0 in zip(T,systems)])
        Y=np.array(Y)
        del C,x,link,inv,r,W,systems,flat,V
        tests=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            v0=z0+h*v+h*h*a
            V1=Z+h*Y+h*h*T
            val=getDof(v0,V1)
            tests.append([h,*val[:2]])
            if val[0]<previous[0]*.9999:break
        print("ACTUAL_BAND",it,mu,floor,max(s[0] for s in independent),max(s[0] for s in joint),tests,flush=True)
        if val[0]>=previous[0]:break
        z0=v0;Z=V1;previous=val
        records.append(dict(independent=independent,joint=joint,tests=tests,actual=val))
        np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records))
        Path('coupled-progress.json').write_text(json.dumps(records)+'\n')
    assert np.max(abs(Z@A.b))<1.e-10 and abs(U.b@z0)<1.e-10
    del A,O,U,bases
    grid=new_grid(*cfg,6,.271)
    A=Band(cfg,grid);O=A.O;U=Operator(*grid,position_space(D,M,K),D,K)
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
    np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records))
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    part=int(os.environ["SECTION"])
    cfg,ini,n,steps=[
        ((82,51,34),(10,9,6),4,4),
        ((126,80,48),(13,11,7),4,4),
        ((170,114,60),(16,15,9),4,4),
        ((101,67,42),(15,13,8),10,4),
        ((122,84,48),(19,17,10),14,4),
        ((149,96,55),(14,13,8),14,4)][part]
    ts=[.015225383132953851,5/256,.51953125,1.]
    if n>4:ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-3)/(n-3))))
    design(cfg,ini,np.array(sorted(ts)),steps,part)
''',end="")

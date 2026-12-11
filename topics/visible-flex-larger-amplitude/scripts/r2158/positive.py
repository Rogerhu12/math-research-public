from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2158/joint.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:21816]
print(prefix+r'''def lifted(A,W,Y):
    p=Y.shape[1];r,q=W.shape[:2]
    U=(Y[A.loc]*A.mult[:,None]).reshape(A.N,3,A.L,p)
    T=np.zeros((r,q,3,p))
    for h in range(3):
        for b in range(2):
            Y0=(A.D[b]@U[:,h].reshape(A.N,-1)).reshape(r,A.L,p)
            for i in range(0,r,32):
                s=slice(i,i+32)
                Q=A.Q[h][b].T@Y0[s]
                for c in range(3):
                    T[s,:,c]+=W[s,:,c,h,b,None]*Q
    return T
def assemble(A,V,W,r,mu):
    S=A.form(W)
    penalty=np.maximum(S[0],1.e-6)*mu
    S[0]+=penalty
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
    Y=np.ascontiguousarray(R[:,2:])
    a=V[:,:,:,0]
    ca=-rhs(a)
    xb=Y[:,0]
    e=A.real(xb)
    ray=lin(W,e)
    proj=V-lifted(A,W,Y)
    print("RANGE",np.max(abs(ca-C[:,0])),np.max(abs(ray+proj[:,:,:,0]-a)),np.linalg.norm(a),np.linalg.norm(a-ray),np.linalg.norm(a)**2-C[:,0]@xb,np.sum((a-ray)**2)+penalty@(xb**2),flush=True)
    ll=proj.reshape(-1,Y.shape[1])
    G=ll.T@ll+Y.T@(penalty[:,None]*Y)
    h=ll.T@r.ravel()
    return G,h,R[:,0].copy(),Y,inv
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
        H=np.diag(len(ts)*floor*np.maximum(np.diag(D0),1.e-5))
        g=np.zeros(U.N);systems=[];independent=[]
        for idx,(b,z) in enumerate(zip(bases[1:],Z)):
            r,W=O.residual(b+A.real(z),True);r-=r0
            C,e,x,link,inv=assemble(A,V,W,r,mu)
            H+=C
            g+=e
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
            qg+=flat.T@q.ravel()-link.T@A.adj(np.einsum('ijr,ijrhl->ijhl',q,W))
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

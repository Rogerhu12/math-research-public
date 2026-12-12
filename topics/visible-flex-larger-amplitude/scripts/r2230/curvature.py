from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2186/normal.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:25503]
print(prefix+r'''def kappa_rows(F,J,Y,target):
    E,B,G=np.moveaxis(togram(F),-1,0)
    det=E*G-B*B
    n=np.cross(F[:,:,1],F[:,:,2])/np.sqrt(det)[:,:,None]
    a,b,c=[dot(F[:,:,i],n) for i in range(3,6)]
    h=(a*G+c*E-2*b*B)/(2*det)
    sig=h+np.where(h<0.,-1.,1.)*np.sqrt(np.maximum(0.,h*h-(a*c-b*b)/det))
    val=np.abs(sig)
    top=np.unravel_index(val.argmax(),val.shape)
    info=(float(val[top]),*map(int,top))
    # Retain the most violated node in each tile.
    i,j=np.where(val>target)
    if not len(i):return info,None,None
    order=np.argsort(-val[i,j])
    _,z=np.unique((i[order]//3)*val.shape[1]+j[order]//2,return_index=True)
    pick=order[np.sort(z)[:220]]
    ix=i[pick];jq=j[pick]
    i=(ix,jq);s=sig[i]
    E,B,G,det,a,b,c,n=E[i],B[i],G[i],det[i],a[i],b[i],c[i],n[i]
    f=F[i];p=f[:,1];q=f[:,2]
    a-=E*s;b-=B*s;c-=G*s
    u,v=np.where(abs(a)>abs(c),b,c),np.where(abs(a)>abs(c),-a,-b)
    zero=(u==0)&(v==0)
    u[zero]=1.
    size=np.sqrt(E*u*u+2*B*u*v+G*v*v)
    u=u/size;v=v/size
    T=u[:,None]*p+v[:,None]*q
    W=np.column_stack([u*u,2*u*v,v*v])
    D=np.einsum('pi,pij->pj',W,f[:,3:6])
    e=dot(p,D);g=dot(q,D)
    gam=np.column_stack([(G*e-B*g)/det,(E*g-B*e)/det])
    C=np.concatenate([-gam,W],axis=1)[:,:,None]*n[:,None,:]
    C[:,:2]-=2*s[:,None,None]*np.column_stack([u,v])[:,:,None]*T[:,None,:]
    C*=np.sign(s)[:,None,None]
    r=len(s)
    if isinstance(J,Operator):
        R=np.zeros((r,J.N))
        for h,d0 in enumerate(J.col):
            R[:,d0]=sum((J.B[h][l][:,ix,:]*J.Q[h][l][:,jq,None]).transpose(1,0,2).reshape(r,-1)*C[:,l-1,h,None] for l in range(1,6))
        return info,R@Y,abs(s)-target
    x,y,_=J.grid
    p=J.raw[0][ix];d=J.raw[1][ix];w=J.raw[2][ix];e=J.D[1][ix].toarray()
    cap=ix>len(x);pole=ix==len(x)
    rad=geom.R*y[ix[cap]-len(x),None]
    u=d.copy();u[cap]=(d[cap]-e[cap])/rad;u[pole]=w[pole]/2
    # Angular second derivative has two radial coefficients for 1 and m^2.
    c0=np.zeros_like(p);c2=-p
    c0[cap]=d[cap]/rad;c2[cap]=-e[cap]/rad
    c0[pole]=w[pole];c2[pole]=-w[pole]/2
    R=np.zeros((r,J.N,3,J.L))
    for h in range(3):
        b,c=[u0[:,jq].T for u0 in J.Q[h]]
        m=J.mm[h].T
        for l,(r0,q0) in enumerate([(d,b),(e,c),(w,b),(u,c),(c0,b),(c2,b*m*m)]):
            R[:,:,h]+=r0[:,:,None]*(C[:,min(l,4),h,None]*q0)[:,None,:]
    Q=csr_matrix(R.reshape(r,-1))
    Q.data*=J.mult[Q.indices]
    Q.indices=J.loc[Q.indices]
    return info,Q@Y,abs(s)-target

def limit_kappa(R,v,A,U,T,bases,ts,z0,Z,systems):
    from scipy.optimize import minimize
    S=[];G=[];v0=v.copy()
    for step in range(4):
        done=True;report=[]
        for j,t in enumerate(np.r_[0.,ts]):
            if .12<t<.81:continue
            if j==0:
                J=U;Y=T;F=bases[0]+J.real(z0+Y@v)
            else:
                off,Y=systems[j-1][:2]
                J=A;F=bases[j]+J.real(Z[j-1]+off+Y@v,True)
            info,M,c=kappa_rows(F,J,Y,3.014)
            report.append([j,*info])
            if M is None:continue
            done=False
            Q=solve_triangular(R[0],M.T,lower=True,check_finite=False).T
            norm=np.linalg.norm(Q,axis=1)
            S.append(Q/norm[:,None])
            G.append((c+M@(v0-v))/norm)
        print("KAPPA",step,max(report,key=lambda z:z[1]),flush=True)
        if done:break
        M=np.vstack(S);g=np.concatenate(G)
        unit=max(np.max(abs(g)),1.e-20);g=g/unit
        def dual(a):
            w=M.T@a
            return .5*(w@w+1.e-6*(a@a))-a@g,M@w+1.e-6*a-g
        opt=minimize(dual,np.zeros(len(g)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(g),options={'maxiter':180,'gtol':2.e-6,'ftol':1.e-10})
        v=v0-solve_triangular(R[0],M.T@opt.x,lower=True,trans=1,check_finite=False)*unit
        print('LIMITED',len(g),opt.nit,unit,flush=True)
    return v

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
        mu=[1.e-11,5.e-13,5.e-14,1.e-14,1.e-14,2.e-14][it]
        floor=[5.e-10,1.e-11,1.e-13,1.e-14,1.e-14,1.e-14][it]
        p=[2,2,2,2.55,3.1,3.8][it]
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
        v=limit_kappa(R,common(g),A,U,T,bases,ts,z0,Z,systems)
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

def geom_knots(n,R):
    s=np.arange(n+1)/n
    x=(s-peak*np.sin(2*np.pi*s)/(2*np.pi))*R
    x[[0,-1]]=0.,R
    return x
if __name__=="__main__":
    part=int(os.environ["SECTION"])
    cfg,ini,n,peak=[
        ((125,84,48),(23,23,14),18,.38),
        ((129,89,49),(25,23,15),19,.60),
        ((145,98,54),(26,25,15),17,.7),
        ((152,102,55),(24,23,14),22,.58),
        ((146,96,54),(29,25,16),19,.54),
        ((174,116,64),(26,23,14),19,.65)][part]
    ts=[.015225383132953851,5/256,.51953125,1.]
    if part:ts.extend([.106,.3164,.644])
    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-len(ts)+1)/(n-len(ts)+1))))
    design(cfg,ini,np.array(sorted(ts)),6,part)
''',end="")

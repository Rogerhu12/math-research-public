from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2230/curvature.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:28211]
print(prefix+r'''                J=U;Y=T;F=bases[0]+J.real(z0+Y@v,True)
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

def geom_knots(n,R):
    s=np.arange(n+1)/n
    x=(s-peak*np.sin(2*np.pi*s)/(2*np.pi))*R
    x[[0,-1]]=0.,R
    return x
def control_basis(U,ini,F):
    sx,sy,L=ini
    def greville(n,r):
        f=spline(geom_knots(n,r))
        return np.asarray([f.t[j+1:j+6].mean() for j in range(len(f.c))])
    x,y,q=U.grid
    xp=greville(sx,X)[:-3]
    yp=greville(sy,geom.R)[::-1]/geom.R
    ii=np.r_[np.argmin(abs(xp[:,None]-x),axis=1),len(x)+np.argmin(abs(yp[:,None]-y),axis=1)]
    n=np.cross(F[ii,:,1],F[ii,:,2])
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    n[len(xp):]*=-1.
    mask=((U.loc==np.arange(U.n))&(U.mult!=0)).reshape(U.N,3*L)
    b=np.cos(2*np.arange(L-2)*q[:,None])
    T=np.zeros((U.n,U.N*(L-2)));start=0
    pinv=[np.linalg.pinv(pair[0].T) for pair in U.Q]
    for j in range(U.N):
        c=np.vstack([pinv[h]@(n[j,:,h,None]*b) for h in range(3)])
        c*=mask[j,:,None]
        Q,s,_=np.linalg.svd(c,full_matrices=False)
        m=np.count_nonzero(s>1.e-4)
        T[j*3*L:(j+1)*3*L,start:start+m]=Q[:,:m]
        start+=m
    T=T[:,:start]
    T=T@null_space((U.b@T)[None,:])
    assert np.linalg.norm(U.b@T)<1.e-11
    print("SHAPE_TILE",ini,T.shape,len(ii),flush=True)
    return T
def hybrid(cfg,ini,ts,budget,part):
    start=time.monotonic()
    grid=new_grid(*cfg,4,.5)
    A=Band(cfg,grid);O=A.O
    U=Band(ini,grid);del U.O
    bases=[O.baseline(t) for t in np.r_[0.,ts]]
    del O.baseline
    z0=np.zeros(U.n);Z=np.zeros((len(ts),A.n))
    T=control_basis(U,ini,bases[0])
    archive={}
    records=[]
    print("SHARED_BAND",cfg,ini,ts.tolist(),U.n,A.n,time.monotonic()-start,flush=True)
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
        mu=[8.e-12,4.e-13,3.e-14,1.4e-14,1.e-14,1.e-14,1.4e-14,3.e-14][it]
        floor=[1.e-9,8.e-12,9.e-14,1.4e-14,9.e-15,5.e-15,5.e-15,5.e-15][it]
        p=[2,2,2,2,2.4,2.8,3.3,4.1][it]
        r0,J0=O.residual(bases[0]+U.real(z0),True)
        V0=lifted(U,J0,T)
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
    grid=new_grid(*cfg,7,.213)
    A=Band(cfg,grid);O=A.O;predict=O.baseline
    U=Band(ini,grid);del U.O
    O.ref=togram(predict(0.)+U.real(z0,True))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    data=[]
    for i,t in enumerate(np.r_[0.,ts]):
        b=predict(t);Zf=A.real(Z[i-1],True) if i else U.real(z0,True)
        note=O.inspect(b+Zf,b)
        print("JOINT_PHYSICAL",float(t),json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=records,audit=data))+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),peak=peak,part=part,**archive)
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    part=int(os.environ["SECTION"])
    ini,freq,L,n,peak=[
        ((18,12,13),6,42,17,.46),
        ((20,14,15),6,47,19,.58),
        ((25,16,15),5,48,20,.58),
        ((21,14,14),7,54,21,.71),
        ((16,11,19),8,50,21,.64),
        ((26,17,14),5,51,24,.67)][part]
    cfg=(ini[0]*freq,ini[1]*freq,L)
    ts=[.015225383132953851,5/256,.51953125,1.,.106,.3164,.644]
    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-6)/(n-6))))
    hybrid(cfg,ini,np.array(sorted(ts)),8,part)
''',end="")

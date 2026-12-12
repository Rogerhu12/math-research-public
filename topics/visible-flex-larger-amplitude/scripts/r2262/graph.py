from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2246/aligned.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:25503]
print(prefix+r'''def geom_knots(n,R):
    s=np.arange(n+1)/n
    x=(s-peak*np.sin(2*np.pi*s)/(2*np.pi))*R
    x[[0,-1]]=0.,R
    return x
def build_frames(ts,deg=(84,75,43)):
    D,M,K=deg
    L=position_space(D,M,K)
    grid=grids(2*D+5,2*K+M+6,M+12)
    F=higher(grid,L,D,K)
    Q=[np.linalg.pinv(z[0].T) for z in F.Q]
    B=[np.linalg.pinv(z[0]) for z in F.B]
    a=[]
    for t in ts:
        U=F.baseline(t)
        n=np.cross(U[:,:,1],U[:,:,2]);n[len(grid[0]):]*=-1.
        n/=np.linalg.norm(n,axis=-1,keepdims=True)
        z=np.concatenate([(B[h]@(Q[h]@n[:,:,h].T)[:,:,None]).ravel() for h in range(3)])
        a.append(z)
        err=np.linalg.norm(F.real(z)[:,:,0]-n,axis=-1)
        print("TRANSVERSE",float(t),err.max(),flush=True)
    return corrected(L,D,K),np.array(a),deg,L
def normalize(X):
    a=X[:,:,0];r=np.linalg.norm(a,axis=-1)
    assert r.min()>.96
    Y=X.copy()
    w=Y[:,:,0]=a/r[:,:,None]
    d=[np.zeros_like(r)]
    for j in range(1,3):
        d.append(dot(X[:,:,j],w))
        Y[:,:,j]=(X[:,:,j]-w*d[j][:,:,None])/r[:,:,None]
    for l,(i,j) in enumerate([(1,1),(1,2),(2,2)],3):
        g=dot(X[:,:,l],w)+r*dot(Y[:,:,i],Y[:,:,j])
        Y[:,:,l]=(X[:,:,l]-g[:,:,None]*w-d[i][:,:,None]*Y[:,:,j]-d[j][:,:,None]*Y[:,:,i])/r[:,:,None]
    return Y
def frames(grid,defn):
    L,a,(D,M,K),_=defn
    U=Operator(*grid,L,D,K)
    return [normalize(U.real(z)) for z in a]
class Scalar:
    def __init__(self,grid,ini,build=True):
        U=self.U=Band(ini,grid);del U.O
        loc=U.loc.reshape(U.N,3,U.L)
        mul=U.mult.reshape(U.N,3,U.L)
        ix=np.arange(U.n).reshape(U.N,3,U.L)
        loc[0,2]=loc[1,2]=ix[1,2]
        mul[0:2,2]=1.
        choose=np.where((loc[:,2]==ix[:,2])&(mul[:,2]!=0))
        I=ix[:,2][choose]
        assert I[0]==ix[1,2,0]
        self.I=I;self.n=len(I)-1
        if not build:return
        V=np.zeros((U.n,self.n))
        V[I[1:]]=np.eye(self.n)
        V[I[0],:U.L-1]=-1.
        W=(V[loc[:,2]]*mul[:,2,:,None])
        self.D=np.empty((sum(map(len,grid[:2])),len(grid[2]),3,self.n))
        for i,(r,q) in enumerate([(csr_matrix(U.raw[0]),U.Q[2][0]),(U.D[0],U.Q[2][0]),(U.D[1],U.Q[2][1])]):
            f=(r@W.reshape(U.N,-1)).reshape(-1,U.L,self.n)
            for j in range(0,len(f),32):
                slab=slice(j,j+32)
                self.D[slab,:,i]=q.T@f[slab]
        test=np.random.default_rng(921).normal(size=self.n)
        err=np.max(abs((self.D@((test)[:,None]))[:,:,:,0]-self.real(test)[:,:,:3]))
        assert err<1.e-8 and np.max(abs(self.D[0,0,0]))<1.e-10
        print("SCALAR",self.n,err,flush=True)
    def real(self,z):
        v=np.zeros(self.U.n);v[self.I[1:]]=z;v[self.I[0]]=-z[:self.U.L-1].sum()
        return self.U.real(v,True)[:,:,:,2].copy()
def prod(u,n):
    X=u[:,:,:1,None]*n
    X[:,:,1:]+=u[:,:,1:,None]*n[:,:,:1]
    for l,(i,j) in enumerate([(1,1),(1,2),(2,2)],3):
        X[:,:,l]+=u[:,:,i,None]*n[:,:,j]+u[:,:,j,None]*n[:,:,i]
    return X
def response(W,n):
    C=np.empty(W.shape[:3]+(3,))
    C[:,:,:,0]=lin(W,n)
    C[:,:,:,1:]=np.einsum('ijrhl,ijh->ijrl',W,n[:,:,0])
    return C
def project_gram(S,C):
    V=np.empty_like(S.D)
    for j in range(0,len(C),32):
        t=slice(j,j+32)
        V[t]=C[t]@S.D[t]
    return V
def graph(cfg,ini,ts,part):
    start=time.monotonic()
    alltimes=np.r_[0.,ts]
    phi=build_frames(alltimes)
    grid=new_grid(*cfg,4,.5)
    A=Band(cfg,grid);O=A.O
    S=Scalar(grid,ini)
    bases=[O.baseline(t) for t in alltimes]
    del O.baseline
    N=frames(grid,phi)
    z0=np.zeros(S.n);Z=np.zeros((len(ts),A.n))
    records=[]
    def getDof(z0,Z,weights=None):
        alpha=S.real(z0)
        base=O.residual(bases[0]+prod(alpha,N[0]))
        res=[];weighted=[]
        for i,(b,z) in enumerate(zip(bases[1:],Z)):
            q=O.residual(b+prod(alpha,N[i+1])+A.real(z))-base
            res.append(stats(q))
            if weights is not None:weighted.append(np.linalg.norm(q*weights[i][:,:,None]))
        vals=np.asarray(res)
        return [float(np.linalg.norm(vals[:,1])),float(vals[:,0].max()),res,float(np.linalg.norm(weighted))]
    previous=getDof(z0,Z)
    matrices={f'm{i}':L for i,L in enumerate(phi[3])}
    def checkpoint():
        np.savez_compressed('coupled-state.npz',cfg=cfg,ini=ini,ts=ts,z0=z0,Z=Z,paid=len(records),a=phi[1],deg=phi[2],peak=peak,part=part,**matrices)
    for it in range(8):
        mu=[4.e-12,1.e-13,1.e-14,6.e-15,6.e-15,9.e-15,1.5e-14,4.e-14][it]
        floor=[6.e-10,3.e-11,8.e-13,5.e-14,1.e-14,8.e-15,8.e-15,8.e-15][it]
        p=[2,2,2,2,2.6,3.,3.6,4.15][it]
        alpha=S.real(z0)
        r0,J0=O.residual(bases[0]+prod(alpha,N[0]),True)
        C0=response(J0,N[0])
        D0=S.D.reshape(-1,S.n)
        H=np.diag(len(ts)*floor*np.maximum(np.einsum('ij,ij->j',D0,D0),1.e-6))
        scale=(previous[0]**2)/len(ts)
        g=np.zeros(S.n);systems=[];weights=[]
        for idx,(b,z) in enumerate(zip(bases[1:],Z)):
            r,W=O.residual(b+prod(alpha,N[idx+1])+A.real(z),True);r-=r0
            C=C0-response(W,N[idx+1])
            V=project_gram(S,C)
            beta=np.minimum(200.,(1.+dot(r,r)/(scale+1.e-26))**(.25*p-.5))
            weights.append(beta)
            W*=beta[:,:,None,None,None];r*=beta[:,:,None]
            B,e,x,link,save=assemble(A,V,W,r,mu,beta,idx)
            del V
            H+=B;g+=e
            systems.append((x,link,save,W,beta,C))
            print('COMPRESSED',it,idx,time.monotonic()-start,flush=True)
        R=cho_factor((H+H.T)*.5,lower=True,check_finite=False)
        def common(rhs):return cho_solve(R,rhs,check_finite=False)
        v=common(g)
        Y=np.array([row[0]+row[1]@v for row in systems])
        def project_step(a,Y):
            da=S.real(a)
            Q0=qres(O,prod(da,N[0]))
            small=np.zeros_like(g);E=[]
            for i,(_,link,save,W,beta,C) in enumerate(systems):
                d=A.real(Y[i])+prod(da,N[i+1])
                q=beta[:,:,None]*(qres(O,d)-Q0)
                rhs=A.adj(np.einsum('ijr,ijrhl->ijhl',q,W))
                name,anchor=save
                L=np.load(name,mmap_mode="r")
                t=cho_solve_banded((L,True),-rhs,check_finite=False)
                t-=anchor*(A.b@t)
                del L
                G=np.einsum('ijrk,ijr->ijk',C,q*beta[:,:,None])
                small+=D0.T@G.ravel()-link.T@rhs
                E.append(t)
            w=common(small)
            return w,np.array([z+sys0[1]@w for z,sys0 in zip(E,systems)])
        before=getDof(z0,Z,weights);best=before;v0=z0;V2=Z;tests=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            u=h*v;B=h*Y;last=1.e10
            for j in range(1,6):
                cur=z0+u;mov=Z+B
                val=getDof(cur,mov,weights)
                tests.append([h,j,*val[:2],val[-1]])
                if val[-1]<best[-1]:
                    v0=cur;V2=mov;best=val
                if j>=2 and (val[-1]>last*.998 or val[-1]>before[-1]*8.):break
                if j==5:break
                last=val[-1]
                w,F=project_step(u,B)
                u=h*v+w;B=h*Y+F
            if best[-1]<before[-1]*.998:break
        for row in systems:Path(row[2][0]).unlink()
        del row,systems,link,r,W,D0
        print("NORMAL_GRAPH",it,mu,floor,before[:2],best[:2],time.monotonic()-start,flush=True)
        if best[-1]>=before[-1]:break
        z0=v0;Z=V2;previous=best
        records.append(dict(tests=tests,actual=best))
        checkpoint()
        Path('coupled-progress.json').write_text(json.dumps(records)+'\n')
    del A,O,S,N,bases
    grid=new_grid(*cfg,7,.213)
    A=Band(cfg,grid);O=A.O
    S=Scalar(grid,ini,False);N=frames(grid,phi)
    alpha=S.real(z0)
    assert np.max(abs(Z@A.b))<1.e-10 and abs(alpha[0,0,0])<1.e-10
    O.ref=togram(O.baseline(0.)+prod(alpha,N[0]))
    E,F,G=np.moveaxis(O.ref,-1,0)
    O.c=F/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-F*O.c)
    data=[]
    for i,t in enumerate(alltimes):
        b=O.baseline(t)
        now=b+prod(alpha,N[i])
        if i:now+=A.real(Z[i-1],True)
        note=O.inspect(now,b)
        print("JOINT_PHYSICAL",float(t),json.dumps(note),flush=True)
        data.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(history=records,audit=data))+'\n')
    checkpoint()
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    part=int(os.environ["SECTION"])
    ini,freq,L,n,peak=[
        ((16,10,12),7,43,17,.53),
        ((20,14,14),6,47,19,.61),
        ((24,16,15),5,48,21,.6),
        ((20,14,16),7,54,20,.68),
        ((16,11,19),8,51,23,.64),
        ((29,18,13),5,52,18,.69)][part]
    cfg=(ini[0]*freq,ini[1]*freq,L)
    ts=[.015225383132953851,5/256,.51953125,1.,.106,.3164,.644]
    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-6)/(n-6))))
    graph(cfg,ini,np.array(sorted(ts)),part)
''',end="")

from pathlib import Path
base=Path(__file__).resolve().parents[1]/"r2122/fixed.py"
print(base.read_text()[:9475]+r'''    def pair(self,L,Y,J2):
        # L[i,q,u,h,j] is the weighted derivative of residual u in column j, coordinate h.
        A=np.zeros((self.N,Y.N),order='C')
        for f in range(3):
          for g in range(3):
            for i in range(2):
              for j in range(2):
                data=np.sum(L[:,:,:,f,i]*J2[:,:,:,g,j],axis=2)
                U=self.B[f][i+1];V=Y.B[g][j+1]
                P=self.Q[f][i+1];S=Y.Q[g][j+1]
                W=(P[:,None,:]*data[None,:,:])@S.T
                W=W[:,:,:,None]*V.transpose(1,0,2)[None,:,:,:]
                T=U.transpose(0,2,1)@W.reshape(*W.shape[:2],-1)
                A[self.col[f],Y.col[g]]+=T.reshape(T.shape[0]*T.shape[1],-1)
        return A

def factor(H,anchor,mu):
    H.flat[::len(H)+1]+=mu
    c=cho_factor(H,lower=True,overwrite_a=True,check_finite=False)
    d=cho_solve(c,anchor,check_finite=False)
    h=d/(d@anchor)
    def solve(y):
        z=cho_solve(c,y,check_finite=False)
        if z.ndim==1:return z-h*(anchor@z)
        z-=np.outer(h,anchor@z)
        return z
    return solve

def adj(Y,r,O):
    return O.adj(np.einsum("ijrhl,ijr->ijhl",Y,r))
def normal(M,O):
    D=O.form(M)
    for f in range(3):
        for g in range(f):D[O.col[g],O.col[f]]=D[O.col[f],O.col[g]].T
    return D.T
def linearp(M,S):
    return np.einsum('ijrhl,ijlh->ijr',M,S[:,:,1:3])
def quadterm(O,S):
    u=O.a[:,:,None]*S[:,:,1];v=O.d[:,:,None]*(S[:,:,2]-O.c[:,:,None]*S[:,:,1])
    return np.stack([dot(u,u),np.sqrt(2.)*dot(u,v),dot(v,v)],axis=-1)
def fit(section):
    d,m,k,D,M,K,nx,ny,nq,n,budget,first=[
      (18,17,9,35,33,18,78,56,57,11,14,1.e-8),
      (21,19,11,42,39,21,94,68,68,14,13,1.e-8),
      (25,23,13,46,45,25,105,74,75,16,11,4.e-9)][section]
    cfg=[d,m,k,D,M,K,nx,ny,nq,n]
    t=.5*(1.-np.cos(np.linspace(0,np.pi,n+1)))
    x=grids(nx,ny,nq)
    L0=position_space(d,m,k);L=position_space(D,M,K)
    P=Operator(*x,L0,d,k);O=Operator(*x,L,D,K)
    print('JOINT_CONFIG',cfg,P.N,O.N,flush=True)
    start=time.monotonic()
    z0=np.zeros(P.N);z=np.zeros((n,O.N))
    B=[basejet(*x,T) for T in t]
    A=[a.copy() for a in B]
    mu=first;hist=[]
    def save():
        np.savez_compressed("coupled-state.npz",cfg=cfg,t=t,z=z,z0=z0,damp=mu,paid=len(hist))
        Path('coupled-progress.json').write_text(json.dumps(hist)+'\n')
    save()
    def train(A,mu):
        r0,J0=P.residual(A[0],True)
        H0=normal(J0,P)
        d0=np.maximum(1.e-6,H0.diagonal())
        S=n*H0
        cache=[];b=[];T=[]
        for a in A[1:]:
            r,J=O.residual(a,True)
            b.append(r-r0)
            C=O.pair(J,P,J0)
            H=normal(J,O)
            inv=factor(H,O.b,mu*np.maximum(H.diagonal(),1.e-6))
            U=inv(C)
            S-=C.T@U
            cache.append((J,C,inv,U))
        S=(S+S.T)*.5
        inv0=factor(S.T,P.b,mu*n*d0)
        def solve(r):
            f=adj(J0,sum(r),P)
            ys=[]
            for (J,C,inv,U),ri in zip(cache,r):
                w=inv(-adj(J,ri,O))
                f+=C.T@w
                ys.append(w)
            y0=inv0(f)
            return y0,np.stack([y+row[3]@y0 for y,row in zip(ys,cache)])
        y0,y=solve(b)
        q0=P.real(y0);q=[O.real(v) for v in y]
        base=linearp(J0,q0)
        lin=[linearp(v[0],h)-base for v,h in zip(cache,q)]
        Q0=quadterm(P,q0)
        qs=[quadterm(O,h)-Q0 for h in q]
        r0,r=solve(qs)
        w0=P.real(r0);w=[O.real(v) for v in r]
        return b,lin,y0,y,q0,q,r0,r,w0,w

    def stats(A):
        g=togram(A[0])
        return max(float(np.max(physical(togram(a),g))) for a in A[1:])
    norm=lambda P:sum(np.sum(v*v) for v in P)
    for it in range(budget):
        take=0
        for trial in range(5):
            try:
                b,lin,y0,y,q0,q,r0,r,w0,w=train(A,mu)
            except np.linalg.LinAlgError:
                mu*=8
                continue
            cost=norm(b)
            best=cost
            if not it:
                k0=O.residual(A[0]+q0)
                test=np.max([np.max(abs(O.residual(a+v)-k0-e-l-quadterm(O,v)+quadterm(P,q0))) for a,v,e,l in zip(A[1:],q,b,lin)])
                print('QUADRATIC_CHECK',test,'MODEL',norm([e+l for e,l in zip(b,lin)])/cost,flush=True)
                assert test<1.e-11 and norm([e+l for e,l in zip(b,lin)])<cost
            for step in (1.,.5,.25,.125,.0625,.03125):
                pred=cost-norm([e+step*l for e,l in zip(b,lin)])
                for bend in (step*step,0.):
                    A0=A[0]+step*q0+bend*w0
                    B0=O.residual(A0)
                    value=norm(O.residual(a+step*v+bend*u)-B0 for a,v,u in zip(A[1:],q,w))
                    if value<best:
                        best=value;take=step;curve=bend;model=pred
                if best<cost-.5*pred:break
            if take:break
            mu*=12
        if not take:break
        z0+=take*y0+curve*r0
        z+=take*y+curve*r
        assert abs(P.b@z0)<1.e-10 and np.max(abs(z@O.b))<1.e-10
        A=[B[0]+P.real(z0)]+[a+O.real(v) for a,v in zip(B[1:],z)]
        ratio=(cost-best)/max(model,1.e-30)
        mu=max(4.e-14,mu*(.24 if take==1. and ratio>.67 else 3. if take<.25 or ratio<.12 else 1.))
        info=[it,float(cost),float(best),float(mu),take,curve,stats(A),float(abs(A[0]-B[0]).max())]
        hist.append(info);save()
        print('JOINT_MOVE',json.dumps(info),time.monotonic()-start,flush=True)
    # On the independent grid use the *new* time-zero map as a single reference.
    xx=grids(213,137,157)
    V=Operator(*xx,L0,d,k);W=Operator(*xx,L,D,K)
    C=basejet(*xx,0.)
    F=C+V.real(z0)
    R=togram(F);W.ref=R
    E,T,G=np.moveaxis(R,-1,0)
    W.c=T/E;W.a=1/np.sqrt(E);W.d=1/np.sqrt(G-T*W.c)
    output=[]
    for j,u in enumerate(t):
        if not j:
            a=F;b=C
        else:
            b=basejet(*xx,u)
            a=b+W.real(z[j-1])
        row=W.inspect(a,b);row['t']=float(u)
        row['diameter']=float(2*np.max(np.linalg.norm(a[:,:,0],axis=-1)))
        output.append(row)
        print('JOINT_REF',json.dumps(row),flush=True)
    Path("coupled-report.json").write_text(json.dumps(dict(history=hist,validation=output))+'\n')
    print('FINISHED_COUPLED',len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':fit(int(os.environ['SECTION']))''',end="")

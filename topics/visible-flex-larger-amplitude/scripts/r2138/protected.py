from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2134/joint.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10988]
print(prefix+r'''
def curvature(A,bound,pen,O=None):
    E,F,G=np.moveaxis(togram(A),-1,0);c=F/E
    a=1/np.sqrt(E);d=1/np.sqrt(G-c*F)
    N=np.cross(A[:,:,1],A[:,:,2])*(a*d)[:,:,None]
    u,v,w=[dot(N,A[:,:,j]) for j in (3,4,5)]
    L=u*a*a;M=(v-c*u)*a*d;R=(w-2*c*v+c*c*u)*d*d
    t=.5*(L+R);mag=np.hypot(.5*(L-R),M)
    big=abs(t)+mag
    active=np.where(big>bound)
    e=pen*(big[active]-bound)
    if O is None:return e@e,big.max()
    i,j=active
    if not len(i):return np.zeros((0,O.N)),e
    a,c,d,L,M,R,t=[s[i,j] for s in (a,c,d,L,M,R,t)]
    N=N[i,j];sgn=np.where(t<0,-1.,1.)
    phi=.5*np.arctan2(2*M,L-R)+np.where(t<0,np.pi/2,0.)
    z=np.sin(phi)*d;y=np.cos(phi)*a-z*c
    AA=A[i,j]
    h=np.stack([y*y,2*y*z,z*z],axis=1)
    W=np.einsum('ij,ijh->ih',h,AA[:,3:])
    Z=AA[:,2]-c[:,None]*AA[:,1]
    b2=dot(Z,W)*d*d;b1=dot(AA[:,1],W)*a*a-b2*c
    V=y[:,None]*AA[:,1]+z[:,None]*AA[:,2]
    C=-np.stack([b1,b2],axis=1)[:,:,None]*N[:,None,:]-2*(sgn*big[i,j])[:,None,None]*np.stack([y,z],axis=1)[:,:,None]*V[:,None,:]
    U=np.concatenate([C,h[:,:,None]*N[:,None,:]],axis=1)*(sgn*pen)[:,None,None]
    J=np.empty((len(i),O.N))
    for f in range(3):
        for k in range(0,len(i),120):
            sub=slice(k,k+120)
            W=0.
            for b in range(1,6):
                B=O.B[f][b][:,i[sub],:].transpose(1,0,2)
                Q=O.Q[f][b][:,j[sub]].T
                W=W+B*(U[sub,b-1,f,None]*Q)[:,:,None]
            J[sub,O.col[f]]=W.reshape(len(W),-1)
    return J,e

def fit(section):
    aid,sha,paid,inner=[16555844271,"0b692aeedb65e723c3417b5e77b058156040f3ea1a96dfb5108ded1881592955",11,"9cddf4da0fd5b1947ddf8b49afe0539167362e3d983314f7f7827b24fe64ed14"]
    data=get_file(aid,sha).read("coupled-state.npz")
    assert hashlib.sha256(data).hexdigest()==inner
    with np.load(io.BytesIO(data)) as f:
        cfg=f['cfg'].tolist()
        d,m,k,D,M,K,nx,ny,nq,n=cfg
        z0=f['z0'].copy();z=f['z'].copy()
        assert int(f['paid'])==paid
    scale,bound,pen,first,budget=[(1.,3.008,2.e-6,4.e-11,16),(.15,3.012,1.e-5,1.e-10,17),(.035,3.014,7.e-5,8.e-10,15)][section]
    z0*=scale;z*=scale
    def safe(a,n=None):return curvature(a,bound,pen,n)
    cfg=[d,m,k,D,M,K,nx,ny,nq,n]
    t=.5*(1.-np.cos(np.linspace(0,np.pi,n+1)))
    x=grids(nx,ny,nq)
    L0=position_space(d,m,k);L=position_space(D,M,K)
    P=Operator(*x,L0,d,k);O=Operator(*x,L,D,K)
    print('JOINT_CONFIG',cfg,P.N,O.N,flush=True)
    start=time.monotonic()

    B=[basejet(*x,T) for T in t]
    A=[B[0]+P.real(z0)]+[a+O.real(v) for a,v in zip(B[1:],z)]
    mu=first;hist=[]
    def save():
        np.savez_compressed("coupled-state.npz",cfg=cfg,t=t,z=z,z0=z0,damp=mu,paid=paid+len(hist))
        Path('coupled-progress.json').write_text(json.dumps(hist)+'\n')
    save()
    def train(A,mu):
        r0,J0=P.residual(A[0],True)
        H0=normal(J0,P)
        d0=np.maximum(1.e-6,H0.diagonal())
        S=n*H0
        T0,v0=safe(A[0],P)
        S+=n*(T0.T@T0)
        G0=n*(v0@T0)
        costK=n*(v0@v0);Gk=[]
        cache=[];b=[];T=[]
        for a in A[1:]:
            r,J=O.residual(a,True)
            b.append(r-r0)
            C=O.pair(J,P,J0)
            H=normal(J,O)
            T,v=safe(a,O)
            H+=T.T@T
            costK+=v@v;Gk.append(v@T)
            inv=factor(H,O.b,mu*np.maximum(H.diagonal(),1.e-6))
            U=inv(C)
            S-=C.T@U
            cache.append((J,C,inv,U))
        S=(S+S.T)*.5
        inv0=factor(S.T,P.b,mu*n*d0)
        def solve(r,active=False):
            f=adj(J0,sum(r),P)
            if active:f-=G0
            ys=[]
            for (J,C,inv,U),ri in zip(cache,r):
                rhs=-adj(J,ri,O)
                if active:rhs-=Gk[len(ys)]
                w=inv(rhs)
                f+=C.T@w
                ys.append(w)
            y0=inv0(f)
            return y0,np.stack([y+row[3]@y0 for y,row in zip(ys,cache)])
        y0,y=solve(b,True)
        q0=P.real(y0);q=[O.real(v) for v in y]
        base=linearp(J0,q0)
        lin=[linearp(v[0],h)-base for v,h in zip(cache,q)]
        Q0=quadterm(P,q0)
        qs=[quadterm(O,h)-Q0 for h in q]
        r0,r=solve(qs)
        w0=P.real(r0);w=[O.real(v) for v in r]
        return b,lin,y0,y,q0,q,r0,r,w0,w,costK

    def stats(A):
        g=togram(A[0])
        return max(float(np.max(physical(togram(a),g))) for a in A[1:])
    norm=lambda P:sum(np.sum(v*v) for v in P)
    for it in range(budget):
        take=0
        for trial in range(5):
            try:
                b,lin,y0,y,q0,q,r0,r,w0,w,costK=train(A,mu)
            except np.linalg.LinAlgError:
                mu*=8
                continue
            cost=norm(b)+costK
            best=cost
            if not it:
                k0=O.residual(A[0]+q0)
                test=np.max([np.max(abs(O.residual(a+v)-k0-e-l-quadterm(O,v)+quadterm(P,q0))) for a,v,e,l in zip(A[1:],q,b,lin)])
                print('QUADRATIC_CHECK',test,'MODEL',norm([e+l for e,l in zip(b,lin)])/cost,flush=True)
                assert test<1.e-11
            for step in (1.,.5,.25,.125,.0625,.03125):
                pred=cost-norm([e+step*l for e,l in zip(b,lin)])
                for bend in (step*step,0.):
                    A0=A[0]+step*q0+bend*w0
                    B0=O.residual(A0)
                    other=[a+step*v+bend*u for a,v,u in zip(A[1:],q,w)]
                    value=norm(O.residual(a)-B0 for a in other)
                    if value>=best:continue
                    value+=n*safe(A0)[0]+sum(safe(a)[0] for a in other)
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
        info=[it,float(cost),float(best),float(mu),take,curve,stats(A),float(abs(A[0]-B[0]).max()),float(max(safe(a)[1] for a in A)),float(costK)]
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
    print('FINISHED_COUPLED',paid+len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':fit(int(os.environ['SECTION']))''',end="")

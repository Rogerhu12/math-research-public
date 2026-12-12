from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:20095]
print(prefix+r'''
def cone(O,X,kmin):
    G=togram(X)
    n=np.cross(X[:,:,1],X[:,:,2])
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    e,j,g=[dot(n,X[:,:,i]) for i in (3,4,5)]
    l=O.a**2*e
    m=O.a*O.d*(j-O.c*e)
    n=O.d**2*(g-2*O.c*j+O.c**2*e)
    E=np.stack([l,m,m,n],axis=-1).reshape(l.shape+(2,2))
    K,P=np.linalg.eigh(E)
    a,b=-K[:,:,0],K[:,:,1]
    ok=np.minimum(a,b)>kmin
    r=np.sqrt(np.maximum(1.e-7,a));s=np.sqrt(np.maximum(1.e-7,b))
    def row(z):
        v=s[:,:,None]*P[:,:,:,0]+z*r[:,:,None]*P[:,:,:,1]
        v/=np.linalg.norm(v,axis=-1,keepdims=True)
        u,w=v[:,:,0],v[:,:,1]
        return np.stack([u*u,np.sqrt(2)*u*w,w*w],axis=-1)
    cov=np.stack([row(1.),row(-1.)],axis=2)
    return ok,cov,np.stack([l,np.sqrt(2.)*m,n],axis=-1),a,b
def spec(R):
    a,b,c=np.moveaxis(R,-1,0)
    return .5*(abs(a+c)+np.hypot(a-c,np.sqrt(2)*b))
def inequalities(R,cov,margin):
    return np.einsum('ijkl,ijl->ijk',cov,R)+margin
def measure(O,X,low,margin):
    r=O.residual(X)
    ok,C,B,a,b=cone(O,X,low)
    Z=inequalities(r,C,0.)
    dF=np.maximum(1.e-16,4*a*b)
    f=np.where(ok,-(B[:,:,2]*r[:,:,0]-B[:,:,1]*r[:,:,1]+B[:,:,0]*r[:,:,2])/dF,0.)
    nova=r-2*f[:,:,None]*B
    m=spec(r)
    need=np.maximum(0.,np.max(Z,axis=-1))
    large=.5*(nova[:,:,0]+nova[:,:,2]+np.hypot(nova[:,:,0]-nova[:,:,2],np.sqrt(2)*nova[:,:,1]))
    note=dict(full=m.max(),outer=m[~ok].max(),inner=m[ok].max(),frac=ok.mean(),
              excess=need[ok].max(),witness=Z[ok].max(),normal=np.max(abs(f)),lifted=spec(nova)[ok].max(),
              lifted_hi=large[ok].max(),K=np.maximum(a,b).max())
    i=np.unravel_index(np.argmax(np.where(ok,need,m)),m.shape)
    note={k:float(v) for k,v in note.items()}
    note.update(index=list(map(int,i)),margin=margin)
    return note,f
def relaxed(A,base,low,margin,part):
    O=A.O
    def loss(r,ok,C,w,eps):
        d=np.maximum(0.,inequalities(r,C,margin))
        p=np.sum(r*r,axis=2)
        val=np.where(ok,eps*p+np.sum(d*d,axis=2),p)
        return np.sum(w*val),np.sqrt(val.max())
    z=np.zeros(A.n)
    hist=[]
    for i in range(14):
        eps=[.02,.002,.0002,2.e-5,3.e-6,5.e-7,1.e-7][min(i,6)]
        mu=[2.e-11,2.e-12,4.e-13,1.e-13,3.e-14][min(i,4)]
        p=[2,2,2,2,2,2,2,2.45,2.85,3.25,4,4.7,5.8,7][i]
        X=base+A.real(z,True)
        r,J=O.residual(X,True)
        ok,C,B,_,_=cone(O,X,low)
        H=inequalities(r,C,margin)
        val=np.where(ok,eps*dot(r,r)+dot(np.maximum(H,0.),np.maximum(H,0.)),dot(r,r))
        w=np.minimum(5.e4,(1.+val/(val.mean()+1.e-29))**(.5*p-1))
        w/=w.mean()
        sharp=np.maximum(1.e-13,np.sqrt(val.mean())*.02)
        active=(H>-sharp)&ok[:,:,None]
        G=np.einsum('ijka,ijkb,ijk->ijab',C,C,active.astype(float))
        G+=np.where(ok,eps,1.)[:,:,None,None]*np.eye(3)
        g=np.einsum('ijka,ijk->ija',C,active.astype(float))*margin
        u=np.linalg.solve(G,g[...,None])[...,0]
        W=np.linalg.cholesky(G).swapaxes(2,3)*np.sqrt(w)[:,:,None,None]
        def push(u):return np.einsum('ijba,ija->ijb',W,u)
        K=np.einsum('ijba,ijahl->ijbhl',W,J)
        inv=A.solve(K,mu)
        t=inv(push(r+u))
        V=A.real(t)
        linear=np.einsum('ijrhl,ijlh->ijr',J,V[:,:,1:3])
        q=O.residual(X+V)-r-linear
        u2=inv(push(q))
        before=loss(r,ok,C,w,eps);best=before;choice=0.;new=z
        for h in [1.,.68,.46,.31,.18,.09,.035,.012,.003]:
            t0=h*t
            trial=t0+h*h*u2
            for rep in range(3):
                f=A.real(trial)
                res=O.residual(X+f)
                obj=loss(res,ok,C,w,eps)
                if obj[0]<best[0]:
                    best=obj;choice=h;new=z+trial
                if rep>=2 or obj[0]>before[0]*30:break
                rem=res-r-np.einsum('ijrhl,ijlh->ijr',J,f[:,:,1:3])
                trial=t0+inv(push(rem))
        del inv
        z=new
        n,_=measure(O,base+A.real(z,True),low,margin)
        hist.append(dict(step=choice,old=before,current=best,metric=n))
        print("RELAX",i,choice,*best,n["outer"],n["excess"],n["inner"],n["K"],flush=True)
        np.savez_compressed('coupled-state.npz',part=part,z=z)
    return z,hist

def attempt(part):
    j=part%3
    cfg,low,margin=[((112,74,45),.09,0.),((143,95,53),.07,2.e-11)][part//3]
    t=[5/256,.31640625,.703125][j]
    A=Band(cfg,new_grid(*cfg,4,.5))
    base=A.O.baseline(t)
    z,hist=relaxed(A,base,low,margin,part)
    assert abs(z@A.b)<1.e-10
    del A,base
    grid=new_grid(*cfg,7,.219)
    A=Band(cfg,grid)
    base=A.O.baseline(t)
    X=base+A.real(z,True)
    stages=[]
    for F in [base,X]:
        note,f=measure(A.O,F,low,margin)
        note['physical']=A.O.inspect(F,base)
        print('CONE_AUDIT',t,json.dumps(note),flush=True)
        stages.append(note)
    np.savez_compressed("coupled-state.npz",cfg=cfg,t=t,part=part,z=z,f=f,low=low,margin=margin)
    Path("coupled-report.json").write_text(json.dumps(dict(history=hist,held=stages))+'\n')
    print("FINISHED_COUPLED",len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    attempt(int(os.environ["SECTION"]))
''',end="")

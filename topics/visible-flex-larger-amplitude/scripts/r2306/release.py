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
def gauge(A,B,Z,t,low,mode):
    F=B+A.real(Z,True)
    x,y,q=A.grid
    R=A.O.residual(F)
    ok,C,H,a,b=cone(A.O,F,low)
    mask=np.where(ok,0.,1.)
    now=spec(R)
    s=np.where(mask>0,now,-1)
    i,j=np.unravel_index(s.argmax(),s.shape)
    gap=inequalities(R,C,0.)
    note=A.O.inspect(F,B)
    note.update(t=t,mode=mode,low=low,outer=float(s.max()),where_out=[int(i<len(x)),float(np.r_[x,y][i]),float(q[j])],
          outer_pair=[float(a[i,j]),float(b[i,j])],inside=float(now[ok].max()),
          over=float(gap[ok].max()),under=float(gap[ok].min()),frac=float(ok.mean()),
          count=int(np.sum(s>1.e-11)))
    print("RELEASED",json.dumps(note),flush=True)
    return note
def section(A,B,low):
    O=A.O
    def lin(J,V):
        return np.einsum('ijahl,ijlh->ija',J,V[:,:,1:3])
    iters=[(.02,2,4.e-13),(.004,2,5.e-14),(.0006,2,1.e-14),(.0001,2,8.e-15),
           (5.e-5,2,6.e-15),(2.e-5,2,5.e-15),(1.e-5,2,5.e-15),(1.e-5,2.5,5.e-15),
           (1.e-5,3.3,1.e-14),(1.e-5,4.2,1.5e-14),(1.e-5,5.5,3.e-14),(1.e-5,7,4.e-14)]
    z=np.zeros(A.n)
    hist=[];check=[z]
    for j,(eps,p,mu) in enumerate(iters):
        X=B+A.real(z,True)
        r,J=O.residual(X,True)
        _,C,H,a,b=cone(O,X,low)
        dist=np.minimum(a,b)
        v=np.clip((dist-low)/low,0.,1.)
        cut=eps+(1.-eps)*(1.-v*v*(3.-2*v))
        rhs=dot(r,r)*cut
        w=np.minimum(2.e4,(1.+rhs/(rhs.mean()+1.e-29))**(.5*p-1))
        beta=np.sqrt(w*cut)[:,:,None]
        fn=A.solve(J*beta[:,:,:,None,None],mu)
        def solve(r):return fn(beta*r)
        first=solve(r)
        before=np.linalg.norm(r*beta)
        cost=before;choice=0.;new=z
        for h in [1.,.55,.35,.17,.07,.025,.008]:
            step=h*first
            for k in range(7):
                V=A.real(step)
                res=O.residual(X+V)
                val=np.linalg.norm(res*beta)
                if val<cost:
                    new=z+step;choice=(h,k);cost=val
                if val>before*100:break
                if k>=2 and (val>prev*1.001 or abs(val-prev)<1.e-6*before):break
                prev=val
                step=h*first+solve(res-r-lin(J,V))
            if cost<before*.996:break
        del fn
        z=new
        R=spec(O.residual(B+A.real(z)))
        rec=[j,choice,eps,mu,p,float(before),float(cost),float(R[dist<=low].max()),float(R.max())]
        print('LOWER',json.dumps(rec),flush=True)
        hist.append(rec)
        if j in (2,6,11):check.append(z)
    return np.stack(check),hist
def attempt(part):
    i,j=divmod(part,3)
    low=.035
    t=[5/256,.51953125,1.][j]
    cfg=[(129,86,49),(231,157,72)][i]
    A=Band(cfg,new_grid(*cfg,5,.5))
    Z,hist=section(A,A.O.baseline(t),low)
    np.savez_compressed('coupled-state.npz',cfg=cfg,t=t,low=low,Z=Z)
    del A
    A=Band(cfg,new_grid(*cfg,7,.189))
    B=A.O.baseline(t)
    data=[gauge(A,B,z,t,low,k) for k,z in enumerate(Z)]
    Path('coupled-report.json').write_text(json.dumps(dict(history=hist,audit=data))+'\n')
    print("FINISHED_COUPLED",len(data),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    attempt(int(os.environ["SECTION"]))
''',end="")

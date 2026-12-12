from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2266/sections.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:30342]
print(prefix+r'''def cone(O,X,kmin):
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

def collar(A):
    x,y,q=A.grid
    u=np.minimum((x-.294)/.075,(1.464-x)/.075)
    s=np.clip(u,0.,1.)
    w=(s**3*(10.-15.*s+6.*s**2))**2
    return np.broadcast_to(np.r_[w,np.zeros_like(y)][:,None],(len(x)+len(y),len(q)))
def check(A,B,Z,t,k):
    O=A.O;F=B+A.real(Z,True)
    x,y,q=A.grid
    r=O.residual(F);u=spec(r);w=collar(A)
    ok,C,H,a,b=cone(O,F,1.e-5)
    rx,ry=F[:,:,1,2],F[:,:,2,2]
    z1=rx*O.a;z2=O.d*(ry-O.c*rx)
    x1=O.a;x2=-O.c*O.d
    L=np.stack([z1*x1,(z1*x2+z2*x1)/np.sqrt(2),z2*x2],axis=-1)
    c=inequalities(L,C,0.)
    SR=inequalities(r,C,0.)
    v=w>0.
    assert ok[v].all() and np.all(c[v]>0)
    price=np.max(SR[v]/(2*c[v]))
    rate=max(1.e-13,price*1.01)
    short=r-2.*(rate*w)[:,:,None]*L+(rate*w)[:,:,None]**2*np.stack((x1*x1,np.sqrt(2)*x1*x2,x2*x2),axis=-1)
    target=w[:,:,None]*(r-2.*rate*L+rate**2*w[:,:,None]*np.stack((x1*x1,np.sqrt(2)*x1*x2,x2*x2),axis=-1))
    defect=short-target
    need=spec(defect)
    i,j=np.unravel_index(need.argmax(),need.shape)
    note=O.inspect(F,O.baseline(t))
    note.update(t=t,stage=k,lower=float(c[v].min()),outer=float(need.max()),price=float(price),Kinside=float(np.maximum(a,b)[v].max()),
          before=float(u[v].max()),after=float(spec(short)[v].max()),maxpsi=float(inequalities(target,C,0.)[v].max()),flat=float(u[w==0].max()),
          where_out=[int(i<len(x)),float(np.r_[x,y][i]),float(q[j])],waist=float(u[0].max()))
    print("ANNULUS",json.dumps(note),flush=True)
    return note
def section(A,B,low):
    O=A.O
    def lin(J,V):
        return np.einsum('ijahl,ijlh->ija',J,V[:,:,1:3])
    iters=[(.02,2,4.e-13),(.004,2,5.e-14),(.0006,2,1.e-14),(.0001,2,8.e-15),
           (5.e-5,2,6.e-15),(2.e-5,2,5.e-15),(1.e-6,2,4.e-15),(1.e-6,2.5,5.e-15),
           (1.e-6,3.3,1.e-14),(1.e-6,4.2,1.5e-14),(1.e-6,5.5,3.e-14),(1.e-6,7,4.e-14)]
    z=np.zeros(A.n)
    hist=[];check=[z]
    for j,(eps,p,mu) in enumerate(iters):
        X=B+A.real(z,True)
        r,J=O.residual(X,True)
        v=collar(A)
        dist=v;low=.0001
        cut=eps+(1.-eps)*(1.-v)**2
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
cases=[None,["Curb",0,16588290079,"a501debab7d03e19ce7742c6497379f8440ea02ebda28f893fdd1921961f0a66",6,"a02582441466f23b9560d0d9d1b6b5b0c27d040e7b501362791da4ed7b33b5d0"],["Tile",3,16587483860,"4853291a58d2857793a65d10c609cb7e33f385aa0a736aeffdd17fba72ee40a7",8,"8f0eab75b8df97c87651d8598174ea452b25ffbe88698ddf347588cfa2e829ff"]]

if __name__=="__main__":
    part=int(os.environ['SECTION'])
    i,j=divmod(part,2)
    t=[5/256,.015225383132953851][j]
    cfg,pitch=[((135,94,49),.48),((262,181,78),.787),((249,173,78),.75),((251,177,76),.74)][i]
    case=cases[max(0,i-1)]
    setup=profile(case) if case else None
    def factory(n,s):
        global peak
        if setup:return new_base(cfg,setup,pitch,n,s)
        peak=pitch
        A=Band(cfg,new_grid(*cfg,n,s))
        return A,A.O.baseline
    A,predict=factory(5,.5)
    Z,hist=section(A,predict(t),0.)
    np.savez_compressed('coupled-state.npz',t=t,cfg=cfg,part=part,Z=Z)
    del A,predict
    A,predict=factory(7,.229)
    B=predict(t)
    data=[check(A,B,z,t,k) for k,z in enumerate(Z)]
    Path('coupled-report.json').write_text(json.dumps(dict(history=hist,data=data))+'\n')
    print('FINISHED_COUPLED',len(Z),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
''',end="")

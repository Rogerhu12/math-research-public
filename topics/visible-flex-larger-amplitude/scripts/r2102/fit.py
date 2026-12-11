from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2098/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:18013]
print(prefix+r'''    k=jax.nn.softplus(8800*(r[3:]-2.971))*.24/8800
    q=.45*first*jax.nn.softplus(13000*(j.linalg.norm(z[0])-1.6525))/13000
    w=.10*jax.nn.softplus(500*(.02-own))/500
    det=j.linalg.norm(j.cross(z[2],z[1]))/j.sqrt(g0[0]*g0[2]-g0[1]**2)
    a=.4*jax.nn.softplus(120*(.51-j.array([1+r[0],1+r[2],det])))/120
    return j.concatenate((r[:3],k,j.array([q,w]),a))
measure=jax.jit(jax.vmap(safety))
jetsafety=jax.jit(jax.vmap(jax.jacfwd(safety)))
def denominator(ts,p):
    from scipy.special import comb
    t=np.atleast_1d(ts)[:,None]
    n=len(p)
    b=np.r_[1.,np.exp(3*np.tanh(p))]
    j=np.arange(n+1)
    C=comb(n,j)*t**j*(1-t)**(n-j)*b[None,:]
    d=C.sum(axis=1)
    return d,C[:,1:]/d[:,None]*(3*(1-np.tanh(p)**2))[None,:],b
def interpolation(ts,z):
    from scipy.interpolate import BarycentricInterpolator
    p=z[-npar:];d,h,b=denominator(ts,p)
    R=BarycentricInterpolator(ts,z[:-npar].reshape(len(ts),-1)*d[:,None],axis=0)
    return lambda t: R(t)/denominator(t,p)[0][0]
def spectral(u,v,g,eps):
    # Each input Gram has already been centered and scaled by the seed form.
    f=g[1]/j.sqrt(g[0]*g[2])
    E=1+v[0];F=f+v[1];G=1+v[2]
    c=F/E;h=G-F*c
    d,w,z=u-v
    b=j.stack([d/E,j.sqrt(2.)*(w-c*d)/j.sqrt(E*h),(z-2*c*w+c*c*d)/h])
    return b*j.sqrt(1+(b@b)/eps**2)
rmetric=jax.jit(jax.vmap(spectral,in_axes=(0,0,0,None)))
rderiv=jax.jit(jax.vmap(jax.jacfwd(spectral,argnums=(0,1)),in_axes=(0,0,0,None)))
def physical(A,ref):
    E,F,G=np.moveaxis(ref,-1,0)
    D=E*G-F*F
    u,w,v=np.moveaxis(A-ref,-1,0)
    t=.5*(u*G-2*w*F+v*E)/D
    return abs(t)+np.sqrt(np.maximum(0,t*t-(u*v-w*w)/D))
class Shared:
    def __init__(self,nx,ny,nq,L,ts,D,K):
        self.ts=ts;self.nq=nq
        x,y,q=grids(nx,ny,nq)
        b,g=raw_fields(x,y,q,0.)
        c,_=raw_fields(x,y,q,1.)
        self.aa=b.reshape(-1,6,3);self.ab=c.reshape(-1,6,3)-self.aa
        self.side=np.repeat(np.r_[np.ones(nx),-np.ones(ny)],nq)
        self.goal=g;self.col=sep(L);self.n=self.col[-1].stop
        self.I=[matrices(x,y,q,L,h,D,K) for h in range(3)]
        self.factor=1/np.sqrt(len(g))
    def step(self,z,normal=False):
        count=len(self.ts);N=self.n
        R=[];cf=self.factor
        if normal: D=[];G=[];S=[]
        for a,(t,w) in enumerate(zip(self.ts,z)):
            A=self.aa+t*self.ab
            for k,B in enumerate(self.col):A[:,:,k]+=(self.I[k]@w[B]).T
            y=A.reshape(-1,18)
            flag=np.full(len(y),float(a==0))
            F=np.asarray(measure(y,self.goal,self.side,flag))
            mark=.22*(A[0,0,0]-self.anchor[a])
            R.append(np.array([mark]))
            R.append((F[:,3:]*cf).ravel())
            if not a:
                base=F[:,:3]
                if normal:Q0=np.empty((len(F),3,N))
            else:
                val=np.asarray(rmetric(F[:,:3],base,self.goal,epsGram))
                R.append((val*cf).ravel())
                if normal:AU,AV=map(np.asarray,rderiv(F[:,:3],base,self.goal,epsGram))
            if not normal:continue
            h=np.asarray(jetsafety(y,self.goal,self.side,flag)).reshape(len(y),-1,6,3)
            b=np.zeros(N);b[self.col[0]]=.22*self.I[0][0,0]
            D.append(np.asfortranarray(np.tril(np.outer(b,b))));G.append(b*mark)
            S.append(np.zeros((N,N),order='F') if a else None)
            from scipy.linalg.blas import dgemm
            for i in range(0,len(y),520):
                ix=slice(i,i+520)
                H=np.concatenate([h[ix,:,:,k]@self.I[k][:,ix].transpose(1,0,2) for k in range(3)],axis=-1)
                H*=cf
                mask=np.max(abs(h[ix,3:]),axis=(-2,-1))>1.e-16
                J=H[:,3:][mask]
                if len(J):
                    D[a]=dsyrk(1.,J,1.,D[a],trans=1,lower=1,overwrite_c=1)
                    G[a]+=J.T@(cf*F[ix,3:][mask])
                if not a:Q0[ix]=H[:,:3]
                else:
                    U=(AU[ix]@H[:,:3]).reshape(-1,N)
                    V=(AV[ix]@Q0[ix]).reshape(-1,N)
                    f=(cf*val[ix]).ravel()
                    D[a]=dsyrk(1.,U,1.,D[a],trans=1,lower=1,overwrite_c=1)
                    D[0]=dsyrk(1.,V,1.,D[0],trans=1,lower=1,overwrite_c=1)
                    S[a]=dgemm(1.,U.T,V,beta=1.,c=S[a],overwrite_c=1)
                    G[a]+=U.T@f;G[0]+=V.T@f
        R.append((filterB@z).ravel())
        r=np.concatenate(R)
        return (r,D,S,np.array(G)+filterB.T@(filterB@z)) if normal else r
def form(D,S,w):
    f=np.sum((filterB@w)**2)
    for a,b in enumerate(w):
        f+=2*(b@(D[a]@b))-D[a].diagonal()@(b*b)
        if a:f+=2*b@(S[a]@w[0])
    return f

def direction(D,S,G,diag,mu):
    from scipy.linalg.lapack import dpotri
    U=[];X=[];n=len(G[0]);m=len(filterB)
    def damp(a):
        A=D[a].copy(order='F');A.flat[::n+1]+=mu*diag[a]
        return A
    Q=np.eye(n*m,order='F')
    E=np.vstack([w*np.eye(n) for w in filterB[:,0]])
    c=np.zeros((m,n))
    A=damp(0);y=-G[0].copy()
    for a in range(1,len(G)):
        L=cho_factor(damp(a),lower=True,overwrite_a=True,check_finite=False)[0]
        Z=solve_triangular(L,S[a],lower=True,check_finite=False)
        u=solve_triangular(L,G[a],lower=True,check_finite=False)
        A=dsyrk(-1.,Z,1.,A,lower=1,trans=1,overwrite_c=1)
        y+=Z.T@u
        B=solve_triangular(L,Z,lower=True,trans=1,check_finite=False)
        b=solve_triangular(L,u,lower=True,trans=1,check_finite=False)
        W,err=dpotri(L,lower=1,overwrite_c=1)
        assert err==0
        W=np.tril(W)+np.tril(W,-1).T
        for i,t in enumerate(filterB[:,a]):
            sl=slice(i*n,i*n+n)
            E[sl]-=t*B;c[i]-=t*b
            for j in range(i+1):
                Q[sl,j*n:j*n+n]+=t*filterB[j,a]*W
        U.append(W);X.append((B,b))
    J=cho_factor(Q,lower=True,overwrite_a=True,check_finite=False)[0]
    F=solve_triangular(J,E,lower=True,check_finite=False)
    u=solve_triangular(J,c.ravel(),lower=True,check_finite=False)
    A=dsyrk(1.,F,1.,A,lower=1,trans=1,overwrite_c=1)
    y-=F.T@u
    root=cho_solve(cho_factor(A,lower=True,overwrite_a=True,check_finite=False),y,check_finite=False)
    lag=solve_triangular(J,u+F@root,lower=True,trans=1,check_finite=False).reshape(m,n)
    r=filterB.T@lag
    return np.stack([root]+[-b-B@root-W@p for W,(B,b),p in zip(U,X,r[1:])])
def seed(L,D,K,ts):
    from scipy.interpolate import BarycentricInterpolator
    a,s,paid=[16535141936,"4ac4db66cbcf077a236850768ad2ad0d6d8c67f3087a0ad846069d7062b7e2d3",126]
    archive=get_file(a,s)
    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:
        assert data['paid']==paid and len(data['ts'])==13 and int(data['npar'])==9
        ins=data['ts'];vec=data['controls'];w=vec[:-9].reshape(len(ins),-1);d0,m0,k0,*_=data['config']
        b=denominator([0.,1.],vec[-9:])[2]
    for j0 in range(len(b),npar+1):
        t=np.arange(1,j0)/j0
        b=np.r_[b[0],t*b[:-1]+(1-t)*b[1:],b[-1]]
    assert np.max(abs(np.log(b)))<3.
    p=np.arctanh(np.log(b[1:])/3)
    def lift(W):
        vals=BarycentricInterpolator(ins,W*denominator(ins,p)[0][:,None],axis=0)(ts)/denominator(ts,p)[0][:,None]
        return np.r_[vals.ravel(),p]
    old=position_space(d0,m0,k0)
    out=np.zeros((len(ins),sep(L)[-1].stop))
    for f,(a,b) in enumerate(zip(sep(old),sep(L))):
        ia=a.start;ib=b.start
        for m in modes(old,f):
            R=old[m];S=L[m]
            if m in modes(L,f):
                c=R@w[:,ia:ia+R.shape[1]].T
                h=np.zeros((D+1+K,len(ins)))
                h[:d0+1]=c[:d0+1];h[D+1:D+1+k0]=c[d0+1:]
                z=np.linalg.lstsq(S,h,rcond=1.e-12)[0]
                assert np.max(abs(S@z-h))<5.e-10
                out[:,ib:ib+S.shape[1]]=z.T
                ib+=S.shape[1]
            ia+=R.shape[1]
    return lift(out)
def integral_diag(J,N,area,x,y,ref):
    # Full sphere, using central inversion. The disk uses its regular polar frame.
    count=len(x)
    P,H,V,R,S,T=np.moveaxis(J,2,0)
    e=dot(H,H);f=dot(H,V);g=dot(V,V)
    k=-.5*(dot(N,R)*g-2*dot(N,S)*f+dot(N,T)*e)/(area*area)
    base=togram(J)
    dr=np.hypot((base[...,0]-ref[...,0])/ref[...,0],(base[...,2]-ref[...,2])/ref[...,2])
    def quad(n,L):
        v=np.polynomial.chebyshev.chebvander(-np.cos(np.linspace(0,np.pi,n)),n-1)
        j=np.arange(n,dtype=float)
        m=L/(1-np.where(j%2,0.,j)**2);m[1::2]=0.
        return np.linalg.solve(v.T,m)
    weights=4*np.pi*np.r_[quad(count,X),quad(len(y),geom.R)*geom.R*y]
    vals=area[:,:,None]*np.stack([np.ones_like(k),k,dot(P,N)/3,dr],axis=2)
    return (weights@vals.mean(axis=1)).tolist()
def validation(z,L,D,K,ts,nx,ny,nq,steps):
    from scipy.interpolate import BarycentricInterpolator
    x,y,q=grids(nx,ny,nq,True)
    B=interpolation(ts,z)
    out=[];wg=np.array([1.,1.,.12])
    for t in np.linspace(0,1,steps):
        J,g=fulljet(x,y,q,L,B(t),t,D,K)
        if t==0:ref=togram(J)
        P,H,V,R,S,T=np.moveaxis(J,2,0)
        N=np.cross(V,H);N[nx:]*=-1
        area=length(N);N/=area[...,None]
        k=np.asarray(calc(J[:,:,1:].reshape(-1,15),g))[:,3:]
        u,up,*_=geom.state(1.);rx=-u*geom.R;rxx=(u*u-up)*geom.R
        A=J[nx].copy()
        A[:,1]=rx*H[nx];A[:,2]=geom.R*V[nx]
        A[:,3]=rx*rx*R[nx]+rxx*H[nx];A[:,4]=rx*(geom.R*S[nx]+V[nx])
        A[:,5]=geom.R**2*T[nx]-geom.R*H[nx]
        seam=float(np.max(abs(A-J[nx-1])))
        waist=float(np.max(abs(J[0]+np.roll(J[0],nq//2,axis=0)*np.array([1,-1,1,1,-1,1])[None,:,None])))
        p=dict(t=float(t),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),spec=float(physical(togram(J),ref).max()),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),
            k=float(k.max()),diameter=float(2*length(P).max()),seam=seam,waist=waist,halfChord=float(np.linalg.norm(P[0,0]-P[0,nq//2])/2))
        out.append(p);print('SHARED_FILM',json.dumps(p),flush=True)
    return out
def check_time(z,L,D,K,ts,nx,ny,nq):
    from scipy.interpolate import BarycentricInterpolator
    from scipy.fft import dct
    x,y,q=grids(nx,ny,nq,True)
    B=interpolation(ts,z)
    d=2*(len(ts)-1)
    rows=[]
    he=.5*(1-np.cos(np.linspace(0,np.pi,d+1)))
    den,_,positive=denominator(he,z[-npar:])
    div=dct(den**2,type=1)/d
    div[[0,-1]]*=.5
    for ind,t in enumerate(he):
        J,g=fulljet(x,y,q,L,B(t),t,D,K)
        gram=togram(J)
        if t==0:
            ref=gram;scale=gram.copy()
            scale[...,1]=np.sqrt(ref[...,0]*ref[...,2])
        rows.append(((gram-ref)/scale)*den[ind]**2)
    coef=dct(np.array(rows),type=1,axis=0)/d
    coef[[0,-1]]*=.5
    M=16*d
    a=np.arange(d+1)
    bound=np.sum(abs(coef)*a[:,None,None,None]**2,axis=0)*(.5*(.5*np.pi/M)**2)
    tt=np.linspace(0,np.pi,M+1)
    peak=np.zeros_like(bound)
    peakinfo=(-1,None);best=(-1,None);capmax=0.
    for theta in tt:
        v=np.tensordot(np.cos(theta*a),coef,axes=1)/denominator(.5*(1.-np.cos(theta)),z[-npar:])[0][0]**2
        p=np.abs(v)
        m=physical(ref+v*scale,ref)
        capmax=max(capmax,float(m[nx:].max()))
        if m.max()>best[0]:
            i,j=np.unravel_index(np.argmax(m),m.shape)
            best=(float(m.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j])])
        peak=np.maximum(peak,p)
        if p.max()>peakinfo[0]:
            i,j,h=np.unravel_index(np.argmax(p),p.shape)
            peakinfo=(float(p.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j]),int(h)])
    bound=(bound+peak*(.5*(.5*np.pi/M)**2*np.sum(a*a*abs(div))))/np.min(positive)**2
    info=dict(spectral=best,capmax=capmax,denominator=positive.tolist(),peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())
    print('TIME_BOUND',json.dumps(info),flush=True)
    return info
def main():
    global epsGram,timepen,npar,prior,filterB
    part=int(os.environ['SECTION'])
    D,M,K,nx,ny,nq,nt,limit,epsGram=[
       (27,23,13,59,39,39,22,95,9.e-7),
       (30,25,15,64,42,42,19,87,7.e-7),
       (27,25,14,60,40,40,28,66,6.e-7)][part]
    npar=9;prior=0
    ts=.5*(1-np.cos(np.linspace(0,np.pi,nt)))
    L=position_space(D,M,K)
    vec=seed(L,D,K,ts)
    pars=vec[-npar:]
    z=vec[:-npar].reshape(nt,-1)
    from scipy.fft import dct
    weights=[[.28,.09,.022,.004],[.20,.04,.01],[.35,.085,.025,.007]][part]
    mask=dct(np.eye(nt),type=1,axis=0)/(nt-1);mask[[0,-1]]*=.5
    filterB=mask[:-len(weights)-1:-1]*denominator(ts,pars)[0][None,:]*np.array(weights)[:,None]*np.sqrt(nt)
    print('TIME_MODES',np.linalg.norm(filterB@z,axis=1),flush=True)
    model=Shared(nx,ny,nq,L,ts,D,K)
    model.anchor=model.aa[0,0,0]+ts*model.ab[0,0,0]+z[:,model.col[0]]@model.I[0][0,0]
    print('ANCHOR',model.anchor.tolist(),flush=True)
    st=time.monotonic();hist=[];mu=8.e-9
    def full():return np.r_[z.ravel(),pars]
    def save():
        np.savez_compressed('coupled-state.npz',controls=full(),config=[D,M,K,nx,ny,nq],npar=npar,ts=ts,paid=len(hist),damping=mu)
        Path('coupled-progress.json').write_text(json.dumps(dict(history=hist))+'\n')
    save()
    for it in range(limit):
        r,H,S,g=model.step(z,True)
        diag=np.maximum(np.array([A.diagonal() for A in H]),1.e-9)
        if not it:
            w=np.random.default_rng(2508).normal(size=z.shape);w/=np.linalg.norm(w)
            tests=[]
            for dt in [1.e-8,1.e-9,1.e-10]:
                q=(model.step(z+dt*w)-model.step(z-dt*w))/(2*dt)
                v=np.sum(g*w);h=form(H,S,w)
                tests.append([float(abs(r@q-v)/(1+abs(v))),float(abs(q@q-h)/(1+h))])
            print('CHECK',tests,flush=True)
            assert min(max(x) for x in tests)<2.e-5
        rr=r@r;ok=False;best=(rr,0.,0.)
        for trial in range(16):
            try:p=direction(H,S,g,diag,mu)
            except np.linalg.LinAlgError:
                mu*=6;continue
            gg=np.sum(g*p);hh=-gg-mu*np.sum(diag*p*p)
            if not it and not trial:
                print('SCHUR',gg,hh,form(H,S,p),flush=True)
            best=(rr,0.,0.)
            for a in [1.,.4,.16,.0625]:
                b=model.step(z+a*p)
                val=b@b;pred=-a*(2*gg+a*hh)
                if val<best[0]:best=(val,a,pred)
                if val<rr-.4*pred:break
            if best[1]:
                val,a,pred=best
                ratio=(rr-val)/max(pred,1.e-40)
                z+=a*p;ok=True
                mu=max(2.e-12,mu*(.29 if a==1. and ratio>.76 else 3. if a<.4 or ratio<.15 else 1.))
                break
            mu*=16
        del H,S
        print('JOINT',it,ok,rr,best,mu,trial,time.monotonic()-st,flush=True)
        if not ok:break
        hist.append([it,float(val),float(mu),a]);save()
    print('TAIL_PAID',np.linalg.norm(filterB@z,axis=1),flush=True)
    del model
    final=validation(full(),L,D,K,ts,151,73,312,6*nt-5)
    bound=check_time(full(),L,D,K,ts,151,73,312)
    Path('coupled-report.json').write_text(json.dumps(dict(differential=tests,history=hist,final=final,timebound=bound))+'\n')
    print('FINISHED_COUPLED',len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
''',end="")

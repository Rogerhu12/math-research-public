"""Fixed initial metric of the actual R2118 motion. Only the new positions change."""
import numpy as np, os,time,hashlib,json,math,io
from pathlib import Path
from scipy.special import eval_jacobi
from scipy.linalg import cho_factor,cho_solve,solve_triangular,null_space
from numpy.polynomial import Chebyshev
import zipfile,urllib.request
from types import SimpleNamespace
def get_file(which,sha):
    req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/%d/zip"%which,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    class RemoveAuth(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k):
            r=super().redirect_request(*a,**k)
            if r:r.remove_header("Authorization")
            return r
    with urllib.request.build_opener(RemoveAuth()).open(req,timeout=120) as resp:data=resp.read()
    assert hashlib.sha256(data).hexdigest()==sha
    return zipfile.ZipFile(io.BytesIO(data))

def loadbody():
    z=get_file(16543322183,"ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60").read('coupled-state.npz')
    assert hashlib.sha256(z).hexdigest()=="99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6"
    with np.load(io.BytesIO(z),allow_pickle=False) as f:
        x,y,U,V,wt,seam=tuple(np.ascontiguousarray(f[k]) for k in ["x","y","U","V","wt","seam"])
    assert np.min(wt)>.8 and np.max(wt)<4
    assert np.array_equal(U[1:,0],U[:-1,-1]) and np.array_equal(V[1:,0],V[:-1,-1])
    assert np.all(U[:,:,0,0,::2,:]==0) and np.all(U[:,:,0,1,1::2,:]==0) and np.all(U[:,:,0,2,::2,:]==0)
    for Q0 in (U,V):
        assert np.all(Q0[:,:,:,:,::2,:2]==0) and np.all(Q0[:,:,:,:,1::2,2]==0)
    return x,y,U,V,wt,seam

xk,yk,U0,V0,wt,seam=loadbody()
X=xk[-1];geom=SimpleNamespace(R=yk[-1])
a,b=seam
U0[:,:,-1,0]=V0[:,:,-1,0]
U0[:,:,-1,1]=a*V0[:,:,-1,1]
U0[:,:,-1,2]=a*a*V0[:,:,-1,2]+b*V0[:,:,-1,1]
def movie(t):
    knot=[0.,.25,.75,1.]
    i=min(2,np.searchsorted(knot,t,side='right')-1)
    z=(t-knot[i])/(knot[i+1]-knot[i])
    s=wt[i]*np.array([math.comb(25,k)*z**k*(1-z)**(25-k) for k in range(26)])
    s=s/s.sum()
    return tuple((s@p[i].reshape(26,-1)).reshape(p.shape[2:]) for p in (U0,V0))
def sample(knots,P,r,disk):
    j=np.clip(np.searchsorted(knots,r,side='right')-1,0,len(knots)-2)
    a,b,c=np.moveaxis(P[j],1,0);d,e,f=np.moveaxis(P[j+1],1,0)
    h=(knots[j+1]-knots[j])[:,None,None];z=(r[:,None,None]-knots[j,None,None])/h
    b=h*b;c=(h*h/2)*c
    i=(d-a)-b-c;k=h*e-b-2*c;l=h*h*f/2-c
    d=10*i-4*k+l;e=-15*i+7*k-2*l;f=6*i-3*k+l
    p=a+z*(b+z*(c+z*(d+z*(e+z*f))))
    s=(b+z*(2*c+z*(3*d+z*(4*e+5*z*f))))/h
    u=(2*c+z*(6*d+z*(12*e+20*z*f)))/h**2
    m=np.arange(26)[None,:,None]
    if not disk:return np.stack((p,s,p,u,s,-m*m*p),axis=1)
    R=np.where(r>0,r,1)[:,None,None]
    q=p/R;v=(s-q)/R;w=(s-m*m*q)/R
    z0=j==0
    # At the pole remove constant and linear terms before differentiation.
    q[z0]=((b+z*(c+z*(d+z*(e+z*f))))/h)[z0]
    v[z0]=((c+z*(2*d+z*(3*e+4*z*f)))/h**2)[z0]
    w[z0]=(((2-m*m)*c+z*((3-m*m)*d+z*((4-m*m)*e+z*(5-m*m)*f)))/h**2)[z0]
    return np.stack((p,s,q,u,v,w),axis=1)
def basejet(x,y,q,t):
    U,V=movie(t)
    C=np.concatenate([sample(xk,U,x,False),sample(yk,V,y*geom.R,True)])
    F=np.empty((len(C),len(q),6,3))
    m=np.arange(26)
    c=np.cos(m[:,None]*q);s=np.sin(m[:,None]*q)
    for k in range(3):
        for b in range(6):
            B=s if k==1 else c
            if b in (2,4): B=m[:,None]*(c if k==1 else -s)
            F[:,:,b,k]=C[:,b,:,k]@B
    return F
def dot(x,y):return np.sum(x*y,axis=-1)
def basis_x(x,D):
    return np.stack([[Chebyshev.basis(k).deriv(j)(2*x/X-1)*(2/X)**j for k in range(D+1)] for j in range(3)],axis=0).transpose(0,2,1)
def radial(x,y,m,D,K):
    R=geom.R
    sx=basis_x(x,D)
    a=np.zeros((6,len(x)+len(y),D+K+1))
    a[:,:len(x),:D+1]=sx[[0,1,0,2,1,0]]
    t=2*y*y-1
    def ym(k,f):
        return f*y**k if f else np.zeros_like(y)
    for j0 in range(K):
        z=eval_jacobi(j0,0,m,t)
        p=(j0+m+1)*eval_jacobi(j0-1,1,m+1,t) if j0 else np.zeros_like(y)
        h=(j0+m+1)*(j0+m+2)*eval_jacobi(j0-2,2,m+2,t) if j0>1 else np.zeros_like(y)
        u=y**m*z
        a[:,len(x):,D+1+j0]=np.array([u,(ym(m-1,m)*z+2*y**(m+1)*p)/R,
                                    ym(m-1,1 if m else 0)*z/R,
                    (ym(m-2,m*(m-1))*z+(4*m+2)*y**m*p+4*y**(m+2)*h)/R**2,
                    (ym(m-2,m-1 if m else 0)*z+2*y**m*p)/R**2,
                    (ym(m-2,m*(1-m))*z+2*y**m*p)/R**2])
    a[5,:len(x)]*=-m*m
    return a
def position_space(D,M,K):
    rx,rxx=seam
    L=[]
    x0,w=np.polynomial.legendre.leggauss(D+1)
    y0,v=np.polynomial.legendre.leggauss(K*2+M+2)
    for m in range(M+1):
        E=radial(np.array([0.,X]),np.array([1.]),m,D,K)
        H=np.vstack([E[[0,3] if m%2==0 else [1],0],E[0,1]-E[0,2],
                 E[1,1]-rx*E[1,2],E[3,1]-rxx*E[1,2]-rx*rx*E[3,2]])
        H/=np.linalg.norm(H,axis=1)[:,None]
        Z=null_space(H)
        V=radial((x0+1)*X/2,(y0+1)/2,m,D,K)
        U=V*np.array([.03,1,m,.009,.009*m,.009])[:,None,None]*np.sqrt(np.r_[w,.45*v])[None,:,None]
        T=U.reshape(-1,Z.shape[0])@Z
        _,q=np.linalg.qr(T,mode='reduced')
        P=Z@solve_triangular(q,np.eye(len(q)))
        assert np.max(abs(H@P))<3e-10
        L.append(P)
    return L
def grids(nx,ny,nq,full=False):
    x=.5*X*(1-np.cos(np.linspace(0,np.pi,nx)))
    y=.5*(1+np.cos(np.linspace(0,np.pi,ny)))
    q=np.linspace(0,2*np.pi if full else np.pi/2,nq,endpoint=not full)
    return x,y,q
def modes(L,h):
    return range(int(h!=2),len(L),2)
def sep(L):
    n=[sum(L[m].shape[-1] for m in modes(L,h)) for h in range(3)]
    return [slice(sum(n[:h]),sum(n[:h+1])) for h in range(3)]
def axes(x,y,q,m,d0,D,K,project):
    B=radial(x,y,m,D,K)@project
    f=np.sin(m*q) if d0 else np.cos(m*q)
    g=m*np.cos(m*q) if d0 else -m*np.sin(m*q)
    return B,np.stack([f,f,g,f,g,f])
def togram(A):
    u=A[...,1,:];v=A[...,2,:]
    return np.stack((dot(u,u),dot(u,v),dot(v,v)),axis=-1)
def physical(A,ref):
    E,F,G=np.moveaxis(ref,-1,0)
    D=E*G-F*F
    u,w,v=np.moveaxis(A-ref,-1,0)
    t=.5*(u*G-2*w*F+v*E)/D
    return abs(t)+np.sqrt(np.maximum(0,t*t-(u*v-w*w)/D))
class Operator:
    def __init__(self,x,y,q,L,D,K):
        self.grid=(x,y,q)
        self.ref=togram(basejet(x,y,q,0.))
        E,F,G=np.moveaxis(self.ref,-1,0)
        self.c=F/E;self.a=1/np.sqrt(E);self.d=1/np.sqrt(G-F*self.c)
        self.B=[];self.Q=[];self.L=L;self.col=sep(L)
        for h in range(3):
            B,Q=zip(*(axes(x,y,q,m,h==1,D,K,L[m]) for m in modes(L,h)))
            assert all(z.shape[-1]==B[0].shape[-1] for z in B)
            self.B.append(np.ascontiguousarray(np.stack(B,axis=1)))
            self.Q.append(np.ascontiguousarray(np.stack(Q,axis=1)))
        self.N=self.col[-1].stop
        self.b=np.zeros(self.N)
        self.b[self.col[0]]=self.B[0][0,:,0,:].ravel()
    def real(self,z):
        x,y,q=self.grid
        out=np.empty((len(x)+len(y),len(q),6,3))
        for h in range(3):
            A=self.B[h];T=self.Q[h]
            vals=A@z[self.col[h]].reshape((A.shape[1],A.shape[-1],1))
            out[:,:,:,h]=(vals[:,:,:,0].transpose(0,2,1)@T).transpose(1,2,0)
        return out
    def adj(self,H):
        g=np.zeros(self.N)
        for h in range(3):
            d=0.
            for l in [1,2]:
                s=self.Q[h][l]@H[:,:,h,l-1].T
                d=d+np.einsum('mi,mid->md',s,self.B[h][l])
            g[self.col[h]]=d.ravel()
        return g
    def form(self,L):
        # L[i,q,u,h,j] is the weighted derivative of residual u in column j, coordinate h.
        A=np.zeros((self.N,self.N),order='C')
        for f in range(3):
          for g in range(f+1):
            for i in range(2):
              for j in range(2):
                data=np.sum(L[:,:,:,f,i]*L[:,:,:,g,j],axis=2)
                U=self.B[f][i+1];V=self.B[g][j+1]
                P=self.Q[f][i+1];S=self.Q[g][j+1]
                W=(P[:,None,:]*data[None,:,:])@S.T
                W=W[:,:,:,None]*V.transpose(1,0,2)[None,:,:,:]
                T=U.transpose(0,2,1)@W.reshape(*W.shape[:2],-1)
                A[self.col[f],self.col[g]]+=T.reshape(T.shape[0]*T.shape[1],-1)
        return A
    def residual(self,A,deriv=False):
        Y=A[:,:,1];Z=A[:,:,2]
        u=self.a[:,:,None]*Y;v=self.d[:,:,None]*(Z-self.c[:,:,None]*Y)
        r=np.stack((dot(u,u)-1,np.sqrt(2.)*dot(u,v),dot(v,v)-1),axis=-1)
        if not deriv:return r
        M=np.zeros(r.shape+(3,2))
        M[:,:,0,:,0]=2*self.a[:,:,None]*u
        M[:,:,1,:,1]=np.sqrt(2.)*self.d[:,:,None]*u
        M[:,:,2,:,1]=2*self.d[:,:,None]*v
        M[:,:,1,:,0]=np.sqrt(2.)*self.a[:,:,None]*v-self.c[:,:,None]*M[:,:,1,:,1]
        M[:,:,2,:,0]=-self.c[:,:,None]*M[:,:,2,:,1]
        return r,M
    def inspect(self,A,B):
        G=togram(A);sig=physical(G,self.ref);ij=np.unravel_index(sig.argmax(),sig.shape)
        E,F,H=np.moveaxis(G,-1,0)
        det=E*H-F*F
        n=np.cross(A[:,:,1],A[:,:,2])/np.sqrt(det)[:,:,None]
        l,m,w=[dot(A[:,:,k],n) for k in (3,4,5)]
        a=(l*H+w*E-2*m*F)/(2*det)
        k=abs(a)+np.sqrt(np.maximum(0,a*a-(l*w-m*m)/det))
        r=self.residual(A);x,y,q=self.grid
        return dict(peak=float(sig.max()),rms=float(np.sqrt(np.mean(dot(r,r)))),where=[int(ij[0]),float(np.r_[x,y][ij[0]]),float(q[ij[1]])],
            K=float(k.max()),mark=float(A[0,0,0,0]),change=np.max(np.linalg.norm(A-B,axis=-1),axis=(0,1)).tolist())

def iterate(config,t,level,save):
    D,M,K,nx,ny,nq=config
    L=position_space(D,M,K)
    O=Operator(*grids(nx,ny,nq),L,D,K)
    B=basejet(*O.grid,t);A=B.copy()
    z=np.zeros(O.N);mu=1.e-11
    print('STAGE',level,config,t,O.N,O.inspect(A,B),flush=True)
    results=[];timer=time.monotonic()
    for it,power in enumerate([2,2,2,3,4,6,8,10,12]):
        r,M0=O.residual(A,True)
        norm=dot(r,r);scale=max(norm.max(),1.e-25)
        beta=(norm/scale+.025)**(.5*power-1)
        M0*=np.sqrt(beta)[:,:,None,None,None]
        g=O.adj(np.einsum('ijr,ijrhl->ijhl',r*np.sqrt(beta)[:,:,None],M0))
        H=O.form(M0)
        # Only lower blocks between coordinate groups were accumulated.
        for f in range(3):
            for h in range(f):H[O.col[h],O.col[f]]=H[O.col[f],O.col[h]].T
        if not it:
            v=np.random.default_rng(235+level).normal(size=z.shape)
            v/=np.linalg.norm(v)
            S=O.real(v)
            J=np.einsum('ijrhl,ijlh->ijr',M0,S[:,:,1:3])
            d=1.e-8
            FD=(O.residual(A+d*S)-O.residual(A-d*S))/(2*d)
            tests=[np.linalg.norm(J-np.sqrt(beta)[:,:,None]*FD)/np.linalg.norm(J),abs(v@H@v/np.sum(J**2)-1),abs(v@g-np.sum(J*r*np.sqrt(beta)[:,:,None]))/(1.e-15+np.linalg.norm(J)*np.linalg.norm(r))]
            print('DIFFERENTIAL',list(map(float,tests)),flush=True)
            assert max(tests)<2.e-5
        dia=np.maximum(H.diagonal(),1.e-9)
        def cost(a):
            r=O.residual(a)
            return float(np.sum((dot(r,r)/scale+.025)**(.5*power)))
        orig=cost(A);best=orig
        for trial in range(12):
            R=H.copy(order='F')
            R.flat[::O.N+1]+=mu*dia
            try:h=cho_factor(R,lower=True,check_finite=False,overwrite_a=True)
            except np.linalg.LinAlgError:
                del R
                mu*=10
                continue
            y,u=cho_solve(h,np.stack([-g,O.b],axis=1),check_finite=False).T
            def project(v):return v-u*((O.b@v)/(O.b@u))
            y=project(y)
            S=O.real(y)
            q=O.residual(A+S)-r-np.einsum('ijrhl,ijlh->ijr',M0,S[:,:,1:3])/np.sqrt(beta)[:,:,None]
            g2=O.adj(np.einsum('ijr,ijrhl->ijhl',q*np.sqrt(beta)[:,:,None],M0))
            u2=project(cho_solve(h,-g2,check_finite=False))
            del h,R
            Z=O.real(u2)
            for step in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                for m in (1.,0.):
                    A1=A+step*S+(m*step**2)*Z
                    value=cost(A1)
                    if value<best:
                        best=value;take=step;curve=m;new=step*y+(m*step**2)*u2
                if best<.6*orig:break
            if best<orig:break
            mu*=16
        del H
        if best==orig:break
        z+=new
        A=B+O.real(z)
        mu=max(5.e-15,mu*(.3 if take>.8 else 4 if take<.15 and power==2 else 1))
        row=O.inspect(A,B)
        results.append([it,power,float(mu),take,curve,row])
        print('REAL_STEP',it,power,mu,take,curve,row['peak'],row['rms'],row['K'],round(time.monotonic()-timer,3),flush=True)
        save(z,results)
    assert abs(z@O.b)<1.e-10
    tx,ty,tq=grids(259,162,166)
    check=Operator(tx,ty,tq,L,D,K)
    Q=basejet(tx,ty,tq,t)
    stats=check.inspect(Q+check.real(z),Q)
    print("FIXED_METRIC",level,t,json.dumps(stats),flush=True)
    return dict(config=config,steps=results,check=stats)
def main():
    part=int(os.environ['SECTION'])
    t=[.125,.25,.40625,.75,.975,1.][part]
    levels=[(31,29,16,70,47,49),(43,41,22,98,66,67),(56,55,31,124,89,89)]
    states={};history=[]
    for i,cfg in enumerate(levels):
        def save(z,res):
            states['z%d'%i]=z
            np.savez_compressed('coupled-state.npz',**states,t=t,config=levels)
            Path('coupled-progress.json').write_text(json.dumps(dict(level=i,steps=res))+'\n')
        history.append(iterate(cfg,t,i,save))
    Path('coupled-report.json').write_text(json.dumps(history)+'\n')
    print('FINISHED_COUPLED',sum(len(x['steps']) for x in history),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()

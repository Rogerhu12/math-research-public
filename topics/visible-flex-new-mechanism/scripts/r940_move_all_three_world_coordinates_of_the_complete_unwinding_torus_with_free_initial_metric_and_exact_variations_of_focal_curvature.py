"""First whole physical correction of the cropped large torus. All states,
including the initial state, have three free periodic world-coordinate fields."""
import json,pathlib
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
TAU=2*np.pi;R=.95;DCAP=9.5
def axis(n,m,period):
    x=TAU*np.arange(n)/n;w=TAU*np.arange(1,m+1)/period
    p=x[:,None]*np.arange(1,m+1);c,s=np.cos(p),np.sin(p)
    return [np.column_stack([np.ones(n),c,s]),np.column_stack([np.zeros(n),-s*w,c*w]),
            np.column_stack([np.zeros(n),-c*w*w,-s*w*w])]
def basis(ns,nu,L,m=5,n=3):
    a=axis(ns,m,L);b=axis(nu,n,TAU)
    return np.stack([np.einsum('ij,kl->ikjl',a[i],b[j]).reshape(ns*nu,-1) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
def apply(B,C):
    return np.stack([np.einsum('pb,tbc->tpc',v,C,optimize=True) for v in B],axis=2)
def physical(W,B=None):
    x,ds,du,dss,dsu,duu=np.moveaxis(W,2,0);D=np.stack((ds,du),axis=2)
    N=np.cross(ds,du);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
    G=D@D.swapaxes(-1,-2);Q=np.linalg.inv(np.linalg.cholesky(G))
    DD=np.stack((dss,dsu,duu),axis=2);h=np.einsum('tpic,tpc->tpi',DD,N)
    H=h[...,[0,1,1,2]].reshape(*h.shape[:-1],2,2)
    k,V=np.linalg.eigh(Q@H@Q.swapaxes(-1,-2))
    if B is None:return G,N,area,k
    vv=Q.swapaxes(-1,-2)@V;legs=[]
    for side in [0,1]:
        v=vv[...,side];v1,v2=v[...,0],v[...,1];lam=k[...,side]
        wi=np.stack((v1*v1,2*v1*v2,v2*v2),axis=-1)
        dd=np.einsum('tpi,tpic->tpc',wi,DD);dv=np.einsum('tpi,tpic->tpc',v,D)
        gamma=np.linalg.solve(G,np.einsum('tpic,tpc->tpi',D,dd)[...,None])[...,0]
        fl=wi[...,0,None]*B[3]+wi[...,1,None]*B[4]+wi[...,2,None]*B[5]-gamma[...,0,None]*B[1]-gamma[...,1,None]*B[2]
        sl=v1[...,None]*B[1]+v2[...,None]*B[2]
        weight=.063/np.maximum(.03,1/R-abs(lam))
        jac=(N[:,:,None,:]*fl[...,None]-2*lam[:,:,None,None]*dv[:,:,None,:]*sl[...,None])*weight[:,:,None,None]
        legs.append(jac)
    return G,N,area,k,legs
def metric(G):
    M=G.mean(axis=0);H=np.linalg.inv(np.linalg.cholesky(M))
    eg=np.linalg.eigvalsh(H[None]@G@H.swapaxes(-1,-2)[None])
    return dict(common_peak=float(abs(eg-1).max()),log_peak=float(abs(np.log(eg)).max()),
             rms=float(np.sqrt(np.mean(np.log(eg)**2))))
def price(W,ns,nu,iu,mark,period):
    G,N,area,k=physical(W);q=metric(G);x=W[:,:,0,:]
    ball=[]
    for xx,nn in zip(x,N):
        tree=cKDTree(xx);yp=xx+R*nn;ym=xx-R*nn
        ball.append([float(tree.query(yp)[0].min()-R),float(tree.query(ym)[0].min()-R),
                     float(cKDTree(yp).query(ym)[0].min()-2*R)])
    diam=lambda a:float(pdist(a[ConvexHull(a).vertices]).max())
    dpre=diam(x[0]);dend=diam(x[-1]);ch=np.linalg.norm(mark[:,0]-mark[:,1],axis=-1)
    return dict(**q,kappa=float(abs(k).max()),balls=np.min(ball,axis=0).tolist(),D0=dpre,Dend=dend,
          image_lower=max(0.,(dend-dpre)/2),initial_mark=float(ch[0]),end_mark=float(ch[-1]),macro=float(abs(ch[-1]-ch[0])/2),
          min_rank=float(area.min()),signed=[float(k.min()),float(k.max())],areas=(area.mean(axis=1)*period*TAU).tolist())
def residual(W,H):
    G=physical(W)[0];return (H[None]@(G-G.mean(axis=0))@H.swapaxes(-1,-2)[None])
def pack(U):
    return np.stack([U[...,0,0],np.sqrt(2)*U[...,0,1],U[...,1,1]],-1)
def unpack(x):
    z=np.zeros((*x.shape[:-1],2,2));z[...,0,0]=x[...,0];z[...,1,1]=x[...,2];z[...,1,0]=z[...,0,1]=x[...,1]/np.sqrt(2)
    return z
def system(W,B,H):
    nt,p,_,_=W.shape;nb=B.shape[-1];G,N,area,k,legs=physical(W,B)
    D=H[None]@W[:,:,1:3,:];raw=pack(H[None]@(G-G.mean(axis=0))@H.swapaxes(-1,-2)[None])
    a=np.linalg.norm(raw,axis=-1);weight=np.sqrt(.35+np.minimum(5, a/(np.sqrt(np.mean(a*a))+1e-10)))
    norm=np.sqrt(nt*p);weight/=norm;size=nt*p*3;nc=nt*nb*3
    mu=.060
    def mv(y):
        c=y.reshape(nt,nb,3);E=np.stack([B[j]@c for j in (1,2)],axis=2);E=H[None]@E
        v=E@D.swapaxes(-1,-2)+D@E.swapaxes(-1,-2);v-=v.mean(axis=0)
        cur=[np.einsum('tpbc,tbc->tp',v,c,optimize=True).ravel()/norm for v in legs]
        return np.concatenate([(weight[...,None]*pack(v)).ravel(),*cur,mu*y])
    def tv(y):
        f=unpack(y[:size].reshape(nt,p,3)*weight[...,None]);f-=f.mean(axis=0)
        L=2*(H.swapaxes(-1,-2)[None]@f@D)
        cc=sum(np.einsum('pb,tpc->tbc',B[j+1],L[:,:,j],optimize=True) for j in [0,1])
        for j,v in enumerate(legs):
            q=y[size+j*nt*p:size+(j+1)*nt*p].reshape(nt,p)/norm
            cc+=np.einsum('tpbc,tp->tbc',v,q,optimize=True)
        return cc.ravel()+mu*y[-nc:]
    lin=LinearOperator((size+2*nt*p+nc,nc),matvec=mv,rmatvec=tv,dtype=float)
    rhs=np.r_[-(weight[...,None]*raw).ravel(),np.zeros(2*nt*p+nc)]
    return lin,rhs,raw,weight
def interpolate(C,sel,j):
    out=np.zeros((len(j),*C.shape[1:]))
    for t,h in enumerate(j):
        i=max(0,min(len(sel)-2,np.searchsorted(sel,h,side='right')-1));a=(h-sel[i])/(sel[i+1]-sel[i]);out[t]=(1-a)*C[i]+a*C[i+1]
    return out
def main():
    src=np.load(next(pathlib.Path('.').rglob('complete-three-coordinate-torus-seeds-with-all-six-traces.npz')))
    sel=src['indices'];ix=int(src['u_index_48']);L=float(src['spine_L']);full=np.array([src['six_'+str(j)] for j in range(int(sel[-1])+1)])
    start=full[sel,::4,::3,:,:];nt,ns,nu=start.shape[:3];p=ns*nu;B=basis(ns,nu,L);nb=B.shape[-1];base=start.reshape(nt,p,6,3)
    M=base[0,:,1:3,:]@base[0,:,1:3,:].swapaxes(-1,-2);H=np.linalg.inv(np.linalg.cholesky(M))
    C=np.zeros((nt,nb,3));trace=[];rng=np.random.default_rng(82124)
    def controls(W,c):
        # The selected physical mark may lie between coarse u samples; evaluate its Fourier perturbation on the original exact angle.
        if ix%3==0:return W[:,[(ns//8)*nu+ix//3,(5*ns//8)*nu+ix//3],0,:]
        bm=basis(ns,48,L)[0][[(ns//8)*48+ix,(5*ns//8)*48+ix]]
        return full[sel][:,[full.shape[1]//8,5*full.shape[1]//8],ix,0,:]+np.einsum('kb,tbc->tkc',bm,c)
    W=base.copy();q0=price(W,ns,nu,ix,controls(W,C),L);q=q0
    for step in range(10):
        op,b,rr,weights=system(W,B,H);d=lsmr(op,b,atol=2e-7,btol=2e-7,maxiter=160)
        c=d[0].reshape(C.shape);dw=apply(B,c);amps=[]
        if step==0:
            u=rng.normal(size=op.shape[1]);z=rng.normal(size=op.shape[0]);doterr=abs(np.dot(op@u,z)-np.dot(u,op.T@z))/max(1,abs(np.dot(op@u,z)))
            e=3e-7;dc=u.reshape(C.shape);dd=apply(B,dc)
            fd=(pack(residual(W+e*dd,H))-pack(residual(W-e*dd,H)))/(2*e)*weights[...,None]
            msize=nt*p*3;metric_fd=np.linalg.norm(fd.ravel()-(op@u)[:msize])/max(1,np.linalg.norm(fd))
        accepted=False
        for j in range(12):
            alpha=2.**(-j);new=W+alpha*dw;cc=C+alpha*c
            test=price(new,ns,nu,ix,controls(new,cc),L);amps.append([alpha,test['common_peak'],test['kappa'],min(test['balls']),test['D0'],test['macro']])
            flo=float(np.sum((weights[...,None]*pack(residual(new,H)))**2))
            if (flo<np.sum((weights[...,None]*rr)**2)*(1-1e-7) and test['kappa']<1/R-.0001
               and min(test['balls'])>=-1e-7 and test['D0']<DCAP and test['macro']>.3*DCAP+.003
               and test['image_lower']>.03):
                W=new;C=cc;q=test;accepted=True;break
        trace.append(dict(accepted=accepted,lsmr_status=int(d[1]),krylov=int(d[2]),trials=amps,actual=q))
        if not accepted:break
    kept={}
    for ds,du in [(2,2),(1,1)]:
        j=np.arange(len(full));A=full[:,::ds,::du];tt,nn,uu=A.shape[:3];bb=basis(nn,uu,L)
        cf=interpolate(C,sel,j);M=A.reshape(tt,nn*uu,6,3)+apply(bb,cf)
        bm=basis(nn,48,L)[0][[(nn//8)*48+ix,(5*nn//8)*48+ix]]
        mk=full[:,[full.shape[1]//8,5*full.shape[1]//8],ix,0,:]+np.einsum('kb,tbc->tkc',bm,cf)
        kept[str((nn,uu))]=price(M,nn,uu,ix,mk,L)
        if ds==1:np.savez_compressed('actual-large-torus-full-physical-first-update.npz',coeff=C,selected=sel,start=M[0],end=M[-1],marks=mk)
    out=dict(initial=q0,coarse=q,held=kept,accepted=sum(r['accepted'] for r in trace),doterr=doterr,metric_fd=metric_fd,trace=trace)
    with open('actual-large-torus-three-coordinate-joint-update-with-free-initial-geometry.json','w') as f:json.dump(out,f)
    print('RESULT '+json.dumps({k:v for k,v in out.items() if k!='trace'},separators=(',',':')))
if __name__=='__main__':main()

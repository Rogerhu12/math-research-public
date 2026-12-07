"""Physical normal graphs and the flat-torus normal variation about a real marked reference."""
import json
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import harmonic as H
D=H.D
TAU=2*np.pi


def seed_jets(t,uv,a):
    v=D.V*uv[:,0];u=TAU*uv[:,1]
    W,N=D.raw(v,u,a,.075*t)
    _,T,A,Z,_,_,j,jp=D.M.spine(v)
    co=np.cos(u);si=np.sin(u)
    def times(x,Y):return x[:,None]*Y
    n=times(co,A)+times(si,Z);e=-times(si,A)+times(co,Z)
    raw=np.stack([n,times(co*j,T),e,times(co*jp,T)-times(co*j*j,A),-times(si*j,T),-n],axis=1)
    raw[:,:,2]=(raw[:,:,2]-np.sin(.075*t)*raw[:,:,0])/np.cos(.075*t)
    length=np.linalg.norm(raw[:,0],axis=1)
    Wn=np.empty_like(raw);Wn[:,0]=raw[:,0]/length[:,None]
    di=np.sum(Wn[:,:1]*raw[:,1:3],axis=-1)
    Wn[:,1:3]=(raw[:,1:3]-di[:,:,None]*Wn[:,:1])/length[:,None,None]
    for l,i,k in [(3,1,1),(4,1,2),(5,2,2)]:
        dij=np.sum(Wn[:,k]*raw[:,i]+Wn[:,0]*raw[:,l],axis=1)
        Wn[:,l]=(raw[:,l]-times(di[:,i-1],Wn[:,k])-times(di[:,k-1],Wn[:,i])-times(dij,Wn[:,0]))/length[:,None]
    scale=np.array([1,D.V,TAU,D.V**2,D.V*TAU,TAU**2])
    if np.max(abs(N-Wn[:,0]))>1e-11:raise ArithmeticError('seed Gauss map')
    return W*scale[None,:,None],Wn*scale[None,:,None]


def functions(uv):
    x=TAU*uv[:,0];th=TAU*uv[:,1]
    quadrant=np.floor(np.mod(th,TAU)/(np.pi/2)).astype(int).clip(0,3)
    ang=np.mod(th,np.pi/2)
    acute=np.where(quadrant%2==0,ang,np.pi/2-ang)
    arc=D.RHO*acute+D.AMP*D.f.integ(acute,768)
    y=TAU*(quadrant/4+np.where(quadrant%2==0,arc/D.L,.25-arc/D.L))
    dy=TAU**2*(D.RHO+D.AMP*np.cos(th)**768)/D.L
    ddy=-(TAU**3/D.L)*768*D.AMP*np.sin(th)*np.cos(th)**767
    modes=[(0,0,0),(1,0,0),(1,0,1),(2,0,0),(2,0,1)]
    for m in (1,2,3,4):
        for n in (-2,-1,0,1,2):
            for k in (0,1):modes.append((n,m,k))
    out=[]
    for n,m,part in modes:
        phase=n*x+m*y-part*np.pi/2
        f=np.cos(phase);g=-np.sin(phase);ax=n*TAU;ay=m*dy
        out.append(np.stack([f,g*ax,g*ay,-f*ax**2,-f*ax*ay,-f*ay**2+g*m*ddy],axis=1))
    return np.stack(out,axis=-1)


def normal_graph(W,N,B,coef):
    p=np.einsum('nib,b->ni',B,coef);Y=W.copy()
    Y[:,0]+=p[:,0,None]*N[:,0]
    for i in (1,2):
        Y[:,i]+=p[:,i,None]*N[:,0]+p[:,0,None]*N[:,i]
    for l,i,k in [(3,1,1),(4,1,2),(5,2,2)]:
        Y[:,l]+=p[:,l,None]*N[:,0]+p[:,i,None]*N[:,k]+p[:,k,None]*N[:,i]+p[:,0,None]*N[:,l]
    normal=np.cross(Y[:,1],Y[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    orientation=np.sign(np.sum(np.cross(W[:,1],W[:,2])*N[:,0],axis=1))
    normal*=orientation[:,None]
    if np.any(np.sum(normal*N[:,0],axis=1)<.001):raise ArithmeticError('normal graph lost transverse slope')
    return Y,normal


def tensor(W,N):
    T=W[:,1:3];G=T@T.swapaxes(1,2)
    second=-np.einsum('ni,nji->nj',N,W[:,3:6])[:,[0,1,1,2]].reshape(-1,2,2)
    return T,G,second


class Graph:
    def __init__(self,t,a,n,m):
        self.t=t;self.a=a;self.mesh=H.Mesh(n,m,2)
        self.data=[]
        for uv in self.mesh.points:
            self.data.append((*seed_jets(t,uv,a),functions(uv)))
        self.count=self.data[0][2].shape[2]
        v=np.r_[np.arange(37)*D.V/37,D.f.SIDE*np.linspace(0,1,13),D.V/2+D.f.SIDE*np.linspace(0,1,13)]
        edge=np.array([-.99,-.8,-.5,-.2,-.01,0,.01,.2,.5,.8,.99])*D.f.SMOOTH
        v=np.unique(np.round(np.mod(np.r_[v,*[z+edge for z in (D.f.SIDE,D.V/2,D.V/2+D.f.SIDE,0.)]],D.V)/D.V,13))
        th=np.unique(np.round(np.mod(np.r_[np.arange(52)/52,*[(z+np.array([-.16,-.11,-.075,-.045,-.02,0,.02,.045,.075,.11,.16])/TAU) for z in (0.,.5)]],1),13))
        raw=np.stack(np.meshgrid(v,th,indexing='ij'),axis=-1).reshape(-1,2)
        self.guards=(raw,*seed_jets(t,raw,a),functions(raw))

    def solve(self,coef):
        M=self.mesh;nn=M.n*M.m;ne=len(M.ids)
        ks=np.zeros((ne,4,4));rhs=np.zeros((ne,4,2));blocks=[];area=0.
        for (W,N,B),grad,weight in zip(self.data,M.grad,M.weight):
            Y,NN=normal_graph(W,N,B,coef);T,G,_=tensor(Y,NN)
            den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
            Z=np.linalg.inv(G)*(den*weight)[:,None,None]
            kg=grad@Z;ks+=kg@grad.swapaxes(-1,-2);rhs-=kg
            blocks.append(Z);area+=weight@den
        K=coo_matrix((ks.ravel(),M.ij),shape=(nn,nn)).tocsc()
        load=np.zeros((nn,2));np.add.at(load,M.ids.ravel(),rhs.reshape(-1,2))
        U=np.zeros((nn,2));self.lu=splu(K[1:,1:]);U[1:]=self.lu.solve(load[1:])
        E=np.zeros((2,2))
        for grad,Z in zip(M.grad,blocks):
            J=U[M.ids].swapaxes(-1,-2)@grad+np.eye(2)
            E+=np.sum(J@Z@J.swapaxes(-1,-2),axis=0)
        self.period=E;self.area=area;self.potential=U
        chart=H.Chart(M,U,None,self.a)
        return chart,np.linalg.inv(E)*np.sqrt(np.linalg.det(E)),area,np.linalg.det(E)

    def query(self,coef,chart,Q,targets):
        M=self.mesh;q=np.mod(targets,1.);count=len(q)
        near=chart.tree.query(q,k=16)[1];pending=np.arange(count)
        i=np.zeros(count,dtype=int);u=np.zeros(count);v=u.copy();j=np.zeros((count,2,2))
        for guess in range(16):
            if not len(pending):break
            active=pending.copy();ix=near[active,guess].copy()
            for repeat in range(45):
                p=q[active]+np.rint(chart.cent[ix]-q[active]);a=np.full(len(active),.5);b=a.copy()
                for _ in range(7):
                    d=chart.base[ix]+chart.e[ix]*a[:,None]+chart.f[ix]*b[:,None]+chart.h[ix]*(a*b)[:,None]-p
                    mat=np.stack([chart.e[ix]+chart.h[ix]*b[:,None],chart.f[ix]+chart.h[ix]*a[:,None]],axis=-1)
                    step=np.linalg.solve(mat,d[...,None])[...,0];a-=step[:,0];b-=step[:,1]
                ok=(a>=-1e-9)&(a<=1+1e-9)&(b>=-1e-9)&(b<=1+1e-9)
                if np.any(ok):
                    i[active[ok]]=ix[ok];u[active[ok]]=a[ok];v[active[ok]]=b[ok];j[active[ok]]=mat[ok]
                if np.all(ok):active=np.empty(0,dtype=int);break
                ix,a,b,active=ix[~ok],a[~ok],b[~ok],active[~ok]
                ix0,ix1=np.divmod(ix,M.m)
                ix=((ix0+np.sign(a-np.clip(a,0,1)).astype(int))%M.n)*M.m+(ix1+np.sign(b-np.clip(b,0,1)).astype(int))%M.m
            pending=active
        if len(pending):raise ArithmeticError(f'canonical inverse has {len(pending)} missing stations')
        raw=np.mod(M.lo[i]+M.scale[i]*np.stack([u,v],axis=-1),1.)
        J=j/M.scale[i,None,:];Jinv=np.linalg.inv(J)
        base,normal=seed_jets(self.t,raw,self.a);B=functions(raw)
        W,N=normal_graph(base,normal,B,coef);T,G,II=tensor(W,N)
        T=Jinv.swapaxes(-1,-2)@T;G=T@T.swapaxes(-1,-2);II=Jinv.swapaxes(-1,-2)@II@Jinv
        return dict(X=W[:,0],N=N,G=G,T=T,II=II,Q=Q,rho=np.sqrt(np.linalg.det(G)),raw=raw,B=B[:,0],NN0=normal[:,0],cell=i,st=np.stack([u,v],axis=-1),Jinv=Jinv,Wnative=W,chart_J=chart.det_min,curv=float(np.max(abs(np.linalg.eigvals(np.linalg.solve(G,II)).real))))

    def response(self,coef,chart,row):
        M=self.mesh;ne=len(M.ids);nb=self.count;period=np.zeros((nb,2,2))
        load=np.zeros((M.n*M.m,2,nb));area=np.zeros(nb)
        def dT(N,B):
            return np.stack([B[:,j,:,None]*N[:,0,None,:]+B[:,0,:,None]*N[:,j,None,:] for j in (1,2)],axis=2)
        for (W,N,B),grad,w in zip(self.data,M.grad,M.weight):
            Y,NN=normal_graph(W,N,B,coef);T,G,_=tensor(Y,NN)
            iG=np.linalg.inv(G);den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
            part=dT(N,B)@T[:,None].swapaxes(-1,-2);dG=part+part.swapaxes(-1,-2)
            L=.5*np.einsum('nij,nbij->nb',iG,dG);area+=np.sum((w*den)[:,None]*L,axis=0)
            dC=(w*den)[:,None,None,None]*(L[...,None,None]*iG[:,None]-iG[:,None]@dG@iG[:,None])
            J=self.potential[M.ids].swapaxes(-1,-2)@grad+np.eye(2)
            period+=np.sum(J[:,None]@dC@J[:,None].swapaxes(-1,-2),axis=0)
            val=-(grad[:,None]@dC@J[:,None].swapaxes(-1,-2)).transpose(0,2,3,1)
            np.add.at(load,M.ids.ravel(),val.reshape(-1,2,nb))
        du=np.zeros_like(load)
        du[1:]=self.lu.solve(load[1:].reshape(len(load)-1,2*nb)).reshape(-1,2,nb)
        ids=row['cell'];x,y=row['st'].T;Ji=row['Jinv']
        val=du[M.ids[ids]];phi=np.stack([(1-x)*(1-y),x*(1-y),(1-x)*y,x*y],axis=1)
        gx=np.stack([y-1,1-y,-y,y],axis=1)/M.dx[ids,None]
        gy=np.stack([x-1,-x,1-x,x],axis=1)/M.dy[ids,None]
        dU=np.einsum('nm,nmab->nab',phi,val)
        dq=-Ji@dU;dJ=np.einsum('nmk,nmab->nbak',np.stack([gx,gy],axis=2),val)
        dlogJ=np.einsum('nka,nbak->nb',Ji,dJ)
        W=row['Wnative'];T=W[:,1:3];G=T@T.swapaxes(-1,-2);iG=np.linalg.inv(G)
        _,N=seed_jets(self.t,row['raw'],self.a);B=functions(row['raw'])
        dY=dT(N,B);part=dY@T[:,None].swapaxes(-1,-2)
        L=np.einsum('nji,nbij->nb',iG,part)
        dg=[]
        for pair in ([3,4],[4,5]):dg.append(np.einsum('nji,nij->n',iG,W[:,pair]@T.swapaxes(-1,-2)))
        mixed=chart.h[ids]/(M.dx[ids,None]*M.dy[ids,None])
        gradlog=np.stack(dg,axis=1)-np.stack([np.sum(Ji[:,1]*mixed,axis=1),np.sum(Ji[:,0]*mixed,axis=1)],axis=1)
        lograte=L-dlogJ+np.einsum('ni,nib->nb',gradlog,dq)-area[None,:]/self.area
        xrate=B[:,0,:,None]*N[:,0,None,:]+np.einsum('nki,nkb->nbi',T,dq)-W[:,0,None,:]*(.5*area/self.area)[None,:,None]
        iq=np.linalg.inv(self.period)
        dQ=row['Q'][None]*np.einsum('ij,bji->b',iq,period)[:,None,None]/2-iq@period@iq*np.sqrt(np.linalg.det(self.period))
        return lograte,dQ,xrate,area/self.area

def fourier_response(row,lograte_area,shape):
    n,m=shape;Q=row['Q'];inv=np.linalg.inv(Q)
    k=np.stack(np.broadcast_arrays(TAU*np.fft.fftfreq(n,1/n)[:,None],TAU*np.fft.fftfreq(m,1/m)[None,:]),axis=-1)
    if n%2==0:k[n//2,:,0]=0.
    if m%2==0:k[:,m//2,1]=0.
    dual=k@inv;kk=np.sum(k*dual,axis=-1);mask=kk>0
    rho=row['rho'].reshape(n,m);II=row['II'].reshape(n,m,2,2)*row['scale']**2
    speed=(row['B']*np.sum(row['N']*row['NN0'],axis=-1)[:,None]).reshape(n,m,-1)
    C=2*II[:,:,None,:,:]*speed[:,:,:,None,None]/rho[:,:,None,None,None]
    trace=np.einsum('ij,nmbij->nmb',inv,C)
    tf=C-trace[...,None,None]*Q/2
    period=tf.mean(axis=(0,1))
    ft=np.fft.fftn(period-tf,axes=(0,1))
    Uhat=np.zeros(ft.shape[:3]+(2,),complex)
    num=np.einsum('nmbij,nmj->nmbi',ft,dual)@inv
    Uhat[mask]=-1j*num[mask]/kk[mask,None,None]
    U=np.fft.ifftn(Uhat,axes=(0,1)).real
    div=np.fft.ifftn(1j*np.einsum('nmi,nmbi->nmb',k,Uhat),axes=(0,1)).real
    grad=np.fft.ifftn(1j*k*np.fft.fftn(np.log(rho))[...,None],axes=(0,1)).real
    rate=trace/2+div+np.einsum('nmi,nmbi->nmb',grad,U)-lograte_area
    return rate.reshape(-1,len(period)),period,grad.reshape(-1,2)

def curvature_rows(graph,coef,row,area_rate,scale):
    W=row['Wnative'];raw=row['raw'];N=row['N']
    T,G,II=tensor(W,N);Ginv=np.linalg.inv(G);L=np.linalg.inv(np.linalg.cholesky(G))
    k,v=np.linalg.eigh(L@II@L.swapaxes(-1,-2));principal=L.swapaxes(-1,-2)@v
    ii=np.unique(np.argsort(np.max(abs(k),axis=1))[-65:])
    T,G,iG,II,k,v= T[ii],G[ii],Ginv[ii],II[ii],k[ii],principal[ii]
    W=W[ii];N=N[ii]
    _,G0=seed_jets(graph.t,raw[ii],graph.a);B=functions(raw[ii])
    Y1=np.stack([B[:,j,:,None]*G0[:,0,None,:]+B[:,0,:,None]*G0[:,j,None,:] for j in (1,2)],axis=2)
    h=np.einsum('nbij,nj->nbi',Y1,N)
    dN=-np.einsum('nij,nbj,nik->nbk',iG,h,T)
    dG=Y1@T[:,None].swapaxes(-1,-2);dG=dG+dG.swapaxes(-1,-2)
    dII=[]
    for l,p,q in [(3,1,1),(4,1,2),(5,2,2)]:
        sec=B[:,l,:,None]*G0[:,0,None,:]+B[:,p,:,None]*G0[:,q,None,:]+B[:,q,:,None]*G0[:,p,None,:]+B[:,0,:,None]*G0[:,l,None,:]
        dII.append(-np.einsum('nbj,nj->nb',sec,N)-np.einsum('nbj,nj->nb',dN,W[:,l]))
    dII=np.stack([dII[0],dII[1],dII[1],dII[2]],axis=-1).reshape(dG.shape)
    rows=[];slack=[]
    for j in (0,1):
        p=v[:,:,j];K=k[:,j];d=np.einsum('ni,nbij,nj->nb',p,dII-K[:,None,None,None]*dG,p)
        d=(d+K[:,None]*area_rate[None,:]/2)/scale
        rows.extend([d,-d]);slack.extend([1/.991-K/scale,1/.991+K/scale])
    return np.concatenate(rows),np.concatenate(slack)


def ball_constraints(graph,coef,row,gw,gn,scale,arate):
    X=scale*np.vstack([row['Wnative'][:,0],gw[:,0]])
    normal=np.vstack([row['N'],gn]);raw=np.vstack([row['raw'],graph.guards[0]])
    tree=cKDTree(X);r=.991;active=[]
    for sign in (1,-1,2):
        if sign==2:
            other=cKDTree(X-r*normal);dist,idx=other.query(X+r*normal,k=9);target=2*r
        else:dist,idx=tree.query(X+sign*r*normal,k=9);target=r
        i=np.repeat(np.arange(len(X)),9);j=idx.ravel();dist=dist.ravel()
        usable=(np.linalg.norm(X[i]-X[j],axis=1)>.02)
        q=np.flatnonzero(usable)
        near=q[np.argsort(dist[q]-target)[:36]]
        active.extend((sign,int(a),int(b)) for a,b in zip(i[near],j[near]))
    ids=np.unique([a for _,i,j in active for a in (i,j)])
    W,N0=seed_jets(graph.t,raw[ids],graph.a);B=functions(raw[ids]);Y,N=normal_graph(W,N0,B,coef);T,G,_=tensor(Y,N)
    dT=np.stack([B[:,j,:,None]*N0[:,0,None,:]+B[:,0,:,None]*N0[:,j,None,:] for j in (1,2)],axis=2)
    dN=-np.einsum('nij,nbj,nik->nbk',np.linalg.inv(G),np.einsum('nbij,nj->nbi',dT,N),T)
    dx=scale*(B[:,0,:,None]*N0[:,0,None,:]-.5*Y[:,0,None,:]*arate[None,:,None])
    constraints=[];slack=[]
    for sign,i,j in active:
        a,b=np.searchsorted(ids,[i,j]);ray=X[j]-X[i];diff=dx[b]-dx[a]
        if sign==2:ray=ray-r*(normal[i]+normal[j]);diff=diff-r*(dN[a]+dN[b]);target=2*r
        else:ray=ray-sign*r*normal[i];diff=diff-sign*r*dN[a];target=r
        dist=np.linalg.norm(ray);constraints.append(-(diff@(ray/dist)));slack.append(dist-target)
    return np.asarray(constraints),np.asarray(slack)


def geometry(row):
    from scipy.spatial.distance import pdist,cdist
    X=np.vstack([row['X'],row['guardX']]);N=np.vstack([row['N'],row['guardN']]);r=.991
    tree=cKDTree(X);slacks=[]
    for sig in (-1,1):
        dst,idx=tree.query(X+sig*r*N,k=3)
        dst=np.where(idx==np.arange(len(X))[:,None],np.inf,dst)
        slacks.append(float(np.min(dst)-r))
    ex=X+r*N;inside=X-r*N
    dd,_=cKDTree(inside).query(ex,k=1);slacks.append(float(np.min(dd)-2*r))
    lengths=pdist(row['X']);diam=-1.;pair=(0,0)
    for i in range(0,len(X),300):
        dist=cdist(X[i:i+300],X,metric='sqeuclidean');idx=np.unravel_index(np.argmax(dist),dist.shape)
        if dist[idx]>diam:diam=float(dist[idx]);pair=(int(i+idx[0]),int(idx[1]))
    return dict(D=float(np.sqrt(diam)),diam_indices=pair,curv=max(row['curv'],row['guardcurv'])/row['scale'],balls=min(slacks),guard_stations=len(row['guardX'])),lengths


def weights(t):
    x=t/.75
    return np.array([(1-2*x)*(1-x),4*x*(1-x),x*(2*x-1)])


def evaluate(graph,coef,grid,Aref,derivative):
    chart,Q,area,det=graph.solve(coef)
    if chart.det_min<=0:raise ArithmeticError('period chart changes sign')
    row=graph.query(coef,chart,Q,grid+np.array([0,graph.t/4]))
    scale=np.sqrt(Aref/area)
    raw,baseN,gaussN,gb=graph.guards
    gw,gn=normal_graph(baseN,gaussN,gb,coef);_,gg,gi=tensor(gw,gn)
    row.update(guardcurv=float(np.max(abs(np.linalg.eigvals(np.linalg.solve(gg,gi)).real))),guardX=scale*gw[:,0],guardN=gn)
    if derivative:
        dr,dQ,dX,da=graph.response(coef,chart,row)
        row.update(dr=dr,dQ=dQ,dX=dX*scale,area_rate=da)
        row['kr'],row['ks']=curvature_rows(graph,coef,row,da,scale)
        krg,ksg=curvature_rows(graph,coef,dict(Wnative=gw,raw=raw,N=gn),da,scale)
        row['kr']=np.vstack([row['kr'],krg]);row['ks']=np.r_[row['ks'],ksg]
        row['br'],row['bs']=ball_constraints(graph,coef,row,gw,gn,scale,da)
        row['guarddX']=scale*(gb[:,0,:,None]*gaussN[:,0,None,:]-.5*gw[:,0,None,:]*da[None,:,None])
    row['X']=row['X']*scale;row['G']=row['G']*scale**2;row['rho']=row['rho']*scale**2
    row.update(scale=scale,detE=det,area_exact_quadrature=area,t=graph.t)
    row['geometry'],row['lengths']=geometry(row)
    return row


def diag(rows):
    logs=np.stack([np.log(z['rho']) for z in rows]);rg=np.ptp(logs,axis=0)
    chord=rows[0]['lengths']-rows[-1]['lengths'];i=int(np.argmax(abs(chord)))
    score=float(np.max(rg)/2);period=float(max(np.linalg.norm(z['Q']-rows[0]['Q']) for z in rows))
    geom=[z['geometry'] for z in rows]
    return dict(scalar_peak=score,rms=float(np.sqrt(np.mean((logs-logs.mean(axis=0))**2))),q_mismatch=period,
                mark=float(abs(chord[i])/2),pair_condensed=i,D0=geom[0]['D'],Dend=geom[-1]['D'],max_curv=max(z['curv'] for z in geom),ball=min(z['balls'] for z in geom),min_J=min(z['chart_J'] for z in rows),max_det_error=max(abs(z['detE']-1) for z in rows))


def condensed_ij(k,n):
    i=int(n-2-np.floor(np.sqrt(-8*k+4*n*(n-1)-7)/2-.5));j=int(k+i+1-n*i+i*(i+1)//2)
    return i,j


def chord_gradient(row,k):
    i,j=condensed_ij(k,len(row['X']))
    d=row['X'][i]-row['X'][j]
    return (row['dX'][i]-row['dX'][j])@(d/np.linalg.norm(d))


def proposal(rows,nb):
    blocks=[];rhs=[];N=3*nb
    def push(block,b,peak=0):
        block=np.atleast_2d(block)
        blocks.append(np.column_stack([block,np.full(len(block),peak)]));rhs.append(np.broadcast_to(b,(len(block),)))
    def lifted(d,j):
        return (weights(rows[j]['t'])[None,:,None]*np.atleast_2d(d)[:,None,:]).reshape(-1,N)
    for j,z in enumerate(rows):
        for h in range(j):
            prev=rows[h]
            diff=np.log(z['rho']/prev['rho']);der=lifted(z['dr'],j)-lifted(prev['dr'],h)
            idx=np.argsort(-abs(diff))[:500]
            for sign in (-1,1):push(sign*der[idx],-sign*diff[idx],-2.)
            for a,b in ((0,0),(0,1),(1,1)):
                delta=z['Q'][a,b]-prev['Q'][a,b];dd=lifted(z['dQ'][:,a,b],j)-lifted(prev['dQ'][:,a,b],h)
                for sign in (-1,1):push(sign*dd,.0015-sign*delta)
        push(lifted(z['kr'],j),np.maximum(z['ks'],1e-6))
        push(lifted(z['br'],j),np.maximum(z['bs'],5e-8))
        # Bounded true normal displacement over every training coordinate.
        def worst_spacing(B):return B[::max(1,len(B)//160)]
        B=worst_spacing(z['B'])
        for sign in (-1,1):push(sign*lifted(B,j),.065)
    d=diag(rows);k=d['pair_condensed'];sign=np.sign(rows[0]['lengths'][k]-rows[-1]['lengths'][k])
    dd=sign*(lifted(chord_gradient(rows[0],k),0)-lifted(chord_gradient(rows[-1],k),len(rows)-1))
    push(-dd,2*d['mark']-.6*9.91)
    for j in (0,len(rows)-1):
        z=rows[j];si,sj=z['geometry']['diam_indices'];X=np.vstack([z['X'],z['guardX']]);dX=np.concatenate([z['dX'],z['guarddX']]);d=X[si]-X[sj];rr=np.linalg.norm(d)
        support=lifted((dX[si]-dX[sj])@(d/rr),j)
        if j:push(-support,rr-9.94)
        else:push(support,9.91-rr)
        if j:continue
        lengths=rows[j]['lengths'];ids=np.argsort(lengths)[-20:]
        for k in ids:
            dd=lifted(chord_gradient(rows[j],int(k)),j)
            if j:push(-dd,lengths[k]-9.94)
            else:push(dd,9.91-lengths[k])
    sol=linprog(np.r_[np.zeros(N),1.],A_ub=np.vstack(blocks),b_ub=np.concatenate(rhs),bounds=[(-.016,.016)]*N+[(0,None)],method='highs')
    if sol.x is None:return None,dict(status=sol.status,message=sol.message)
    res=float(np.max(np.vstack(blocks)@sol.x-np.concatenate(rhs)))
    return sol.x[:N].reshape(3,nb),dict(status=sol.status,objective=sol.fun,full_inequality_residual=res,rows=sum(map(len,blocks)))


def grid(n,m,shift=.217):
    return np.stack(np.meshgrid((np.arange(n)+shift)/n,(np.arange(m)+shift*.63)/m,indexing='ij'),axis=-1).reshape(-1,2)


def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    phases=[0.,.375,.75];size=(32,84);nodes=grid(*size);gs=[Graph(t,.00139*t*t,45,96) for t in phases]
    nb=gs[0].count;c=np.zeros((3,nb));A=D.Mass(0.,768).A
    train=lambda c,derive:[evaluate(g,weights(g.t)@c,nodes,A,derive) for g in gs]
    rows=train(c,True);initial=diag(rows);print('ACTUAL_NORMAL_MODEL_INITIAL',json.dumps(initial),flush=True)
    g=gs[2];row=rows[2];v=np.sin(np.arange(nb)*.781+.23);v/=np.linalg.norm(v);eta=2e-6
    zz=[evaluate(g,j*eta*v,nodes,A,False) for j in (-1,1)]
    fd=(np.log(zz[1]['rho'])-np.log(zz[0]['rho']))/(2*eta)
    qp=(zz[1]['Q']-zz[0]['Q'])/(2*eta)
    err=fd-row['dr']@v
    four,period,gr= fourier_response(row,row['area_rate'],size)
    # Gauge of the independent Fourier inverse is an arbitrary constant torus translation.
    residual=(four@v-fd)
    tfix=np.linalg.lstsq(gr,residual,rcond=None)[0]
    errors=dict(native_rms=float(np.sqrt(np.mean(err**2))),native_p99=float(np.quantile(abs(err),.99)),native_worst=float(np.max(abs(err))),
                native_Q=float(np.max(abs(qp-np.einsum('b,bij->ij',v,row['dQ'])))),fourier_rms=float(np.sqrt(np.mean((residual-gr@tfix)**2))),
                fourier_Q=float(np.max(abs(qp-np.einsum('b,bij->ij',v,period)))),direction_rms=float(np.sqrt(np.mean(fd**2))))
    print('MARKED_PERIOD_COLLAR_VARIATION',json.dumps(errors),flush=True)
    history=[];cur=initial
    for it in range(4):
        direction,log=proposal(rows,nb)
        h=dict(iteration=it,model=log,trials=[]);history.append(h)
        if direction is None:break
        chosen=False
        for step in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=c+step*direction
            amplitude=1.25*float(np.max(np.sum(abs(trial),axis=1)))
            if amplitude>=.90:
                h['trials'].append([step,dict(global_normal_amplitude_upper=amplitude)]);continue
            r=train(trial,False);d=diag(r);d['global_normal_amplitude_upper']=amplitude
            h['trials'].append([step,d])
            if (d['scalar_peak']<cur['scalar_peak']-1e-7 and d['mark']>=.3*9.91 and d['D0']<=9.91 and d['Dend']>=9.94 and d['max_curv']<=1/.991+1e-6 and d['ball']>=-5e-7 and d['q_mismatch']<.0028):
                chosen=True;c=trial;cur=d;h['accepted']=step;rows=train(c,True);break
        print('ACTUAL_RECOMPUTED_PERIOD_NORMAL_STEP',json.dumps(h),flush=True)
        if not chosen:break
    (out/'accepted-training-summary.json').write_text(json.dumps(dict(initial=initial,history=history,FD=errors,train=cur),indent=2))
    np.savez_compressed(out/'complete-three-clock-normal-graph.npz',coefficients=c,t=np.asarray(phases),target_area=A)
    # Full independent physical and material layout, with more temporal phases.
    test=grid(39,105,.413);held=[];saved={}
    for i,t in enumerate(np.linspace(0,.75,9)):
        g=Graph(t,.00139*t*t,68,146);z=evaluate(g,weights(t)@c,test,A,False)
        held.append(z)
        saved[f'X{i}']=z['X'];saved[f'N{i}']=z['N'];saved[f'II{i}']=z['II']*z['scale'];saved[f'G{i}']=z['G'];saved[f'raw{i}']=z['raw'];saved[f'world_native_six{i}']=z['Wnative']*z['scale'];saved[f'guardX{i}']=z['guardX'];saved[f'guardN{i}']=z['guardN']
        # Keep only the independent geometric arrays used by diag.
        for key in list(z):
            if key not in ('geometry','rho','lengths','Q','detE','chart_J'):z.pop(key)
    end=diag(held)
    np.savez_compressed(out/'nine-independent-whole-torus-normal-graph-fields.npz',**saved)
    final=dict(initial=initial,FD=errors,history=history,train=cur,independent=end,global_normal_amplitude_upper=1.25*float(np.max(np.sum(abs(c),axis=1))),seed_exterior_radius_lower=(2.1201-.00139*.75**2-.10940111)*np.cos(.075*.75)**2,initial_native_diameter_bound_before_normal_change=9.903370,seconds=time.monotonic()-start)
    (out/'physical-normal-period-and-density.json').write_text(json.dumps(final,indent=2)+'\n')
    print('COMPLETE_NEW_NORMAL_GRAPH_RESULT',json.dumps(dict(train=cur,independent=end,seconds=final['seconds'])),flush=True)

if __name__=='__main__':main()

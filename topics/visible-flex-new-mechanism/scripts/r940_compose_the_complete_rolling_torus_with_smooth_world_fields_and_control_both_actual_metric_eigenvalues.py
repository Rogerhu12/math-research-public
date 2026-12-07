"""World-space physical displacements and movable harmonic labels on a complete torus."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist,cdist

import previous as P
H=P.H
D=P.D
TAU=2*np.pi
rwork=.991


def world(t,uv):
    W,N=D.raw(uv[:,0]*D.V,TAU*uv[:,1],.00139*t*t,.075*t)
    return W*np.array([1,D.V,TAU,D.V**2,D.V*TAU,TAU**2])[None,:,None],N


def field_basis(W,centres,widths):
    d=W[:,0,None]-centres
    s2=widths**2
    f=np.exp(-np.sum(d*d,axis=-1)/(2*s2[None,:]))
    T=W[:,1:3];dot=np.einsum('nki,nji->njk',d,T);rows=[f]
    for i in range(2):rows.append(-f*dot[:,i]/s2)
    for k,i,j in [(3,0,0),(4,0,1),(5,1,1)]:
        dd=np.einsum('nbi,ni->nb',d,W[:,k])+np.sum(T[:,i]*T[:,j],axis=1)[:,None]
        rows.append(f*(dot[:,i]*dot[:,j]/s2**2-dd/s2))
    return np.stack(rows,axis=1)


def changed(W,N,B,coef):
    Y=W+B@coef
    normal=np.cross(Y[:,1],Y[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    normal*=np.sign(np.sum(np.cross(W[:,1],W[:,2])*N,axis=1))[:,None]
    return Y,normal


def vector_jet(B,indices):
    # (station, coefficient, material derivative, world component).
    q=B[:,indices].transpose(0,2,1)
    return (q[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(B),-1,len(indices),3)


def canonical(chart,mesh,targets):
    q=np.mod(targets,1.)
    guesses=chart.tree.query(q,k=18)[1]
    waiting=np.arange(len(q))
    cells=np.empty(len(q),dtype=int);st=np.empty_like(q);J=np.empty((len(q),2,2))
    for column in range(18):
        if not len(waiting):break
        active=waiting.copy();idx=guesses[active,column]
        for _ in range(45):
            goal=q[active]+np.rint(chart.cent[idx]-q[active]);a=np.full(len(idx),.5);b=a.copy()
            for j in range(8):
                F=chart.base[idx]+chart.e[idx]*a[:,None]+chart.f[idx]*b[:,None]+chart.h[idx]*(a*b)[:,None]
                jac=np.stack([chart.e[idx]+chart.h[idx]*b[:,None],chart.f[idx]+chart.h[idx]*a[:,None]],axis=-1)
                step=np.linalg.solve(jac,(F-goal)[...,None])[...,0];a-=step[:,0];b-=step[:,1]
            ok=(a>=-1e-8)&(b>=-1e-8)&(a<=1+1e-8)&(b<=1+1e-8)&(np.linalg.norm(F-goal,axis=1)<4e-10)
            cells[active[ok]]=idx[ok];st[active[ok]]=np.stack([a[ok],b[ok]],axis=1)
            J[active[ok]]=jac[ok]/mesh.scale[idx[ok],None,:]
            if ok.all():active=np.empty(0,int);break
            a,b,idx,active=a[~ok],b[~ok],idx[~ok],active[~ok]
            iv,iu=np.divmod(idx,mesh.m)
            idx=((iv+np.sign(a-np.clip(a,0,1)).astype(int))%mesh.n)*mesh.m+(iu+np.sign(b-np.clip(b,0,1)).astype(int))%mesh.m
        waiting=active
    if len(waiting):raise ArithmeticError('missing canonical materials: %d'%len(waiting))
    return cells,st,np.linalg.inv(J),np.mod(mesh.lo[cells]+mesh.scale[cells]*st,1.)


class Body:
    def __init__(self,t,n,m,centres,widths):
        self.t=t;self.mesh=H.Mesh(n,m,2);self.centres=centres;self.widths=widths
        self.parts=[self.raw(uv) for uv in self.mesh.points]
        v=np.r_[np.arange(35)*D.V/35,D.f.SIDE*np.linspace(0,1,15),D.V/2+D.f.SIDE*np.linspace(0,1,15)]
        offsets=np.array([-.999,-.85,-.65,-.5,-.3,-.12,0,.12,.3,.5,.65,.85,.999])*D.f.SMOOTH
        for s in (0.,D.f.SIDE,D.V/2,D.V/2+D.f.SIDE):v=np.r_[v,s+offsets]
        v=np.unique(np.round(np.mod(v,D.V)/D.V,13))
        th=np.unique(np.round(np.mod(np.r_[np.arange(55)/55,*[z+np.arange(-8,9)*.017/TAU for z in (0,.5)]],1.),13))
        self.guardraw=np.stack(np.meshgrid(v,th,indexing='ij'),axis=-1).reshape(-1,2)
        self.guard=self.raw(self.guardraw)
    def raw(self,uv):
        W,N=world(self.t,uv)
        return W,N,field_basis(W,self.centres,self.widths)
    def solve(self,c,derive):
        M=self.mesh;nv=M.n*M.m;ne=len(M.ids);nb=c.size
        stiff=np.zeros((ne,4,4));right=np.zeros((ne,4,2));parts=[];area=0.
        for (W,N,B),grad,w in zip(self.parts,M.grad,M.weight):
            Y,normal=changed(W,N,B,c);T=Y[:,1:3];G=T@T.swapaxes(-1,-2)
            den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1);iG=np.linalg.inv(G);Z=iG*(w*den)[:,None,None]
            gz=grad@Z;stiff+=gz@grad.swapaxes(-1,-2);right-=gz
            parts.append((B,T,iG,den,Z));area+=w@den
        K=coo_matrix((stiff.ravel(),M.ij),shape=(nv,nv)).tocsc()
        rhs=np.zeros((nv,2));np.add.at(rhs,M.ids.ravel(),right.reshape(-1,2))
        lu=splu(K[1:,1:]);U=np.zeros((nv,2));U[1:]=lu.solve(rhs[1:])
        E=np.zeros((2,2));rate=np.zeros(nb);du=None
        if derive:dload=np.zeros((nv,2,nb))
        for (B,T,iG,den,Z),grad,w in zip(parts,M.grad,M.weight):
            J=U[M.ids].swapaxes(-1,-2)@grad+np.eye(2);E+=np.sum(J@Z@J.swapaxes(-1,-2),axis=0)
            if derive:
                dp=vector_jet(B,[1,2])@T[:,None].swapaxes(-1,-2);dG=dp+dp.swapaxes(-1,-2)
                L=.5*np.einsum('nij,nbij->nb',iG,dG);rate+=np.sum((w*den)[:,None]*L,axis=0)
                dC=(w*den)[:,None,None,None]*(L[...,None,None]*iG[:,None]-iG[:,None]@dG@iG[:,None])
                load=-(grad[:,None]@dC@J[:,None].swapaxes(-1,-2)).transpose(0,2,3,1)
                np.add.at(dload,M.ids.ravel(),load.reshape(-1,2,nb))
        if derive:
            du=np.zeros_like(dload);du[1:]=lu.solve(dload[1:].reshape(nv-1,-1)).reshape(nv-1,2,nb)
        return H.Chart(M,U,None,0.),E,area,rate/area,du

    def evaluate(self,controls,labels,Aref,derive=False):
        c=controls[:-2].reshape(-1,3);offset=controls[-2:]+[0,self.t/4]
        ch,E,area,arate,du=self.solve(c,derive);M=self.mesh
        if ch.det_min<=0:raise ArithmeticError('harmonic chart loses orientation')
        cells,st,Ji,uv=canonical(ch,M,labels+offset);W,N,B=self.raw(uv);Y,NN=changed(W,N,B,c)
        T,G,II=P.tensor(Y,NN);Gc=Ji.swapaxes(-1,-2)@G@Ji
        scale=np.sqrt(Aref/area);gw,gn=changed(*self.guard,c)
        rr=dict(X=Y[:,0]*scale,N=NN,G=Gc*scale**2,raw=uv,II=Ji.swapaxes(-1,-2)@II@Ji*scale,native=Y*scale,
                guardX=gw[:,0]*scale,guardN=gn,E=E,area=area,scale=scale,chart_J=ch.det_min,offset=offset)
        # All physical gates use a fixed native layout plus the current material labels.
        R=np.concatenate([Y,gw]);Nall=np.vstack([NN,gn]);Base=np.concatenate([B,self.guard[2]])
        rr.update(geometry_batch(R,Nall,Base,scale,arate,derive))
        if not derive:return rr
        x,y=st.T
        phi=np.stack([(1-x)*(1-y),x*(1-y),(1-x)*y,x*y],axis=1)
        gx=np.stack([y-1,1-y,-y,y],axis=1)/M.dx[cells,None]
        gy=np.stack([x-1,-x,1-x,x],axis=1)/M.dy[cells,None]
        val=du[M.ids[cells]]
        change=np.einsum('nk,nkab->nab',phi,val)
        dr=Ji@np.concatenate([-change,np.broadcast_to(np.eye(2),(len(x),2,2))],axis=-1)
        dJ=np.einsum('nki,nkab->nbai',np.stack([gx,gy],axis=-1),val)
        dJ=np.pad(dJ,((0,0),(0,2),(0,0),(0,0)))
        cross=ch.h[cells]/(M.dx[cells,None]*M.dy[cells,None])
        dJ[:,:,:,0]+=np.einsum('ni,nb->nbi',cross,dr[:,1])
        dJ[:,:,:,1]+=np.einsum('ni,nb->nbi',cross,dr[:,0])
        dt=vector_jet(B,[1,2]);dd=dt@T[:,None].swapaxes(-1,-2);rawG=np.pad(dd+dd.swapaxes(-1,-2),((0,0),(0,2),(0,0),(0,0)))
        for k,pair in enumerate(([3,4],[4,5])):
            dT=Y[:,pair]@T.swapaxes(-1,-2)
            rawG+=(dT+dT.swapaxes(-1,-2))[:,None]*dr[:,k,:,None,None]
        A=dJ@Ji[:,None];adj=Gc[:,None]@A
        arate=np.r_[arate,0.,0.]
        rr['dG']=scale**2*(Ji[:,None].swapaxes(-1,-2)@rawG@Ji[:,None]-adj-adj.swapaxes(-1,-2)-Gc[:,None]*arate[None,:,None,None])
        phys=vector_jet(B,[0])[:,:,0]
        rr['dx']=scale*(np.pad(phys,((0,0),(0,2),(0,0)))+np.einsum('nki,nkb->nbi',T,dr)-.5*Y[:,0,None,:]*arate[None,:,None])
        return rr


def geometry_batch(Y,N,B,scale,arate,derive):
    X=scale*Y[:,0];n=len(X);T,G,II=P.tensor(Y,N)
    L=np.linalg.inv(np.linalg.cholesky(G));k,e=np.linalg.eigh(L@II@L.swapaxes(-1,-2))
    principal=L.swapaxes(-1,-2)@e
    diameter=0.;i0=j0=0
    for i in range(0,n,280):
        mat=cdist(X[i:i+280],X,metric='sqeuclidean');idx=np.unravel_index(np.argmax(mat),mat.shape)
        if mat[idx]>diameter:diameter=float(mat[idx]);i0,j0=i+idx[0],idx[1]
    tree=cKDTree(X);matches=[];margin=np.inf
    for sign in (-1,1,2):
        d,ids=(cKDTree(X-rwork*N).query(X+rwork*N,k=6) if sign==2 else tree.query(X+sign*rwork*N,k=6))
        t=rwork*(2 if sign==2 else 1)
        selfid=ids==np.arange(n)[:,None]
        d=np.where(selfid,np.inf,d);margin=min(margin,float(np.min(d)-t))
        i,j=np.where(d<t+.025);to=ids[i,j];ds=np.linalg.norm(X[i]-X[to],axis=1)
        valid=ds>.015
        if derive:matches.append((sign,i[valid],to[valid]))
    d=np.sqrt(diameter);out=dict(D=d,curv=float(np.max(abs(k))/scale),ball=margin)
    if not derive:return out
    nb=len(arate);A=np.zeros((n,4,nb));DN=np.zeros((n,nb,3))
    for start in range(0,n,320):
        sl=slice(start,min(n,start+320));df=vector_jet(B[sl],[1,2]);F=Y[sl];normal=N[sl]
        dn=-np.einsum('nij,nbj,nik->nbk',np.linalg.inv(G[sl]),np.einsum('nbij,nj->nbi',df,normal),T[sl])
        DN[sl]=dn
        sym=df@T[sl,None].swapaxes(-1,-2);dI=sym+sym.swapaxes(-1,-2)
        sec=vector_jet(B[sl],[3,4,5]);di=-np.einsum('nbpj,nj->nbp',sec,normal)-np.einsum('npj,nbj->nbp',F[:,3:6],dn)
        di=di[:,:,[0,1,1,2]].reshape(dI.shape)
        for h in (0,1):
            v=principal[sl,:,h];K=k[sl,h];kk=np.einsum('ni,nbij,nj->nb',v,di-K[:,None,None,None]*dI,v)
            A[sl,2*h]=(kk+K[:,None]*arate[None]/2)/scale;A[sl,2*h+1]=-A[sl,2*h]
    curv_slack=1/rwork-np.stack([k[:,0],-k[:,0],k[:,1],-k[:,1]],axis=1)/scale
    bank=[(np.pad(A.reshape(-1,nb),((0,0),(0,2))),np.maximum(curv_slack.ravel(),0.))]
    DX=scale*(vector_jet(B,[0])[:,:,0]-.5*Y[:,0,None,:]*arate[None,:,None])
    # Price every nearby sampled ball pair; append the worst violated rows to the working LP.
    for sign,p,q in matches:
        for st in range(0,len(p),700):
            i=p[st:st+700];j=q[st:st+700];ch=X[j]-X[i];d2=np.sum(ch*ch,axis=1)
            if sign==2:
                ray=ch-rwork*(N[i]+N[j]);delta=DX[j]-DX[i]-rwork*(DN[i]+DN[j]);rad=2*rwork
            else:
                ray=ch-sign*rwork*N[i];delta=DX[j]-DX[i]-sign*rwork*DN[i];rad=rwork
            val=(np.sum(ray*ray,axis=1)-rad**2)/d2
            jac=2*np.einsum('nji,ni->nj',delta,ray)/d2[:,None]
            bank.append((np.pad(-jac,((0,0),(0,2))),np.maximum(val,0.)))
    out['pool']=(np.vstack([v[0] for v in bank]),np.concatenate([v[1] for v in bank]))
    out['dD']=np.r_[((DX[i0]-DX[j0])@(X[i0]-X[j0]))/d,0.,0.]
    return out


def eig(G,Hh):
    L=np.linalg.inv(np.linalg.cholesky(Hh));ee,v=np.linalg.eigh(L@G@L.swapaxes(-1,-2))
    return ee,L.swapaxes(-1,-2)@v


def diagnostics(rows):
    high=0.;rms=0.;pairs=0;extreme=None
    for j,z in enumerate(rows):
        for i in range(j):
            h=rows[i];e,v=eig(z['G'],h['G'])
            logs=np.log(e);which=np.unravel_index(np.argmax(abs(logs)),logs.shape)
            if abs(logs[which])>high:high=float(abs(logs[which]));extreme=[i,j,int(which[0]),int(which[1])]
            rms+=np.sum(logs*logs);pairs+=logs.size
    l0=pdist(rows[0]['X']);l1=pdist(rows[-1]['X']);q=int(np.argmax(abs(l0-l1)))
    return dict(log_half_diameter=high/2,pair_log_rms=float(np.sqrt(rms/pairs)),active=extreme,
                material_half_chord=float(abs(l0[q]-l1[q])/2),pair=q,D0=rows[0]['D'],Dend=rows[-1]['D'],
                max_curv=max(z['curv'] for z in rows),min_ball=min(z['ball'] for z in rows),min_chart_jac=min(z['chart_J'] for z in rows),
                max_period_det_error=max(abs(np.linalg.det(z['E'])-1) for z in rows))


def direction(rows,cur):
    n=rows[0]['dG'].shape[1];N=3*n;aa=[];bb=[]
    def row(d,i):
        a=np.zeros((len(np.atleast_2d(d)),N));a[:,i*n:(i+1)*n]=d
        return a
    def add(a,b,x=0.):
        a=np.atleast_2d(a);aa.append(np.column_stack([a,np.full(len(a),x)]));bb.append(np.broadcast_to(b,len(a)))
    for j,z in enumerate(rows):
        for i in range(j):
            h=rows[i];e,V=eig(z['G'],h['G']);lev=np.max(abs(np.log(e)),axis=1)
            idx=np.argsort(lev)[-480:]
            for k in range(2):
                v=V[idx,:,k];lam=e[idx,k]
                der=row(np.einsum('ni,nbij,nj->nb',v,z['dG'][idx],v)/lam[:,None],j)-row(np.einsum('ni,nbij,nj->nb',v,h['dG'][idx],v),i)
                for sig in (-1,1):add(sig*der,-sig*np.log(lam),-2.)
            # At a repeated eigenvalue every direction in its eigenspace is active.
            close=idx[e[idx,1]/e[idx,0]<1.02]
            if len(close):
                for angle in (np.pi/8,np.pi/4,3*np.pi/8,5*np.pi/8,3*np.pi/4,7*np.pi/8):
                    v=np.cos(angle)*V[close,:,0]+np.sin(angle)*V[close,:,1]
                    lam=np.einsum('ni,nij,nj->n',v,z['G'][close],v)
                    der=row(np.einsum('ni,nbij,nj->nb',v,z['dG'][close],v)/lam[:,None],j)-row(np.einsum('ni,nbij,nj->nb',v,h['dG'][close],v),i)
                    for sig in (-1,1):add(sig*der,-sig*np.log(lam),-2.)
    k=cur['pair'];a,b=P.condensed_ij(k,len(rows[0]['X']))
    changes=[];ds=[]
    for j in (0,2):
        z=rows[j];ray=z['X'][a]-z['X'][b];d=np.linalg.norm(ray);ds.append(d)
        changes.append(row((z['dx'][a]-z['dx'][b])@(ray/d),j))
    sig=np.sign(ds[0]-ds[1]);add(-sig*(changes[0]-changes[1]),abs(ds[0]-ds[1])-.6*9.91)
    add(row(rows[0]['dD'],0),9.91-rows[0]['D']);add(-row(rows[-1]['dD'],2),rows[-1]['D']-9.94)
    active=[set() for _ in rows];pools=[z['pool'] for z in rows]
    box=np.tile(np.r_[np.full(n-2,.032),.009,.009],3);box[n-2:n]=0.
    bounds=[(-u,u) for u in box]+[(0,None)]
    for i,(K,g) in enumerate(pools):
        # Activate by derivatives as well as current slack.
        price=abs(K)@box[i*n:(i+1)*n]-g
        ids=np.argsort(price)[-150:];active[i].update(ids.tolist());add(row(K[ids],i),g[ids])
    rounds=[]
    for it in range(24):
        fit=linprog(np.r_[np.zeros(N),1],A_ub=np.vstack(aa),b_ub=np.concatenate(bb),bounds=bounds,method="highs")
        if fit.x is None:return None,dict(status=int(fit.status),message=fit.message,rounds=rounds)
        ds=fit.x[:N].reshape(3,n);bad=0.;new=0
        for i,(K,g) in enumerate(pools):
            v=K@ds[i]-g;bad=max(bad,float(np.max(v)))
            ids=np.flatnonzero(v>8e-8);ids=ids[np.argsort(v[ids])[-350:]]
            ids=np.asarray([j for j in ids if j not in active[i]],dtype=int)
            if len(ids):
                active[i].update(ids.tolist());add(row(K[ids],i),g[ids]);new+=len(ids)
        rounds.append([it,new,bad,float(fit.fun)])
        if bad<=2e-7:
            return ds,dict(status=0,predicted=float(fit.fun),largest_all_geometry_violation=bad,all_guard_rows=sum(len(K) for K,_ in pools),rounds=rounds)
        if not new:break
    return None,dict(status=4,message="geometry cut tolerance",rounds=rounds)


def compare_reference(path):
    with np.load(path) as z:
        rows=[dict(X=z[f'X{i}'],G=z[f'G{i}'],D=0.,curv=0.,ball=0.,chart_J=1.,E=np.eye(2)) for i in range(9)]
        e0=diagnostics(rows)
        allx=np.vstack([rows[i]['X'] for i in (0,4,8)])
        local=[]
        for z0 in rows:
            e,_=eig(z0['G'],rows[0]['G']);local.append(np.max(abs(np.log(e)),axis=1))
        weight=np.tile(1+np.max(local,axis=0),3);ids=[int(np.argmax(weight))]
        near=np.linalg.norm(allx-allx[ids[0]],axis=1)
        for j in range(1,22):
            i=int(np.argmax(near*(weight if j%3 else 1)));ids.append(i);near=np.minimum(near,np.linalg.norm(allx-allx[i],axis=1))
        centres=allx[ids];width=np.asarray([1.45 if j%3 else 2.3 for j in range(len(ids))])
    return centres,width,dict(log_half_diameter=e0['log_half_diameter'],pair_log_rms=e0['pair_log_rms'],material_half_chord=e0['material_half_chord'],active=e0['active'])


def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    centres,width,original=compare_reference('nine-independent-whole-torus-normal-graph-fields.npz')
    Aref=D.Mass(0.,768).A;times=(0.,.375,.75);labels=P.grid(32,84)
    bs=[Body(t,45,96,centres,width) for t in times]
    n=centres.size+2;c=np.zeros((3,n))
    def train(C,der=False):return [b.evaluate(P.weights(b.t)@C,labels,Aref,der) for b in bs]
    rows=train(c,True);before=cur=diagnostics(rows)
    print('REAL_WORLD_LABEL_START',json.dumps(dict(train=before,previous_independent=original)),flush=True)
    # Central finite differences for location, every Gram entry and both moving-label derivatives.
    v=np.cos(.31+.713*np.arange(n));v/=np.linalg.norm(v);v[-2:]*=.14
    eta=9e-7;hi=bs[-1].evaluate(eta*v,labels,Aref,False);lo=bs[-1].evaluate(-eta*v,labels,Aref,False)
    measured=(hi['G']-lo['G'])/(2*eta);pred=np.einsum('nbij,b->nij',rows[-1]['dG'],v)
    L=np.linalg.inv(np.linalg.cholesky(rows[-1]['G']));err=L@(measured-pred)@L.swapaxes(-1,-2)
    dx=(hi['X']-lo['X'])/(2*eta)-np.einsum('nbi,b->ni',rows[-1]['dx'],v)
    fd=dict(relative_gram_rms=float(np.sqrt(np.mean(err**2))),relative_gram_p99=float(np.quantile(abs(err),.99)),
            relative_gram_max=float(np.max(abs(err))),xyz_rms=float(np.sqrt(np.mean(dx**2))),xyz_max=float(np.max(abs(dx))))
    print('WORLD_NORMALIZED_FULL_GRAM_FD',json.dumps(fd),flush=True)
    history=[]
    for it in range(5):
        step,model=direction(rows,cur);h=dict(it=it,model=model,trials=[]);history.append(h)
        if step is None:break
        for alpha in (1.,.6,.35,.2,.1,.05,.025,.0125,.00625):
            new=c+alpha*step
            lip=1.25*np.max(np.sum(np.linalg.norm(new[:,:-2].reshape(3,-1,3),axis=-1)/width[None,:],axis=1))/np.sqrt(np.e)
            if lip>=.87:
                h['trials'].append([alpha,dict(global_lip=float(lip))]);continue
            zz=train(new);v0=diagnostics(zz);v0['global_lip']=float(lip);h['trials'].append([alpha,v0])
            if (v0['log_half_diameter']<cur['log_half_diameter']-1e-6 and v0['D0']<=9.91 and v0['Dend']>=9.94 and
                    v0['material_half_chord']>=.3*9.91 and v0['max_curv']<=1/rwork+1e-6 and v0['min_ball']>=-1e-7):
                c=new;cur=v0;h['accepted']=alpha;rows=train(c,True);break
        print('NEW_WORLD_SPECTRAL_STEP',json.dumps(h),flush=True)
        if 'accepted' not in h:break
    np.savez_compressed(out/'world-physical-fields-and-full-translation-coefficients.npz',controls=c,centres=centres,widths=width,t_train=times,target_area=Aref)
    (out/'full-world-training-history.json').write_text(json.dumps(dict(before=before,FD=fd,history=history,train=cur),indent=2)+'\n')
    if np.any(c):
        held=[];saved={};hg=P.grid(39,105,.413)
        for j,t in enumerate(np.linspace(0,.75,9)):
            b=Body(t,68,146,centres,width);z=b.evaluate(P.weights(t)@c,hg,Aref,False)
            for key in ('X','N','G','II','raw','native','guardX','guardN','E','offset'):saved[f'{key}{j}']=z[key]
            held.append({k:z[k] for k in ('X','G','D','curv','ball','chart_J','E')})
        independent=diagnostics(held)
        np.savez_compressed(out/'actual-nine-phase-complete-world-and-material-metrics.npz',**saved)
    else:
        independent=dict(**original,parent_artifact=16098076052,no_accepted_change=True)
    d=dict(train=cur,previous_independent=original,independent=independent,FD=fd,seconds=time.monotonic()-start)
    (out/'final-complete-world-physical-metric.json').write_text(json.dumps(d,indent=2)+'\n')
    print('COMPLETE_WORLD_FIELD_RESULT',json.dumps(d),flush=True)


if __name__=='__main__':main()

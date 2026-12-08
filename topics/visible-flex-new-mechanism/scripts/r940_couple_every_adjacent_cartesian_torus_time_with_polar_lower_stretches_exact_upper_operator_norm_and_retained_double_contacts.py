"""Coupled finite stretches and contact exchange from the accepted Cartesian movie.

The tangent upper bound is an exact 5x5 Schur block. A polar lower 2x2
pencil bounds the smallest genuine singular value. Each real time uses both
adjacent coefficient fields; the fixed prescribed metric is unchanged.
"""
from pathlib import Path
import time,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import clarabel
import r940_use_all_three_periodic_cartesian_spline_coordinates_and_finite_matrix_cones_on_the_returned_prescribed_area_torus as last
fix=last.fix;base=last.base;R=last.R;DMAX=last.DMAX

class Movie(last.Movie):
    def __init__(self):
        super().__init__()
        a=np.load(next(Path('cartesian').rglob('actual-periodic-cartesian-spline-continuation-with-all-three-finite-tensor-directions.npz')))
        if not np.array_equal(a['time'],self.kn):raise ValueError('time labels')
        self.delta[:]=a['spline'];self.extra=np.zeros_like(self.delta)
    def raw(self,t,p):
        return super().raw(t,p)+last.evals(last.values(p),last.old.saved.blend(self.kn,self.extra,t))

def modes(m,p,fields):
    b=last.values(p);L=m.lower(p);X=sparse.diags(L[:,0,0])@b[1]+sparse.diags(L[:,0,1])@b[2]
    Y=sparse.diags(L[:,1,0])@b[1]+sparse.diags(L[:,1,1])@b[2];out=[]
    ms=m.parent.m.base.ms;M=last.values(ms)[0].toarray()
    neg=np.linalg.pinv(M)@M
    nodes=np.stack(np.meshgrid(np.arange(last.NX)/last.NX,np.arange(last.NY)/last.NY,indexing='ij'),axis=-1).reshape(-1,2)
    for i,t in enumerate(m.kn):
        W=m.raw(t,p);T=L@W[:,1:3];u,s,v=np.linalg.svd(T,full_matrices=False)
        goal=(u*(1-s)[:,None,:])@v
        score=np.max(abs(s-1),axis=1);w=score/(max(score)+1e-14);wave=2*np.pi*p
        local=[np.ones(len(p)),.04+w**4,.015+w**8,
               .02+w**3*(1+np.cos(wave[:,0]))**2,.02+w**3*(1-np.cos(wave[:,0]))**2,
               .02+w**3*(1+np.sin(wave[:,1]))**2,.02+w**3*(1-np.sin(wave[:,1]))**2]
        dirs=[m.delta[i].copy()]
        for wt in local:
            solver=splu((X.T@X.multiply(wt[:,None])+Y.T@Y.multiply(wt[:,None])+.018*sparse.eye(last.NC)).tocsc())
            dirs.append(solver.solve(X.T@(wt[:,None]*goal[:,0])+Y.T@(wt[:,None]*goal[:,1])))
        # A physical normal bump on a formerly active focal area supplies an
        # independent shape direction which the pure tangent-fit rows omit.
        pt=np.array(fields[int(np.argmin(abs(fields[:,0]-t))),1:3],float)[None,:];w0=m.raw(t,pt)[0];n=np.cross(w0[1],w0[2]);n/=np.linalg.norm(n)
        d=(nodes-pt+.5)%1-.5
        for wid in (1.15,2.4):
            g=np.exp(-np.sum((d*[last.NX,last.NY])**2,axis=1)/(2*wid**2))
            dirs.append(g[:,None]*n)
        d=np.stack(dirs,axis=-1)
        if i in (0,len(m.kn)-1):d-=np.einsum('pq,qck->pck',neg,d)
        d/=np.maximum(1e-13,np.max(abs(d),axis=(0,1)))[None,None,:]/.025
        out.append(d)
    return np.asarray(out)

def mix(m,t,bank):
    i=min(len(m.kn)-2,max(0,int(np.searchsorted(m.kn,t,side='right')-1)))
    a=(t-m.kn[i])/(m.kn[i+1]-m.kn[i]);w=bank.shape[-1]
    return np.concatenate(((1-a)*bank[i],a*bank[i+1]),axis=-1),np.arange(i*w,(i+2)*w)

def jets(p,c):
    flat=c.reshape(last.NC,-1)
    return np.stack([b@flat for b in last.values(p)],axis=1).reshape(len(p),6,3,c.shape[-1])
def tri(X):
    return np.stack([(1 if j==i else np.sqrt(2))*X[i,j] for j in range(len(X)) for i in range(j+1)],axis=0)

class Cones:
    def __init__(self,n):self.n=n;self.A=[];self.b=[];self.K=[]
    def add(self,v,A,ix,cone):
        mat=sparse.coo_matrix(np.asarray(A).reshape(len(v),len(ix)))
        self.A.append(sparse.csc_matrix((-mat.data,(mat.row,ix[mat.col])),shape=(len(v),self.n)))
        self.b.append(np.asarray(v));self.K.append(cone)
    def metric(self,T,D,ix):
        U,s,V=np.linalg.svd(T,full_matrices=False);Q=U@V;F=T@Q.T
        ix=np.r_[ix,self.n-1];L=np.zeros((2,2,len(ix)));d=np.einsum('ijr,kj->ikr',D,Q)
        L[:,:,:-1]=(d+d.swapaxes(0,1))/2;L[:,:,-1]=np.eye(2)
        self.add(tri((F+F.T)/2-np.eye(2)),tri(L),ix,clarabel.PSDTriangleConeT(2))
        P=np.eye(5);P[:2,2:]=T;P[2:,:2]=T.T
        G=np.zeros((5,5,len(ix)));G[:2,2:,:-1]=D;G[2:,:2,:-1]=D.transpose(1,0,2);G[:,:,-1]=np.eye(5)
        self.add(tri(P),tri(G),ix,clarabel.PSDTriangleConeT(5))

def focals(W,L):
    T=W[...,1:3,:];G=T@T.swapaxes(-1,-2);normal=np.cross(T[...,0,:],T[...,1,:]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    S=np.einsum('...ki,...i->...k',W[...,3:,:],normal)[...,[0,1,1,2]].reshape(G.shape)
    return np.stack([L@(G+j*R*S)@L.swapaxes(-1,-2) for j in (-1,1)],axis=-3)

def build(m,bank,tracking,graph):
    n=len(m.kn)*bank.shape[-1]+1;C=Cones(n)
    p=fix.pts(77,43,.207,.413);Lg=m.lower(p)
    times=np.unique(np.r_[m.kn,(m.kn[:-1]+m.kn[1:])/2,np.linspace(m.kn[0],m.kn[-1],18)])
    guard=fix.pts(57,33,.694,.287);fd=3e-5
    for t in times:
        d,ix=mix(m,t,bank);w=m.raw(t,p);T=Lg@w[:,1:3];s=np.linalg.svd(T,compute_uv=False);err=np.max(abs(s-1),axis=1)
        ids=last.leaders(p,err,23);D=np.einsum('pij,pjcr->picr',Lg[ids],jets(p[ids],d)[:,1:3])
        for A,B in zip(T[ids],D):C.metric(A,B,ix)
        near=np.argsort(abs(tracking-t))[:4];ww=m.raw(t,guard);r=base.shape_data(ww)[0];local=last.leaders(guard,-r,7)
        pp=np.vstack([guard[local],*[graph[int(i)]['local_label'] for i in near]])
        f=m.raw(t,pp);B=jets(pp,d);lf=np.linalg.inv(np.linalg.cholesky(f[:,1:3]@f[:,1:3].swapaxes(1,2)))
        basef=focals(f,lf)
        ds=(focals(f[None]+fd*B.transpose(3,0,1,2),lf)-focals(f[None]-fd*B.transpose(3,0,1,2),lf))/(2*fd)
        for j in range(len(pp)):
            for h in (0,1):C.add(tri(basef[j,h]-.00005*np.eye(2)),tri(ds[:,j,h].transpose(1,2,0)),ix,clarabel.PSDTriangleConeT(2))
        for i in near:
            pc=graph[int(i)]['pair']
            if pc is None:continue
            pair=np.asarray(pc[0]);W=m.raw(t,pair);B=jets(pair,d);z=last.radvals(W)
            J=np.stack([(last.radvals(W+fd*B[:,:,:,j])-last.radvals(W-fd*B[:,:,:,j]))/(2*fd) for j in range(len(ix))],axis=1)
            C.add(z-1.5e-5,J,ix,clarabel.NonnegativeConeT(3))
        if t==m.kn[0]:
            pair=np.asarray(graph[0]['diameter_pair']);W=m.raw(t,pair);P=W[1,0]-W[0,0];nrm=np.linalg.norm(P);dd=jets(pair,d)
            a=P@(dd[1,0]-dd[0,0])/nrm
            C.add([DMAX-nrm-2e-5],-a[None],ix,clarabel.NonnegativeConeT(1))
    C.add(np.r_[np.full(n-1,1.2),1.0],-np.eye(n),np.arange(n),clarabel.NonnegativeConeT(n))
    C.add(np.r_[np.full(n-1,1.2),0.],np.eye(n),np.arange(n),clarabel.NonnegativeConeT(n))
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=110
    z=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n-1,.00009),1e-6],format='csc'),np.r_[np.zeros(n-1),1.],
                 sparse.vstack(C.A,format='csc'),np.concatenate(C.b),C.K,settings).solve()
    if str(z.status) not in ('Solved','AlmostSolved'):return np.zeros_like(m.extra),[str(z.status),None,len(C.K)]
    par=np.asarray(z.x)
    return np.einsum('tpcj,tj->tpc',bank,par[:-1].reshape(len(m.kn),-1)),[str(z.status),float(par[-1]),len(C.K)]

def tensor_scan(m,source,bank,p,ts):
    L=m.lower(p);B=last.values(p);orig=[];d=[]
    for t in ts:
        orig.append(L@m.raw(t,p)[:,1:3]);d.append(L@last.evals(B,last.old.saved.blend(m.kn,bank,t))[:,1:3])
    return list(zip(orig,d))
def objective(data,a):
    mx=0;ml=0;av=0
    for o,d in data:
        T=o+a*d;s=np.linalg.eigvalsh(T@T.swapaxes(1,2));mx=max(mx,float(abs(s-1).max()));ml=max(ml,float(abs(np.log(s)).max()));av+=float(np.mean(np.log(s)**2))
    return [mx,ml,float(np.sqrt(av/len(data)))]
def main():
    start=time.monotonic();m=Movie();q=json.loads(next(Path('cartesian').rglob('periodic-cartesian-finite-tensor-cone-and-contact-tests.json')).read_text())
    tracking=np.asarray(q['time']);graph=q['geometry']
    fp=np.column_stack((tracking,np.asarray([v['local_label'] for v in graph])))
    b=modes(m,fix.pts(79,45,.167,.377),fp);delta,model=build(m,b,tracking,graph)
    times=np.unique(np.r_[tracking,np.linspace(m.kn[0],m.kn[-1],85)]);p=fix.pts(101,59,.437,.293)
    data=tensor_scan(m,None,delta,p,times);before=objective(data,0.)
    orders=np.argsort([min(x['focal'],x['remote']) for x in graph]);tg=np.unique(np.r_[m.kn,tracking[orders[:24]],np.linspace(m.kn[0],m.kn[-1],31)])
    gp=fix.pts(83,49,.713,.457);actual=[];keep=0.;final=before
    marks0=base.macro(m.marks(),m.parent.m.base.weights)
    for a in (1.,.5,.25,.125,.0625,.03125,.015625):
        val=objective(data,a)
        if val[0]>=before[0]-1e-5:continue
        m.extra[:]=a*delta;rows=[]
        for j,t in enumerate(tg):
            r=fix.facts(m,t,gp,j==0);rows.append(r)
            if min(r['focal'],r['remote'])<R or j==0 and r['diameter']>DMAX:break
        if len(rows)==len(tg) and min(v['focal'] for v in rows)>=R and min(v['remote'] for v in rows)>=R and rows[0]['diameter']<=DMAX:
            keep=a;final=val;actual=rows;break
    m.extra[:]=keep*delta;marks=base.macro(m.marks(),m.parent.m.base.weights)
    out=dict(scale=keep,tensor_times=len(times),geometry_times=len(actual),predicted=model,initial=before,actual=final,macro=[float(marks0),float(marks)],
        D=actual[0]['diameter'] if actual else None,focal=min((x['focal'] for x in actual),default=None),remote=min((x['remote'] for x in actual),default=None),seconds=time.monotonic()-start)
    np.savez_compressed('jointly-coupled-polar-stretch-world-field-on-all-native-time-knots.npz',kn=m.kn,extra=m.extra,directions=b,all_proposed=delta,physical_parent=48119597923)
    Path('joint-three-dimensional-stretch-endpoints-two-real-time-neighbors-and-contact-prices.json').write_text(json.dumps(dict(result=out,geometry=actual,geometry_times=tg.tolist())))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()

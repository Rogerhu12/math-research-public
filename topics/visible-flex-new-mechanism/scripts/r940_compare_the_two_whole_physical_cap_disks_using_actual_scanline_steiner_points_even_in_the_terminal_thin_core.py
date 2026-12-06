"""A common material overlay whose thin intersections carry no independent physical coordinates."""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree,ConvexHull,distance
import clarabel
import r940_construct_a_positive_common_overlay_of_the_two_actual_enclosed_cap_disks_and_solve_their_barycentric_metric_defect as p
g=p.g
def refine(P,spacing):
    k=len(P);T=[tuple(t) for t in p.ear(P)];V=list(P.copy());lo=P.min(axis=0);hi=P.max(axis=0)
    # The terminal cap core is much thinner than the nominal mesh spacing.
    # Intersect actual polygon sections rather than assuming an interior grid row exists.
    axis=int(np.argmax(hi-lo));other=1-axis;grid=[];local=[]
    for u in np.arange(lo[axis]+spacing*.39,hi[axis],spacing):
        hits=[]
        for A,B in zip(P,np.roll(P,-1,axis=0)):
            if (A[axis]>u)!=(B[axis]>u):hits.append(A[other]+(B[other]-A[other])*(u-A[axis])/(B[axis]-A[axis]))
        hits.sort()
        assert len(hits)%2==0
        for low,high in zip(hits[::2],hits[1::2]):
            width=high-low
            if width<=1e-8:continue
            count=max(1,int(np.ceil(width/spacing)))
            for kk in range(count):
                pt=np.zeros(2);pt[axis]=u;pt[other]=low+width*(kk+.5)/count;grid.append(pt);local.append(min(spacing*.17,width*.07))
    if not grid:
        for tri in T:grid.append(P[np.asarray(tri)].mean(axis=0));local.append(0.)
    # Insert physical Steiner points before flipping the unconstrained edges.
    for u,clear in zip(grid,local):
        d=P-np.roll(P,1,axis=0);v=u-np.roll(P,1,axis=0);h=np.clip(np.sum(d*v,axis=1)/np.sum(d*d,axis=1),0,1)
        if np.min(np.linalg.norm(v-h[:,None]*d,axis=1))<clear:continue
        got=None
        for j,(a,b,c) in enumerate(T):
            z0=p.orient(V[a],V[b],u);z1=p.orient(V[b],V[c],u);z2=p.orient(V[c],V[a],u)
            if min(z0,z1,z2)>1e-9:got=(j,a,b,c);break
        if got is None:continue
        j,a,b,c=got;id=len(V);V.append(u);T[j]=(a,b,id);T.extend([(b,c,id),(c,a,id)])
    V=np.array(V)
    def score(t):
        a,b,c=V[t];return p.orient(a,b,c)/(np.sum((a-b)**2)+np.sum((c-b)**2)+np.sum((a-c)**2))
    for it in range(80):
        ed={}
        for i,t in enumerate(T):
            for j in range(3):
                a,b=t[j],t[(j+1)%3];ed.setdefault(tuple(sorted((a,b))),[]).append((i,a,b,t[(j+2)%3]))
        used=set();swaps=0
        for e,pair in ed.items():
            if len(pair)!=2:continue
            i,a,b,c=pair[0];j,bb,aa,d=pair[1]
            if i in used or j in used:continue
            nt=[[c,d,b],[d,c,a]]
            if min(score(nt[0]),score(nt[1]))>min(score(list(T[i])),score(list(T[j])))+1.e-10:
                T[i],T[j]=tuple(nt[0]),tuple(nt[1]);used|={i,j};swaps+=1
        if not swaps:break
    assert np.min([score(list(t)) for t in T])>0
    T=np.array(T);ii=p.edges(T);a,b=ii.T;weight=1/np.maximum(1e-10,np.linalg.norm(V[a]-V[b],axis=1))
    # Mean-value coordinates for the physical vertex star produce strictly positive harmonic weights.
    rr=[];cc=[];vv=[]
    for j in range(3):
        x,y,z=T[:,j],T[:,(j+1)%3],T[:,(j+2)%3]
        U=V[y]-V[x];W=V[z]-V[x];nu=np.linalg.norm(U,axis=1);nw=np.linalg.norm(W,axis=1)
        cot2=(U[:,0]*W[:,1]-U[:,1]*W[:,0])/np.maximum(nu*nw+np.sum(U*W,axis=1),1e-14)
        rr.extend((x,x,x));cc.extend((x,y,z));vv.extend((cot2*(1/nu+1/nw),-cot2/nu,-cot2/nw))
    L=sparse.coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(len(V),len(V))).tocsr()
    a=2*np.pi*np.arange(k)/k;boundary=np.stack((np.cos(a),np.sin(a)),axis=1)
    U=np.vstack((boundary,spsolve(L[k:,k:],-L[k:,:k]@boundary)))
    exact=np.rint(U*10**9).astype(np.int64)
    # Orientation is established on the integer common convex parameter chart.
    def signed(tt):
        a,b,c=[tuple(map(int,exact[v])) for v in tt];return p.orient(a,b,c)
    sg=np.array([signed(t) for t in T],dtype=object);si=1 if sg[0]>0 else -1
    assert all(x*si>0 for x in sg)
    return V,T,exact,si
def sat_overlap(A,B):
    # Open convex triangles overlap with positive area iff none of the six inward edge halfspaces separates them.
    def inside_dirs(a,b):
        for x,y in zip(a,np.roll(a,-1,axis=0)):
            dx=int(y[0])-int(x[0]);dy=int(y[1])-int(x[1])
            if max(dx*(int(v[1])-int(x[1]))-dy*(int(v[0])-int(x[0])) for v in b)<=0:return False
        return True
    return inside_dirs(A,B) and inside_dirs(B,A)
def overlaps(top0,top1):
    U=[z[2][z[1]] if z[3]>0 else z[2][z[1]][:,::-1,:] for z in (top0,top1)]
    b=U[1];blo=b.min(axis=1);bhi=b.max(axis=1);out=[]
    for i,a in enumerate(U[0]):
        lo=a.min(axis=0);hi=a.max(axis=0);ids=np.flatnonzero(np.all(np.minimum(hi,bhi)-np.maximum(lo,blo)>0,axis=1))
        out.extend((i,j) for j in ids if sat_overlap(a,b[j]))
    o=np.array(out,int);assert len(np.unique(o[:,0]))==len(U[0]) and len(np.unique(o[:,1]))==len(U[1])
    return o
def planar_grad(P,T):
    J=np.stack((P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1);inv=np.linalg.inv(J)
    out=np.zeros((len(T),3,2));out[:,1:]=inv.transpose(0,2,1);out[:,0]=-out[:,1]-out[:,2];return out
def build(n,spacing):
    l=np.linspace(0,g.PERIOD,n,endpoint=False)
    for u in (p.p.END-p.p.E,g.LH-p.p.END+p.p.E,g.LH):l[np.argmin(abs(l-u))]=u
    l=np.sort(l);w=g.rim_width(l)[0];pairs=[];tops=[];trs=[];gr=[];X=[];fixed=[];hard=[]
    for lam in [1.,.02]:
        b=g.Body(lam);W=b.eval(l,0*l);C=W[0];N=np.cross(W[1],W[2]);rs=[]
        for d in [0.,.025]:rs.append(p.raw(l,w+d,b))
        for a in [.24,.55,1.]:
            y=w+.025+a*(p.H-w-.025);V=p.raw(l,y,b);rs.append(V+p.prior.smooth(a)*(C+y[:,None]*np.array([0.,1.,0.])-V))
        for a in np.linspace(0,1,7)[1:]:
            off,y,_,_=p.prior.profile(np.array([a]));rs.append(C+off[0]*N+np.array([0.,p.H+y[0],0.]))
        top=refine(p.prior.coord(rs[-1]),spacing);V,T,UV,si=top
        k=len(l);topstart=10*k;h=rs[-1][0,1];Y=np.vstack(rs+[np.column_stack((V[k:,0],np.full(len(V)-k,h),V[k:,1]))])
        ring=np.vstack([p.prior.strips(i*k,(i+1)*k,k) for i in range(10)])
        oritop=any(any(v==0 and t[(j+1)%3]==1 for j,v in enumerate(t)) for t in T)
        if not oritop:T=T[:,::-1];top=(V,T,UV,-si)
        tr=np.vstack((ring,T+topstart))
        # Use a common cylindrical coordinate frame on strips; the top uses each actual positive parameter triangulation.
        u=np.column_stack((np.tile(l,11),np.repeat(np.arange(11),k)))
        z=u[ring].copy();high=z[:,:,0].max(axis=1)>g.PERIOD*.8;near=z[:,:,0]<g.PERIOD*.2
        z[:,:,0]+=g.PERIOD*(high[:,None]&near)
        J=np.stack((z[:,1]-z[:,0],z[:,2]-z[:,0]),axis=1);dq=np.zeros((len(ring),3,2));dq[:,1:]=np.linalg.inv(J).transpose(0,2,1);dq[:,0]=-dq[:,1]-dq[:,2]
        gr.append(np.concatenate((dq,planar_grad(UV/1e9,T))))
        X.append(Y);trs.append(tr);tops.append(top);fixed.append(np.arange(2*k))
        q=np.linspace(0,g.PERIOD,120,endpoint=False);ww=g.rim_width(q)[0];hard.append(np.concatenate([b.eval(q,a*ww)[0] for a in [0.,.5,1.]]))
    rings=20*len(l);o=overlaps(*tops);pair=np.vstack((np.column_stack((np.arange(rings),np.arange(rings))),o+rings))
    return l,X,trs,gr,pair,fixed,tops,hard
def geometry(Y,tr,hard):
    signs=np.array([1.,-1.,1.]);E,F,a,N,C=p.geom(Y,tr)
    edge={}
    for fi,t in enumerate(tr):
        for x,y in zip(t,np.roll(t,-1)):edge.setdefault(tuple(sorted((x,y))),[]).append(fi)
    v=np.array([[x,y,*f] for (x,y),f in edge.items() if len(f)==2],int)
    x,y,fa,fb=v.T;du=(a[fa]+a[fb])/(3*np.maximum(1e-10,np.linalg.norm(Y[x]-Y[y],axis=1)))
    proxy=np.linalg.norm(N[fa]-N[fb],axis=1)/du
    cloud=np.vstack((Y,Y*signs,hard,hard*signs));tree=cKDTree(cloud);unknown=0
    for side in [-1.,1.]:
        O=C+side*N;lists=tree.query_ball_point(O,1);count=np.fromiter((len(ins) for ins in lists),int);f=np.repeat(np.arange(len(tr)),count)
        if not len(f):continue
        ids=np.concatenate([np.asarray(e,int) for e in lists if len(e)]);ok=np.linalg.norm(cloud[ids]-C[f],axis=1)>.8
        if ok.any():unknown=max(unknown,float(1-np.min(np.linalg.norm(cloud[ids[ok]]-O[f[ok]],axis=1))))
    ia,ib=p.farthest(cloud);return dict(diameter=float(np.linalg.norm(cloud[ia]-cloud[ib])),hinge_peak=float(proxy.max()),
                 hinge_p95=float(np.quantile(proxy,.95)),ball=unknown,area_min=float(a.min()/2))
def frames(X,tr,gr,pair):return [p.frames(x,t,g)[v] for x,t,g,v in zip(X,tr,gr,pair.T)]
def audit(X,tr,gr,pair,hard):
    F=frames(X,tr,gr,pair);C=sum(p.fundamental(f) for f in F)/2;L=np.linalg.cholesky(C);Z=[np.linalg.solve(L,f) for f in F]
    G=(p.fundamental(Z[1])-p.fundamental(Z[0]))/2;e=np.max(abs(np.linalg.eigvalsh(G)),axis=1)
    return dict(peak=float(e.max()),p95=float(np.quantile(e,.95)),mean=float(np.mean(e)),worst_pair=pair[int(np.argmax(e))].tolist(),
                geom=[geometry(x,t,h) for x,t,h in zip(X,tr,hard)])
def program(X,tr,gr,pair,fix,rho,hard,original):
    F=frames(X,tr,gr,pair);C=sum(p.fundamental(f) for f in F)/2;L=np.linalg.cholesky(C)
    Z=[np.linalg.solve(L,f) for f in F];G=(p.fundamental(Z[1])-p.fundamental(Z[0]))/2
    free=np.concatenate([np.repeat(~np.isin(np.arange(len(x)),f),3) for x,f in zip(X,fix)])
    nv=int(sum(len(x) for x in X))*3;nf=int(free.sum());K=len(pair)
    def op(j,faces,vals):
        k=len(faces);ids=3*(tr[j][faces]+(len(X[0]) if j else 0))[:,:,None]+np.arange(3)
        rr=np.broadcast_to(np.arange(k)[:,None,None],ids.shape)
        return sparse.coo_matrix((vals.ravel(),(rr.ravel(),ids.ravel())),shape=(k,nv)).tocsc()[:,free]
    deriv=[[],[]]
    for j in range(2):
        faces=pair[:,j];Q=np.linalg.solve(L,gr[j][faces].transpose(0,2,1)).transpose(0,2,1)
        for a,b in [(0,0),(1,1),(0,1)]:deriv[j].append(op(j,faces,Q[:,:,a,None]*Z[j][:,b,None,:]+Q[:,:,b,None]*Z[j][:,a,None,:]))
    mats=[];rhs=[];cones=[]
    def append(arr,cs,size):
        m=len(cs[0]);perm=np.arange(m*size).reshape(size,m).T.ravel();mats.append(sparse.vstack(arr,format='csr')[perm]);rhs.append(np.stack(cs,axis=1).ravel());cones.extend([clarabel.SecondOrderConeT(size)]*m)
    for sig in [-1.,1.]:
        J=[(rho-sig)*a/2+(rho+sig)*b/2 for a,b in zip(*deriv)]
        H=rho*np.eye(2)[None,:,:]+sig*G
        M=[-(J[0]+J[1])/2,-(J[0]-J[1])/2,-J[2]]
        M=[sparse.hstack((v,-np.ones((K,1)) if i==0 else sparse.csc_matrix((K,1)))) for i,v in enumerate(M)]
        append(M,[(H[:,0,0]+H[:,1,1])/2,(H[:,0,0]-H[:,1,1])/2,H[:,0,1]],3)
    # Based on each physical parent face rather than on a possibly tiny common-overlay intersection.
    for j in range(2):
        frames0=p.frames(X[j],tr[j],gr[j]);L0=np.linalg.cholesky(p.fundamental(frames0));Q=np.linalg.solve(L0,gr[j].transpose(0,2,1)).transpose(0,2,1)
        count=len(Q);faces=np.arange(count);M=[sparse.csc_matrix((count,nf+1))];cs=[np.full(count,.32)]
        for a in range(2):
            for b in range(3):
                value=np.zeros((count,3,3));value[:,:,b]=Q[:,:,a]
                M.append(sparse.hstack((op(j,faces,value),sparse.csc_matrix((count,1)))));cs.append(np.zeros(count))
        append(M,cs,7)
    # Full Euclidean diameter, including lower mirror and fixed original annulus points.
    sign=np.array([1.,-1.,1.]);cloud=np.vstack((X[0],X[0]*sign,hard[0],hard[0]*sign));h=ConvexHull(cloud).vertices
    dist=distance.cdist(cloud[h],cloud[h]);bound=max(10.,original[0]['diameter'])
    ii,jj=np.where(np.triu(dist>bound-.10,1));a0=h[ii];b0=h[jj];ng=len(ii)
    def target_matrix(j,ids,axis):
        n=len(X[j]);moving=ids<2*n
        rr=np.flatnonzero(moving);cc=3*((ids[moving]%n)+(len(X[0]) if j else 0))+axis
        dv=np.where(ids[moving]>=n,sign[axis],1.)
        return sparse.coo_matrix((dv,(rr,cc)),shape=(len(ids),nv)).tocsc()[:,free]
    if ng:
        cm=[sparse.csc_matrix((ng,nf+1))];cb=[np.full(ng,bound)]
        for axis in range(3):
            jac=target_matrix(0,a0,axis)-target_matrix(0,b0,axis)
            cm.append(sparse.hstack((-jac,sparse.csc_matrix((ng,1)))));cb.append(cloud[a0,axis]-cloud[b0,axis])
        append(cm,cb,4)
    for j in range(2):
        Y=X[j];E,B,area,N,Cc=p.geom(Y,tr[j]);cloud=np.vstack((Y,Y*sign,hard[j],hard[j]*sign));tree=cKDTree(cloud)
        limit=max(.002,original[j]['ball'])+.001
        for side in [-1.,1.]:
            O=Cc+side*N;rr=tree.query_ball_point(O,1-limit+.025);nn=np.fromiter((len(q) for q in rr),int)
            fi=np.repeat(np.arange(len(tr[j])),nn)
            if not len(fi):continue
            ti=np.concatenate([np.asarray(q,int) for q in rr if q])
            ok=np.linalg.norm(cloud[ti]-Cc[fi],axis=1)>.8;fi=fi[ok];ti=ti[ok]
            if not len(fi):continue
            dd=np.linalg.norm(cloud[ti]-O[fi],axis=1);order=np.lexsort((dd,fi))
            fi,ti,dd=fi[order],ti[order],dd[order];sel=np.r_[True,np.diff(fi)!=0]
            f,t,dd=fi[sel],ti[sel],dd[sel];w=(cloud[t]-O[f])/np.maximum(dd,1e-12)[:,None]
            H=np.broadcast_to(w[:,None,:]/3,(len(f),3,3)).copy()+side*p.normals_pull(E[f],B[f],area[f],N[f],w)
            D=op(j,f,H)
            for axis in range(3):D-=sparse.diags(w[:,axis])@target_matrix(j,t,axis)
            mats.append(sparse.hstack((D,sparse.csc_matrix((len(f),1)))));rhs.append(limit+dd-1)
            cones.append(clarabel.NonnegativeConeT(len(f)))
    n=nf//3;I=sparse.eye(nf,format='csr');M=[sparse.csc_matrix((n,nf+1))]+[sparse.hstack((I[j::3],sparse.csc_matrix((n,1)))) for j in range(3)]
    append(M,[np.full(n,.18)]+[np.zeros(n)]*3,4)
    A=sparse.vstack(mats,format='csc');b=np.concatenate(rhs);c=np.r_[np.zeros(nf),1.];sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=120;sett.time_limit=55.;sett.max_threads=1
    solver=clarabel.DefaultSolver(sparse.csc_matrix((nf+1,nf+1)),c,A,b,cones,sett);sol=solver.solve();d=np.zeros(nv);d[free]=np.asarray(sol.x)[:-1]
    z=np.asarray(sol.x);idx=3*len(X[0])
    return [d[:idx].reshape(-1,3),d[idx:].reshape(-1,3)],dict(status=str(sol.status),epigraph=float(z[-1]),model_rows=A.shape[0],iterations=int(sol.iterations),
                                                           stationarity=float(np.max(abs(A.T@np.asarray(sol.z)+c))))
def main(out):
    t=time.perf_counter();l,X,tri,grad,pairs,fix,top,hard=build(58,.38);ref=[x.copy() for x in X];old=audit(X,tri,grad,pairs,hard);initial=old;history=[]
    for step in range(5):
        d,report=program(X,tri,grad,pairs,fix,max(.25,old['peak']-.06),hard,old['geom']);accepted=False;trials=[]
        for a in [1.,.6,.3,.15,.075,.0375]:
            Y=[x+a*v for x,v in zip(X,d)];new=audit(Y,tri,grad,pairs,hard);trials.append([a,new])
            ok=new['geom'][0]['diameter']<=max(10.,old['geom'][0]['diameter'])+1e-8
            ok&=all(n['ball']<=max(.003,o['ball'])+.003 and n['hinge_p95']<=max(1.,o['hinge_p95'])*1.10 and n['hinge_peak']<=max(1.,o['hinge_peak'])*1.10 for o,n in zip(old['geom'],new['geom']))
            if ok and new['peak']<old['peak']-1e-8:X=Y;old=new;accepted=True;break
        history.append(dict(proposal=report,accepted=accepted,trials=trials))
        if not accepted:break
    for j in range(2):
        np.savez_compressed(out/f'original-physical-parent-disk-{j}.npz',world=X[j],seed=ref[j],faces=tri[j],gradient=grad[j],fixed=fix[j],l=l,top_planar=top[j][0],top_faces=top[j][1],parameter_integer=top[j][2])
    np.savez_compressed(out/'all-common-positive-area-overlap-face-pairs.npz',pair=pairs)
    result=dict(physical_vertices=[len(x) for x in X],physical_faces=[len(a) for a in tri],overlaps=len(pairs),planar_core_bbox=[[t[0].min(axis=0).tolist(),t[0].max(axis=0).tolist()] for t in top],planar_core_area=[float(sum(abs(p.orient(*t[0][f])) for f in t[1])/2) for t in top],initial=initial,final=old,history=history,seconds=time.perf_counter()-t)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print('INDEPENDENT_PHYSICAL_DISKS',json.dumps({k:v for k,v in result.items() if k!='history'}),'ACCEPTED',sum(h['accepted'] for h in history),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))

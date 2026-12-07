"""Jointly change the two actual physical cap interiors using their registered harmonic, area and geometric loads."""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh,spsolve
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.linalg import eigh
from scipy.optimize import linprog
from flint import ctx
import r940_compare_the_two_whole_physical_cap_disks_using_actual_scanline_steiner_points_even_in_the_terminal_thin_core as cap
import r940_enclose_the_registration_independent_full_cap_areas_and_two_sided_physical_disk_boundary_energies_on_both_actual_whole_cap_meshes as dn
def physical(X,T,mark):
    F=[dn.solve_disk(x,t,mark) for x,t in zip(X,T)];grad=[];ratio=[];a=[];area_grad=[]
    for j in [0,1]:
        ar,_,_=dn.table(X[j],T[j]);a.append(float(ar.sum()));area_grad.append(dn.area_vertices(X[j],T[j])/a[-1])
    for j in [0,1]:
        h=1-j;v,vec=eigh(F[j][1],F[h][0]);q=vec[:,-1];den=q@F[h][0]@q;num=q@F[j][1]@q
        d=[None,None];d[j]=-dn.load_vertices(X[j],T[j],F[j][3]@q)/num;d[h]=-dn.load_vertices(X[h],T[h],F[h][2]@q)/den
        grad.append(d);ratio.append(float(num/den))
    return ratio,a,grad,area_grad
def direction(X,T,fixed,forces):
    ar,gr,N=dn.table(X,T);n=len(X);K=dn.stiffness(X,T).tocsr()
    M=np.zeros(n);np.add.at(M,T.ravel(),np.repeat(ar/3,3));vn=np.zeros_like(X)
    np.add.at(vn,T.ravel(),np.repeat(ar[:,None]*N,3,axis=0));vn/=np.maximum(np.linalg.norm(vn,axis=1),1e-12)[:,None]
    fr=np.setdiff1d(np.arange(n),fixed);D=sparse.diags(M[fr]);Ki=K[fr][:,fr]
    ew,vec=eigsh(Ki,M=D,k=13,sigma=0,which='LM',v0=np.cos(fr+.3))
    ans=[]
    def add(v):
        vv=np.zeros_like(X);vv[fr]=v;s=np.linalg.norm(vv,axis=1).max()
        if s>1e-12:ans.append(vv/s)
    for j in range(13):
        a=vec[:,j]
        add(a[:,None]*vn[fr]);add(a[:,None]*np.array([0,1,0])[None,:])
        if j<7:
            for axis in [0,2]:add(a[:,None]*np.eye(3)[axis])
    for F in forces:
        for d in [.1,.45,1.25]:
            mat=(D+d*d*Ki).tocsc();v=spsolve(mat,F[fr]);add(v)
            add(spsolve(mat,np.sum(F[fr]*vn[fr],axis=1))[:,None]*vn[fr])
    return np.array(ans)
def tangent_fields(x,t,g,dirs):
    f=cap.p.frames(x,t,g);df=np.einsum('fvi,dfvk->dfik',g,dirs[:,t,:],optimize=True);return f,df
def geometry_rows(Y,T,H,dirs,r0=1.):
    sign=np.array([1.,-1.,1.]);E,F,A,N,C=cap.p.geom(Y,T);D=len(dirs)
    dE=dirs[:,T[:,1]]-dirs[:,T[:,0]];dF=dirs[:,T[:,2]]-dirs[:,T[:,0]]
    dC=dirs[:,T].mean(axis=2);dd=np.cross(dE,F)+np.cross(E,dF);dA=np.einsum('dfj,fj->df',dd,N)
    dN=(dd-dA[:,:,None]*N)/A[None,:,None]
    ed={}
    for fi,t in enumerate(T):
        for a,b in zip(t,np.roll(t,-1)):ed.setdefault(tuple(sorted((a,b))),[]).append(fi)
    e=np.array([[a,b,*f] for (a,b),f in ed.items() if len(f)==2]);a,b,i,j=e.T
    diff=Y[a]-Y[b];len0=np.linalg.norm(diff,axis=1);du=(A[i]+A[j])/(3*len0)
    h=N[i]-N[j];nn=np.linalg.norm(h,axis=1);hinge=nn/du
    dlen=np.einsum('dej,ej->de',dirs[:,a]-dirs[:,b],diff)/len0
    dh=(np.einsum('dej,ej->de',dN[:,i]-dN[:,j],h)/np.maximum(nn,1e-12))/du-hinge*((dA[:,i]+dA[:,j])/(A[i]+A[j])-dlen/len0)
    cons=[];limits=[];hgate=max(1.,float(hinge.max()))+.012
    use=hinge>min(hgate-.22,2.);cons.append(dh[:,use].T);limits.append(hgate-hinge[use])
    CC=np.vstack((Y,Y*sign,H,H*sign));tree=cKDTree(CC);n=len(Y)
    def target(ids):
        out=np.zeros((D,len(ids),3));ok=ids<2*n
        out[:,ok]=dirs[:,ids[ok]%n]*np.where((ids[ok]>=n)[:,None],sign,1)
        return out
    balls=[];bs=[]
    for side in [-1.,1.]:
        O=C+side*N;near=tree.query_ball_point(O,r0+.018);cnt=np.fromiter((len(q) for q in near),int)
        f=np.repeat(np.arange(len(T)),cnt)
        if not len(f):continue
        v=np.concatenate([np.asarray(q,int) for q in near if q]);sel=np.linalg.norm(CC[v]-C[f],axis=1)>.8
        f,v=f[sel],v[sel]
        if not len(f):continue
        delta=CC[v]-O[f];dist=np.linalg.norm(delta,axis=1);order=np.lexsort((dist,f))
        f,v,delta,dist=f[order],v[order],delta[order],dist[order];ok=np.r_[True,np.diff(f)!=0]
        f,v,delta,dist=f[ok],v[ok],delta[ok],dist[ok]
        dv=target(v)-dC[:,f]-side*dN[:,f];balls.append((-np.einsum('dij,ij->di',dv,delta)/dist).T);bs.append(r0-dist)
    if bs:
        b=np.concatenate(bs);maxb=max(.001,b.max());cons.append(np.vstack(balls));limits.append(maxb+.00045-b)
    hh=ConvexHull(CC).vertices;dist=distance.cdist(CC[hh],CC[hh]);mx=dist.max()
    i,j=np.where(np.triu(dist>mx-.12,1));a,b=hh[i],hh[j];nrm=(CC[a]-CC[b])/dist[i,j][:,None]
    diameter=(np.einsum('dij,ij->di',target(a)-target(b),nrm).T,max(10.,mx)+1e-7-dist[i,j])
    return cons,limits,diameter
def run_model(X,T,G,P,fix,hard,mark):
    ratios,areas,stress,da=physical(X,T,mark);obs=cap.audit(X,T,G,P,hard)
    B=[direction(X[j],T[j],fix[j],[a[j] for a in stress]+[da[j]]) for j in [0,1]]
    k0=len(B[0]);nv=sum(map(len,B));A=[];b=[]
    def add(M,v,tcol=0):A.append(np.column_stack((M,np.full(len(M),tcol))));b.append(np.asarray(v).ravel())
    def both(q):return np.r_[np.einsum('dij,ij->d',B[0],q[0]),np.einsum('dij,ij->d',B[1],q[1])]
    for i in [0,1]:add(both(stress[i])[None,:],[-np.log(ratios[i])],-1)
    ar=np.log(areas[0]/areas[1]);dr=both([da[0],-da[1]])
    for sign in [-1.,1.]:add((sign*dr)[None,:],[abs(ar)+.0005-sign*ar])
    # Compare the complete two-state metric at all material overlaps, using the true eigenvector derivative.
    f=[];df=[];Q=[]
    for j in [0,1]:
        ft,dt=tangent_fields(X[j],T[j],G[j],B[j]);f.append(ft[P[:,j]]);df.append(dt[:,P[:,j]])
    M=(cap.p.fundamental(f[0])+cap.p.fundamental(f[1]))/2;L=np.linalg.cholesky(M)
    Z=[np.linalg.solve(L,h) for h in f];ew,V=np.linalg.eigh((cap.p.fundamental(Z[1])-cap.p.fundamental(Z[0]))/2)
    for eig in [0,1]:
        val=ew[:,eig];v=V[:,:,eig];cv=np.linalg.solve(L.transpose(0,2,1),v[:,:,None])[:,:,0];part=[]
        for j in [0,1]:
            actual=np.einsum('fi,fij->fj',cv,f[j]);var=np.einsum('fi,dfij->dfj',cv,df[j])
            part.append((2*j-1-val)[None,:]*np.einsum('dfj,fj->df',var,actual))
        mat=np.hstack([u.T for u in part]);peak=obs['peak']
        for sign in [-1.,1.]:
            ids=sign*val>peak-.08;add(sign*mat[ids],peak+.0003-sign*val[ids])
    for j in [0,1]:
        mats,bs,diam=geometry_rows(X[j],T[j],hard[j],B[j]);c=len(B[j]);off=k0 if j else 0
        if j==0:mats.append(diam[0]);bs.append(diam[1])
        for v,y in zip(mats,bs):
            q=np.zeros((len(v),nv));q[:,off:off+c]=v;add(q,y)
        # Smooth collective displacement constraint, measured on every physical vertex.
        J=B[j].transpose(1,2,0).reshape(-1,c);full=np.zeros((len(J),nv));full[:,off:off+c]=J
        add(full,np.full(len(J),.15));add(-full,np.full(len(J),.15))
    AA=np.vstack(A);bb=np.concatenate(b);sol=linprog(np.r_[np.zeros(nv),1.],A_ub=AA,b_ub=bb,bounds=[(-.095,.095)]*nv+[(None,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    d=[np.einsum('d,dij->ij',sol.x[:k0],B[0]),np.einsum('d,dij->ij',sol.x[k0:-1],B[1])]
    return d,obs,ratios,areas,dict(directions=nv,rows=len(AA),predicted_max_log=float(sol.fun),objective_before=float(np.log(max(ratios))))
def main(src,out):
    start=time.perf_counter();ctx.prec=144;z=[np.load(src/f'whole-cap-free-domain-material-and-world-{j}.npz') for j in range(2)]
    X=[q['world'] for q in z];T=[q['tri'] for q in z];gr=[q['gradient'] for q in z];fix=[q['fixed'] for q in z]
    hard=[np.load(src/f'full-retained-annulus-{j}.npz')['W'][0] for j in range(2)];P=np.load(src/'all-positive-area-whole-disk-overlaps.npz')['pairs']
    mark=np.load(src/'physical-disk-stress-and-energy-0.npz')['outer_values'];initial=[q.copy() for q in X];ledger=[]
    for step in range(5):
        d,ob,rr,aa,model=run_model(X,T,gr,P,fix,hard,mark);accepted=False;trials=[]
        for t in [1.,.55,.3,.15,.075,.0375,.01875]:
            y=[x+t*v for x,v in zip(X,d)];r=cap.audit(y,T,gr,P,hard);R,A,_,_=physical(y,T,mark)
            trials.append(dict(fraction=t,energy_ratios=R,areas=A,geometry=r['geom'],metric=r['peak']))
            ok=r['geom'][0]['diameter']<=max(10.,ob['geom'][0]['diameter'])+1e-8 and r['peak']<ob['peak']+.0006
            ok&=abs(np.log(A[0]/A[1]))<=abs(np.log(aa[0]/aa[1]))+.0008
            ok&=all(v['ball']<=max(.001,u['ball'])+.0015 and v['hinge_peak']<=max(1.,u['hinge_peak'])*1.025+.008 for u,v in zip(ob['geom'],r['geom']))
            if ok and max(R)<max(rr)-1e-6:X=y;accepted=True;break
        ledger.append(dict(model=model,accepted=accepted,trials=trials))
        if not accepted:break
    report,loads,F,vec=dn.bound(X,T,None,mark);last=cap.audit(X,T,gr,P,hard)
    for j in range(2):np.savez_compressed(out/f'joint-physical-invariant-corrected-cap-{j}.npz',world=X[j],seed=initial[j],tri=T[j],gradient=gr[j],fixed=fix[j],
                  l=z[j]['l'],area_gradient=dn.area_vertices(X[j],T[j]),energy_gradient0=loads[0][j],energy_gradient1=loads[1][j],U=F[j][0],L=F[j][1],potential=F[j][2],stream=F[j][3])
    outrec=dict(directed=report,full_metric=last,attempts=ledger,seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(outrec,indent=2)+'\n');print('PHYSICAL_CAP_FORCES',json.dumps(dict(directed=report,full_metric=last,accepted=sum(x['accepted'] for x in ledger),seconds=outrec['seconds'])),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))

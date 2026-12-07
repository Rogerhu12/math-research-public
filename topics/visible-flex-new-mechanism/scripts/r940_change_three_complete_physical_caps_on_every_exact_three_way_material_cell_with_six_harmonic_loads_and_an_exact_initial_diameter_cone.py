"""Three physical full cap disks with one true triple overlay and an exact initial diameter cone."""
import sys,json,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from scipy.spatial import ConvexHull,distance
from scipy.linalg import eigh
import clarabel
from flint import ctx
import r940_continue_the_two_accepted_actual_physical_cap_interiors_and_build_the_entire_intermediate_cap_with_all_six_signed_energy_comparisons as three
old=three.old;dn=three.dn;cap=three.cap
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def cut(poly,tr):
    for a,b in zip(tr,tr[1:]+tr[:1]):
        if not poly:return []
        out=[];u=poly[-1];du=cross(a,b,u)
        for v in poly:
            dv=cross(a,b,v)
            if (du<0 and dv>0) or (du>0 and dv<0):
                frac=Q(du,du-dv);out.append((u[0]+frac*(v[0]-u[0]),u[1]+frac*(v[1]-u[1])))
            if dv>=0:out.append(v)
            u=v;du=dv
        poly=out
    return poly
def area(poly):return sum((det(a,b) for a,b in zip(poly,poly[1:]+poly[:1])),Q(0))
def triple(T,k,U,P02,P01,P21):
    region=[]
    for tr,uv in zip(T,U):
        verts=[tuple(map(int,v)) for v in uv];r=[]
        for t in tr[2*k:]-k:
            c=[verts[i] for i in t];r.append(c if area(c)>0 else c[::-1])
        region.append(r)
    left={};right={}
    for a,b in P01:
        if a>=2*k:left.setdefault(int(a)-2*k,set()).add(int(b)-2*k)
    for a,b in P21:
        if a>=2*k:right.setdefault(int(a)-2*k,set()).add(int(b)-2*k)
    trp=[(i,i,i) for i in range(2*k)];sums=[[Q(0) for v in r] for r in region]
    for a,c in P02:
        if a<2*k:continue
        a=int(a)-2*k;c=int(c)-2*k;poly=cut(region[0][a],region[2][c])
        assert area(poly)>0
        for b in left[a]&right[c]:
            ar=area(cut(poly,region[1][b]))
            if ar<=0:continue
            trp.append((a+2*k,b+2*k,c+2*k))
            for i,j in enumerate((a,b,c)):sums[i][j]+=ar
    for r,q in zip(region,sums):assert all(area(v)==t for v,t in zip(r,q))
    return np.array(trp,int)
def three_obs(X,T,G,trp):
    F=cap.frames(X,T,G,trp);GG=np.array([cap.p.fundamental(v) for v in F])
    best=np.full(len(trp),1e9);low=np.zeros(len(trp));which=np.zeros(len(trp),int)
    weights=[(1,1,1),(1,1,0),(0,1,1),(1,0,1),(2,1,1),(1,2,1),(1,1,2)]
    for idx,w in enumerate(weights):
        M=np.einsum('n,nfij->fij',np.array(w)/sum(w),GG);L=np.linalg.cholesky(M)
        val=np.array([np.linalg.eigvalsh(cap.p.fundamental(np.linalg.solve(L,f))) for f in F])
        x=val[:,:,0].min(axis=0);z=val[:,:,1].max(axis=0);ev=(z-x)/(z+x);use=ev<best;best[use]=ev[use];which[use]=idx
        if idx in (1,2,3):
            i,j=[k for k,v in enumerate(w) if v];x=val[[i,j],:,0].min(axis=0);z=val[[i,j],:,1].max(axis=0);low=np.maximum(low,(z-x)/(z+x))
    q=int(best.argmax());return dict(upper=float(best[q]),pair_lower=float(low.max()),p95_upper=float(np.quantile(best,.95)),mean_upper=float(best.mean()),worst=trp[q].tolist(),choice=int(which[q]))
def intrinsic(X,T,H):
    F=[dn.solve_disk(x,t,H) for x,t in zip(X,T)];ex=[];A=[];ag=[]
    for x,t in zip(X,T):
        ar=dn.table(x,t)[0].sum();A.append(float(ar));ag.append(dn.area_vertices(x,t)/ar)
    for i in range(3):
        for j in range(3):
            if i==j:continue
            ei,vec=eigh(F[i][1],F[j][0]);v=vec[:,-1];num=v@F[i][1]@v;den=v@F[j][0]@v
            ex.append((i,j,float(num/den),-dn.load_vertices(X[i],T[i],F[i][3]@v)/num,-dn.load_vertices(X[j],T[j],F[j][2]@v)/den))
    return A,ag,ex,F
def model(X,T,gr,trp,PP,fix,hard,H,entry,bnd):
    A,ag,ex,F=intrinsic(X,T,H);ss=[]
    for j in range(3):
        q=[a if i==j else b for i,k,ratio,a,b in ex if i==j or k==j]
        ss.append(old.direction(X[j],T[j],fix[j],q+[ag[j]]))
    nvar=sum(map(len,ss));off=np.r_[0,np.cumsum([len(z) for z in ss])];mats=[];rhs=[];cones=[]
    def rows(v,b,sg=0):
        if not len(b):return
        mats.append(sparse.csr_matrix(np.column_stack((v,np.full(len(b),sg)))));rhs.append(np.asarray(b));cones.append(clarabel.NonnegativeConeT(len(b)))
    def piece(j,v):
        y=np.zeros((len(v),nvar));y[:,off[j]:off[j+1]]=v;return y
    for i,j,r,a,b in ex:
        g=piece(i,np.einsum('dij,ij->d',ss[i],a)[None,:])+piece(j,np.einsum('dij,ij->d',ss[j],b)[None,:])
        rows(g,[-np.log(r)],-1)
    maxArea=np.log(max(A)/min(A));ga=[piece(j,np.einsum('dij,ij->d',s,a)[None,:]) for j,(s,a) in enumerate(zip(ss,ag))]
    for i in range(3):
        for j in range(3):
            if i!=j:rows(ga[i]-ga[j],[maxArea+.0003-np.log(A[i]/A[j])])
    for (i,j),pair in zip([(0,1),(0,2),(2,1)],PP):
        ff=[];dd=[]
        for h,sel in [(i,pair[:,0]),(j,pair[:,1])]:
            a,b=old.tangent_fields(X[h],T[h],gr[h],ss[h]);ff.append(a[sel]);dd.append(b[:,sel])
        M=sum(cap.p.fundamental(a) for a in ff)/2;L=np.linalg.cholesky(M);Z=[np.linalg.solve(L,a) for a in ff]
        ew,V=np.linalg.eigh((cap.p.fundamental(Z[1])-cap.p.fundamental(Z[0]))/2)
        for ind in [0,1]:
            u=ew[:,ind];cv=np.linalg.solve(L.transpose(0,2,1),V[:,:,ind,None])[:,:,0]
            grad=[]
            for side in [0,1]:
                act=np.einsum('fi,fij->fj',cv,ff[side]);vary=np.einsum('fi,dfij->dfj',cv,dd[side]);grad.append(((2*side-1-u)*np.einsum('dfj,fj->df',vary,act)).T)
            for sg in [-1,1]:
                use=sg*u>entry['upper']-.08
                rows(sg*(piece(i,grad[0][use])+piece(j,grad[1][use])),entry['upper']+.00025-sg*u[use])
    for j in range(3):
        mat,bs,_=old.geometry_rows(X[j],T[j],hard[j],ss[j])
        for v,b in zip(mat,bs):rows(piece(j,v),b)
        Qv=ss[j].transpose(1,2,0).reshape(-1,len(ss[j]));rows(piece(j,Qv),np.full(len(Qv),.12));rows(piece(j,-Qv),np.full(len(Qv),.12))
    rows(np.eye(nvar),np.full(nvar,.075));rows(-np.eye(nvar),np.full(nvar,.075))
    # True diameter of every included pair is bounded along every amplitude fraction by convexity of its Euclidean norm.
    n=len(X[0]);sign=np.array([1,-1,1]);cloud=np.vstack((X[0],X[0]*sign,hard[0],hard[0]*sign));h=ConvexHull(cloud).vertices
    D=distance.cdist(cloud[h],cloud[h]);ii,jj=np.where(np.triu(D>max(10.,D.max())-.14,1));ia,ib=h[ii],h[jj]
    def disp(ids):
        ok=ids<2*n;u=np.zeros((len(ids),3,len(ss[0])));u[ok]=ss[0][:,ids[ok]%n].transpose(1,2,0)*np.where((ids[ok]>=n)[:,None],sign,1)[:,:,None];return u
    delta=disp(ia)-disp(ib);num=len(ia);ar=np.zeros((num,4,nvar+1));ar[:,1:,:len(ss[0])]=-delta
    bb=np.column_stack((np.full(num,10.),cloud[ia]-cloud[ib]))
    mats.append(sparse.csr_matrix(ar.reshape(num*4,nvar+1)));rhs.append(bb.ravel());cones.extend([clarabel.SecondOrderConeT(4)]*num)
    M=sparse.vstack(mats,format='csc');b=np.concatenate(rhs);obj=np.r_[np.zeros(nvar),1.]
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=130;st.max_threads=1;st.time_limit=60.;sol=clarabel.DefaultSolver(sparse.csc_matrix((nvar+1,nvar+1)),obj,M,b,cones,st).solve()
    z=np.asarray(sol.x);d=[np.einsum('d,dij->ij',z[off[i]:off[i+1]],v) for i,v in enumerate(ss)]
    return d,A,[q[2] for q in ex],dict(status=str(sol.status),predicted_epigraph=float(z[-1]),rows=M.shape[0],directions=nvar,exact_diameter_cones=num)
def main(src,out):
    start=time.perf_counter();ctx.prec=144
    z=[np.load(src/f'three-physical-caps-{j}.npz') for j in range(3)];oldz=[np.load(src/f'whole-cap-free-domain-material-and-world-{j}.npz') for j in range(2)]
    X=[q['world'] for q in z];T=[q['faces'] for q in z];G=[q['gradient'] for q in z];l=z[0]['l'];k=len(l);fix=[np.arange(2*k)]*3;H=z[0]['trace']
    previous=[np.load(src/f'full-retained-annulus-{j}.npz') for j in [0,9,18]]
    assert all(abs(float(d['lam'])-target)<1e-14 for d,target in zip(previous,[1,.51,.02]) if 'lam' in d.files)
    hard=[d['W'][0] for d in previous]
    ep=np.load(src/'all-positive-area-whole-disk-overlaps.npz')['pairs'];m=np.load(src/'two-true-middle-material-overlays.npz')
    U=[oldz[0]['parameter_after_true_collar'],m['mid_parameter'],oldz[1]['parameter_after_true_collar']]
    scales=[int(oldz[0]['integer_scale']),int(m['scale']),int(oldz[1]['integer_scale'])];sc=max(scales);U=[a*(sc//h) for a,h in zip(U,scales)]
    assert np.array_equal(U[0][:k],U[1][:k]) and np.array_equal(U[1][:k],U[2][:k])
    P=[m['initial'],ep,m['terminal']];trip=triple(T,k,U,ep,P[0],P[2]);entry=three_obs(X,T,G,trip);orig=entry
    initialgeo=[cap.geometry(x,t,h) for x,t,h in zip(X,T,hard)];geo=initialgeo;ledger=[]
    for it in range(18):
        d,A,r,rep=model(X,T,G,trip,P,fix,hard,H,entry,geo);mx=max(three.relative_rate(x,t,v) for x,t,v in zip(X,T,d))
        scale=min(1.,.45/max(1e-12,mx));okstep=False;trials=[]
        for h in [1.,.55,.3,.15,.075,.0375,.01875]:
            a=h*scale;Y=[x+a*v for x,v in zip(X,d)];ob=three_obs(Y,T,G,trip);ar,_,ex,_=intrinsic(Y,T,H);rr=[v[2] for v in ex];ng=[cap.geometry(x,t,v) for x,t,v in zip(Y,T,hard)]
            trials.append(dict(alpha=a,max_ratio=max(rr),areas=ar,three=ob,geometry=ng))
            ok=max(rr)<max(r)-1e-6 and ob['upper']<=entry['upper']+.00065 and ng[0]['diameter']<=10.+1e-8
            ok&=max(ar)/min(ar)<=max(A)/min(A)*1.0008
            ok&=all(y['ball']<=min(max(.001,x['ball'])+.0015,z0['ball']+.003) and y['hinge_peak']<=min(max(1.,x['hinge_peak'])*1.025+.008,z0['hinge_peak']*1.08+.02) for x,y,z0 in zip(geo,ng,initialgeo))
            if ok:X=Y;entry=ob;geo=ng;okstep=True;break
        ledger.append(dict(model=rep,entry_ratio=max(r),accepted=okstep,rate=mx,trials=trials))
        if not okstep:break
    A,ag,ex,F=intrinsic(X,T,H);sig=three.signed_table(X,T,H,F)
    for j,(x,t,gr,f) in enumerate(zip(X,T,G,F)):
        np.savez_compressed(out/f'joint-real-three-cap-{j}.npz',world=x,faces=t,gradient=gr,U=f[0],L=f[1],potential=f[2],stream=f[3],parameter_after_collar=U[j],scale=sc,l=l,trace=H)
    np.savez_compressed(out/'every-positive-area-three-body-material-cell.npz',triple=trip,initial_middle=P[0],initial_terminal=P[1],terminal_middle=P[2])
    rec=dict(exact_triple_cells=len(trip),initial_common=orig,final_common=entry,shapes=geo,directed=sig,accepted=sum(e['accepted'] for e in ledger),seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');(out/'real-three-cap-trials.json').write_text(json.dumps(ledger)+'\n');print('ACTUAL_THREE_COUPLED',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))

"""Test four true marked directions by the harmonic period forms of a branched double cover."""
import json,sys,itertools
from pathlib import Path
from collections import deque
import numpy as np
from scipy.spatial import ConvexHull
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,breadth_first_order,dijkstra
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
from r940_move_the_complete_opened_rolling_sphere_using_its_closed_laplace_spectrum_and_two_physical_moments import sphere,unit,raw_hull,radial,read_extra,bump,Price,Boundary,normal_bank,bank_material,ClosedCarrier,load_single


def sparse(i,j,w,n):
    return coo_matrix((w,(i,j)),shape=(n,n)).tocsr()


def edges(f,pair=None):
    n=int(f.max())+1;ee=f[:,[0,1,1,2,2,0]].reshape(-1,2)
    code=np.min(ee,axis=1)*n+np.max(ee,axis=1)
    if pair is None:
        order=np.argsort(code);lo,hi=order[::2],order[1::2]
    else:
        lo,hi=pair;order=np.argsort(code[lo]);lo,hi=lo[order],hi[order]
    assert np.array_equal(ee[lo],ee[hi,::-1])
    ranks=np.empty(len(ee),int);ranks[lo]=ranks[hi]=np.arange(len(lo))
    return ee,lo,hi,ranks,np.sort(ee[lo],axis=1)


def sym_graph(ed,weight,n):
    i,j=ed.T
    return sparse(np.r_[i,j],np.r_[j,i],np.r_[weight,weight],n)


class SphereMesh:
    def __init__(self,x,u,marks):
        self.x=x;self.u=u;self.marks=marks;f=ConvexHull(u).simplices.copy()
        n=np.cross(u[f[:,1]]-u[f[:,0]],u[f[:,2]]-u[f[:,0]])
        flip=np.einsum('ij,ij->i',n,u[f[:,0]])<0;f[flip]=f[flip][:,[0,2,1]]
        self.f=f;self.ee,self.a,self.b,self.ranks,ed=edges(f);self.ed=ed
        w=np.linalg.norm(x[ed[:,0]]-x[ed[:,1]],axis=1);self.graph=sym_graph(ed,w,len(x))
        self.ids={(int(i),int(j)):k for k,(i,j) in enumerate(ed)}

    def path(self,i,j,blocked):
        w=self.graph.copy();rw,col=w.nonzero();bad=np.isin(rw,blocked)|np.isin(col,blocked)
        w.data[bad]=np.inf
        dist,previous=dijkstra(w,indices=int(i),return_predecessors=True);assert np.isfinite(dist[j])
        zz=[int(j)]
        while zz[-1]!=i:zz.append(int(previous[zz[-1]]))
        return zz[::-1]

    def cover(self,idx):
        a,b,c,d=self.marks[list(idx)];p=self.path(a,b,[c,d]);q=self.path(c,d,p);cuts=np.zeros(len(self.ed),int)
        for path in (p,q):
            for i,j in zip(path,path[1:]):cuts[self.ids[min(i,j),max(i,j)]]=1
        F=len(self.f);n=3*F;left=self.a;right=self.b
        nxt=lambda ix:(ix//3)*3+(ix%3+1)%3
        I=[];J=[]
        for sheet in (0,1):
            s1=n*sheet;s2=n*(sheet^cuts)
            I.extend((s1+left,s1+nxt(left)));J.extend((s2+nxt(right),s2+right))
        i=np.concatenate(I);j=np.concatenate(J)
        cnt,lab=connected_components(sparse(i,j,np.ones(len(i),np.int8),2*n),directed=False)
        assert cnt==len(self.x)*2-4
        f=lab.reshape(2*F,3);copy=np.zeros(cnt,int);copy[lab]=np.tile(self.f.ravel(),2)
        assert np.array_equal(copy[f],np.tile(self.f,(2,1)))
        # Two branch vertices can be adjacent, producing two distinct edges with identical ends.
        lo=np.concatenate([n*sheet+left for sheet in (0,1)])
        hi=np.concatenate([n*(sheet^cuts)+right for sheet in (0,1)])
        return f,copy,(lo,hi)


def closed_periods(x,f,copy,pair,need_jac=False,save=None):
    n=len(x);F=len(f);ee,left,right,rank,ed=edges(f,pair);E=len(ed);assert n-E+F==0
    primal=sym_graph(ed,np.ones(E,np.int8),n)
    order,parent=breadth_first_order(primal,0,directed=False,return_predecessors=True);assert len(order)==n
    codes=(ed[:,0]*n+ed[:,1]);kids=order[1:];pars=parent[kids];T=np.zeros(E,bool)
    T[np.searchsorted(codes,np.minimum(kids,pars)*n+np.maximum(kids,pars))]=True
    ea,eb=left//3,right//3;used=np.flatnonzero(~T)
    dual=sym_graph(np.stack((ea[used],eb[used]),axis=1),used+1,F)
    order,pre=breadth_first_order(dual,0,directed=False,return_predecessors=True);assert len(order)==F
    ix=order[1:];de=np.min(np.c_[ea[used],eb[used]],axis=1)*F+np.max(np.c_[ea[used],eb[used]],axis=1)
    index=np.argsort(de);key=np.minimum(ix,pre[ix])*F+np.maximum(ix,pre[ix]);j0=used[index[np.searchsorted(de[index],key)]]
    rem=np.ones(E,bool);rem[T]=False;rem[j0]=False;free=np.flatnonzero(rem);assert len(free)==2
    av=np.zeros((E,2));av[free]=np.eye(2)
    orient=np.sign(ee[:,1]-ee[:,0]);az=orient[left];balance=np.zeros((F,2))
    for k in free:
        balance[ea[k]]+=az[k]*av[k];balance[eb[k]]-=az[k]*av[k]
    for cur,e in zip(ix[::-1],j0[::-1]):
        ff=balance[cur];sg=az[e] if ea[e]==cur else -az[e]
        av[e]=-sg*ff;balance[pre[cur]]+=ff
    form=(av[rank]*orient[:,None]).reshape(F,3,2)
    assert np.max(abs(form.sum(axis=1)))==0
    loc=np.stack((np.zeros_like(form[:,0]),form[:,0],-form[:,2]),axis=1)
    a,b,c=x[f].transpose(1,0,2);z=np.cross(b-a,c-a);rr=np.linalg.norm(z,axis=1);A=rr/2;N=z/rr[:,None]
    grad=np.stack((np.cross(N,c-b),np.cross(N,a-c),np.cross(N,b-a)),axis=1)/rr[:,None,None]
    kt=A[:,None,None]*(grad@grad.transpose(0,2,1))
    rows=np.broadcast_to(f[:,:,None],(F,3,3)).ravel();cols=np.broadcast_to(f[:,None,:],(F,3,3)).ravel()
    K=sparse(rows,cols,kt.ravel(),n);rhs=np.zeros((n,2))
    np.add.at(rhs,f.ravel(),-(kt@loc).reshape(-1,2));Y=np.zeros_like(rhs)
    Y[1:]=splu(K[1:,1:].tocsc()).solve(rhs[1:]);v=np.einsum('fij,fik->fjk',loc+Y[f],grad)
    if save is not None:
        dest,mesh,marks=save
        np.savez_compressed(dest,spherical_vertices=mesh.u,sphere_faces=mesh.f,sphere_positions=mesh.x,
                            covered_faces=f,covered_to_sphere_vertices=copy,integer_face_primitive=loc.astype(np.int16),
                            dyadic_vertex_potential=Y,ordered_mark_vertices=mesh.marks[list(marks)])
    mat=np.einsum('f,fak,fbk->ab',A,v,v)
    if not need_jac:return mat,None
    out=np.zeros((2,2,max(copy)+1,3))
    for i in range(2):
        for j in range(i,2):
            g0,g1=v[:,i],v[:,j];dot=(g0*g1).sum(axis=1)
            for k in range(3):
                dz=grad[:,k];g=A[:,None]*(dot[:,None]*dz-(dz*g0).sum(axis=1)[:,None]*g1-(dz*g1).sum(axis=1)[:,None]*g0)
                np.add.at(out[i,j],copy[f[:,k]],g)
            if i!=j:out[j,i]=out[i,j]
    return mat,out


def reduce_lattice(H):
    M=np.eye(2,dtype=int)
    for _ in range(100):
        B=M.T@H@M
        if B[1,1]<B[0,0]-1e-12:M=M[:,::-1];continue
        k=int(np.rint(B[0,1]/B[0,0]))
        if k==0:return M,B
        M[:,1]-=k*M[:,0]
    raise ArithmeticError('lattice reduction did not terminate')


def gap(H0,H1):
    U,A=reduce_lattice(H0/np.sqrt(np.linalg.det(H0)));V,B=reduce_lattice(H1/np.sqrt(np.linalg.det(H1)))
    lo=np.linalg.eigvalsh(B).min()
    best=float(eigh(B,A,eigvals_only=True)[-1])+1e-10;bounds=np.ceil(np.sqrt(best*np.diag(A)/lo)).astype(int)
    banks=[]
    for k in (0,1):
        n=int(bounds[k]);z=np.array(list(itertools.product(range(-n,n+1),repeat=2)),int)
        banks.append(z[(np.einsum('ni,ij,nj->n',z,B,z)<=best*A[k,k]+1e-9)&np.any(z!=0,axis=1)])
    winner=np.eye(2,dtype=int)
    for v in banks[0]:
        for w in banks[1]:
            if abs(v[0]*w[1]-v[1]*w[0])!=1:continue
            M=np.column_stack((v,w));x=eigh(M.T@B@M,A,eigvals_only=True)[-1]
            if x<best:best=x;winner=M
    eq=V@winner@np.rint(np.linalg.inv(U)).astype(int)
    return np.log(best),eq


def make_mesh(B,q,base,pa,small,large,phase,nd,lev):
    u=sphere(lev)[0];marks=unit(base['p'][-10:]);u=u[np.max(u@marks.T,axis=1)<1-1e-10]
    mid=np.arange(len(u),len(u)+len(marks));u=np.vstack((u,marks))
    s=float(base['scale']);R=float(base['parallel']);h,y=q['axes'][phase]
    P=Price(B,q['poly'],unit(normal_bank(nd).astype(float)),.86*(1-phase/2),3.77)
    raw=raw_hull(B,P,h,y);rho,_=radial(u,B.C3,s,R,*raw);rho+=read_extra(pa,phase,u)
    if phase:
        for part,amp in [(small,float(large['former_fraction'])),(large,1.)]:
            for c,r,w in zip(part['centers'],part['radii'],part['coeff']):
                if w:rho+=w*amp*bump(u,c,r)
    x=s*B.C3+u*rho[:,None];x[mid]=base['X'][-10:]
    return SphereMesh(x,u,mid)


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    raw,sp,prev=map(Path,sys.argv[6:9]);rr=sorted(raw.rglob('phase-*-complete-material-rays.npz'));pa=sorted(raw.rglob('physical-nonconvex-*.npz'));sc=sorted(sp.rglob('physical-spectral-step-*.npz'));st=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));assert len(rr)==len(pa)==3 and len(sc)==len(st)==2
    curve=q['curve'];orig=np.array(Boundary(ws[pg['waist']],pg).waist['k']);pg['zero_based_curvature_changes']={str(i):float(v*curve[0]) for i,v in enumerate(orig)}
    pg.update(r=.955,rolling_background=dict(left=[curve[1]]*2,right=[curve[2]]*2,corner=[.00008,.00008]));B=ClosedCarrier(ws[pg['waist']],pg,0.);q['poly']=bank_material(geo)[0]
    picks=list(itertools.combinations(range(10),4));allrows=[]
    resume=next(Path(sys.argv[9]).rglob('three-phase-four-point-branched-energies.json')) if len(sys.argv)>9 else None
    if resume:
        allrows=json.loads(resume.read_text());assert len(allrows)==len(q['cover_meshes']);rows=allrows[-1]
    for stage,(nd,lev) in enumerate(q['cover_meshes']):
        if resume and stage!=len(q['cover_meshes'])-1:continue
        mesh=[make_mesh(B,q,np.load(rr[j]),pa,np.load(sc[j-1]) if j else None,np.load(st[j-1]) if j else None,j,nd,lev) for j in range(3)]
        if resume:break
        rows=[]
        for idx in picks:
            mats=[]
            for v in mesh:
                f,cp,pair=v.cover(idx);H,_=closed_periods(v.x[cp],f,cp,pair);mats.append(H)
            gaps=[gap(mats[0],h)[0] for h in mats[1:]];rows.append(dict(marks=idx,logK=gaps,dets=[float(np.linalg.det(h)) for h in mats],H=np.array(mats).tolist()))
        ranked=sorted(rows,key=lambda a:max(a['logK']),reverse=True);print('TRUE FOUR-MARK LATTICES',stage,'sets',len(rows),'worst',json.dumps(ranked[0]),flush=True)
        allrows.append(rows);(out/'three-phase-four-point-branched-energies.json').write_text(json.dumps(allrows))
        if stage==0:
            picks=list(dict.fromkeys([v['marks'] for v in ranked[:q['keep']]]+[max(rows,key=lambda v:v['logK'][j])['marks'] for j in (0,1)]))
    w=max(rows,key=lambda v:v['logK'][1]);idx=w['marks'];v=mesh[2];f,cp,pair=v.cover(idx)
    H,J=closed_periods(v.x[cp],f,cp,pair,True,(out/'terminal-integral-period-pair-and-dyadic-potentials.npz',v,idx))
    v0=mesh[0];f0,cp0,p0=v0.cover(idx);Ht,_=closed_periods(v0.x[cp0],f0,cp0,p0,False,(out/'initial-integral-period-pair-and-dyadic-potentials.npz',v0,idx))
    assert np.max(abs(Ht-np.array(w['H'][0])))<1e-8;ld,M=gap(Ht,H)
    print('BOTH PRIMAL PERIOD BUDGETS',idx,'log ratio',ld,'potential margin after both trial determinants',ld-np.log(np.linalg.det(Ht)*np.linalg.det(H))/2,flush=True)
    k,wvec=eigh(M.T@H@M,Ht);z=M@wvec[:,-1];jac=np.einsum('a,abij,b->ij',z,J,z)/(z@H@z)-.5*np.einsum('ab,abij->ij',np.linalg.inv(H),J)
    # A true finite physical direction away from all ten protected positions.
    g=np.einsum('ij,ij->i',v.u,jac);protect=v.u[v.marks];s0=np.load(st[-1]);protect=np.vstack((protect,s0['width_dirs'],np.load(pa[-1])['center']))
    bank=sphere(2)[0];d=[];cap=[]
    for c in bank:
        r=min(.8,.78*np.arccos(np.clip(protect@c,-1,1)).min())
        if r<.25:continue
        b=bump(v.u,c,r);d.append(g@b);cap.append((c,r,b))
    n=int(np.argmax(np.abs(d)));c,r,b=cap[n];b=-np.sign(d[n])*b;pred=-abs(d[n]);hist=[]
    for a in (-.0001,.0001,.015,.03):
        h,_=closed_periods((v.x+a*b[:,None]*v.u)[cp],f,cp,pair);val=gap(Ht,h)[0];hist.append((a,val))
    print('WHOLE BRANCHED SHAPE DERIVATIVE',idx,'prediction',pred,'centered',(hist[1][1]-hist[0][1])/.0002,'actual trials',hist,flush=True)
    np.savez_compressed(out/'four-point-physical-gradient-and-real-finite-step.npz',marks=idx,gradient=jac,source_vertices=v.x,center=c,radius=r,sign=-np.sign(d[n]),trials=hist)
if __name__=='__main__':main()

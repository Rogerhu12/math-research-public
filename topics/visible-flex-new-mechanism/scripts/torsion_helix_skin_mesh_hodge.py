"""Mesh Hodge material traces on actual closed ribbon skins (unit periods)."""
import heapq
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist
import torsion_full_torus_periodic_fit as geom


def dot(a,b):
    return np.sum(a*b,axis=-1)


class Triangles:
    def __init__(self,p,f,n):
        self.p,self.f,self.n=p,f.copy(),n
        tri=p[self.f]
        raw=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        if np.median(dot(raw,np.mean(n[self.f],axis=1)))<0.:
            self.f=self.f[:,[0,2,1]]
            tri=p[self.f];raw=-raw
        self.double=np.linalg.norm(raw,axis=1)
        if min(self.double)<=0.:
            raise ArithmeticError('Projected CGAL skin contains a zero-area material face')
        self.area=self.double/2.
        self.normal=raw/self.double[:,None]
        opp=np.roll(tri,-2,axis=1)-np.roll(tri,-1,axis=1)
        self.grad=np.cross(self.normal[:,None,:],opp)/self.double[:,None,None]
        ordered=np.stack((self.f,np.roll(self.f,-1,axis=1)),axis=2)
        self.sign=np.where(ordered[:,:,1]>ordered[:,:,0],1,-1)
        e,inv,count=np.unique(np.sort(ordered,axis=2).reshape(-1,2),axis=0,
                              return_inverse=True,return_counts=True)
        self.edges=e;self.eid=inv.reshape(-1,3)
        if np.any(count!=2) or np.any(np.bincount(inv.ravel(),weights=self.sign.ravel())!=0):
            raise ArithmeticError('The extracted indexed surface is not a closed oriented 2-manifold')
        self.euler=len(p)-len(e)+len(f)
        self.length=np.linalg.norm(p[e[:,1]]-p[e[:,0]],axis=1)
        ltri=self.length[self.eid]
        self.quality=2*np.sqrt(3)*self.double/np.sum(ltri*ltri,axis=1)
        self.tree=cKDTree(.5*(p[e[:,0]]+p[e[:,1]]))

    def stats(self):
        return dict(vertices=len(self.p),faces=len(self.f),edges=len(self.edges),euler=self.euler,
              triangle_quality_quantiles=np.quantile(self.quality,[0,.01,.5,1]),
              edge_quantiles=np.quantile(self.length,[0,.01,.5,.99,1]),area=float(self.area.sum()),
              face_normal_agreement=np.quantile(dot(self.normal,np.mean(self.n[self.f],axis=1)),[0,.01,.5]))

    def cocycle(self,core,eta,offset,nn):
        angles=2*np.pi*(np.arange(nn)+offset)/nn
        p,_,n,_,_=core.frame(angles)
        a,b=p-eta*n,p+eta*n
        strip=np.concatenate((np.stack((a,np.roll(a,-1,axis=0),np.roll(b,-1,axis=0)),axis=1),
                              np.stack((a,np.roll(b,-1,axis=0),b),axis=1)))
        be=np.zeros(len(self.edges),dtype=int)
        for q in strip:
            center=q.mean(axis=0)
            ind=np.asarray(self.tree.query_ball_point(center,np.max(np.linalg.norm(q-center,axis=1))+
                                                      self.length.max()/2+1.e-10),dtype=int)
            if len(ind)==0:
                continue
            ed=self.edges[ind]
            x0=self.p[ed[:,0]]
            v=self.p[ed[:,1]]-x0
            u,w=q[1]-q[0],q[2]-q[0]
            pv=np.cross(v,w)
            det=pv@u
            use=abs(det)>1.e-16
            denom=np.where(use,det,1.)
            s=x0-q[0]
            uu=dot(s,pv)/denom
            cross=np.cross(s,u)
            vv=dot(v,cross)/denom
            l=cross@w/denom
            hit=use&(uu>=0)&(vv>=0)&(uu+vv<1)&(l>0)&(l<1)
            be[ind[hit]]+=np.where(det[hit]<0,1,-1)
        face=np.sum(self.sign*be[self.eid],axis=1)
        return be, int(np.max(abs(face))),int(np.count_nonzero(face))

    def core_cycle(self,be,core):
        angle=2*np.pi*(np.arange(32)+.177)/32
        y=core.frame(angle)[0]
        err,nearest=cKDTree(self.p).query(y)
        a,b=self.edges.T
        matrix=sparse.csr_matrix((np.r_[self.length,self.length],(np.r_[a,b],np.r_[b,a])),
                                shape=(len(self.p),len(self.p)))
        lookup={tuple(edge):int(v) for edge,v in zip(self.edges,be) if v}
        total=0;actual=0.;steps=0
        for i,u in enumerate(nearest):
            u=int(u);v=int(nearest[(i+1)%len(nearest)])
            dist,pred=dijkstra(matrix,indices=u,return_predecessors=True,limit=4*core.length/len(nearest))
            if not np.isfinite(dist[v]):
                return dict(completed=False,max_vertex_offset=float(err.max()))
            actual+=dist[v]
            while v!=u:
                prev=int(pred[v])
                total+=(1 if v>prev else -1)*lookup.get((min(v,prev),max(v,prev)),0)
                v=prev;steps+=1
        return dict(completed=True,period=total,length=actual,edges=steps,max_vertex_offset=err.max())


def harmonic(mesh,core,diam,nstrip):
    retry=[]
    for off,width in ((.173,.035),(.317,.045),(.459,.055),(.119,.065)):
        be,closure,bad=mesh.cocycle(core,width*diam,off,nstrip)
        retry.append(dict(offset=off,width=width*diam,max_curl=closure,invalid_faces=bad,
                           nonzero=int(np.count_nonzero(be))))
        if closure==0 and np.any(be):
            break
    else:
        raise ArithmeticError('Interior/exterior push-off cut failed its exact integer face-curl check')
    en=mesh.edges
    graph=sparse.csr_matrix((np.ones(2*len(en)),(np.r_[en[:,0],en[:,1]],np.r_[en[:,1],en[:,0]])),
                             shape=(len(mesh.p),len(mesh.p)))
    ords,parents=sparse.csgraph.breadth_first_order(graph,0,return_predecessors=True)
    if len(ords)!=len(mesh.p):
        raise ArithmeticError('Actual full mesh is disconnected')
    lookup={tuple(e):int(v) for e,v in zip(en,be) if v}
    pot=np.zeros(len(mesh.p),dtype=int)
    for j in ords[1:]:
        i=parents[j]
        pot[j]=pot[i]+(1 if j>i else -1)*lookup.get((min(i,j),max(i,j)),0)
    periods=be-(pot[en[:,1]]-pot[en[:,0]])
    gcd=int(np.gcd.reduce(abs(periods)))
    if gcd!=1:
        raise ArithmeticError('The measured core-dual cohomology class is not primitive')
    local=be[mesh.eid]*mesh.sign
    raw=local[:,0,None]*mesh.grad[:,1]-local[:,2,None]*mesh.grad[:,2]
    kw=mesh.area[:,None,None]*(mesh.grad@mesh.grad.transpose(0,2,1))
    rr=np.broadcast_to(mesh.f[:,:,None],kw.shape).ravel()
    cc=np.broadcast_to(mesh.f[:,None,:],kw.shape).ravel()
    L=sparse.coo_matrix((kw.ravel(),(rr,cc)),shape=(len(mesh.p),len(mesh.p))).tocsr()
    rhs=np.bincount(mesh.f.ravel(),weights=(-mesh.area[:,None]*dot(mesh.grad,raw[:,None,:])).ravel(),
                     minlength=len(mesh.p))
    phi=np.r_[0.,spsolve(L[1:,1:],rhs[1:])]
    residual=L@phi-rhs
    b=raw+np.einsum('ij,ijk->ik',phi[mesh.f],mesh.grad)
    lam=dot(b,b)
    edge=be+phi[en[:,1]]-phi[en[:,0]]
    dface=edge[mesh.eid]*mesh.sign
    v0=phi[mesh.f[:,0]]
    val=np.column_stack((v0,v0+dface[:,0],v0-dface[:,2]))
    stat=dict(cocycle_attempts=retry,primitive_gcd=gcd,core_cycle=mesh.core_cycle(be,core),
           harmonic_relative_residual=np.linalg.norm(residual)/max(np.linalg.norm(rhs),1.e-25),
           absolute_weak_divergence=np.max(abs(residual)),lambda_quantiles=np.quantile(lam,[0,.001,.01,.5,.99,.999,1]),
           edge_potential_span=np.max(abs(edge)),true_mesh_area=np.sum(mesh.area))
    # Lower and upper link directions switch twice at each ordinary level point.
    # Every triangle with opposite signed increments at a vertex contributes
    # one switch in the cyclic link of that vertex.
    outgoing=dface
    incoming=-np.roll(dface,1,axis=1)
    switches=np.bincount(mesh.f.ravel(),weights=(outgoing*incoming<0).ravel(),minlength=len(mesh.p))
    stat.update(nonregular_PL_vertices=int(np.sum(switches!=2)),near_zero_edge_differences=int(np.sum(abs(edge)<1.e-12)))
    return b,lam,val,edge,phi,stat


def full_leaf_spread(lam,val):
    lo=val.min(axis=1);hi=val.max(axis=1)
    events=[]
    for k,(a,b) in enumerate(zip(lo,hi)):
        span=b-a;start=a%1.
        if span>=1.:
            items=[(0.,1.)]
        elif start+span<=1.:
            items=[(start,start+span)]
        else:
            items=[(0.,start+span-1.),(start,1.)]
        for v,w in items:
            if w>v:
                events.extend(((v,1,k),(w,-1,k)))
    events.sort()
    active=np.zeros(len(lam),int)
    small=[];large=[];pos=0;worst=-1.;witness=None;resolved=-1.
    while pos<len(events):
        q=events[pos][0]
        while pos<len(events) and events[pos][0]==q:
            _,d,i=events[pos];pos+=1;active[i]+=d
            if d>0:
                heapq.heappush(small,(lam[i],i));heapq.heappush(large,(-lam[i],i))
        while small and not active[small[0][1]]:heapq.heappop(small)
        while large and not active[large[0][1]]:heapq.heappop(large)
        if pos==len(events) or not small or not large:
            continue
        ratio=-large[0][0]/max(small[0][0],1.e-30)-1.
        if events[pos][0]-q>1.e-9:
            resolved=max(resolved,ratio)
        if ratio>worst:
            worst=ratio;witness=[q,events[pos][0],int(small[0][1]),int(large[0][1])]
    return dict(all_leaf_lambda_ratio_minus_one=worst,spread_on_phase_intervals_wider_than_1e_9=resolved,
                critical_level_interval_and_faces=witness)


def contour(mesh,b,lam,val,edge,phi,level,m):
    lower=val.min(axis=1);upper=val.max(axis=1)
    starts=np.ceil(lower-level).astype(int)
    active=np.flatnonzero(level+starts<upper)
    outgoing={}
    for face in active:
        j=starts[face]
        while level+j<upper[face]:
            h=level+j;q=[]
            for k in range(3):
                v,w=val[face,k],val[face,(k+1)%3]
                if min(v,w)<=h<max(v,w):
                    t=(h-v)/(w-v)
                    a=mesh.f[face,k];d=mesh.f[face,(k+1)%3]
                    p=(1.-t)*mesh.p[a]+t*mesh.p[d]
                    e=mesh.eid[face,k];tc=t if a<d else 1.-t
                    identifier=(int(e),int(np.rint(phi[min(a,d)]+tc*edge[e]-level)))
                    q.append((identifier,p))
            if len(q)!=2:
                return None
            if np.dot(q[1][1]-q[0][1],np.cross(mesh.normal[face],b[face]))<0:
                q=q[::-1]
            key=q[0][0]
            if key in outgoing:
                return None
            physical=np.linalg.norm(q[1][1]-q[0][1])
            outgoing[key]=(q[1][0],q[0][1],physical*np.sqrt(lam[face]))
            j+=1
    if not outgoing:
        return None
    first=next(iter(outgoing));key=first;allp=[];lengths=[]
    while key in outgoing:
        key,vec,ds=outgoing.pop(key)
        allp.append(vec);lengths.append(ds)
    if key!=first or outgoing:
        return None
    cum=np.r_[0.,np.cumsum(lengths)]
    if cum[-1]<1.e-9 or min(lengths)<0.:
        return None
    x=cum[-1]*np.arange(m)/m
    k=np.minimum(np.searchsorted(cum,x,side='right')-1,len(allp)-1)
    frac=(x-cum[k])/np.maximum(np.asarray(lengths)[k],1.e-30)
    p=np.asarray(allp)
    return (1.-frac[:,None])*p[k]+frac[:,None]*p[(k+1)%len(p)],cum[-1]


def align(ref,p):
    e=[np.mean((np.roll(p,k,axis=0)-ref)**2) for k in range(len(p))]
    k=int(np.argmin(e))
    return np.roll(p,k,axis=0),k


def material_trace(mesh,core,diam,b,lam,val,edge,phi,ny,nx,desired_h):
    rows=[];length=[];miss=[]
    for j in range(ny):
        y=(j+.41713)/ny
        c=contour(mesh,b,lam,val,edge,phi,y,nx)
        if c is None:
            miss.append(j)
        else:
            p,d=c
            if rows:
                p,_=align(rows[-1],p)
            rows.append(p);length.append(d)
    if miss:
        return dict(requested_levels=ny,incomplete_or_multicomponent=miss,
                    complete_levels=len(rows),periods=length)
    p=np.stack(rows)
    wrap0,tw=align(p[-1],p[0])
    wrap1=np.roll(p[-1],-tw,axis=0)
    a=.5*nx*(np.roll(p,-1,axis=1)-np.roll(p,1,axis=1))
    up=np.concatenate((p[1:],wrap0[None]),axis=0)
    dn=np.concatenate((wrap1[None],p[:-1]),axis=0)
    v=.5*ny*(up-dn)
    gram=np.stack((dot(a,a),dot(a,v),dot(v,v)),axis=-1)
    determinant=gram[:,:,0]*gram[:,:,2]-gram[:,:,1]**2
    if np.min(determinant)<=1.e-12:
        return dict(complete_levels=ny,chart_min_gram_det=np.min(determinant),periods=length)
    errors=[]
    for k in range(1,nx):
        errors.append(geom.relative_eigen_error(gram,np.roll(gram,-k,axis=1)))
    marks=np.arange(0,ny,max(1,ny//9));subset=p[marks,::max(1,nx//36)].reshape(-1,3)
    actual=[]
    for k in sorted(set([1,int(round(nx*.125)),int(round(nx*desired_h/core.length)),
                         nx//4,nx//3,nx//2,3*nx//4])):
        q=np.roll(p,-k,axis=1)[marks,::max(1,nx//36)].reshape(-1,3)
        x=subset-subset.mean(axis=0);y=q-q.mean(axis=0)
        u,ss,vt=np.linalg.svd(x.T@y)
        err=np.linalg.norm(x@(u@vt)-y,axis=1)
        lower=max(np.sqrt(np.mean(err**2)),np.max(abs(pdist(q)-pdist(subset)))/2)
        actual.append(dict(phase_fraction=k/nx,material_lower=lower,material_over_D=lower/diam,
                           candidate_alignment_upper_sample=err.max(),metric_error=errors[(k-1)%len(errors)]))
    t=2*np.pi*np.arange(96)/96
    src=core.frame(t)[0];target=core.frame(t+desired_h/core.d)[0]
    nearest,index=cKDTree(p.reshape(-1,3)).query(src)
    iy,ix=np.unravel_index(index,(ny,nx))
    drift=[]
    for k in range(nx):
        diff=np.linalg.norm(p[iy,(ix+k)%nx]-target,axis=1)
        drift.append(np.max(diff))
    return dict(complete_levels=ny,incomplete_or_multicomponent=[],samples_per_level=nx,
         measured_flat_period_range=[min(length),max(length)],wrap_shift_nodes=tw,
         parameter_gram_min_det=np.min(determinant),full_tested_advection_metric=max(errors),
         worst_advective_phase=(np.argmax(errors)+1)/nx,actual_material=actual,
         core_label_grid_initial_max_offset=nearest.max(),best_advected_reference_core_sup_drift=min(drift),
         best_reference_core_phase=np.argmin(drift)/nx)

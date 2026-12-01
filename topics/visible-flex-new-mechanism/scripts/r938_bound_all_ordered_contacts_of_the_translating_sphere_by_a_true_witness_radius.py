"""Search all finite rolling-sphere ordered contacts using a proved radius cutoff; both orders of short paths remain integrated."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from r938_stable_integrated_short_material_contacts_on_the_actual_translating_sphere import StableContacts

def grouped_diameter(P):
    groups=[np.arange(len(P))]
    while max(map(len,groups))>60:
        nxt=[]
        for group in groups:
            if len(group)<=60:nxt.append(group);continue
            x=P[group];axis=np.argmax(np.ptp(x,axis=0));order=group[np.argsort(x[:,axis])]
            k=len(order)//2;nxt.extend((order[:k],order[k:]))
        groups=nxt
    lo=np.array([P[j].min(axis=0) for j in groups]);hi=np.array([P[j].max(axis=0) for j in groups])
    upper=np.maximum(hi[:,None,:]-lo[None,:,:],hi[None,:,:]-lo[:,None,:])
    upper=np.einsum('ijk,ijk->ij',upper,upper)*(1.+1.e-12)+1.e-280
    u,v=np.triu_indices(len(groups));keys=np.argsort(-upper[u,v]);best=-1.;pair=None;tests=0
    for h in keys:
        i,j=u[h],v[h]
        if upper[i,j]<best:break
        a,b=groups[i],groups[j];D=cdist(P[a],P[b],metric='sqeuclidean')
        k,l=np.unravel_index(np.argmax(D),D.shape);tests+=D.size
        if D[k,l]>best:best=float(D[k,l]);pair=(int(a[k]),int(b[l]))
    if pair is None:raise ArithmeticError('empty whole shell')
    return np.sqrt(best).item(),pair,tests

def members(keys,excluded):
    if not len(excluded):return np.zeros(len(keys),dtype=bool)
    ii=np.searchsorted(excluded,keys)
    return (ii<len(excluded))&(excluded[np.minimum(ii,len(excluded)-1)]==keys)

class BoundedContacts(StableContacts):
    def __init__(self,mesh):
        super().__init__(mesh);n=len(mesh.labels)
        blocked=set(self.index)|set(self.same)|{(j,i) for i,j in self.same}
        self.excluded=np.array(sorted(i*n+j for i,j in blocked),dtype=np.int64)
    def table(self,P,N,tau,number,coef,phase,seed,angles):
        if not np.isfinite(P).all() or not np.isfinite(N).all():raise ArithmeticError('nonfinite position or normal')
        n=len(P);tree=cKDTree(P);diam,pair,diam_tests=grouped_diameter(P)
        integrated=[];zeros=[]
        if self.edges:
            measures=[tab.moments(phase,seed,angles,coef) for tab in self.tables]
            T,F,B=measures[1]
            def calculate(t,f,b):
                l2=np.einsum('ij,ij->i',t,t)
                proj=np.stack(((N[self.starts]*f).sum(1),(N[self.ends]*b).sum(1)),axis=1)
                rates=np.divide(2*tau*abs(proj),l2[:,None],out=np.zeros_like(proj),where=l2[:,None]>0)
                return l2,proj,rates
            rr,proj,score=calculate(T,F,B);_,_,small=calculate(*measures[0])
            self.recent=(T,F,B,proj,rr,phase,seed,angles.copy())
            for k,(i,j) in enumerate(zip(self.starts,self.ends,strict=True)):
                if rr[k]==0:zeros.extend(((int(i),int(j)),(int(j),int(i))))
                for branch,(a,b) in enumerate(((i,j),(j,i))):
                    integrated.append((float(score[k,branch]),int(a),int(b),1 if proj[k,branch]>=0 else -1))
            pk=max(integrated)
            self.last_summary=dict(unordered_short_paths=len(rr),identical_rational_rays=len(self.same),
                short_peak=[pk[0],self.mesh.label(pk[1]),self.mesh.label(pk[2]),pk[3]],
                maximum_four_to_eight_difference=float(np.max(abs(score-small))),
                zero_integrated_tangent_average=int(sum(rr==0)),integration='same four panels with four and eight nodes')
        else:self.last_summary=dict(unordered_short_paths=0,identical_rational_rays=len(self.same))
        ns=float(np.linalg.norm(N,axis=1).max())
        k=min(12,n);neighbors=tree.query(P,k=k)[1].reshape(n,k)
        def assess(i,j):
            d=P[j]-P[i];num=np.einsum('ij,ij->i',N[i],d);dd=np.einsum('ij,ij->i',d,d)
            return dd,np.divide(2*tau*abs(num),dd,out=np.zeros_like(num),where=dd>0),np.where(num>=0,1,-1)
        i=np.repeat(np.arange(n),k);j=neighbors.ravel()
        keep=(i!=j)&~members(i*n+j,self.excluded);dd,seed_score,_=assess(i[keep],j[keep])
        candidates=np.r_[seed_score,[r[0] for r in integrated]]
        lower=np.partition(candidates,-number)[-number] if len(candidates)>=number else 0.
        # For ordinary pairs the exact inequality is score <= 2*tau*max|N|/length.
        # Keep a margin in the finite geometric search; all integrated pairs were already evaluated.
        radius=(2*tau*ns/lower)*(1.+1.e-10)+1.e-12*(1+diam) if lower>0 else np.inf
        pool=sorted(integrated,reverse=True)[:number];search_count=0;direct_max=0.
        for first in range(0,n,32):
            group=np.arange(first,min(first+32,n));near=tree.query_ball_point(P[group],radius)
            lengths=np.array([len(v) for v in near]);ii=np.repeat(group,lengths)
            jj=np.concatenate([np.asarray(v,dtype=int) for v in near])
            diff=ii!=jj;ii,jj=ii[diff],jj[diff]
            dd,raw,sg=assess(ii,jj);search_count+=len(raw)
            direct_max=max(direct_max,float(raw.max(initial=0.)))
            good=~members(ii*n+jj,self.excluded);bad=good&(dd==0)
            zeros.extend((int(i),int(j)) for i,j in zip(ii[bad],jj[bad],strict=True))
            ids=np.flatnonzero(good);count=min(number,len(ids))
            if count:
                pick=ids[np.argpartition(raw[ids],-count)[-count:]]
                pool.extend((float(raw[h]),int(ii[h]),int(jj[h]),int(sg[h])) for h in pick)
                pool=sorted(pool,reverse=True)[:number]
        self.last_summary.update(original_direct_difference_peak_over_search=float(direct_max),
            largest_alias_position_discrepancy=max((float(np.linalg.norm(P[i]-P[j])) for i,j in self.same),default=0.),
            all_positions=n,all_direct_ordered_candidates=int(search_count),lower_for_the_top_table=float(lower),
            cauchy_radius=None if not np.isfinite(radius) else float(radius),diameter_direct_comparisons=int(diam_tests),
            exact_cutoff_formula='2*tau*max normal length / kth known ordered score; separate true short paths')
        return pool,diam,pair,zeros

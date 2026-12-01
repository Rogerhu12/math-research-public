"""Observe the new common form at the physically moving wide endpoint of the coherent sphere."""
from functools import lru_cache
from math import ceil,isqrt
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import physical_basis,clock,extra,metric
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import Ambient

class DesignAmbient(Ambient):
    def __init__(self,source,compact,origin,centers,contraction):
        super().__init__(source,compact,origin,[],.106)
        self.centers=centers
        self.contraction=contraction
        self.new_width=64+6*len(centers)
    def dilation(self,t):
        return 1.-self.contraction*float(t)**3
    def static(self,M):
        return super().static(M),physical_basis(M,self.centers)
    def physical(self,cache,t,q):
        original,B=cache
        old=len(q)-self.new_width
        X,original_columns=super().physical(original,t,q[:old])
        factor=self.dilation(t)
        return factor*X+B@q[old:],np.concatenate((factor*original_columns,B),axis=2)

def bound_controls(C,den=10**12):
    # Exact upper bound on every binary control-vector norm, including all 64 vectors,
    # rounded up onto a prescribed rational grid.
    radii=[]
    for row in C:
        v=sum(Fraction.from_float(float(x))**2 for x in row)*den**2
        k=isqrt(v.numerator//v.denominator)
        radii.append(k if k*k*v.denominator==v.numerator else k+1)
    return Fraction(max(radii),den)

class DesignShell:
    def __init__(self,mesh,ambient,parent_at,tau):
        self.mesh=mesh;self.ambient=ambient;self.parent_at=parent_at;self.tau=tau
        self.bernstein=physical_basis(mesh.material,ambient.centers)
        self.labels=[tuple(x) for x in mesh.labels]
        self.near=sorted((int(i),int(j)) for i,j in cKDTree(mesh.material[:,0]).query_pairs(2.e-7,output_type='ndarray'))
        self.by={}
        for i,j in self.near:
            self.by.setdefault(i,[]).append(j);self.by.setdefault(j,[]).append(i)
        self.reference=self.parent(0.)
    @lru_cache(maxsize=30)
    def parent(self,t):
        self.mesh.select(float(t));c=self.parent_at(float(t))
        return self.mesh.primitive_cache[float(t)]+self.mesh.b@c
    def evaluate(self,t,C):
        q=np.concatenate((self.parent_at(t),extra(C,t)))
        Y=self.ambient.dilation(t)*self.parent(t)+self.bernstein@extra(C,t)
        wide=self.reference+self.bernstein@C[0]
        gram,W=metric(wide,Y);T=Y[:,1:3];G=T@T.transpose(0,2,1)
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        Q=np.linalg.inv(np.linalg.cholesky(G))
        H=Y[:,[3,4,4,5]].reshape(len(Y),2,2,3)
        second=np.einsum('nabc,nc->nab',H,n);ks,axes=np.linalg.eigh(Q@second@Q.transpose(0,2,1))
        dirs=Q.transpose(0,2,1)@axes;coinc=[];pool=[];near_scores=[]
        P=Y[:,0];D2=0.;diam=(0,0)
        for start in range(0,len(Y),96):
            ids=np.arange(start,min(start+96,len(Y)));d=P[None,:,:]-P[ids,None,:]
            rr=np.einsum('ijd,ijd->ij',d,d);ii,j=np.unravel_index(np.argmax(rr),rr.shape)
            if rr[ii,j]>D2:D2=float(rr[ii,j]);diam=(ids[ii],j)
            rr[np.arange(len(ids)),ids]=np.inf
            for ii,i in enumerate(ids):
                for j in self.by.get(int(i),[]):rr[ii,j]=np.inf
            zero=np.argwhere(rr==0)
            coinc.extend([self.labels[ids[i]],self.labels[j]] for i,j in zero)
            proj=np.einsum('ijd,id->ij',d,n[ids]);score=2*self.tau*abs(proj)/np.where(rr>0,rr,np.inf)
            count=min(16,score.size)
            for k in np.argpartition(score.ravel(),-count)[-count:]:
                i,j=np.unravel_index(k,score.shape)
                pool.append((float(score[i,j]),int(ids[i]),int(j),1 if proj[i,j]>=0 else -1))
        for i,j in self.near:
            for a,b in ((i,j),(j,i)):
                read=self.ambient.pair(self.labels[a],self.labels[b],t,q,self.tau,8)
                if read is None:continue
                _,info=read
                norm2=info['average_tangent_squared']
                if not norm2>0:
                    coinc.append([self.labels[a],self.labels[b]]);continue
                orientation=1 if n[a]@info['normalized_cofactor']>=0 else -1
                projection=orientation*info['signed_physical_projection_per_material_length_squared']
                score=2*self.tau*abs(projection)/norm2
                pool.append((float(score),a,b,1 if projection>=0 else -1))
                near_scores.append((a,b,float(score)))
        pool=sorted(pool,reverse=True)[:16]
        top,i,j,sg=pool[0];site,di=np.unravel_index(np.argmax(abs(ks)),ks.shape)
        row=dict(solver_geometric_time=t,physical_time=1.-t,operator=gram['maximum_operator_error'],
            gram_peak=[self.labels[gram['gram_site']],gram['eigenvalues']],minimum=[self.labels[gram['least_site']],gram['least_eigenvalue']],
            component=[self.labels[gram['component_site']],*gram['component_indices'],gram['greatest_component']],
            curvature=[float(abs(ks[site,di])*self.tau),self.labels[site],ks[site].tolist()],balls=[top,self.labels[i],self.labels[j],sg],
            ordered_short_count=len(near_scores),coincidences=coinc,finite_diameter=float(np.sqrt(D2)),diameter=[self.labels[k] for k in diam])
        packet=dict(Y=Y,wide=wide,k=ks,dirs=dirs,gram=G,normal=n,active_source=[r[1] for r in pool[:4]],
            ball_rows=pool,W=W,coefficient=q)
        return row,packet
    def geo_rows(self,state,t,C,cols,cap):
        P=state['Y'];X=P[:,0];T=P[:,1:3];n=state['normal'];ks=state['k']
        B=self.bernstein[:,:,cols];w=clock(t,len(C)-1)
        rows=[];rad=self.tau
        for i in np.argsort(-abs(ks).max(axis=1))[:cap]:
            D=np.linalg.solve(state['gram'][i],T[i])
            gamma=P[i,3:]@D.T
            for h in range(2):
                v=state['dirs'][i,:,h];vv=np.array((v[0]**2,2*v[0]*v[1],v[1]**2))
                ht=(vv@(B[i,3:]-gamma@B[i,1:3]))[:,None]*n[i]
                k=ks[i,h]
                jac=ht-2*k*(v@B[i,1:3])[:,None]*(v@T[i])
                for sg in (-1,1):
                    rows.append((2,sg*rad*k-1.,sg*rad*w[:,None,None]*jac))
        for _,i,j,sign in state['ball_rows'][:cap]:
            d=X[j]-X[i];sq=d@d
            if j in self.by.get(i,[]):
                test=self.ambient.pair(self.labels[i],self.labels[j],t,state['coefficient'],rad,8)
                if test is not None:
                    for cost,grad in test[0]:rows.append((3,cost,w[:,None,None]*grad[-self.ambient.new_width:][cols]))
            elif sq>0:
                v=np.linalg.solve(state['gram'][i],T[i]@d)
                b=B[j,0]-B[i,0];projected=b-v@B[i,1:3]
                for sg in (-1,1):
                    f=sg*2*rad*(n[i]@d)/sq
                    grad=(sg*2*rad*projected[:,None]*n[i]-2*f*b[:,None]*d)/sq
                    rows.append((3,f-1.,w[:,None,None]*grad))
        return rows

def global_wide_embedding(C):
    """The complete convex material prism including all material chords."""
    from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import mild
    q=Fraction.from_float
    P=mild.velocity(mild.START)[0].coef
    r=q(float(mild.R));a=q(float(mild.START));turn=q(float(mild.TURN))
    velocity_offset=abs(q(float(P[0].real))-1)+abs(q(float(P[0].imag)))
    velocity_offset+=sum(abs(q(float(z.real)))+abs(q(float(z.imag))) for z in P[1:])
    # ||J-I|| is bounded by the sum of the first and third column deviations.
    original=velocity_offset+r*a/turn+a*q(float(np.pi))
    tol=bound_controls(C)
    # Each derivative of a cubic tensor polynomial in (P+1)/2 is bounded by
    # three times the largest coefficient norm; sqrt(3)<7/4.
    additional=Fraction(21,4)*tol
    m=1-original-additional
    return dict(mild_velocity_deviation_upper=str(velocity_offset),original_derivative_deviation_upper=str(original),
                whole_endpoint_displacement_upper=str(tol),whole_endpoint_derivative_deviation_upper=str(additional),
                full_chord_lower_factor=str(m),embedded_immersion_on_all_material=bool(m>0),
                source='convex material prism and exact binary coefficient sum',reach_claim=False)

def whole_endpoint_perturbation(rows):
    # All windows have pairwise disjoint open support. In a window z=|D|^2,
    # each scalar is bounded by max_{0<=z<=1} z(1-z)^4=256/3125.
    broad=bound_controls(rows[:64])
    groups=rows[64:].reshape(-1,6,3)
    local=max((sum(bound_controls(v[None]) for v in group) for group in groups),default=Fraction(0))
    return broad+Fraction(256,3125)*local

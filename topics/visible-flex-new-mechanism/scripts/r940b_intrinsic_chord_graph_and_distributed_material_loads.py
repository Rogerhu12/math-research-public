"""Closed-surface intrinsic chord intervals and two affine material loads at one common terminal time."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Chords:
    @measured('B0_true_initial_short_chords_and_intrinsic_upper_paths_for_every_marked_pair')
    def __init__(self,x,D,extra):
        self.D=float(D);r=.1*D;dist=cdist(x,x);edges=(dist>1.e-11*D)&(dist<2.*r*(1.-2.e-11))
        i,j=np.nonzero(edges);cost=2.*r*np.arcsin(dist[i,j]/(2.*r))
        U=shortest_path(csr_matrix((cost,(i,j)),shape=dist.shape),directed=False)
        # Choose distributed nearby, intermediate and remote true labels from the computed graph.
        # Explicit previously bad contacts enter even if a selected graph component is disconnected.
        pairs={tuple(sorted((int(i),int(j)))) for i,j in extra if i!=j}
        for i,ds in enumerate(dist):
            order=np.argsort(ds);ok=order[ds[order]>1.e-8*D]
            if not len(ok):continue
            for a,b in ((0.,.08),(.08,.18),(.18,.29),(.29,.60),(.60,1.01)):
                g=ok[(ds[ok]>=a*D)&(ds[ok]<b*D)]
                if len(g):
                    for pos in np.linspace(0,len(g)-1,min(5,len(g)),dtype=int):
                        j=g[pos];pairs.add((min(i,j),max(i,j)))
        I=np.asarray(sorted(pairs),int).reshape(-1,2);self.i,self.j=I.T
        self.low=dist[self.i,self.j];self.upper=U[self.i,self.j]
        self.scale=np.maximum(.035*D,self.low);self.local_weights=1./(self.scale*np.sqrt(max(1,len(self.i))))
        self.reference=x[self.j]-x[self.i]
        self.scope=dict(initial_graph_vertices=len(x),undirected_short_edges=len(cost)//2,selected_spatial_pairs=len(I),
                        disconnected_upper_pairs=int(np.isinf(self.upper).sum()),assumed_reach_radius=float(r))
    def bounds(self,eta):
        r=.1*self.D
        if not 0.<=eta<1.:raise ValueError('a two-sided positive metric tolerance is required')
        return 2.*r*np.sin(np.minimum(np.pi/2.,np.sqrt(1.-eta)*self.low/(2.*r))),np.sqrt(1.+eta)*self.upper
    def project(self,y,eta):
        v=y[self.j]-y[self.i];n=np.linalg.norm(v,axis=1);lo,hi=self.bounds(eta)
        unit=v/np.maximum(n[:,None],1.e-250)
        missing=n==0.
        if np.any(missing):
            f=self.reference[missing];fn=np.linalg.norm(f,axis=1)
            f=f/np.maximum(fn[:,None],1.e-250);f[fn==0.]=(1.,0.,0.);unit[missing]=f
        target=np.clip(n,lo,hi);dev=target-n
        return target[:,None]*unit-v,dict(minimum_slack=float(np.minimum(n-lo,hi-n).min()),
            maximum_scaled_excess=float(np.max(abs(dev)/self.scale)),rms=float(np.linalg.norm(dev*self.local_weights)),
            violated=int((abs(dev)>2.e-10*self.D).sum()))


def proper(C,sign):
    U,s,V=np.linalg.svd(C,full_matrices=False);d=np.ones(3);d[-1]=sign*np.sign(np.linalg.det(U@V))
    return (U*d)@V,float(d@s)


@measured('B0_distributed_zero_sum_spatial_material_loads_over_each_orthogonal_component')
def loads(x,z):
    rec=registration(x,z,35);rows=[];stats=[]
    for section in rec['components']:
        h=section['parity'];idx=section['indices'];w=section['weights'];a=x[idx];b=z[idx]
        aw=a-w@a;bw=b-w@b;C=section['rotation'].copy();candidates=[]
        for k in range(36):
            difference=bw-aw@C.T;u=w[:,None]*difference;u-=w[:,None]*u.sum(axis=0)
            norm=np.linalg.norm(u,axis=1).sum()
            if norm>1.e-13:
                u/=norm;M=u.T@a;Q,support=proper(M,h)
                v=float(np.sum(u*b))-support;candidates.append((v,u.copy(),support))
            beat,_=proper((w[:,None]*difference).T@aw,h)
            A=aw@(beat-C).T;den=float(np.sum(w[:,None]*A*A))
            if den<1.e-24:break
            t=np.clip(np.sum(w[:,None]*difference*A)/den,0.,1.)
            if t<=1.e-12:break
            C+=t*(beat-C)
        if not candidates:return None,dict(reason='zero_material_load_on_a_rotation_component',parity=h)
        val,u,s=max(candidates,key=lambda a:a[0]);arr=np.zeros_like(x);arr[idx]=u
        rows.append((arr,s));stats.append(dict(parity=h,initial_load_value=val,indices=idx,load=u,
             support=s,zero_sum_residual=np.linalg.norm(u.sum(axis=0)),sum_vector_norms=np.linalg.norm(u,axis=1).sum()))
    return rows,dict(components=stats,measured_rigid_lower=rec['lower'])


def constrained_quadratic(factor,scale,step,loads,needed):
    # In the scaled norm the minimizer for each active subset of the two affine halfspaces is explicit.
    from scipy.linalg import cho_solve
    R=np.asarray(loads);bounds=np.asarray(needed)
    directions=np.stack([cho_solve(factor,v/scale[:,None])/scale[:,None] for v in R])
    H=np.einsum('irc,jrc->ij',R,directions);slack=np.einsum('irc,rc->i',R,step)-bounds
    if np.min(slack)>=-2.e-10:return step,dict(active=[],residual=slack)
    feasible=[]
    for I in ([0],[1],[0,1]):
        ii=np.array(I,int);lam=np.linalg.lstsq(H[np.ix_(ii,ii)],-slack[ii],rcond=5.e-14)[0]
        residual=slack+H[:,ii]@lam
        if np.min(lam)>=-1.e-9 and np.min(residual)>=-2.e-8*max(1.,np.max(abs(bounds))):
            inc=np.tensordot(lam,directions[ii],axes=1)
            feasible.append((float(lam@(H[np.ix_(ii,ii)]@lam)),step+inc,dict(active=I,residual=residual)))
    if not feasible:return None,dict(unresolved_affine_halfspaces=True,initial_residual=slack)
    _,answer,record=min(feasible,key=lambda v:v[0]);return answer,record

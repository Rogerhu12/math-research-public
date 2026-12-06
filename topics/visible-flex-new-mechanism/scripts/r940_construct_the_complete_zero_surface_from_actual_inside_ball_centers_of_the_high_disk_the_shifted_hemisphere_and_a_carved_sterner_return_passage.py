"""Return an implicit half-scale skin with the true spherical cap and disk contact samples.
The squared upper/lower energies and Frank-Wolfe dual gaps are saved together with every mesh.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist,pdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra,connected_components
from skimage.measure import marching_cubes
import plate
import spherical as hemi
import tube
R=plate.R;S=plate.S;DY=plate.DY
def norm(a):return np.linalg.norm(a,axis=-1)
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def in_hull(points,cloud):
    h=ConvexHull(cloud);out=np.zeros(len(points),bool)
    for i in range(0,len(points),3072):
        x=points[i:i+3072]
        out[i:i+len(x)]=((x@h.equations[:,:3].T+h.equations[:,3])<-.006).all(axis=1)
    return out
def control_set(P,N,rec,mode,phase):
    Q,V=plate.lower(96,28);o=np.array([0.,DY,0.])
    A=np.vstack((P-R*N,Q-R*V));ah=A[ConvexHull(A).vertices]
    bh=cKDTree(P+R*N);rows=[]
    axis=np.deg2rad(rec['angle'])-.35*phase;e=np.array([np.cos(axis),np.sin(axis),0.]);z=rec['z']
    target=rec['physical_required']-R
    maxc=rec['available_projection']-2*R-.18
    price=min(target,maxc) if mode==2 else (maxc-.65 if mode==1 else -100.)
    h=.24
    xx=np.arange(-4.8,4.801,h);zz=np.arange(-.4,7.801,h)
    Z=np.stack(np.meshgrid(xx,xx,zz,indexing='ij'),axis=-1).reshape(-1,3)
    gap=np.minimum(bh.query(Z)[0],hemi.nearest(norm((Z-o)[:,:2]),Z[:,2],S+R,1.,0.))
    dist_plate=np.hypot(Z[:,2]-z,np.maximum(0.,Z@e-price))
    valid=(gap>=2*R+.095)&(dist_plate>=2*R+.03)
    Z=Z[valid]
    extras=[]
    if mode:
        # Admit actual helpers only if their two inner-ball diameter price is below the current budget.
        # At later phases the physical reference diameter remains the initial one.
        dmax=(10. if phase==0 else 10.45)-2*R-.025
        far=hemi.far(norm((Z-o)[:,:2]),Z[:,2],S-R,1.,0.)
        for v in np.array_split(ah,max(1,len(ah)//90)):
            far=np.maximum(far,cdist(Z,v).max(axis=1))
        Z=Z[far<dmax]
        f=np.array([-e[1],e[0],0.])
        for h0 in (z,z-.45,z+.45,z-.9,z+.9,z+1.35,z-1.35):
            for w in (0.,-.6,.6,-1.1,1.1):
                sel=np.flatnonzero((abs(Z[:,2]-h0)<.2)&(abs((Z-o)@f-w)<.25))
                if len(sel):
                    for j in sel[np.argsort(-(Z[sel]@e))]:
                        if not extras or np.max(norm(Z[j]-np.array(extras)))<dmax:
                            extras.append(Z[j]);break
    support=np.vstack((ah,np.array(extras))) if extras else ah
    free=Z[in_hull(Z,support)]
    if mode:
        connect=np.linalg.norm(free[:,:2]-o[:2],axis=1)<2.0
        near=(free[:,2]>3.8)|(free[:,2]<.75)
        lateral=(abs((free-o)@np.array([-e[1],e[0],0.]))<1.6)
        free=free[connect|near|lateral]
    allp=np.vstack((A,free,np.array(extras).reshape(-1,3)))
    return np.unique(np.round(allp,11),axis=0),dict(hard_count=len(A),free_count=len(free),helpers=extras,
               plate_axis=e.tolist(),plate_z=z,center_price=price,forced_crossing=price+R)
class Skin:
    def __init__(self,A):
        self.A=A;self.T=cKDTree(A);self.q=dot(A,A)
    def evaluate(self,X,nit,initial=None):
        if initial is None:
            _,ind=self.T.query(X);a=self.A[ind].copy();value=self.q[ind].copy()
        else:a,value=initial[0].copy(),initial[1].copy()
        for i in range(nit+1):
            v=2*X-a;_,j=self.T.query(v);direction=self.A[j]-a
            sq=self.q[j]-value;gap=np.maximum(0.,dot(v,direction)-.5*sq)
            if i==nit:break
            step=np.clip(gap/np.maximum(1.e-20,dot(direction,direction)),0.,1.)
            a+=step[:,None]*direction;value+=step*sq
        var=np.maximum(0.,value-dot(a,a));F=dot(X-a,X-a)+.5*var-R*R
        return F,gap,a,value,var
def surface(A,dx):
    skin=Skin(A);lo=np.floor((A.min(axis=0)-R-.22)/dx)*dx
    dims=np.ceil((A.max(axis=0)+R+.24-lo)/dx).astype(int)+1
    X=lo+dx*np.indices(dims).reshape(3,-1).T
    val=np.empty(len(X));dg=np.empty(len(X));block=16000
    for j in range(0,len(X),block):
        x=X[j:j+block];F,G,a,v,_=skin.evaluate(x,28);focus=abs(F-G/2)<.55+G/2
        if np.any(focus):
            f,g,*_=skin.evaluate(x[focus],102,(a[focus],v[focus]));F[focus]=f;G[focus]=g
        val[j:j+len(x)]=F-G/2;dg[j:j+len(x)]=G
    verts,faces,_,_=marching_cubes(val.reshape(dims),0.,spacing=(dx,dx,dx))
    V=verts+lo
    for _ in range(3):
        F,G,a,v,var=skin.evaluate(V,165);delta=V-a
        V-=((F-G/2)/(2*np.maximum(1.e-6,dot(delta,delta))))[:,None]*delta
    F,G,a,v,var=skin.evaluate(V,240);N=(V-a)/np.maximum(1.e-14,norm(V-a))[:,None]
    return V,faces,N,F,G,var,norm(V-a),lo,dims,val.reshape(dims),dg.reshape(dims)
def graph(V,F):
    E=np.sort(np.concatenate((F[:,[0,1]],F[:,[1,2]],F[:,[2,0]])),axis=1)
    E,count=np.unique(E,axis=0,return_counts=True)
    row,col=E.T;wt=norm(V[row]-V[col]);g=csr_matrix((np.r_[wt,wt],(np.r_[row,col],np.r_[col,row])),shape=(len(V),len(V)))
    k,components=connected_components(g,directed=False)
    return g,dict(components=k,euler=int(len(V)-len(E)+len(F)),boundary_edges=int((count!=2).sum()))
def run(src,receipts,mode,phase,out):
    tube.S=S;tube.H=plate.H
    with open(receipts) as f:rules=json.load(f)
    r=sorted(rules,key=lambda v:-v['margin'])[0]
    # Restore the true hard-field indices unequivocally before applying the signed normals.
    ph,pn,_=tube.upper(src,34,96,3,0.);p,n=ph[phase],pn[phase];angle=np.pi*phase/4
    A,meta=control_set(p,n,r,mode,angle);V,F,N,res,gap,var,reach,lo,dims,raw,rawgap=surface(A,.155)
    G,counts=graph(V,F);tree=cKDTree(V);Q,_=plate.lower(48,15);weak=np.argmin(p[:,2]);hi=int(np.argmax(p[:,2]))
    bottom=np.array([0.,DY,-S]);rim=np.array([0.,DY+S,0.]);wp=tree.query(p[weak])[1]
    dist=dijkstra(G,directed=False,indices=wp);qi=tree.query(rim)[1];bi=tree.query(bottom)[1]
    nzcover=tree.query(p)[0];qcover=tree.query(Q)[0]
    ah=A[ConvexHull(A).vertices]
    synth=meta.pop('helpers')
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'actual-lower-skin-and-its-material-contacts.npz',X=V,faces=F,N=N,
        true_centers=A,helpers=np.array(synth).reshape(-1,3),zero_residual=res,duality_gap=gap,
        local_radius=reach,active_variance=var,geometry_grid=raw.astype('f'),grid_gap=rawgap.astype('f'),
        origin=lo,step=.155,hard_positions=p,hard_normals=n,hard_rim=p[-96:],radial_index=weak,
        weak_path_distances=dist)
    rec=dict(phase=phase,mode=mode,rule=r,setup=meta,counts=counts,work_radius=R,total_centers=len(A),
        mesh_vertices=len(V),diam_envelope=float(pdist(ah).max()+2*R),
        minimum_zero_radius=float(reach.min()),percentile_radius=np.quantile(reach,[.001,.01,.05,.5]).tolist(),
        max_gap=float(gap.max()),median_gap=float(np.median(gap)),max_zero_residual=float(abs(res-gap/2).max()),
        weak_to_lower_rim_mesh=float(dist[qi]) if np.isfinite(dist[qi]) else None,
        weak_to_lower_pole_mesh=float(dist[bi]) if np.isfinite(dist[bi]) else None,
        max_upper_mesh_distance=float(nzcover.max()),max_lower_mesh_distance=float(qcover.max()),
        height_zone=[float(p[:,2].min()),float(p[:,2].max())])
    (out/'complete-half-scale-skin.json').write_text(json.dumps(rec,separators=(',',':')))
    print('COMPLETE_POSITIVE_EXIT_SKIN',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),Path(sys.argv[5]))
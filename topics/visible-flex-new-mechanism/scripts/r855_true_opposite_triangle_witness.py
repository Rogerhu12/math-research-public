"""Two endpoint shell images on the same fixed angular indexing and nearest points on their entire triangle meshes."""
import numpy as np
from scipy.spatial import cKDTree
def mapped(P,perm,phase):
    X=P[perm].copy()
    if phase:
        X[:,:2]=np.column_stack((-X[:,1],X[:,0]))
    return X
def nearest_triangle(p,P,F):
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]
    v=b-a;w=c-a;y=p-a
    dot=lambda x,z:np.einsum('ij,ij->i',x,z)
    vv=dot(v,v);ww=dot(w,w);normal=np.cross(v,w);area2=dot(normal,normal)
    scale=vv*ww
    nz=area2>np.finfo(float).eps*scale
    denominator=np.where(nz,area2,1.)
    u=dot(np.cross(y,w),normal)/denominator
    h=dot(np.cross(v,y),normal)/denominator
    inside=nz&(u>=0)&(h>=0)&(u+h<=1)
    bary=np.stack((1-u-h,u,h),axis=1);base=a+u[:,None]*v+h[:,None]*w
    ds=np.where(inside,dot(base-p,base-p),np.inf)
    for i,j in ((0,1),(1,2),(2,0)):
        q=P[F[:,i]];d=P[F[:,j]]-q
        n=dot(d,d);t=np.clip(dot(p-q,d)/np.maximum(n,1e-300),0.,1.)
        q=q+t[:,None]*d;rr=dot(q-p,q-p);use=rr<ds
        ds[use]=rr[use];bary[use]=0.;bary[use,i]=1-t[use];bary[use,j]=t[use]
    # ds on a thin face is the true closest edge candidate. If its orthogonal
    # projection is interior, its planar distance to the nearest side is at
    # most the inradius. The same bound holds when the projection is outside.
    # Separate the global lower-envelope face from the attainable upper face.
    thin=~nz
    lower=ds.copy()
    if np.any(thin):
        perimeter=np.sqrt(vv[thin])+np.sqrt(ww[thin])+np.linalg.norm(b[thin]-c[thin],axis=1)
        radius=np.divide(np.sqrt(area2[thin]),perimeter,out=np.zeros_like(perimeter),where=perimeter>0)
        lower[thin]=np.maximum(0.,ds[thin]-radius**2)
    ix=int(np.argmin(ds));lo=int(np.argmin(lower))
    return (float(np.sqrt(lower[lo])),float(np.sqrt(ds[ix])),F[ix].tolist(),
            bary[ix].tolist(),F[lo].tolist(),int(np.count_nonzero(thin)))
def read(P,L,F,n):
    if n%4:raise ValueError('need actual quarter period at the fixed seam mesh')
    active=np.flatnonzero(L<=1);perm=np.arange(len(P));rings=active[1:].reshape(-1,n)
    perm[active[1:]]=np.roll(rings,n//4,axis=1).ravel()
    other=P.copy();other[active]=mapped(P,perm[active],1)
    # The outer ring has exact fourfold angular labeling. Its material sector stays
    # attached to the same stationary faces after the inverse quarter turn.
    seam=rings[-1]
    if np.max(abs(other[seam]-P[seam]))>1e-10:raise ValueError('opposite material seam does not match static cap')
    probe=[];summary=[]
    for side,(a,b) in enumerate(((P,other),(other,P))):
        d,_=cKDTree(b).query(a)
        subset=np.unique(np.r_[np.argsort(-d)[:8],rings[:,0][np.argmax(a[rings[:,0],2])],int(seam[0])])
        for ix in subset:
            dist,upper,tri,weights,lo_face,nthin=nearest_triangle(a[ix],b,F)
            rows=[int(perm[j] if (not side and L[j]<=1) else j) for j in tri]
            src=int(perm[ix] if (side and L[ix]<=1) else ix)
            probe.append(['witness_triangle',src,side,rows,weights])
            summary.append(dict(distance=dist,phase=side,original_source=src,source=a[ix].tolist(),
                                target_faces=rows,barycentric=weights,attained_distance_upper=upper,
                                lower_face=[int(perm[j] if (not side and L[j]<=1) else j) for j in lo_face],
                                thin_faces=nthin,numerical_envelope_width=upper-dist))
    k=int(np.argmax([x['distance'] for x in summary]))
    return summary,[probe[k]]

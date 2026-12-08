"""Nested spatial/time refinement of the actual common-tensor spectrum."""
import numpy as np
import r940_solve_the_full_registered_torus_tensor_in_two_positive_periodic_material_coordinates_and_one_free_spatial_common_metric as mat

def frame(raw,x):
    total=np.zeros((len(x),2,2))
    for h in mat.TIME:
        t=raw.six(h,x)[:,1:3];total+=t@t.swapaxes(1,2)
    return np.linalg.inv(np.linalg.cholesky(total/len(mat.TIME)))

def scattered(raw,world,v,q,z):
    xy=z[:,1:]%1
    x,k=np.unique(xy,axis=0,return_inverse=True)
    b=mat.Basis(x);target=np.eye(2)+mat.symmetric(b.field(q)[0])
    L=np.linalg.inv(np.linalg.cholesky(target))@frame(raw,x)
    ans=np.empty(len(z))
    for h in np.unique(z[:,0]):
        ids=np.where(z[:,0]==h)[0];pts=xy[ids];bs=mat.Basis(pts)
        shift,D=bs.field(mat.at(v,h))
        T=world.six(float(h),pts+shift)[:,1:3]
        U=L[k[ids]]@((D+np.eye(2))@T)
        ans[ids]=np.max(abs(np.log(np.linalg.eigvalsh(U@U.swapaxes(1,2)))),axis=1)
    return ans

def bank(layout,v,q):
    normalized=np.linalg.inv(np.linalg.cholesky(np.eye(2)+mat.symmetric(layout.bs.field(q)[0])))@layout.inverse
    rows=[]
    for h in layout.hs:
        t=layout.transform(h,v)[0];z=normalized@t
        rows.append(np.max(abs(np.log(np.linalg.eigvalsh(z@z.swapaxes(1,2)))),axis=1))
    return np.asarray(rows)

def peaks(layout,values,limit=18):
    # A wrapped, dimensionless separation chooses more than a single cell.
    best=[];flat=values.ravel()
    for k in np.argsort(-flat)[:max(1600,60*limit)]:
        i,j=np.unravel_index(k,values.shape)
        z=np.r_[layout.hs[i],layout.x[j]]
        if all(max(abs(z[0]-a[0])/.043,np.max(abs((z[1:]-a[1:]+.5)%1-.5)/[.027,.048]))>1 for a in best):
            best.append(z)
        if len(best)>=limit:break
    return np.asarray(best)

def refine(raw,world,v,q,centers,levels=3):
    centers=np.asarray(centers).copy()
    offset=np.stack(np.meshgrid(*([[-1.,0.,1.]]*3),indexing='ij'),axis=-1).reshape(-1,3)
    width=np.array([.7/80,1/113,1/47])
    results=[]
    for j in range(levels):
        grid=centers[:,None,:]+(width/(2**(j+1)))[None,None,:]*offset[None]
        grid[:,:,0]=grid[:,:,0].clip(0.,.7);grid[:,:,1:]%=1
        y=scattered(raw,world,v,q,grid.reshape(-1,3)).reshape(grid.shape[:2])
        ids=np.argmax(y,axis=1);centers=grid[np.arange(len(ids)),ids];vals=y[np.arange(len(ids)),ids]
        results.append(float(vals.max()))
    return centers,vals,results

def select_saved(raw,data):
    fine=mat.Layout(raw,np.linspace(0.,.7,81),(mat.chart.grid(113,47)+[.313/113,.411/47])%1)
    vs=(mat.NT,mat.NX,mat.NY,2);qs=(mat.NX,mat.NY,3)
    archive=[np.zeros(np.prod(vs)+np.prod(qs))]+list(data['history'])
    coarse=[];peaksets=[];records=[]
    for i,z in enumerate(archive):
        v=z[:mat.NM].reshape(vs);q=z[mat.NM:].reshape(qs)
        score=bank(fine,v,q);coarse.append(float(score.max()));peaksets.append(peaks(fine,score,14))
    order=np.argsort(coarse)[:min(4,len(coarse))]
    winner=None
    for i in order:
        z=archive[i];v=z[:mat.NM].reshape(vs);q=z[mat.NM:].reshape(qs)
        pts,vals,levels=refine(raw,raw,v,q,peaksets[i])
        cost=max(coarse[i],float(vals.max()))
        records.append(dict(index=int(i),nested=levels,score=cost))
        if winner is None or cost<winner[0]:winner=(cost,int(i),v.copy(),q.copy(),pts.copy())
    _,n,v,q,pts=winner
    return np.rint(mat.Q*v).astype(np.int64),np.rint(mat.Q*q).astype(np.int64),pts,dict(
        whole81_by_saved_step=coarse,independent_nested=records,selected=n,
        selected_peak=float(winner[0]))

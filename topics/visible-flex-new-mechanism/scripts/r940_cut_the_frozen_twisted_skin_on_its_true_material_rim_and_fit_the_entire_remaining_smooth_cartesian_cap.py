"""Cut the actual positive-thickness twisted skin, register its complete free cap, and fit world two-jets."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from uv import boundary_cycle, trim_closed_mesh, tutte_material_disk
from cap import Rim, Disk, geometry


def closest_chart(X,rim,u0):
    u=u0.copy();s=np.zeros(len(X))
    for _ in range(8):
        V=rim.evaluate(u);D=rim.evaluate(u,1)
        F=V[:,0]+s[:,None]*V[:,1]+.5*s[:,None]**2*V[:,2]
        T=V[:,1]+s[:,None]*V[:,2]
        G=D[:,0]+s[:,None]*D[:,1]+.5*s[:,None]**2*D[:,2]
        a=np.einsum('ij,ij->i',T,T);b=np.einsum('ij,ij->i',T,G);c=np.einsum('ij,ij->i',G,G)
        R=X-F;d=np.einsum('ij,ij->i',T,R);e=np.einsum('ij,ij->i',G,R)
        den=np.maximum(a*c-b*b,1.e-15)
        s+=np.clip((c*d-b*e)/den,-.13,.13)
        u+=np.clip((a*e-b*d)/den,-.075,.075)
        s=np.clip(s,-.65,.65)
    V=rim.evaluate(u);F=V[:,0]+s[:,None]*V[:,1]+.5*s[:,None]**2*V[:,2]
    return s,np.mod(u,2*np.pi),np.linalg.norm(X-F,axis=1)


def trace_one_ring(V,F,W,pole):
    rim=Rim(W);angles=np.arange(len(W))*2*np.pi/len(W)
    dist,near=cKDTree(W[:,0]).query(V)
    E=np.unique(np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],axis=1),axis=0)
    mean_edge=np.median(np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1))
    start=np.argmin(np.linalg.norm(V-pole,axis=1))
    s=np.zeros(len(V));arg=np.zeros(len(V));err=np.full(len(V),np.inf)
    close=dist<max(.70,mean_edge*5.)
    s[close],arg[close],err[close]=closest_chart(V[close],rim,angles[near[close]])
    trials=[]
    for width in (.18,.28,.42,.64):
        valid=close&(dist<width)&(err<max(.085,.38*width,1.3*mean_edge))
        a,b=E.T
        crossed=valid[a]&valid[b]&(s[a]*s[b]<0)
        G=coo_matrix((np.ones((~crossed).sum()),(a[~crossed],b[~crossed])),shape=(len(V),len(V)))
        nc,labels=connected_components(G.tocsr(),directed=False)
        trials.append([width,int(nc),int(crossed.sum())])
        if nc!=2:continue
        donor=labels==labels[start]
        # Both vertex fields must be retained: every crossing has true local
        # coordinates rather than a global proxy from the nearest hard point.
        if not np.all(valid[a[donor[a]!=donor[b]]]&valid[b[donor[a]!=donor[b]]]):continue
        mag=np.where(valid,np.maximum(abs(s),1.e-13),1.)
        level=np.where(donor,mag,-mag)
        try:
            Z,tri,ids=trim_closed_mesh(V,F,level);ring,edges=boundary_cycle(tri,len(Z))
            _,initial=cKDTree(W[:,0]).query(Z[ring])
            st,at,er=closest_chart(Z[ring],rim,angles[initial])
            material=tutte_material_disk(Z,tri,at)
        except ValueError as exc:
            trials[-1].append(str(exc));continue
        return Z,tri,ids,material,dict(width=width,mean_edge=float(mean_edge),trials=trials,
                  rim_thickness=float(np.max(abs(st))),rim_world_projection_error=float(np.max(er)),
                  hard_seed_distance=float(np.linalg.norm(V[start]-pole)))
    raise ValueError(('unable to separate the two actual sides of the material ring',trials,mean_edge))


def info(J):
    G,N,A,k=geometry(J)
    return dict(min_area=float(A.min()),max_abs_curvature=float(abs(k).max()),
                fraction_over_required=float(np.mean(abs(k).max(1)>1/.782)),
                minimum_eigenvalue=float(np.linalg.eigvalsh(G).min()))


def main():
    out=Path('out');out.mkdir(exist_ok=True)
    cfg=json.loads(Path('input.json').read_text())
    ar=np.load(next(Path('mesh').rglob(cfg['mesh_member'])))
    V=ar[cfg['V']];F=ar[cfg['faces']].astype(int)
    Xhard=ar[cfg['hard']];Nhard=ar[cfg['normal']]
    collar=np.load(next(Path('shoulder').rglob('all-real-nonradial-shoulder-00.npz')))
    W=collar['W'][1]
    print('ORIGINAL_PHYSICAL_SKIN_AND_RIM',V.shape,F.shape,Xhard.shape,W.shape,flush=True)
    Z,tri,ids,mat,meta=trace_one_ring(V,F,W,Xhard[0])
    meta.update(triangles=len(tri),vertices=len(Z),boundary_stations=len(mat['ring']),
                dyadic_bits=int(mat['dyadic_bits']),minimum_integer_area=int(mat['minimum_integer_area']),
                angular_correction=float(mat['angular_correction']),mean_value=bool(mat['mean_value_weights']))
    print('WHOLE_MATERIAL_DISK',json.dumps(meta),flush=True)
    (out/'registered-complete-free-disk.json').write_text(json.dumps(meta,indent=1))
    np.savez_compressed(out/'actual-entire-free-material-disk.npz',V=Z,F=tri,source_mesh_ids=ids,W=W,**mat)
    uv=mat['uv'];rim=Rim(W);rho=np.linalg.norm(uv,axis=1)
    dist,near=cKDTree(W[:,0]).query(Z)
    close=(dist<.35)&(rho<.994)&(rho>.76)
    s,u,er=closest_chart(Z[close],rim,near[close]*(2*np.pi/len(W)))
    mask=(s>.025)&(er<.09)
    ratio=s[mask]/(1-rho[close][mask])
    L=float(np.clip(np.median(ratio),1.,10.)) if len(ratio) else 4.
    sel=rho<.53
    if sel.sum()<4:sel=rho<.78
    aff=np.linalg.lstsq(np.c_[np.ones(sel.sum()),uv[sel]],Z[sel],rcond=None)[0]
    x=Z[tri];areas=np.linalg.norm(np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]),axis=1)/2
    weight=np.zeros(len(Z));np.add.at(weight,tri.ravel(),np.repeat(areas/3,3));weight/=weight.sum()
    # Supply separately measured material errors on all mesh triangle centers,
    # and evaluate regular Cartesian derivatives across the entire disk.
    held_uv=uv[tri].mean(1);held_xyz=Z[tri].mean(1)
    eu=np.arange(288)*2*np.pi/288;rr=np.linspace(0,1,105)
    hx,hu=np.meshgrid(rr[1:],eu,indexing='ij')
    sample=np.r_[[[0.,0.]],np.c_[(hx*np.cos(hu)).ravel(),(hx*np.sin(hu)).ravel()]]
    ering=np.arange(len(W))*2*np.pi/len(W);co=np.cos(ering)[:,None];si=np.sin(ering)[:,None]
    rows=[]
    for n,penalty in ((13,2.e-6),(23,3.e-7),(35,6.e-8)):
        disk=Disk(rim,aff,L,n,.07);C=disk.fit(uv,Z,weight,penalty)
        J=disk.evaluate(sample,C);fit=disk.evaluate(uv,C);test=disk.evaluate(held_uv,C)
        WJ=disk.evaluate(np.c_[co,si],C)
        Vx,Vy,Vxx,Vxy,Vyy=(WJ[:,j] for j in range(1,6))
        Fr=co*Vx+si*Vy;Fu=-si*Vx+co*Vy
        Frr=co**2*Vxx+2*co*si*Vxy+si**2*Vyy
        Fru=Fu-co*si*Vxx+(co**2-si**2)*Vxy+si*co*Vyy
        Fuu=-Fr+si**2*Vxx-2*si*co*Vxy+co**2*Vyy
        raw=np.stack((WJ[:,0],-Fr/L,Fu,Frr/L**2,-Fru/L,Fuu),axis=1)
        result=dict(spans=n,L=L,vertex_error=float(np.linalg.norm(fit[:,0]-Z,axis=1).max()),
                    center_error=float(np.linalg.norm(test[:,0]-held_xyz,axis=1).max()),
                    vertex_weighted_rms=float(np.sqrt(np.sum(weight*((fit[:,0]-Z)**2).sum(1)))),
                    hard_six=np.max(np.abs(raw-W),axis=(0,2)).tolist(),regular_pole=J[0].tolist(),
                    uniform=info(J),vertices=info(fit),triangle_centers=info(test))
        # Include the actually retained hard cap, ending at the .015 collar.
        # The outer .030 row supplies the open buffer and is replaced by the fitted free disk.
        retained_count=1+64*256+256
        if len(Xhard)!=retained_count+256:raise ValueError(('hard material order',len(Xhard)))
        capN=geometry(J)[1];HR=Nhard[1+64*256:retained_count]
        NN=np.cross(WJ[:,1],WJ[:,2]);NN/=np.linalg.norm(NN,axis=1)[:,None]
        aligned=float(np.mean(np.einsum('ij,ij->i',NN[::4],HR)))
        orient=1 if aligned>0 else -1
        X=np.r_[Xhard[:retained_count],J[:,0]];N=np.r_[Nhard[:retained_count],orient*capN]
        required=.782;inside=X-required*N;outside=X+required*N
        # Inclusive contacts at the same hard point give exactly zero artificial margin.
        tp=cKDTree(X);oe=cKDTree(outside)
        result['signed_rim_normal_alignment']=aligned
        result['finite_ordinary_out_distance']=float(tp.query(outside)[0].min())
        result['finite_ordinary_in_distance']=float(tp.query(inside)[0].min())
        result['finite_opposite_center_distance']=float(oe.query(inside)[0].min())
        verts=X[ConvexHull(X).vertices];centered=inside[ConvexHull(inside).vertices]
        from scipy.spatial.distance import cdist
        def diameter(P):
            return max(float(cdist(part,P).max()) for part in np.array_split(P,max(1,(len(P)+119)//120)))
        result['finite_diameter']=diameter(verts)
        result['finite_inside_ball_diameter']=diameter(centered)+2*required
        # Audit the material edge vectors on the complete recovered triangulation.
        ref=Z[tri[:,1:]]-Z[tri[:,0,None]]
        target=fit[tri[:,1:],0]-fit[tri[:,0,None],0]
        lens=np.linalg.norm(ref,axis=2)
        result['largest_reference_edge_length']=float(lens.max())
        result['relative_edge_error_peak']=float(np.max(abs(np.linalg.norm(target,axis=2)/lens-1)))
        rows.append(result);key=f'cartesian-whole-free-cap-{n}'
        np.savez_compressed(out/(key+'.npz'),uv=sample,six=J,coeff=C,affine=aff,L=L,spans=n,hard=W,
                            hard_fixed_circle=raw,material_vertex_output=fit,independent_triangle_output=test)
        (out/'all-actual-smooth-cap-reconstructions.json').write_text(json.dumps(rows,indent=1))
        print('COMPLETE_SMOOTH_WORLD_CAP',json.dumps(result),flush=True)

if __name__=='__main__':main()

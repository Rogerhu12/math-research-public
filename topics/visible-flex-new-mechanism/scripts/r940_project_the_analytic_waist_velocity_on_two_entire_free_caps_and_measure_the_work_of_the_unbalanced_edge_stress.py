"""Free-cap first strain and the curvature-controlled work test on registered graph chords."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.sparse.csgraph import dijkstra,connected_components
from scipy.sparse.linalg import lsmr
from scipy.spatial import Delaunay,cKDTree

def enneper(p,u):
    c=np.cos(u);s=np.sin(u);c2=np.cos(2*u);s2=np.sin(2*u);c3=np.cos(3*u);s3=np.sin(3*u)
    p=np.broadcast_to(p,u.shape);lam=1+p*p
    X=np.column_stack([p*c-p**3*c3/3,p*s+p**3*s3/3,p*p*c2])
    T=np.column_stack([c-p*p*c3,s+p*p*s3,2*p*c2])/lam[:,None]
    E=np.column_stack([-s+p*p*s3,c+p*p*c3,-2*p*s2])/lam[:,None]
    V=np.column_stack([4*p**3*s3/3,4*p**3*c3/3,-2*p*p*s2])
    Vs=np.column_stack([4*p*p*s3,4*p*p*c3,-4*p*s2])/lam[:,None]
    Ve=np.column_stack([4*p*p*c3,-4*p*p*s3,-4*p*c2])/lam[:,None]
    return X,V,Vs,Ve,T,E

def hsource(inp,kind):
    root=Path(inp)
    if kind=='enneper':
        z=np.load(next(root.rglob('whole-free-material-disk-small1075.npz')))
        X=z['mesh_xyz'];faces=z['faces'];uv=z['uv'];ring=z['ring'].astype(int)
        sp=z['boundary_six'];u=z['boundary_angle'];q=1.075
        xx,v,_,_,_,_=enneper(q,u)
        # Verify the analytic formula against the same world data before pricing.
        if np.linalg.norm(xx-sp[:,0],axis=1).max()>1e-7:raise ArithmeticError('analytic Enneper normalization does not match the true boundary')
        ua=np.tile(2*np.pi*np.arange(256)/256,5);pa=np.repeat(q-np.array([0.,.02,.055,.10,.18]),256)
        H,V,Vs,Ve,T,E=enneper(pa,ua)
        target=z['ring_target_six'][:,0]
        return X,faces,uv,ring,H,V,Vs,Ve,T,E,.4795,float(np.linalg.norm(X[ring]-target,axis=1).max()),target,enneper(q,z['angles'])[1]
    z=np.load(next(root.rglob('complete-free-world-cap-and-true-native-circle-*.npz')))
    f=np.load(next(root.rglob('whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz')))
    xx=z['V'];faces=z['faces'];uv=z['uv'];ring=z['boundary'].astype(int);u=z['material_u']
    P=f['native_P'];keep=P<=3.999000001;W=f['W'][0,keep];P=P[keep]
    if not len(P):raise ArithmeticError('the certifiably retained native open disk is absent')
    H=W[:,:,0].reshape(-1,3);V=W[:,:,2].reshape(-1,3);Vs=W[:,:,4].reshape(-1,3);Ve=(W[:,:,5]/P[:,None,None]).reshape(-1,3)
    T=W[:,:,1].reshape(-1,3);E=(W[:,:,2]/P[:,None,None]).reshape(-1,3)
    j=(u%(2*np.pi))*W.shape[1]/(2*np.pi);i=np.floor(j).astype(int);d=(j-i)[:,None]
    reg=(1-d)*W[0,i,0]+d*W[0,(i+1)%W.shape[1],0]
    vr=(1-d)*W[0,i,2]+d*W[0,(i+1)%W.shape[1],2]
    return xx,faces,uv,ring,H,V,Vs,Ve,T,E,.814,float(np.linalg.norm(xx[ring]-reg,axis=1).max()),reg,vr

def edges_from_face(f):
    return np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1),axis=0)
def build_mesh(X,uv,faces,ring,H,V,Vs,Ve,T,E,r,count,extra):
    n=len(X)
    # Re-triangulation is only an inexpensive choice of registered pairs.
    # Every retained edge is shorter than the intrinsic reach cutoff.
    if count and count<n:
        inner=np.setdiff1d(np.arange(n),ring);isk=max(1,math.ceil(len(inner)/count))
        rs=max(1,math.ceil(len(ring)/max(64,round(4*math.sqrt(count)))))
        ids=np.unique(np.r_[inner[::isk],ring[::rs]])
        mesh=X[ids];p=uv[ids];ff=Delaunay(p).simplices;edge=edges_from_face(ff)
    else:ids=np.arange(n);mesh=X;edge=edges_from_face(faces)
    nf=len(mesh)
    if extra:
        tree=cKDTree(mesh);dst,near=tree.query(mesh,k=7)
        i=np.repeat(np.arange(nf),6);j=near[:,1:].ravel();edge=np.unique(np.sort(np.r_[edge,np.column_stack([i,j])],axis=1),axis=0)
    uids=np.arange(len(H))[::2] if count and count<800 else np.arange(len(H))
    hard=H[uids];hardV=V[uids];total=np.r_[mesh,hard]
    ds,j=cKDTree(hard).query(mesh,k=8)
    i=np.repeat(np.arange(nf),8);j=j.ravel()
    flag=ds.ravel()<(.48 if extra else .30)*r
    edge=np.r_[edge,np.column_stack([i[flag],nf+j[flag]])]
    e0,e1=edge.T
    D=total[e0]-total[e1];d=np.linalg.norm(D,axis=1)
    use=(d>.015*r)&(d<1.75*r)&(e0!=e1)
    return ids,uids,nf,total,hardV,edge[use],D[use],d[use]
def mat(nf,edges,D):
    m=len(D);i,j=edges.T;row=np.repeat(np.arange(m),3);kk=np.tile(np.arange(3),m)
    ra=[];ca=[];val=[]
    for ids,sgn in [(i,1),(j,-1)]:
        mask=np.repeat(ids<nf,3);ra.append(row[mask]);ca.append((3*np.repeat(ids,3)+kk)[mask]);val.append((sgn*D.ravel())[mask])
    return sparse.coo_matrix((np.concatenate(val),(np.concatenate(ra),np.concatenate(ca))),shape=(m,3*nf)).tocsr()
def block_pre(A,nf):
    G=A.T@A;ids=np.arange(3*nf).reshape(nf,3)
    block=np.empty((nf,3,3))
    for j in range(3):
        for k in range(3):block[:,j,k]=np.asarray(G[ids[:,j],ids[:,k]]).ravel()
    w,v=np.linalg.eigh(block);w=np.maximum(w,1e-7*np.maximum(w[:,-1:],1e-7))
    p=(v/np.sqrt(w)[:,None,:])@v.transpose(0,2,1)
    return sparse.bsr_matrix((p,np.arange(nf),np.arange(nf+1)),shape=(3*nf,3*nf)).tocsr()

def arc(d,r):
    return 2*r*np.arcsin(np.minimum(1.,d/(2*r)))
def work_bound(r,eps,nf,total,edges,D,d,Hvel,Hgrad,omega,hard_error=0.):
    er=np.r_[np.full(nf,eps),np.full(len(Hvel),hard_error)];i,j=edges.T
    err=er[i]+er[j];h=arc(d+err,r)
    if np.any(d+err>=2*r):return None
    table=sparse.coo_matrix((np.r_[h,h],(np.r_[i,j],np.r_[j,i])),shape=(len(total),len(total))).tocsr()
    dist=dijkstra(table,directed=False,indices=np.arange(nf,len(total)),min_only=True)[:nf]
    F=np.zeros_like(total);np.add.at(F,i,omega[:,None]*D);np.add.at(F,j,-omega[:,None]*D)
    ferr=np.zeros(len(total));np.add.at(ferr,i,abs(omega)*err);np.add.at(ferr,j,abs(omega)*err)
    work=abs(np.einsum('ij,ij->',F[nf:],Hvel))
    free=np.linalg.norm(F[:nf],axis=1)+ferr[:nf]
    if np.any((~np.isfinite(dist))&(free>1e-12)):return None
    dist=np.nan_to_num(dist,posinf=0)
    vh=float(np.linalg.norm(Hvel,axis=1).max())+hard_error;gh=float(np.linalg.norm(Hgrad,axis=(1,2)).max())+hard_error
    num=work-np.dot(ferr[nf:],np.linalg.norm(Hvel,axis=1)+hard_error)-hard_error*np.linalg.norm(F[nf:],axis=1).sum()-np.dot(free,vh+gh*dist)
    den=np.dot(abs(omega),h**4)/(12*r)+np.dot(free,.5*dist**2)
    return dict(candidate_minimum_geodesic_second_derivative=max(0.,float(num/max(den,1e-300))),
       hard_work=float(work),bounded_work_error=float(work-num),fourth_power_term=float(np.dot(abs(omega),h**4)/(12*r)),
       free_force_l21=float(free.sum()),worst_intrinsic_path_to_hard=float(dist.max()),position_error=eps,hard_position_speed_and_speed_derivative_error=hard_error)
def fit_one(source,count,extra,exact_lp):
    X,faces,uv,ring,H,V,Vs,Ve,T,E,r,*_=source
    ids,hi,nf,total,v,edges,D,d=build_mesh(X,uv,faces,ring,H,V,Vs,Ve,T,E,r,count,extra)
    A=mat(nf,edges,D);base=np.r_[np.zeros((nf,3)),v]
    rhs=np.einsum('ij,ij->i',D,base[edges[:,0]]-base[edges[:,1]])
    # Both the known rigid column test and the clamped nonrigid hard load
    # are evaluated using the identical chord assembly.
    rot=np.cross(np.array([.31,-.18,.21]),total)+[.7,.15,-.3]
    rig=np.einsum('ij,ij->i',D,rot[edges[:,0]]-rot[edges[:,1]])
    weighting=1/np.maximum(d*d,(.015*r)**2);B=A.multiply(weighting[:,None]).tocsr();b=weighting*rhs
    P=block_pre(B,nf);K=B@P
    res=lsmr(K,-b,atol=1e-10,btol=1e-10,maxiter=1500 if count else 2600)
    x=(P@res[0]).reshape(nf,3);raw=A@x.ravel()+rhs
    stress=weighting*weighting*raw;grad=np.stack([Vs[hi],Ve[hi]],axis=-1)
    diag=dict(vertices=nf,hard=len(v),edges=len(d),shortest=float(d.min()),median=float(np.median(d)),longest=float(d.max()),
       rigid_test=float(np.max(abs(rig)/d**2)),lsmr_stop=int(res[1]),iterations=int(res[2]),
       rms_chord_half_strain=float(np.sqrt(np.mean((raw/d**2)**2))),max_chord_half_strain=float(np.max(abs(raw)/d**2)),
       max_free_speed=float(np.max(np.linalg.norm(x,axis=1))),radius=r)
    opt=None
    if exact_lp:
        # C is min max 12r times chord work / h^4. The eps=0 stress dual
        # is optimal for this finite graph up to LP feasibility tolerances.
        hh=arc(d,r);scale=(12*r)/np.maximum(hh**4,1e-20);M=A.multiply(scale[:,None]).tocsr();b0=rhs*scale
        top=sparse.hstack([M,-np.ones((len(d),1))]);bot=sparse.hstack([-M,-np.ones((len(d),1))])
        lp=linprog(np.r_[np.zeros(3*nf),1.],A_ub=sparse.vstack([top,bot]).tocsr(),b_ub=np.r_[-b0,b0],
             bounds=[(None,None)]*(3*nf)+[(0,None)],method='highs',options={'time_limit':210})
        diag['lp_success']=bool(lp.success);diag['lp_status']=str(lp.message)
        if lp.success:
            opt=float(lp.fun);pot=-np.asarray(lp.ineqlin.marginals)
            stress=scale*(pot[:len(d)]-pot[len(d):])
    diag['lp_primal_C']=opt
    # Actual weights need no exact discrete equilibrium; the residual
    # free forces are paid by a registered shortest graph route.
    W=stress/max(1e-20,np.max(abs(stress)))
    diag['work']=[work_bound(r,t,nf,total,edges,D,d,v,grad,W,herr) for t,herr in ((0.,0.),(1e-7,1e-9),(1e-5,1e-7),(.0002,1e-6),(.002,1e-5))]
    return diag,dict(free_vertex_ids=ids,upper_ids=hi,point=total,true_hard_velocity=v,free_velocity=x,edges=edges,stress=W)
def main(inp,out,kind):
    src=hsource(inp,kind);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    reports=[]
    for count,extra,lp in [(320,True,True),(1050,True,False),(3600,True,False),(0,False,False)]:
        result,fields=fit_one(src,count,extra,lp);reports.append(result)
        np.savez_compressed(out/('registered-edge-work-'+str(count)+'.npz'),**fields)
        print('EDGE_WORK',json.dumps(result),flush=True)
    y,faces,uv,ring,H,V,Vs,Ve,T,E,r,err,reg,vreg=src
    # A separate raw PL-rim load diagnoses the difference between the
    # approximate cut and a zero-tolerance weld.
    ff=edges_from_face(faces);boundary=np.zeros(len(y),bool);boundary[ring]=True
    sep=np.sqrt(np.sum((y[ring]-reg)**2,axis=1))
    rep=dict(object=kind,source_vertices=len(y),source_faces=len(faces),raw_cut_nodes=len(ring),
       raw_cut_to_true_hard_max=err,raw_cut_to_true_hard_median=float(np.median(sep)),reference_reach=r,
       fixed_hard_count=len(H),comparison='genuine upper anchors; polyhedral displacements of sampled free points',
       graphs=reports)
    (out/'whole-cap-velocity-and-work.json').write_text(json.dumps(rep,indent=2))
    print('FULL_EDGE_WORK_RESULT',json.dumps(rep),flush=True)
if __name__=='__main__':main(*sys.argv[1:])

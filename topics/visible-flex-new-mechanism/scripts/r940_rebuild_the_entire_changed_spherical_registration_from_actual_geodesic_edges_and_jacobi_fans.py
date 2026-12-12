"""Refit all geodesic edges of a marked spherical triangulation and price both complete fan metrics."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack
from scipy.spatial import ConvexHull

import r940_short_geodesic_shooting_and_jacobi_fields_on_raw_physical_spherical_rays as geo
import r940_price_all_four_physical_layers_in_geometric_ray_coordinates_and_isolate_the_actual_focal_peaks as fourth

reg=fourth.reg
sel=fourth.sel


class Fifth:
    def __init__(self,root,cfg):
        self.old=fourth.Bridge(root,cfg)
        dat=np.load(next(root.rglob('whole-nine-true-distance-tree-and-physical-gram-correction-of-the-fifth-spherical-layer.npz')))
        self.params=dat;self.width=cfg['inner_window'];self.clock_data=self.old.clock
        c=self.clock_data;m=self.old.fourth['marks']
        self.clock=reg.Clock(m,reg.Kernel(c['sites'],m[1],float(c['rate'])));self.clock.steps=list(c['controls'])

    def image(self,t,q):
        return self.geometry(t,q)[0]

    def geometry(self,t,q):
        S=self.old.sample(t,q);z=self.params;ends=z['time_ends'];h=z['coeff']
        ww=np.where(ends==0,1-t,t);interior=(ends>0)&(ends<1);tau=ends[interior]
        ww[interior]=t*(1-t)/(tau*(1-tau))*np.exp(-.5*((t-tau)/self.width)**2)
        coeff=z['directions']*(ww*h)[:,None]
        ns=[np.interp(t,z['time'],z['normalizations'][:,k]) for k in (0,1)]
        F=sel.mover.WorldFields(S[0],z['centers'],float(z['width']))
        return sel.peakfit.material_price((S[0],S[1]),F,coeff,ns)

    def rays(self,t,p):
        return self.old.model.model.site(float(t),self.clock(float(t),p))[1]


def marked_sphere(model,level):
    pts=list(sel.bank.old.lat.loop.joint.sphere(level)[0]);pinned=[]
    for a in model.params['witness_initial']:
        d=np.linalg.norm(pts-a,axis=1);j=int(np.argmin(d))
        if d[j]>1e-10:pts.append(a);j=len(pts)-1
        pinned.append(j)
    pts=geo.unit(np.array(pts));faces=ConvexHull(pts).simplices.copy()
    for row in faces:
        if pts[row[0]]@np.cross(pts[row[1]],pts[row[2]])<0:row[1],row[2]=row[2],row[1]
    edges=np.array(sorted({tuple(sorted((i,j))) for a,b,c in faces for i,j in ((a,b),(b,c),(c,a))}))
    return pts,faces,edges,np.array(pinned)


def get_edges(sphere,q,edges,steps):
    path,err=sphere.shoot(q[edges[:,0]],q[edges[:,1]],steps)
    return path,sphere.length(path),err


def adjust(sphere,q,edges,pinned,reference,steps,rounds,trust):
    path,L,err=get_edges(sphere,q,edges,steps)
    if max(err)>1.e-5:return q,path,L,err,[]
    rows=[];m=len(edges);n=len(q)
    for it in range(rounds):
        res=np.log(L/reference);baseline=max(abs(res))
        jac=[];js=[];ii=[]
        for j,sg in [(0,-1),(1,1)]:
            side=0 if not j else -1;ids=edges[:,j];z=path[side]
            vel=sphere.differential(z[:,:3],z[:,3:6],False)[0]
            unitvel=geo.unit(vel);E=geo.tangent(q[ids])
            for k in (0,1):
                w=sphere.differential(q[ids],E[:,:,k],False)[0]
                jac.extend(sg*np.sum(w*unitvel,axis=1)/L);js.extend(2*ids+k);ii.extend(range(m))
        J=coo_matrix((jac,(ii,js)),shape=(m,2*n)).tocsr()
        A=vstack([hstack([J,-np.ones((m,1))]),hstack([-J,-np.ones((m,1))])]).tocsr()
        limits=[(-trust,trust)]*(2*n)+[(0,None)]
        for v in pinned:limits[2*v:2*v+2]=[(0,0),(0,0)]
        # Bound the displacement of every free vertex in its current tangent plane.
        sol=linprog(np.r_[np.zeros(2*n),1],A_ub=A,b_ub=np.r_[-res,res],bounds=limits,method='highs')
        if not sol.success:break
        direction=np.einsum('nri,ni->nr',geo.tangent(q),sol.x[:-1].reshape(-1,2))
        found=False
        for f in (1.,.5,.25):
            z=geo.unit(q+f*direction);z[pinned]=q[pinned];trial,V,E=get_edges(sphere,z,edges,steps)
            score=max(abs(np.log(V/reference)))
            if max(E)<1.e-5 and score<baseline-1.e-4:
                q,path,L,err=z,trial,V,E;rows.append([it,f,baseline,score,float(max(E))]);found=True;break
        if not found:break
    return q,path,L,err,rows


def price_fans(sphere,q,faces,edges,path,L,steps,sub,charges=False):
    eidx={tuple(v):i for i,v in enumerate(edges)};f=len(faces)
    A,B,C=faces.T
    j=np.array([eidx[tuple(sorted((b,c)))] for b,c in zip(B,C)])
    sign=np.where(B<=C,1.,-1.);sidx=np.arange(1,sub)*steps//sub
    xs=sidx/steps;ridx=xs.copy()
    jj=np.repeat(j,len(xs));si=np.tile(sidx,f);sg=np.repeat(sign,len(xs))
    idx=np.where(sg>0,si,steps-si);base=path[idx,jj]
    start=np.repeat(q[A],len(xs),axis=0);target=base[:,:3]
    radial,err=sphere.shoot(start,target,steps)
    ell=sphere.length(radial);end=radial[-1]
    v=sphere.differential(target,base[:,3:6]*sg[:,None],False)[0]
    u=sphere.differential(end[:,:3],end[:,3:6],False)[0];ellp=np.sum(geo.unit(u)*v,axis=1)
    opposite=L[jj];sch=opposite**2-ellp**2
    orientation=np.sum(target*np.cross(end[:,3:6],base[:,3:6]*sg[:,None]),axis=1)
    ratio=radial[sidx,:,6]/radial[-1,:,6][None,:]
    shape=(len(sidx),f,len(xs));G=np.zeros(shape+(2,2));G[...,0,0]=np.broadcast_to(ell**2,(len(sidx),len(ell))).reshape(shape)
    G[...,0,1]=G[...,1,0]=(ridx[:,None]*ell[None,:]*ellp[None,:]).reshape(shape)
    G[...,1,1]=((ridx[:,None]*ellp[None,:])**2+sch[None,:]*ratio**2).reshape(shape)
    flat=radial[sidx,:,:3].reshape(-1,3);K=sphere.differential(flat,np.zeros_like(flat))[2].reshape(shape)
    meta=dict(endpoint=float(max(err)),orientation=float(min(orientation)),
             jacobi=float(radial[1:,:,6].min()),schur=float(min(sch)),ell_min=float(min(ell)),
             determinant=float(np.linalg.det(G).min()))
    scaled=K*ell.reshape(1,f,-1)**2
    if not charges:return G,scaled,meta
    be=np.sqrt(np.maximum(sch,0.));j1=radial[-1,:,6];dj=radial[-1,:,7]
    moment=(be/ell*(1-dj/j1)).reshape(f,-1)
    primitive=((be/ell)[None,:]*(ratio/ridx[:,None]-1)).reshape(shape)
    return G,scaled,meta,moment,primitive


def interval_prices(grams):
    G=np.stack(grams);shape=G.shape
    flat=G.reshape(len(G),-1,2,2);positive=(np.linalg.det(flat)>0).all(axis=0)
    if not positive.any():return [None,None,0,int(len(positive))]
    flat=flat[:,positive];root=np.linalg.cholesky(flat[0]);inv=np.linalg.inv(root);R=inv[None,...]@flat@np.swapaxes(inv,-1,-2)[None,...]
    E=np.linalg.eigvalsh(R);return [float(E.min()),float(E.max()),int(positive.sum()),int(len(positive))]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    model=Fifth(root,cfg);p,faces,edges,pinned=marked_sphere(model,cfg['level']);times=cfg['times'];targets=None
    original=[];adjusted=[];records=[];orig_K=[];best_K=[];nodes=[];displacements=[]
    for it,tt in enumerate(times):
        t=float(tt);sphere=geo.PhysicalSphere(lambda q:model.image(t,q),cfg['grid'])
        q=model.rays(t,p);oldpath,oldL,err=get_edges(sphere,q,edges,cfg['steps'])
        if targets is None:targets=oldL.copy()
        G,k,meta=price_fans(sphere,q,faces,edges,oldpath,oldL,cfg['steps'],cfg['fan_subdivision'])
        original.append(G);orig_K.append(k);qold=q.copy()
        if it:q,path,L,E,h=adjust(sphere,q,edges,pinned,targets,cfg['steps'],cfg['rounds'],cfg['trust'])
        else:q,path,L,E,h=q,oldpath,oldL,err,[]
        if h:g2,k2,ref=price_fans(sphere,q,faces,edges,path,L,cfg['steps'],cfg['fan_subdivision'])
        else:g2,k2,ref=G,k,meta.copy()
        adjusted.append(g2);best_K.append(k2);nodes.append(q)
        dot=np.sum(qold*q,axis=1)
        if min(dot)<=0:raise ArithmeticError('the corrected vertex left its original hemisphere')
        disp=q/dot[:,None]-qold;disp[pinned]=0.;displacements.append(disp)
        rec=dict(time=t,faces=len(faces),edges=len(edges),fixed_material_vertices=list(map(int,pinned)),
             raw_edge=float(max(abs(np.log(oldL/targets)))),new_edge=float(max(abs(np.log(L/targets)))),
             raw_endpoint=float(max(err)),new_endpoint=float(max(E)),old_fan=meta,new_fan=ref,history=h,
             raw_at_fixed_nodes=float(np.max(abs(qold[pinned]-q[pinned]))),
             old_spectrum=interval_prices(original),new_spectrum=interval_prices(adjusted),
             old_scaled_curvature_difference=float(abs(k-orig_K[0]).max()),
             new_scaled_curvature_difference=float(abs(k2-best_K[0]).max()))
        records.append(rec);print('MARKED TRUE GEODESIC FANS',json.dumps(rec),flush=True)
        np.savez_compressed(out/'true-registered-physical-geodesic-triangles-and-fitted-material-vertices.npz',
               original_grams=original,changed_grams=adjusted,original_scaled_curvatures=orig_K,changed_scaled_curvatures=best_K,
               material=p,physical_ray_vertices=nodes,triangles=faces,edges=edges,pinned=pinned,reference_edges=targets,
               reports=np.array(json.dumps(records)))
    audited=[];stats=[];audK=[]
    for tt in cfg['audit_times']:
        t=float(tt);qold=model.rays(t,p)
        j=min(len(times)-2,max(0,int(np.searchsorted(times,t,side='right')-1)));w=(t-times[j])/(times[j+1]-times[j])
        d=(1-w)*displacements[j]+w*displacements[j+1]
        d-=qold*np.sum(qold*d,axis=1)[:,None];q=geo.unit(qold+d);q[pinned]=qold[pinned]
        sphere=geo.PhysicalSphere(lambda z:model.image(t,z),cfg['audit_grid'])
        path,L,err=get_edges(sphere,q,edges,cfg['audit_steps'])
        if not audited:l0=L.copy()
        G,k,meta=price_fans(sphere,q,faces,edges,path,L,cfg['audit_steps'],cfg['audit_fan_subdivision'])
        audited.append(G);audK.append(k)
        z=dict(time=t,edge_resid=float(max(abs(np.log(L/l0)))),shooting=float(max(err)),fan=meta,spectrum=interval_prices(audited),
               scaled_curvature_difference=float(abs(k-audK[0]).max()))
        stats.append(z);print('INDEPENDENT INTEGRATED RAY FANS',json.dumps(z),flush=True)
        np.savez_compressed(out/'independent-finer-physical-geodesic-fans-through-the-continuous-vertex-clock.npz',
                   grams=audited,scaled_curvatures=audK,displacements=displacements,pinned=pinned,times=cfg['audit_times'][:len(stats)],
                   stats=np.array(json.dumps(stats)))
if __name__=='__main__':main()

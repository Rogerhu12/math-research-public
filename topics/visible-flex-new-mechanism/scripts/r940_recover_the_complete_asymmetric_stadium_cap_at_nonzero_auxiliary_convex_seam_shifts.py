"""Build shifted two-cap convex realization seeds for the complete asymmetric stadium disk.

The common rim is an intrinsic flat-cylinder arclength grid. All nodes on each
side, including both pole nodes, are physical unknowns. Inner-target chord
approximations, flat-collar exact lengths, and independent diagonal / normal /
convexity diagnostics are saved separately; this is a numerical seed.
"""
from pathlib import Path
import argparse
import importlib.util
import json
import time
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.optimize import least_squares

def module(root):
    p=root/'r940_evaluate_the_complete_asymmetric_plane_cut_stadium_caps_with_physical_six_jets_and_two_regular_material_charts.py'
    sp=importlib.util.spec_from_file_location('asymmetric_reference',p)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

def sample_cap(m,s,nr):
    # Every angular material line sees its own two smoothed transitions.
    tr,st,_,_=m.transition_nodes(s,0.)
    broad=np.linspace(m.SEAM,np.pi/2,101)
    narrow=np.arctan(1.38/m.B)
    theta=[];labels=[]
    for a in s:
        t=np.unique(np.r_[broad,narrow,tr[st==a]])
        theta.extend(t);labels.extend(np.full_like(t,a))
    theta=np.array(theta);labels=np.array(labels)
    data=m.evaluate_in_chunks(theta,labels,0.)
    all_a=[]; row_s=[]
    for a in s:
        take=labels==a;ts=theta[take];pos=data['jets'][take,0]
        dist=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(pos,axis=0),axis=1))]
        j=np.argmin(abs(ts-narrow))
        lengths=np.r_[0.,np.linspace(dist[j],dist[-1],nr)]
        all_a.append(np.interp(lengths,dist,ts));row_s.append(np.full(nr+1,a))
    alpha=np.array(all_a).T;sgrid=np.array(row_s).T
    f=m.evaluate_in_chunks(alpha.ravel(),sgrid.ravel(),0.)
    shape=alpha.shape
    xyz=f['jets'][:,0].reshape(*shape,3);normal=f['N'].reshape(*shape,3)
    return xyz,normal,alpha

def topology(n,nr):
    # rim shared, then independent rings and one pole on each disk.
    ring=np.arange(n);idx=[[ring],[ring]];count=n
    for side in range(2):
        for k in range(1,nr):
            idx[side].append(np.arange(count,count+n));count+=n
        idx[side].append(np.full(n,count));count+=1
    idx=np.array(idx);faces=[];diags=[];sides=[];flat=[]
    for side in range(2):
        for row in range(nr):
            lo=idx[side,row];up=idx[side,row+1]
            for j in range(n):
                jj=(j+1)%n
                tri=[(lo[j],lo[jj],up[j])]
                if row+1<nr:
                    tri.append((lo[jj],up[jj],up[j]))
                    diags.append((lo[j],up[jj],side,row,j))
                for t in tri:
                    faces.append(t);sides.append(side);flat.append(row==0)
    return idx,np.array(faces),np.array(diags),np.array(sides),np.array(flat),count

def mesh(m,n,nr,t,info):
    ids,faces,diag,sides,flat,count=info
    base_s=np.arange(n)*m.PERIOD/n
    blocks=[sample_cap(m,(base_s+shift)%m.PERIOD,nr) for shift in (0.,t)]
    pos=[];norm=[];a_list=[];h=m.WALL_END
    for side,(xyz,nn,aa) in enumerate(blocks):
        if side:
            xyz=xyz.copy();nn=nn.copy();xyz[:,:,1]=2*h-xyz[:,:,1];nn[:,:,1]*=-1
        p=np.zeros((count,3));k=p.copy()
        p[ids[side].ravel()]=xyz.reshape(-1,3);k[ids[side].ravel()]=nn.reshape(-1,3)
        pos.append(p);norm.append(k);a_list.append(aa)
    pts=pos[0].copy();pts[ids[1,1:].ravel()]=pos[1][ids[1,1:].ravel()]
    # Store targets and exact constant-metric rows in a shared edge dictionary.
    ed={};held={};orientation=faces.copy()
    for ii,(tri,si,is_flat) in enumerate(zip(faces,sides,flat)):
        rr=pos[si][tri]; direction=norm[si][tri].sum(axis=0)
        if np.cross(rr[1]-rr[0],rr[2]-rr[0])@direction<0:
            orientation[ii]=tri[[0,2,1]]
        for i,j in zip(tri,np.roll(tri,-1)):
            key=tuple(sorted((i,j)))
            if key in ed:continue
            length=np.linalg.norm(pos[si][j]-pos[si][i])
            if is_flat:
                row=ids[si,0:2]
                ki,ji=np.argwhere(row==i)[0];kj,jj=np.argwhere(row==j)[0]
                ds=(0 if ji==jj else m.PERIOD/n)
                length=np.hypot(ds,.04*(kj-ki))
            ed[key]=length
    for i,j,si,row,jj in diag:
        measured=np.linalg.norm(pos[si][i]-pos[si][j])
        if row==0:measured=np.hypot(m.PERIOD/n,.04)
        held[tuple(sorted((i,j)))]=measured
    return pts,orientation,np.array(list(ed)),np.array(list(ed.values())),np.array(list(held)),np.array(list(held.values())),np.asarray(a_list),np.asarray([v for v in norm])

def row_structure(edges):
    return (np.repeat(np.arange(len(edges)),6),
            np.column_stack([3*edges[:,0,None]+np.arange(3),
                             3*edges[:,1,None]+np.arange(3)]).ravel())

def fit(x,edges,target,held,h_target,maxeval):
    # Include a quarter-weight independent diagonal in the row fit; save a
    # second actual-midpoint diagnostic using patches / frame after the fit.
    e=np.vstack((edges,held));tar=np.r_[target,h_target]
    w=np.r_[np.ones(len(edges)),np.full(len(held),.32)]
    row,col=row_structure(e)
    def fx(p):
        p=p.reshape(-1,3)
        return w*(np.linalg.norm(p[e[:,1]]-p[e[:,0]],axis=1)-tar)/tar
    def jac(p):
        p=p.reshape(-1,3);d=p[e[:,1]]-p[e[:,0]]
        v=w[:,None]*d/(np.linalg.norm(d,axis=1)*tar)[:,None]
        val=np.column_stack((-v,v)).ravel()
        return coo_matrix((val,(row,col)),shape=(len(e),p.size)).tocsr()
    res=least_squares(fx,x.ravel(),jac=jac,method='trf',max_nfev=maxeval,
                      ftol=2e-9,xtol=2e-9,gtol=5e-9,tr_solver='lsmr',
                      tr_options={'maxiter':150,'atol':2e-6,'btol':2e-6})
    return res.x.reshape(-1,3),dict(nfev=int(res.nfev),optimality=float(res.optimality),cost=float(res.cost))

def reports(x,faces,ids):
    tr=x[faces];cross=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0])
    lens=np.linalg.norm(cross,axis=1)
    nf=cross/np.maximum(lens,1e-15)[:,None]
    vn=np.zeros_like(x)
    for i in range(3):np.add.at(vn,faces[:,i],cross)
    vn/=np.maximum(np.linalg.norm(vn,axis=1),1e-15)[:,None]
    links=[set() for _ in x]
    for i,j,k in faces:
        links[i].update((j,k));links[j].update((i,k));links[k].update((i,j))
    ks=[];condition=[];kposition=[]
    for ii,nb in enumerate(links):
        nb=np.array(list(nb));e=x[nb]-x[ii];u=e[np.argmax(np.linalg.norm(e,axis=1))]
        u=u-(u@vn[ii])*vn[ii];u/=max(1e-14,np.linalg.norm(u));v=np.cross(vn[ii],u)
        mat=np.column_stack((e@u,e@v));de=vn[nb]-vn[ii]
        ss=np.linalg.lstsq(mat,np.column_stack((de@u,de@v)),rcond=None)[0]
        ks.append(np.linalg.eigvalsh((ss+ss.T)/2));kposition.append(ii)
        condition.append(np.linalg.cond(mat))
    # Global convex support check via farthest support of each face normal.
    outside=[]
    for a in range(0,len(faces),160):
        b=min(len(faces),a+160)
        outside.extend((np.max(nf[a:b]@x.T,axis=1)-
                        np.einsum('ij,ij->i',nf[a:b],tr[a:b,0])).tolist())
    return vn,np.asarray(ks),np.asarray(condition),np.array(outside),lens

def execute(root,out):
    m=module(root);out.mkdir(parents=True,exist_ok=True);log=[]
    for n,nr,steps in ((32,8,65),(64,14,75)):
        info=topology(n,nr);ids=info[0];x=None;prior=0.
        for frac in (0.,1/64,1/32,1/16,1/8,3/16,1/4):
            t=frac*m.PERIOD
            p,tri,e,target,de,dtarg,a,Nref=mesh(m,n,nr,t,info)
            if x is None:x=p
            before=time.monotonic();x,st=fit(x,e,target,de,dtarg,steps)
            # Restore pole midpoint/rigid translation; no additional shape change.
            mid=(x[ids[0,-1,0]]+x[ids[1,-1,0]])/2
            x=x-mid+np.array([0,m.WALL_END,0])
            vn,ks,cond,outside,area=reports(x,tri,ids)
            rim=x[ids[0,0]];half=n//2
            lengths=np.linalg.norm(rim[:half]-rim[half:],axis=1)
            err=np.linalg.norm(x[e[:,0]]-x[e[:,1]],axis=1)/target-1
            derr=np.linalg.norm(x[de[:,0]]-x[de[:,1]],axis=1)/dtarg-1
            tag=f'cap-shift-n{n}-k{int(round(frac*64)):02d}'
            file=out/(tag+'.npz')
            np.savez_compressed(file,xyz=x,normal=vn,principal_discrete=ks,
                material_s=np.arange(n)*m.PERIOD/n,shift=t,alpha=a,ring_vertex=ids,
                faces=tri,edges=e,target_length=target,other_diagonal=de,
                other_target=dtarg,edge_relative=err,diagonal_relative=derr,
                face_support_defect=outside,face_area2=area,condition=cond,
                true_unmoved_cap_vertex_normal=Nref)
            row=dict(n=n,nr=nr,phase_fraction=frac,t=t,seconds=time.monotonic()-before,
                    **st,rim_weak=float(lengths[0]),rim_strong=float(lengths[n//4]),
                    edge_max=float(abs(err).max()),edge_rms=float(np.mean(err**2)**.5),
                    diagonal_max=float(abs(derr).max()),negative_k=float(ks.min()),
                    largest_k=float(ks.max()),convex_support_error=float(outside.max()),
                    normal_vs_true_at_zero=(float(np.max(np.linalg.norm(vn[ids[0].ravel()]-Nref[0,ids[0].ravel()],axis=1))) if frac==0 else None),
                    min_area2=float(area.min()),file=file.name)
            log.append(row);print('COMPLETE_SHIFTED_AUXILIARY_DISKS',json.dumps(row),flush=True)
            (out/'actual-convex-cap-glue-seeds.json').write_text(json.dumps(log,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--root',type=Path,required=True)
    pa.add_argument('--out',type=Path,required=True);a=pa.parse_args();execute(a.root,a.out)

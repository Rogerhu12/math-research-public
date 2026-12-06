"""Restore the complete initial stadium and the five exact common-belt fields.
Use only the prescribed |v|<=.30 material at later times. The return and cap are free.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
MIR=np.array([1.,-1.,1.]);R0=.9499;RF=.90;KFAC=np.sqrt(1.000001/.999999)
def mirror(a):return a*MIR
def true_belt(f,si,vi,ix,sign):
    J=f['jets'];N=f['N'];Y=J[vi[:,None],si[None,:],0].reshape(-1,3);n=N[vi[:,None],si[None,:]].reshape(-1,3)
    return np.where(sign[:,None]<0,mirror(Y[ix]),Y[ix]),np.where(sign[:,None]<0,mirror(n[ix]),n[ix])
def loss(a,L,r):
    v=np.minimum(a,L/(2*r));return r*(v-np.sin(a)+np.sin(a-v))
def run(rdir,cdir,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    sample=[0,2,4,6,8];az=256
    with np.load(Path(rdir)/'negative-whole-circle-0.npz') as init:
        gsize=len(init['s']);si=np.arange(az)*gsize//az;vi=np.array(sample)
        xx=np.arange(len(si)*len(vi));keep=np.arange(len(si),len(xx))
        ix=np.r_[xx,keep];sign=np.r_[np.ones(len(xx)),-np.ones(len(keep))]
        Y0,N0=true_belt(init,si,vi,ix,sign);s=init['s'][si];per=float(init['angular_period'])
        u=np.broadcast_to(s,(len(vi),len(s))).ravel()[ix];v=np.broadcast_to(init['v'][vi,None],(len(vi),len(s))).ravel()[ix]*sign
    with np.load(Path(cdir)/'closed-transverse-caps-0.npz') as initcap:
        middle=initcap['jets'][:,:,0];C=initcap['cap'];th=initcap['cap_angles']
        # Fill angular gaps in the saved actual cap. Linear interpolation points would not be on the surface.
        # The saved cap includes 57 full uniform ray latitudes and 17 additional rows on the true rounding.
        P=np.vstack((middle.reshape(-1,3),C.reshape(-1,3)));P=np.vstack((P,mirror(P)))
        labels=np.r_[np.repeat(initcap['v']>.30000001,middle.shape[1]),np.full(C.size//3,2)]
        labels=np.r_[labels,labels]
    _,cell=np.unique(np.floor(P/.099).astype(int),axis=0,return_index=True)
    cloud=np.vstack((Y0,P[np.sort(cell)]));typ=np.r_[np.zeros(len(Y0),dtype=np.int16),labels[np.sort(cell)]]
    ij=cKDTree(cloud).query_pairs(.54,output_type='ndarray');dd=np.linalg.norm(cloud[ij[:,0]]-cloud[ij[:,1]],axis=1)
    length=2*R0*np.arcsin((dd+1e-7)/(2*R0));a,b=ij.T
    mat=csr_matrix((np.r_[length,length],(np.r_[a,b],np.r_[b,a])),shape=(len(cloud),len(cloud)))
    n=len(Y0);D=np.empty((n,n));pre=np.empty((n,len(cloud)),dtype=np.int32)
    for j in range(0,n,40):
        ii=np.arange(j,min(j+40,n));A,B=dijkstra(mat,indices=ii,return_predecessors=True)
        D[ii]=A[:,:n];pre[ii]=B
    if not np.all(np.isfinite(D)):raise ArithmeticError('initial graph disconnected')
    du=abs(u[:,None]-u[None,:]);du=np.minimum(du,per-du)
    intrinsic_belt_lb=np.hypot(du,v[:,None]-v[None,:])
    genuine=D<intrinsic_belt_lb-.015
    np.savez_compressed(out/'initial-closed-stadium-paths.npz',D=D,Y0=Y0,N0=N0,s=u,v=v,cloud=cloud,
        type=typ,predecessor=pre,true_cap_shortcut=genuine,si=si,vi=vi,ix=ix,sign=sign)
    result=[];sphere_directions=np.eye(3)
    for j in range(5):
        with np.load(Path(rdir)/f'negative-whole-circle-{j}.npz') as dd:
            Y,N=true_belt(dd,si,vi,ix,sign);phase=float(dd['phase'])
        maxima={};mins={};count=0
        def row(name,A,mask,off):
            if not mask.any():return
            v0=np.where(mask,A,-np.inf);p,q=np.unravel_index(np.argmax(v0),A.shape);val=float(v0[p,q])
            if val>maxima.get(name,[-1e300])[0]:maxima[name]=[val,int(off+p),int(q)]
        for i in range(0,n,48):
            ii=np.arange(i,min(i+48,n));d=Y[None,:,:]-Y[ii,None,:];z=np.linalg.norm(d,axis=-1)
            q=D[ii]*KFAC;W=np.divide(d,np.maximum(z,1e-70)[:,:,None])
            g=genuine[ii];use=(intrinsic_belt_lb[ii]>1.0)&(np.arange(n)[None,:]>ii[:,None]);count+=int((g&use).sum())
            src=N[ii,None,:];tgt=N[None,:,:]
            direct=z-q
            c=np.clip(np.sum(src*tgt,axis=-1),-1,1);nv=RF*np.arccos(c)-q
            for tag,A in [('chord',direct),('normal_arc',nv)]:
                row(tag,A,use,i);row(tag+'_cap',A,g&use,i)
            # The projection may be more restrictive in an oblique direction than in the chord direction.
            aa=np.sum(W*src,axis=-1);bb=np.sum(W*tgt,axis=-1)
            gs=(src-aa[:,:,None]*W)*np.sign(aa)[:,:,None];gt=(tgt-bb[:,:,None]*W)*np.sign(bb)[:,:,None]
            candidates=[W]+[W+sc*F for sc in (.20,.50,1.) for F in (gs,gt,(gs+gt)/2)]
            best=np.full(z.shape,-np.inf)
            for ww in candidates:
                w=ww/np.maximum(np.linalg.norm(ww,axis=-1)[:,:,None],1e-70)
                aa=np.arcsin(np.clip(abs(np.sum(w*src,axis=-1)),0,1));bb=np.arcsin(np.clip(abs(np.sum(w*tgt,axis=-1)),0,1))
                best=np.maximum(best,np.sum(d*w,axis=-1)+loss(aa,q,RF)+loss(bb,q,RF)-q)
            row('tangent_plane',best,use,i);row('tangent_plane_cap',best,g&use,i)
        paths={}
        for tag,(cost,a,b) in maxima.items():
            chain=[b];s0=b
            while s0!=a:
                s0=int(pre[a,s0])
                if s0<0 or len(chain)>len(cloud):raise ArithmeticError('bad predecessor')
                chain.append(s0)
            paths[tag]=dict(from_v=float(v[a]),to_v=float(v[b]),from_s=float(u[a]),to_s=float(u[b]),length=float(D[a,b]),
               chord=float(np.linalg.norm(Y[a]-Y[b])),count=len(chain),through_cap=int(sum(typ[x]==2 for x in chain)),chain=chain)
        report=dict(phase=phase,price=maxima,shortcut_count=count,paths=paths);result.append(report)
        print('COMPLETE_STADIUM_CAP_PATHS',json.dumps({k:v for k,v in report.items() if k!='paths'},separators=(',',':')),flush=True)
    summary=dict(vertices=len(cloud),receivers=n,undirected_edges=len(ij),graph_radius=R0,necessary_terminal_radius=RF,rows=result)
    print('STADIUM_PATH_LEDGER',len(cloud),n,len(ij),flush=True)
    (out/'full-cap-path-ledger.json').write_text(json.dumps(summary,separators=(',',':')))
if __name__=='__main__':run(*sys.argv[1:])

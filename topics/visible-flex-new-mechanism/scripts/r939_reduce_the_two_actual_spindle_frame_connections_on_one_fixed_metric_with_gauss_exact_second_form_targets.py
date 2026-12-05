"""Fit real surface derivatives to determinant-preserving second forms on the actual initial metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r939_repair_the_focal_curvatures_and_opposed_ball_centers_of_the_actual_pole_separated_spindle_at_fixed_initial_metric as repair

des, lib, tr = repair.des, repair.lib, repair.tr
orders = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


def dot(a,b):
    return np.sum(a*b,axis=-1)


def moving_frame(Y):
    p,q=Y[1],Y[2]
    length=np.sqrt(dot(p,p))
    t1=p/length[:,None]
    c=np.cross(p,q)
    n=c/np.sqrt(dot(c,c))[:,None]
    t2=np.cross(n,t1)
    E=np.stack((t1,t2,n),axis=-1)
    D=np.zeros((len(p),2,2),dtype=Y.dtype)
    D[:,0,0]=length;D[:,0,1]=dot(t1,q);D[:,1,1]=dot(t2,q)
    b=np.stack((dot(n,Y[3]),dot(n,Y[4]),dot(n,Y[4]),dot(n,Y[5])),axis=-1).reshape(-1,2,2)
    gamma=np.stack((dot(t2,Y[3]),dot(t2,Y[4])),axis=-1)/length[:,None]
    return E,D,b,gamma


def par(k,U):
    return (U*k[:,None,:])@tr(U)


def spow(A,p):
    vals,U=np.linalg.eigh(A)
    return par(vals**p,U)


def soft_positive(A,sign):
    vals,U=np.linalg.eigh(sign*A)
    # A C2 positive floor agrees with the input above .25. The positivity sign is fixed by the cap.
    x=np.clip((vals-.12)/.13,0,1)
    y=.12+.13*x**3*(6+x*(-8+3*x))
    return par(np.where(vals>=.25,vals,y),U)


def matexp_sym(A,weight):
    vals,U=np.linalg.eigh(A)
    return par(np.exp(weight[:,None]*np.log(vals)),U)


def measured(Y,f0,weights):
    E,D,b,gamma=moving_frame(Y)
    _,D0,b0,gamma0=f0
    inv=np.linalg.inv(D0);actual=np.linalg.inv(D)
    H=tr(inv)@b@actual
    spin=(tr(inv)@(gamma-gamma0)[:,:,None])[:,:,0]
    length=D@inv-np.eye(2)
    columns=np.concatenate((H.reshape(-1,4)*weights[0],
                            spin*weights[1],length.reshape(-1,4)*weights[2]),axis=1)
    return columns,H,E


def gauss_target(Y,f0,s,cfg):
    _,D0,b0,_=f0
    inv=np.linalg.inv(D0)
    S0=tr(inv)@b0@inv
    _,H,_=measured(Y,f0,[1,1,1]);H=(H+tr(H))*.5
    hard=abs(s)>=cfg['connection_hard']
    sign=1 if np.mean(np.trace(S0[hard],axis1=1,axis2=2))>0 else -1
    A=soft_positive(S0,sign);D=soft_positive(H,sign)
    D*=np.sqrt(np.linalg.det(A)/np.linalg.det(D))[:,None,None]
    root=spow(A,.5);ri=np.linalg.inv(root)
    transfer=ri@spow(root@D@root,.5)@ri
    w=np.clip((abs(s)-(cfg['connection_hard']-.35))/.35,0,1)
    w=w**3*(10+w*(-15+6*w))
    T=matexp_sym(transfer,w)
    # Congruence remains in SL(2) for all amplitudes and all parabolic ranks.
    generators=np.array([[[1.,0],[0,-1.]],[[0.,1],[0,0]],[[0.,0],[1,0]]])
    for _ in range(cfg['connection_projection_steps']):
        S=tr(T)@S0@T
        elastic=S-H
        Ks=np.stack([tr(V)@S+S@V for V in generators],axis=-1).reshape(-1,4,3)
        rhs=-tr(Ks)@elastic.reshape(-1,4,1)
        v=np.linalg.solve(tr(Ks)@Ks+.003*np.eye(3),rhs)[:,:,0]
        # Smooth bounded update and a zero update on the true cap.
        v*=((1-w)/np.sqrt(1+np.sum(v*v,axis=1)/.28**2))[:,None]
        h=np.exp(v[:,0]);step=np.zeros_like(T)
        step[:,0,0]=h*(1+v[:,1]*v[:,2]);step[:,0,1]=h*v[:,1]
        step[:,1,0]=v[:,2]/h;step[:,1,1]=1/h
        T=T@step
    S=tr(T)@S0@T
    k0=np.linalg.eigvalsh(S0);actual=np.linalg.eigvalsh(S)
    summary=dict(determinant_error=float(abs(np.linalg.det(S)-np.linalg.det(S0)).max()),
        transfer_det_error=float(abs(np.linalg.det(T)-1).max()),
        hard_second_difference=float(abs((S-H)[hard]).max()),
        positive=int(np.sum(k0[:,0]>1e-6)),negative=int(np.sum(k0[:,1]<-1e-6)),
        indefinite=int(np.sum((k0[:,0]<-1e-6)&(k0[:,1]>1e-6))),
        near_parabolic=int(np.sum(np.min(abs(k0),axis=1)<=1e-6)),
        near_zero_rank=int(np.sum(np.max(abs(k0),axis=1)<=1e-6)),
        largest_transfer=float(np.linalg.svd(T,compute_uv=False)[:,0].max()),
        curvature_target=float(abs(actual).max()),curvature_reference=float(abs(k0).max()))
    return S,T,summary


def basis(z,cfg):
    kn=lib.knots(dict(deform_end=6.26,deform_cells=cfg['connection_cells']))
    return lib.material_basis(z['s'],z['u'],kn,cfg['connection_angles'],orders)


def temporal(t):
    return np.array([t*t,4*t*t*(1-t),16*t*t*(1-t)**2])


def differentiate(Y,f0,weights):
    # The reference and fitted second form stay fixed in the inner physical step.
    # Ordinary bilinear products, not conjugate products, define the analytic extension.
    out=[]
    for k in range(1,6):
        block=[]
        for a in range(3):
            wet=Y.astype(complex)
            wet[k,:,a]+=1e-27j
            block.append(measured(wet,f0,weights)[0].imag/1e-27)
        out.append(np.stack(block,axis=-1))
    return np.stack(out,axis=2)


def linear(z,it,idx,cfg,cache):
    Y=z['jets'][it]
    f0=moving_frame(z['jets'][0]);w=cfg['connection_weights']
    S,T,report=gauss_target(Y,f0,z['s'],cfg)
    values,H,E=measured(Y,f0,w)
    target=np.zeros_like(values);target[:,:4]=S.reshape(-1,4)*w[0]
    diff=values-target
    if cache is not None:
        np.savez_compressed(cache,S=S,T=T,position=values[:,6:],connection=diff[:,:6],ids=idx)
    Yi=Y[:,idx];F=tuple(v[idx] for v in f0)
    jac=differentiate(Yi,F,w)
    bands=[]
    for j in range(diff.shape[1]):
        ax=[]
        for a in range(3):
            A=sum(lib.scale(z['basis'][k+1][idx],jac[:,j,k,a]) for k in range(5))
            ax.append(A)
        spatial=sparse.hstack(ax,format='csr')
        bands.append(sparse.hstack([t*spatial for t in temporal(z['times'][it])],format='csr'))
    return sparse.vstack(bands,format='csr'),-diff[idx].T.ravel(),report


def advance(z,x,a):
    coeff=x.reshape(3,3,-1)
    Y=z['jets'].copy()
    for i,t in enumerate(z['times']):
        c=np.einsum('k,kab->ba',temporal(t),coeff)
        for j,B in enumerate(z['basis']):
            Y[i,j]+=a*(B@c)
    if not np.array_equal(Y[0],z['jets'][0]):raise ArithmeticError('frozen initial immersion changed')
    hard=abs(z['s'])>6.30211
    if not np.array_equal(Y[:,:,hard],z['jets'][:,:,hard]):raise ArithmeticError('hard-cap jets changed')
    return {**z,'jets':Y}

def topology(z):
    from scipy.spatial import Delaunay
    from scipy.sparse.csgraph import dijkstra
    s=z['s'];u=np.mod(z['u'],2*np.pi)
    _,keep=np.unique(np.round(np.column_stack((s,u)),12),axis=0,return_index=True)
    q=np.column_stack((s[keep],u[keep]))
    cover=np.vstack([q+[0,2*np.pi*j] for j in (-1,0,1)])
    mesh=Delaunay(cover)
    tri=mesh.simplices
    cent=cover[tri].mean(axis=1)
    tri=tri[(cent[:,1]>=0)&(cent[:,1]<2*np.pi)]
    tri=keep[tri%len(q)]
    valid=(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])
    tri=tri[valid]
    e=np.unique(np.sort(np.vstack((tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]])),axis=1),axis=0)
    i,j=e.T
    du=(u[j]-u[i]+np.pi)%(2*np.pi)-np.pi
    dist=np.hypot(s[j]-s[i],du)
    G=sparse.csr_matrix((np.tile(dist,2),(np.r_[i,j],np.r_[j,i])),shape=(len(s),len(s)))
    paths=[]
    for v in np.arange(8)*np.pi/4:
        delta=(u[keep]-v+np.pi)%(2*np.pi)-np.pi
        a=keep[np.argmin((s[keep]+6.48)**2+delta**2+100*(s[keep]>-6.303))]
        b=keep[np.argmin((s[keep]-6.48)**2+delta**2+100*(s[keep]<6.303))]
        _,pred=dijkstra(G,directed=False,indices=int(a),return_predecessors=True)
        path=[int(b)]
        while path[-1]!=a:
            prev=int(pred[path[-1]])
            if prev<0 or len(path)>len(keep):raise ValueError('disconnected cap-to-cap graph')
            path.append(prev)
        paths.append(path[::-1])
    return tri,paths


def develop(z,it,S,topo):
    Y0=z['jets'][0];Y=z['jets'][it]
    E0,D0,b0,g0=moving_frame(Y0);E,D,b,g=moving_frame(Y);iv=np.linalg.inv(D0)
    S0=tr(iv)@b0@iv
    components=(S-S0)@D0
    omega=E0[:,:,0,None]*components[:,1,None,:]-E0[:,:,1,None]*components[:,0,None,:]
    def edges(a,b):
        ds=z['s'][b]-z['s'][a]
        du=(z['u'][b]-z['u'][a]+np.pi)%(2*np.pi)-np.pi
        rv=.5*((omega[a,:,0]+omega[b,:,0])*ds[:,None]+(omega[a,:,1]+omega[b,:,1])*du[:,None])
        rel=Rotation.from_rotvec(rv)
        dx=Rotation.from_rotvec(.5*rv).apply(Y0[0,b]-Y0[0,a])
        return rel,dx
    tri,paths=topo
    A,x=edges(tri[:,0],tri[:,1]);B,y=edges(tri[:,1],tri[:,2]);C,w=edges(tri[:,2],tri[:,0])
    rot=(A*B*C).magnitude();trans=np.linalg.norm(x+A.apply(y)+(A*B).apply(w),axis=1)
    result=[]
    Q=E@tr(E0)
    for p in paths:
        a=np.array(p[:-1]);b=np.array(p[1:])
        R,dx=edges(a,b)
        targ=Rotation.from_matrix(Q[p[-1]])
        live=Rotation.from_matrix(Q[p[0]])
        x=Y[0,p[0]].copy()
        for j in range(len(dx)):
            x+=live.apply(dx[j]);live=live*R[j]
        result.append(dict(start=p[0],end=p[-1],edges=len(a),ang=float((targ.inv()*live).magnitude()),
                           position=float(np.linalg.norm(x-Y[0,p[-1]]))))
    return dict(triangles=len(tri),rotation_max=float(rot.max()),rotation_rms=float(np.mean(rot**2)**.5),
                translation_max=float(trans.max()),translation_rms=float(np.mean(trans**2)**.5),
                paths=result)


def check(z,cfg,times,geometry=True,topo=None):
    f0=moving_frame(z['jets'][0]);rows=[]
    for it in times:
        Y=z['jets'][it]; S,T,rec=gauss_target(Y,f0,z['s'],cfg)
        v,H,E=measured(Y,f0,[1,1,1]);res=v.copy();res[:,:4]-=S.reshape(-1,4)
        rec.update(t=float(z['times'][it]),rms_connection=float(np.mean(np.sum(res[:,:6]**2,axis=1))**.5),
                max_connection=float(np.linalg.norm(res[:,:6],axis=1).max()),
                rms_position_equation=float(np.mean(np.sum(v[:,6:]**2,axis=1))**.5))
        if topo is not None:rec['development']=develop(z,it,S,topo)
        rows.append(rec)
    whole=repair.maxima(z,cfg)[0] if geometry else {}
    whole.update(connection_rows=rows,connection=max(r['rms_connection'] for r in rows),
                 position=max(r['rms_position_equation'] for r in rows))
    return whole


def select_times(z,targets):
    return np.unique(np.argmin(abs(z['times'][:,None]-np.asarray(targets)[None,:]),axis=0))


def run(cfg,out):
    report=dict(parent=47533301168,steps=[],baseline=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    zs=[des.arrays(f'localfilm/fixed-initial-local-spindle-{i}.npz') for i in range(5)]
    tops=[]
    for i,z in enumerate(zs):
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=basis(z,cfg);top=topology(z);tops.append(top)
        tri,paths=top
        np.savez_compressed(out/f'material-network-{i}.npz',triangles=tri,**{f'path{k}':p for k,p in enumerate(paths)})
        report['baseline'].append(check(z,cfg,select_times(z,[0,.25,.5,.75,1]),True,top));save()
    bounds=lambda r:{k:max(j[k] for j in r) for k in ('e','k','ball','connection','position')}
    print('GAUSS_FIXED_FRAME_BASE',json.dumps(bounds(report['baseline'])),flush=True)
    for stage in range(cfg['connection_steps']):
        mats=[];rhs=[];cur=[]
        for i,z in enumerate(zs[:2]):
            times=select_times(z,cfg['connection_times'])
            cur.append(check(z,cfg,times))
            n=len(z['s']);ids=np.unique(np.linspace(0,n-1,min(cfg['connection_nodes'],n),dtype=int))
            for it in times:
                A,b,res=linear(z,it,ids,cfg,out/f'target-{stage}-{i}-{it}.npz')
                mats.append(A);rhs.append(b)
        A=sparse.vstack(mats,format='csr');b=np.concatenate(rhs);base=bounds(cur)
        sparse.save_npz(out/f'actual-connection-system-{stage}.npz',A)
        np.save(out/f'actual-connection-rhs-{stage}.npy',b)
        scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),.18)
        dx=lsmr(A@sparse.diags(1/scale),b,damp=cfg['connection_regularization'],
                atol=2e-6,btol=2e-6,maxiter=cfg['connection_iterations'])
        x=dx[0]/scale
        np.save(out/f'actual-connection-direction-{stage}.npy',x)
        rec=dict(incoming=base,rows=A.shape[0],cols=A.shape[1],nnz=A.nnz,krylov=int(dx[2]),trials=[])
        report['steps'].append(rec);save()
        score=lambda q:q['connection']+.45*q['e']+.08*q['k']+2*q['ball']+.2*q['position']
        best=score(base);winner=0.
        for f in cfg['connection_scales']:
            trial=[]
            for z in zs[:2]:
                view=advance(z,x,f)
                trial.append(check(view,cfg,select_times(view,cfg['connection_times'])))
            val=bounds(trial);rec['trials'].append(dict(scale=f,**val));save()
            if (val['connection']<base['connection']-1e-7 and val['e']<=base['e']+1e-4 and
                  val['k']<=base['k']+.001 and val['ball']<=base['ball']+.00002 and score(val)<best):
                winner=f;best=score(val);rec['selected']=dict(scale=f,**val)
        print('GAUSS_FIXED_FRAME_STEP',json.dumps(rec),flush=True)
        if not winner:break
        for i,z in enumerate(zs):zs[i]=advance(z,x,winner)
    for i,z in enumerate(zs):
        val=check(z,cfg,select_times(z,[0,.25,.5,.75,1]),True,tops[i]);report['final'].append(val)
        np.savez_compressed(out/f'gauss-developed-physical-spindle-{i}.npz',
                **{k:v for k,v in z.items() if k not in ('whiten','basis')})
        save()
        terminal=val['connection_rows'][-1]
        print('GAUSS_FIXED_FRAME_END',json.dumps(dict(layout=i,**bounds([val]),transfer=terminal)),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

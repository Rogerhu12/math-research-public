"""Measure and correct the full interior strip obtained by radial development of the fixed physical metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import linalg,sparse
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r939_fit_eight_complete_cap_pose_returns_on_the_fixed_spindle_metric_and_reuse_the_actual_cartesian_connection_matrix as roots

lie,lib,des,tr=roots.lie,roots.lib,roots.des,roots.tr


def grid(z,nr,na,phase):
    target_s=np.linspace(-6.51,6.51,nr)
    target_u=(np.arange(na)+phase)*2*np.pi/na
    ss,uu=np.meshgrid(target_s,target_u,indexing='ij')
    tree=cKDTree(np.column_stack((z['s'],np.cos(z['u']),np.sin(z['u']))))
    _,ind=tree.query(np.column_stack((ss.ravel(),np.cos(uu.ravel()),np.sin(uu.ravel()))))
    ind=ind.reshape(nr,na)
    for row,mask in ((0,z['s']<-6.303),(-1,z['s']>6.303)):
        candidates=np.flatnonzero(mask)
        if not len(candidates):raise ValueError('missing genuine cap slice')
        pts=np.column_stack((z['s'][candidates],np.cos(z['u'][candidates]),np.sin(z['u'][candidates])))
        addresses=np.column_stack((ss[row],np.cos(uu[row]),np.sin(uu[row])))
        _,pick=cKDTree(pts).query(addresses)
        ind[row]=candidates[pick]
    if np.min(np.diff(z['s'][ind],axis=0))<=0 or len(np.unique(ind))!=ind.size:
        raise ValueError('actual material strip repeats a node or crosses its radial order')
    if np.max(z['s'][ind[0]])>=-6.303 or np.min(z['s'][ind[-1]])<=6.303:
        raise ValueError('both material ends must be inside the true caps')
    a=(np.roll(z['u'][ind],-1,axis=1)-z['u'][ind]+np.pi)%(2*np.pi)-np.pi
    if np.min(a)<=0 or np.max(a)>.9:raise ValueError('angular labels invert on the registered strip')
    return ind


def strip_frame(z,old,i,it,ind,cfg,steps):
    ids=ind.ravel();path=[np.arange(k,ids.size,ind.shape[1]) for k in range(ind.shape[1])]
    source=Path(f'returnfilm/returned-tensor-{i}-{it}.npz')
    if i<2 and source.exists():
        with np.load(source) as tab:
            if len(tab['s'])!=len(z['s']) or not np.array_equal(tab['s'],z['s']):
                raise ValueError('complete target archive has a different material layout')
            S=tab['S'][ids]
    else:
        Y=old['jets'][it][:,ids];s=z['s'][ids]
        F0=lie.moving_frame(z['jets'][0][:,ids])
        S,_,_=lie.gauss_target(Y,F0,s,cfg)
        for c in steps:S=roots.update(S,roots.factors(z['previous_basis'][ids],float(z['times'][it]),c))
    E0,D0,b0,_=lie.moving_frame(z['jets'][0][:,ids])
    E,D,b,_=lie.moving_frame(z['jets'][it][:,ids])
    iv=np.linalg.inv(D0)
    return dict(s=z['s'][ids],u=z['u'][ids],t=float(z['times'][it]),Q=E@tr(E0),
        E0=E0,D0=D0,S0=tr(iv)@b0@iv,S=S,paths=path,X0=z['jets'][0,0,ids],
        Y=z['jets'][it,0,ids],B=z['scalar'][ids],index=ids,it=int(it),grid=tuple(ind.shape))


def hats(v):
    d=np.zeros((len(v),3,3))
    d[:,0,1]=-v[:,2];d[:,0,2]=v[:,1];d[:,1,0]=v[:,2]
    d[:,1,2]=-v[:,0];d[:,2,0]=-v[:,1];d[:,2,1]=v[:,0]
    return d


def jac(w):
    a=np.linalg.norm(w,axis=1);big=a>1e-4;k=hats(w)
    b=.5-a*a/24;c=1/6-a*a/120
    b[big]=(1-np.cos(a[big]))/(a[big]**2)
    c[big]=(a[big]-np.sin(a[big]))/(a[big]**3)
    return np.eye(3)+b[:,None,None]*k+c[:,None,None]*(k@k)


def edge(f,omega,domega,a,b):
    delta=np.column_stack((f['s'][b]-f['s'][a],(f['u'][b]-f['u'][a]+np.pi)%(2*np.pi)-np.pi))
    w=(.5*(omega[a]+omega[b])@delta[:,:,None])[:,:,0]
    R=Rotation.from_rotvec(w).as_matrix();half=Rotation.from_rotvec(.5*w).as_matrix()
    dx=(half@(f['X0'][b]-f['X0'][a])[:,:,None])[:,:,0]
    if domega is None:return R,dx,None,None
    A=.5*(domega[a]@delta[:,None,:,None])[...,0]
    C=.5*(domega[b]@delta[:,None,:,None])[...,0]
    dw=(A[:,:,:,None]*f['B'][a].toarray()[:,None,None,:]+C[:,:,:,None]*
        f['B'][b].toarray()[:,None,None,:]).transpose(0,2,1,3).reshape(len(a),3,-1)
    return R,dx,jac(w)@dw,-hats(dx)@jac(.5*w)@(.5*dw)


def strip(f,S,cfg,derive):
    nr,na=f['grid'];ls=np.arange(nr*na).reshape(nr,na)
    om=roots.omega(f,S);dom=None
    if derive:
        G=f['D0'];E=f['E0'];dS=tr(roots.gens)[None]@S[:,None]+S[:,None]@roots.gens[None]
        comp=dS@G[:,None]
        dom=E[:,None,:,0,None]*comp[:,:,1,None,:]-E[:,None,:,1,None]*comp[:,:,0,None,:]
    R=f['Q'][ls[0]].copy();X=f['Y'][ls[0]].copy()
    n=3*f['B'].shape[1]
    omD=np.zeros((na,3,n));xD=np.zeros_like(omD)
    Xall=[X.copy()];Rall=[R.copy()];vals=[];js=[];rot_list=[];e_list=[];grams=[]
    for k in range(1,nr):
        a,b=ls[k-1],ls[k]
        rel,dx,wD,dD=edge(f,om,dom,a,b)
        seg=(R@dx[:,:,None])[:,:,0]
        if derive:
            xD=xD-hats(seg)@omD+R@dD
            omD=omD+R@wD
        X=X+seg;R=R@rel
        Xall.append(X.copy());Rall.append(R.copy())
        a=ls[k];b=np.roll(a,-1)
        rel,dx,wD,dD=edge(f,om,dom,a,b)
        pred=R@rel;trial=X+(R@dx[:,:,None])[:,:,0]
        right=np.roll(R,-1,axis=0);nextX=np.roll(X,-1,axis=0)
        mismatch=right@tr(pred)
        turn=Rotation.from_matrix(mismatch).as_rotvec()
        gap=nextX-trial
        ell=np.linalg.norm(f['X0'][b]-f['X0'][a],axis=1)
        if np.min(ell)<1e-6:raise ValueError('degenerate transverse sampled chord')
        gap=gap/ell[:,None];turn=turn/ell[:,None]
        rot_list.extend(np.linalg.norm(turn,axis=1));e_list.extend(np.linalg.norm(gap,axis=1))
        weight=1/np.sqrt((nr-1)*na)
        vals.append(weight*np.concatenate((cfg['strip_spin']*turn,gap),axis=1).ravel())
        # A finite-chord Gram (both material edges can have a radial and angular component).
        D0=np.stack((f['X0'][ls[k]]-f['X0'][ls[k-1]],f['X0'][b]-f['X0'][a]),axis=-1)
        Dy=np.stack((X-Xall[k-1],nextX-X),axis=-1)
        P=tr(np.linalg.inv(np.linalg.cholesky(tr(D0)@D0)))
        grams.extend(np.abs(np.linalg.eigvalsh(tr(Dy@P)@(Dy@P))-1).max(axis=1))
        if derive:
            predOm=omD+R@wD
            predX=xD-hats((R@dx[:,:,None])[:,:,0])@omD+R@dD
            rr=np.linalg.solve(jac(turn*ell[:,None]),np.roll(omD,-1,axis=0)-mismatch@predOm)
            xx=np.roll(xD,-1,axis=0)-predX
            js.append((weight*np.concatenate((cfg['strip_spin']*rr,xx),axis=1)/ell[:,None,None]).reshape(-1,n))
    endR=R@tr(f['Q'][ls[-1]])
    turn=Rotation.from_matrix(endR).as_rotvec();gap=X-f['Y'][ls[-1]]
    w=cfg['strip_end_weight']/np.sqrt(na)
    vals.append(w*np.concatenate((cfg['strip_spin']*turn,gap),axis=1).ravel())
    if derive:
        js.append(w*np.concatenate((cfg['strip_spin']*np.linalg.solve(jac(turn),omD),xD),axis=1).reshape(-1,n))
        rows=np.vstack(js);rows=np.hstack([a*rows for a in lie.temporal(f['t'])])
    else:rows=None
    rec=dict(transverse_rms=float(np.mean(np.square(e_list))**.5),transverse_max=float(max(e_list)),
             spin_rms=float(np.mean(np.square(rot_list))**.5),chord_gram_max=float(max(grams)),
             terminal_distance=float(np.linalg.norm(gap,axis=1).max()),
             terminal_rotation=float(np.linalg.norm(turn,axis=1).max()),
             max_curvature_target=float(abs(np.linalg.eigvalsh(S)).max()))
    return np.concatenate(vals),rows,rec,np.stack(Xall),np.stack(Rall)

def geometry_stats(frames,cfg):
    total=[];rows=[]
    for f in frames:
        r,_,rec,_,_=strip(f,f['S'],cfg,False);total.append(r);rows.append(rec)
    return float(np.mean(np.concatenate(total)**2)**.5),rows


def tensor_fit(frames,cfg,out,rep,save):
    count=9*frames[0]['B'].shape[1];accepted=[]
    for j in range(cfg['strip_stages']):
        data=[strip(f,f['S'],cfg,True) for f in frames]
        r=np.concatenate([a[0] for a in data]);J=np.vstack([a[1] for a in data])
        rec=dict(before=float(np.mean(r*r)**.5),incoming=[a[2] for a in data],trials=[])
        rep['tensor'].append(rec);save()
        if j==0:
            # Centered-difference the complete prefix Jacobian at the first trained time.
            f=frames[0];rng=np.random.default_rng(18971);v=rng.normal(size=count);v/=np.linalg.norm(v)
            d=roots.factors(f['B'],f['t'],v);h=4e-6
            fd=(strip(f,roots.update(f['S'],h*d),cfg,False)[0]-
                  strip(f,roots.update(f['S'],-h*d),cfg,False)[0])/(2*h)
            rep['prefix_fd_relative']=float(np.linalg.norm(fd-data[0][1]@v)/max(1e-14,np.linalg.norm(fd)))
            print('SPINDLE_PREFIX_FINITE_DIFFERENCE',rep['prefix_fd_relative'],flush=True)
            save()
            if rep['prefix_fd_relative']>4e-5:raise ArithmeticError('signed strip matrix validation failed')
        scale=np.maximum(np.linalg.norm(J,axis=0),.08);M=J/scale
        x=-linalg.solve(M.T@M+cfg['strip_damp']**2*np.eye(count),M.T@r,assume_a='pos')/scale
        np.savez_compressed(out/f'prefix-system-{j}.npz',normal=M.T@M,scaled_rhs=M.T@r,
                            scale=scale,unscaled_direction=x,physical_residual=r)
        best=rec['before'];winner=0.
        maxk=max(a['max_curvature_target'] for a in rec['incoming'])
        bestpos=max(a['terminal_distance'] for a in rec['incoming'])
        for a in cfg['strip_scales']:
            rr=[];summ=[];mx=0.
            for f in frames:
                v=roots.factors(f['B'],f['t'],a*x);S=roots.update(f['S'],v)
                vals,_,s,_,_=strip(f,S,cfg,False);rr.append(vals);summ.append(s)
                mx=max(mx,float(abs(v).max()))
            val=float(np.mean(np.concatenate(rr)**2)**.5)
            trial=dict(scale=a,rms=val,spatial_increment=mx,
                target_curvature=max(v['max_curvature_target'] for v in summ),
                terminal_distance=max(v['terminal_distance'] for v in summ),
                transverse=max(v['transverse_rms'] for v in summ))
            rec['trials'].append(trial)
            if (val<best-1e-7 and mx<.45 and trial['target_curvature']<=maxk+.047
                        and trial['terminal_distance']<=bestpos+.05):
                winner=a;best=val;rec['selected']=trial
        save();print('SPINDLE_PREFIX_FIT',json.dumps({k:rec[k] for k in rec if k!='incoming'}),flush=True)
        if not winner:break
        step=winner*x;accepted.append(step)
        for f in frames:f['S']=roots.update(f['S'],roots.factors(f['B'],f['t'],step))
        np.save(out/'accepted-strip-moment-controls.npy',np.stack(accepted))
    return accepted


def target_jets(f,S,cfg,z):
    _,_,rec,X,R=strip(f,S,cfg,False)
    nr,na=f['grid'];i=f['index'];Y0=z['jets'][0][:,i]
    Tg=tr(f['D0'])@(S-f['S0'])@f['D0']
    target=Y0.copy();target[3]+=Tg[:,0,0,None]*f['E0'][:,:,2]
    target[4]+=Tg[:,0,1,None]*f['E0'][:,:,2];target[5]+=Tg[:,1,1,None]*f['E0'][:,:,2]
    target=np.einsum('nij,knj->kni',R.reshape(-1,3,3),target);target[0]=X.reshape(-1,3)
    A=R[-1]@tr(f['Q'].reshape(nr,na,3,3)[-1]);upper=z['poles'][f['it'],1]
    Y=f['Y'].reshape(nr,na,3)[-1]
    pole=X[-1]-(A@(Y-upper)[:,:,None])[:,:,0]
    U,_,V=linalg.svd(A.mean(axis=0));rot=U@np.diag([1,1,np.linalg.det(U@V)])@V
    pole_mean=pole.mean(axis=0)
    rec.update(angular_pose_spread=float(Rotation.from_matrix(A@rot.T).magnitude().max()),
        inferred_pole_spread=float(np.linalg.norm(pole-pole_mean,axis=1).max()),
        inferred_polar_distance=float(np.linalg.norm(pole_mean-z['poles'][f['it'],0])),
        physical_prescribed_polar_distance=float(np.linalg.norm(upper-z['poles'][f['it'],0])))
    return target,rec


def actual_fit(zs,groups,cfg,out,rep,save):
    mats=[];lhs=[];differ=[]
    w=np.asarray(cfg['strip_jet_weight'])
    for z,fs in zip(zs[:2],groups[:2]):
        for f in fs:
            i=f['index'];target,_=target_jets(f,f['S'],cfg,z)
            initial,_=target_jets(f,f['initial_target'],cfg,z)
            Y=z['jets'][f['it']][:,i]
            # A common B-spline position supplies all six requested derivatives.
            for k in range(6):
                J=sparse.kron(sparse.eye(3),z['basis'][k][i]*w[k],format='csr')
                mats.append(sparse.hstack([v*J for v in lie.temporal(f['t'])],format='csr'))
                lhs.append(w[k]*(target[k]-Y[k]).T.ravel())
                differ.append(w[k]*(target[k]-initial[k]).T.ravel())
    A=sparse.vstack(mats,format='csr')
    Rhs=np.stack((np.concatenate(lhs),np.concatenate(differ)),axis=1)
    sparse.save_npz(out/'all-developed-physical-jet-rows.npz',A)
    np.save(out/'all-developed-physical-jet-rhs.npy',Rhs)
    norm=np.maximum(np.asarray(A.power(2).sum(axis=0)).ravel(),.18**2)
    M=(A.T@A).toarray()+np.diag(cfg['strip_world_damp']**2*norm+1e-7);fac=linalg.cho_factor(M)
    goal={k:max(a[k] for a in rep['baseline_physical'][:3]) for k in ('e','k','ball')}
    rows=[roots.limit_rows(z,it,goal,cfg) for z in zs[:3] for it,t in enumerate(z['times']) if t>0]
    L=sparse.vstack([a for a,b in rows],format='csr');lim=np.concatenate([b for a,b in rows])
    lens=np.sqrt(np.asarray(L.power(2).sum(axis=1)).ravel());keep=lens>1e-8
    const_violation=int(np.sum((~keep)&(lim<0)))
    L=lib.scale(L[keep],1/lens[keep]).toarray();lim=lim[keep]/lens[keep]
    H=linalg.cho_solve(fac,L.T);D=L@H+np.eye(len(lim))*cfg['dual_relax']
    sparse.save_npz(out/'new-current-physical-safeguards.npz',sparse.csr_matrix(L))
    outrec=dict(rows=A.shape[0],dim=A.shape[1],nnz=A.nnz,safety=len(lim),constant_violation=const_violation,solves=[])
    rep['world']=outrec;save()
    win=None;best=goal['e']+.31*goal['k']+4*goal['ball']
    for j,name in enumerate(('absolute','change')):
        x0=linalg.cho_solve(fac,A.T@Rhs[:,j]);prior=L@x0-lim
        def dual(v):
            y=D@v
            return .5*(v@y)-prior@v,y-prior
        sol=minimize(dual,np.zeros(len(lim)),method='L-BFGS-B',jac=True,bounds=[(0,None)]*len(lim),
                     options={'maxiter':cfg['dual_iterations'],'ftol':3e-13})
        x=x0-H@sol.x
        np.savez_compressed(out/f'world-{name}-direction.npz',coeff=x,dual=sol.x,rhs=lim)
        rec=dict(name=name,dual_iterations=int(sol.nit),max_normalized_slack=float((L@x-lim).max()),trials=[])
        outrec['solves'].append(rec)
        for a in cfg['strip_world_scales']:
            stats=[lie.repair.maxima(lie.advance(z,x,a),cfg)[0] for z in zs[:3]]
            m=lie.repair.compact(stats);rec['trials'].append(dict(scale=a,**m))
            score=m['e']+.31*m['k']+4*m['ball']
            if (m['e']<=goal['e']+2e-5 and m['k']<=goal['k']+.0001 and
                     m['ball']<=goal['ball']+2e-6 and score<best-2e-7):
                win=a*x;best=score;outrec['selected']=dict(name=name,scale=a,**m)
        save()
    print('SPINDLE_PREFIX_WORLD',json.dumps(outrec),flush=True)
    return win


def run(cfg,out):
    rep=dict(parent=47535230662,tensor=[],baseline_physical=[],layouts=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    zs=[des.arrays(f'returnfilm/pose-controlled-physical-spindle-{i}.npz') for i in range(5)]
    old=json.loads(Path('returnfilm/summary.json').read_text());steps=np.load('returnfilm/accepted-pose-controls.npy')
    rep['baseline_physical']=[{k:v['physical'][k] for k in ('e','k','ball','k0')} for v in old['layouts']]
    groups=[]
    for i,z in enumerate(zs):
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=lie.basis(z,cfg)
        z['previous_basis']=roots.scalar_basis(z,cfg)
        z['scalar']=roots.scalar_basis(z,{**cfg,'return_cells':cfg['strip_cells'],'return_angles':cfg['strip_angles']})
        before=des.arrays(f'gaussprevious/gauss-developed-physical-spindle-{i}.npz')
        nr,na=cfg['strip_dimensions'][i];ind=grid(z,nr,na,.19+i*.113)
        np.save(out/f'strip-material-nodes-{i}.npy',ind)
        fs=[]
        for it in lie.select_times(z,cfg['strip_times']):
            f=strip_frame(z,before,i,it,ind,cfg,steps)
            f['initial_target']=f['S'].copy();fs.append(f)
        groups.append(fs)
    train=groups[0]+groups[1];changes=tensor_fit(train,cfg,out,rep,save)
    for fs in groups[2:]:
        for f in fs:
            for step in changes:f['S']=roots.update(f['S'],roots.factors(f['B'],f['t'],step))
    dx=actual_fit(zs,groups,cfg,out,rep,save)
    if dx is not None:np.save(out/'accepted-developed-spatial-step.npy',dx)
    for i,(z,fs) in enumerate(zip(zs,groups)):
        rr=[];initial=[]
        for f in fs:
            Y,reading=target_jets(f,f['S'],cfg,z)
            Yold,r0=target_jets(f,f['initial_target'],cfg,z)
            rr.append(reading);initial.append(r0)
            np.savez_compressed(out/f'developed-strip-{i}-{f["it"]}.npz',s=f['s'],u=f['u'],t=f['t'],
                        requested_jets=Y,S=f['S'],baseline_target=f['initial_target'])
        if dx is not None:z=lie.advance(z,dx,1.)
        m=lie.repair.maxima(z,cfg)[0]
        rep['layouts'].append(dict(initial=initial,new=rr,physical=m));save()
        np.savez_compressed(out/f'signed-strip-physical-movie-{i}.npz',
                  **{k:v for k,v in z.items() if k not in ('basis','whiten','scalar','previous_basis')})
        print('SPINDLE_PREFIX_RESULT',json.dumps(dict(layout=i,initial_end=initial[-1],end=rr[-1],
                  physical={k:m[k] for k in ('e','k','ball','k0')})),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

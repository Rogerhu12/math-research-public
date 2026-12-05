"""Use one periodic rotation field, close its position form and fit a physical C2 spindle on the fixed metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import linalg,sparse
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

import r939_drive_the_full_interior_spindle_strip_by_its_signed_relative_pose_and_position_moments_and_develop_the_physical_two_jets as prefix

roots,lie,lib,des,tr=prefix.roots,prefix.lie,prefix.lib,prefix.des,prefix.tr


def polar(Y0,Y):
    E0,D0,_,_=lie.moving_frame(Y0);E,D,_,_=lie.moving_frame(Y)
    H=D@np.linalg.inv(D0)
    c=H[:,0,0]+H[:,1,1];s=H[:,1,0]-H[:,0,1];d=np.sqrt(c*c+s*s)
    V=np.zeros_like(E);V[:,0,0]=V[:,1,1]=c/d;V[:,0,1]=-s/d;V[:,1,0]=s/d;V[:,2,2]=1
    return E@V@tr(E0)


def coframe(z,it,ids,shape,cfg):
    Y0=z['jets'][0][:,ids];Y=z['jets'][it][:,ids]
    R=polar(Y0,Y);der=[]
    for k,ix in enumerate(((3,4),(4,5))):
        a=Y0.astype(complex);b=Y.astype(complex)
        a[1:3]+=1e-25j*Y0[list(ix)];b[1:3]+=1e-25j*Y[list(ix)]
        der.append(polar(a,b).imag*1e25)
    P0=Y0[1:3].transpose(1,0,2);p=Y[1:3].transpose(1,0,2)
    H0=Y0[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    h=Y[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    A=np.einsum('nij,nkj->nki',R,P0)
    D=np.einsum('nij,nabj->nabi',R,H0)+np.einsum('anij,nbj->nabi',np.stack(der),P0)
    B=[a[ids].toarray() for a in z['rotbasis']]
    err=np.abs(np.einsum('nai,nbi->nab',A,A)-np.einsum('nai,nbi->nab',P0,P0)).max()
    if err>1e-11:raise ArithmeticError('polarized reference coframe changed metric')
    hard=abs(z['s'][ids])>=cfg['connection_hard']
    return dict(s=z['s'][ids],u=z['u'][ids],P0=P0,Y0=Y0,Y=Y,p=p,h=h,A=A,D=D,
                B=B,t=float(z['times'][it]),it=it,idx=ids,shape=shape,
                hard_coframe=float(abs((A-p)[hard]).max()),hard_second=float(abs((D-h)[hard]).max()))


def rotate(f,c):
    w=np.einsum('k,kab->ba',lie.temporal(f['t']),c.reshape(3,3,-1))
    v=f['B'][0]@w;R=Rotation.from_rotvec(v).as_matrix()
    dv=np.stack([a@w for a in f['B'][1:3]],axis=-1)
    spin=(prefix.jac(v)@dv).transpose(0,2,1)
    A=np.einsum('nij,nkj->nki',R,f['A'])
    D=np.einsum('nij,nabj->nabi',R,f['D'])+np.cross(spin[:,:,None,:],A[:,None,:,:])
    return A,D,float(np.linalg.norm(v,axis=1).max())


def edge(f,A,D,left,right,deriv,hermite=True):
    l=left.ravel();r=right.ravel()
    delta=np.column_stack((f['s'][r]-f['s'][l],(f['u'][r]-f['u'][l]+np.pi)%(2*np.pi)-np.pi))
    dd=np.einsum('na,nb->nab',delta,delta)
    total=np.zeros((len(l),3));B=f['B']
    if deriv:J=np.zeros((len(l),3,3*B[0].shape[1]))
    for ix,sg in ((l,1),(r,-1)):
        v=np.einsum('nai,na->ni',A[ix],delta)
        j=np.einsum('nabi,nab->ni',D[ix],dd)
        vref=np.einsum('nai,na->ni',f['p'][ix],delta)
        jref=np.einsum('nabi,nab->ni',f['h'][ix],dd)
        w=sg/12 if hermite else 0.
        total+=.5*(v-vref)+w*(j-jref)
        if deriv:
            b=B[0][ix];db=B[1][ix]*delta[:,0,None]+B[2][ix]*delta[:,1,None]
            M=(-.5*prefix.hats(v)-w*prefix.hats(j))[:,:,:,None]*b[:,None,None,:]
            M-=w*prefix.hats(v)[:,:,:,None]*db[:,None,None,:]
            J+=M.reshape(len(l),3,-1)
    return total.reshape(*left.shape,3),J.reshape(*left.shape,3,-1) if deriv else None


def read(f,A,D,cfg,deriv=False,hermite=True):
    nr,na=f['shape'];ix=np.arange(nr*na).reshape(nr,na)
    radial,rJ=edge(f,A,D,ix[:-1],ix[1:],deriv,hermite)
    top=ix[1:];other=np.roll(top,-1,axis=1)
    across,aJ=edge(f,A,D,top,other,deriv,hermite)
    shift=np.concatenate((np.zeros((1,na,3)),np.cumsum(radial,axis=0)))
    e=np.roll(shift[1:],-1,axis=1)-shift[1:]-across
    length=np.linalg.norm(f['Y0'][0][other]-f['Y0'][0][top],axis=-1)
    normalized=e/length[:,:,None]
    # Derivative end averages give a local test independent of the finite prefix quadrature.
    curl=D[:,1,0]-D[:,0,1];ar=np.linalg.norm(np.cross(f['P0'][:,0],f['P0'][:,1]),axis=1)
    clen=curl/ar[:,None]
    wa=1/np.sqrt((nr-1)*na);wb=cfg['rotation_end_weight']/np.sqrt(na)
    wc=cfg['rotation_curl_weight']/np.sqrt(nr*na)
    vals=np.concatenate((wa*normalized.ravel(),wb*shift[-1].ravel(),wc*clen.ravel()))
    if deriv:
        sJ=np.concatenate((np.zeros_like(rJ[:1]),np.cumsum(rJ,axis=0)))
        a=(np.roll(sJ[1:],-1,axis=1)-sJ[1:]-aJ)/length[:,:,None,None]
        B=f['B']
        # d(curl)=eta cross curl + eta_u cross As - eta_s cross Au.
        c=(-prefix.hats(curl)[:,:,:,None]*B[0][:,None,None,:]
            -prefix.hats(A[:,0])[:,:,:,None]*B[2][:,None,None,:]
            +prefix.hats(A[:,1])[:,:,:,None]*B[1][:,None,None,:])
        c=(c/ar[:,None,None,None]).reshape(len(ar),3,-1)
        J0=np.vstack((wa*a.reshape(-1,a.shape[-1]),wb*sJ[-1].reshape(-1,a.shape[-1]),
                       wc*c.reshape(-1,a.shape[-1])))
        J=np.hstack([t*J0 for t in lie.temporal(f['t'])])
    else:J=None
    rec=dict(transverse_max=float(np.linalg.norm(normalized,axis=-1).max()),
             transverse_rms=float(np.mean(np.sum(normalized**2,axis=-1))**.5),
             end_max=float(np.linalg.norm(shift[-1],axis=-1).max()),
             end_translation_mean=shift[-1].mean(axis=0).tolist(),
             end_angular_spread=float(np.linalg.norm(shift[-1]-shift[-1].mean(axis=0),axis=1).max()),
             local_curl_rms=float(np.mean(np.sum(clen*clen,axis=-1))**.5),
             local_curl_max=float(np.linalg.norm(clen,axis=1).max()),
             hard_position_form_error=f['hard_coframe'],hard_coframe_derivative_error=f['hard_second'])
    return vals,J,rec,shift
def fit_rotors(frames,cfg,out,rep,save):
    steps=[];n=9*frames[0]['B'][0].shape[1]
    for k in range(cfg['rotation_steps']):
        vals=[read(f,f['A'],f['D'],cfg,True) for f in frames]
        r=np.concatenate([x[0] for x in vals]);J=np.vstack([x[1] for x in vals])
        if k==0:
            f=frames[0];v=np.random.default_rng(93149).normal(size=n);v/=np.linalg.norm(v)
            h=3e-6;Ap,Dp,_=rotate(f,h*v);Am,Dm,_=rotate(f,-h*v)
            fd=(read(f,Ap,Dp,cfg)[0]-read(f,Am,Dm,cfg)[0])/(2*h)
            rep['rotation_fd_relative']=float(np.linalg.norm(fd-vals[0][1]@v)/max(1e-13,np.linalg.norm(fd)))
            save();print('GLOBAL_ROTOR_DERIVATIVE',rep['rotation_fd_relative'],flush=True)
            if rep['rotation_fd_relative']>1e-5:raise ArithmeticError('rotation position-primitive derivative')
        norms=np.maximum(np.linalg.norm(J,axis=0),.025);M=J/norms
        H=M.T@M+cfg['rotation_damp']**2*np.eye(n)
        step=-linalg.solve(H,M.T@r,assume_a='pos')/norms
        np.savez_compressed(out/f'global-rotation-step-{k}.npz',normal=H,scaled_rhs=M.T@r,
                            norms=norms,stage_direction=step)
        best=float(np.mean(r*r)**.5);rec=dict(before=best,trials=[]);win=0
        for a in cfg['rotation_scales']:
            vv=[];row=[];angle=0
            for f in frames:
                A,D,an=rotate(f,a*step);angle=max(angle,an)
                val,_,d,_=read(f,A,D,cfg);vv.append(val);row.append(d)
            rms=float(np.mean(np.concatenate(vv)**2)**.5)
            trial=dict(a=a,rms=rms,rotation=angle,end=max(d['end_max'] for d in row),
                  transverse=max(d['transverse_max'] for d in row),curl=max(d['local_curl_max'] for d in row))
            rec['trials'].append(trial)
            if angle<.26 and rms<best-2e-9:best=rms;win=a;rec['selected']=trial
        rep['rotations'].append(rec);save();print('GLOBAL_ROTOR_FIT',json.dumps(rec),flush=True)
        if not win:break
        x=win*step;steps.append(x);np.save(out/'accepted-global-rotations.npy',np.stack(steps))
        for f in frames:f['A'],f['D'],_=rotate(f,x)
    return steps


def developed(f,cfg):
    _,_,row,shift=read(f,f['A'],f['D'],cfg)
    Y=f['Y'];A,D=f['A'],f['D']
    P=np.stack((Y[0]+shift.reshape(-1,3),A[:,0],A[:,1],D[:,0,0],.5*(D[:,0,1]+D[:,1,0]),D[:,1,1]))
    return P,row


def physical(zs,groups,cfg,out,rep,save):
    mats=[];right=[]
    w=np.array(cfg['rotation_jet_weights'])
    for z,fs in zip(zs[:2],groups[:2]):
        for f in fs:
            Y=f['Y'];T,row=developed(f,cfg);base=f['base_developed'];i=f['idx']
            for k in range(6):
                J=sparse.kron(sparse.eye(3),z['basis'][k][i]*w[k],format='csr')
                mats.append(sparse.hstack([v*J for v in lie.temporal(f['t'])],format='csr'))
                right.append(np.stack((w[k]*(T[k]-Y[k]).T.ravel(),w[k]*(T[k]-base[k]).T.ravel()),axis=1))
    J=sparse.vstack(mats,format='csr');rhs=np.concatenate(right)
    sparse.save_npz(out/'physical-rotor-jet-matrix.npz',J);np.save(out/'physical-rotor-targets.npy',rhs)
    diag=np.maximum(np.asarray(J.power(2).sum(axis=0)).ravel(),.02)
    H=(J.T@J).toarray()+np.diag(diag*cfg['rotation_world_damp']**2+1e-8);fac=linalg.cho_factor(H)
    goal={k:max(r[k] for r in rep['baseline_physical'][:3]) for k in ('e','k','ball')}
    blocks=[roots.limit_rows(z,it,goal,cfg) for z in zs[:3] for it,t in enumerate(z['times']) if t>0]
    L=sparse.vstack([a for a,b in blocks],format='csr');lim=np.concatenate([b for a,b in blocks])
    scale=np.sqrt(np.asarray(L.power(2).sum(axis=1)).ravel());ok=scale>1e-8
    L=lib.scale(L[ok],1/scale[ok]).toarray();lim=lim[ok]/scale[ok]
    Hcov=linalg.cho_solve(fac,L.T);dual=L@Hcov+np.eye(len(lim))*cfg['dual_relax']
    sparse.save_npz(out/'physical-active-safety-rows.npz',sparse.csr_matrix(L));np.save(out/'physical-safety-limits.npy',lim)
    info=dict(rows=J.shape[0],columns=J.shape[1],nnz=J.nnz,safety=len(lim),raw_trials=[])
    rep['physical_step']=info;save();winner=None
    best=goal['e']+.29*goal['k']+4*goal['ball']
    for j,name in enumerate(('developed','correction')):
        x0=linalg.cho_solve(fac,J.T@rhs[:,j]);d=L@x0-lim
        def value(y):
            g=dual@y
            return .5*(y@g)-y@d,g-d
        sol=minimize(value,np.zeros(len(lim)),method='L-BFGS-B',jac=True,bounds=[(0,None)]*len(lim),
            options={'maxiter':cfg['dual_iterations'],'ftol':3e-13})
        x=x0-Hcov@sol.x
        np.savez_compressed(out/f'physical-rotor-{name}.npz',x=x,dual=sol.x,slack=L@x-lim)
        rec=dict(name=name,iterations=int(sol.nit),trials=[]);info['raw_trials'].append(rec)
        for a in cfg['rotation_world_scales']:
            stats=[lie.repair.maxima(lie.advance(z,x,a),cfg)[0] for z in zs[:3]]
            v=lie.repair.compact(stats);rec['trials'].append(dict(scale=a,**v))
            merit=v['e']+.29*v['k']+4*v['ball']
            if (v['e']<=goal['e']+1.5e-5 and v['k']<=goal['k']+.0002 and
                    v['ball']<=goal['ball']+2e-6 and merit<best-2e-7):
                best=merit;winner=a*x;info['selected']=dict(name=name,scale=a,**v)
        save()
    print('GLOBAL_ROTOR_WORLD',json.dumps(info),flush=True)
    return winner


def run(cfg,out):
    rep=dict(parent=47536563077,rotations=[],layouts=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    zs=[des.arrays(f'strips/signed-strip-physical-movie-{i}.npz') for i in range(5)]
    prev=json.loads(Path('strips/summary.json').read_text())
    rep['baseline_physical']=[{k:v['physical'][k] for k in ('e','k','ball','k0')} for v in prev['layouts']]
    groups=[]
    for i,z in enumerate(zs):
        z['basis']=lie.basis(z,cfg);z['whiten']=des.whiten(z['jets'][0])
        kn=lib.knots(dict(deform_end=6.26,deform_cells=cfg['rotation_cells']))
        z['rotbasis']=lib.material_basis(z['s'],z['u'],kn,cfg['rotation_angles'],[(0,0),(1,0),(0,1)])
        tab=np.load(f'strips/strip-material-nodes-{i}.npy')
        fs=[]
        for it in lie.select_times(z,cfg['rotation_times']):
            f=coframe(z,it,tab.ravel(),tab.shape,cfg)
            T,start=developed(f,cfg);f['base_developed']=T;f['baseline']=start
            fs.append(f)
        groups.append(fs)
    steps=fit_rotors(groups[0]+groups[1],cfg,out,rep,save)
    for fs in groups[2:]:
        for f in fs:
            for x in steps:f['A'],f['D'],_=rotate(f,x)
    dx=physical(zs,groups,cfg,out,rep,save)
    if dx is not None:np.save(out/'accepted-physical-rotor-step.npy',dx)
    for i,(z,fs) in enumerate(zip(zs,groups)):
        checks=[]
        for f in fs:
            T,cur=developed(f,cfg);trap=read(f,f['A'],f['D'],cfg,hermite=False)[2]
            checks.append(dict(time=f['t'],initial=f['baseline'],end=cur,trapezoid=trap))
            np.savez_compressed(out/f'actual-rotation-coframe-{i}-{f["it"]}.npz',ids=f['idx'],t=f['t'],
                 final_position_form=f['A'],final_derivative=f['D'],desired_integrable_jets=T)
        if dx is not None:z=lie.advance(z,dx,1.)
        stats=lie.repair.maxima(z,cfg)[0]
        rep['layouts'].append(dict(checks=checks,physical=stats));save()
        np.savez_compressed(out/f'global-rotor-physical-spindle-{i}.npz',
                **{k:v for k,v in z.items() if k not in ('basis','whiten','rotbasis')})
        print('GLOBAL_ROTOR_RESULT',json.dumps(dict(layout=i,baseline=checks[-1]['initial'],end=checks[-1]['end'],
              trapezoid=checks[-1]['trapezoid'],physical={k:stats[k] for k in ('e','k','ball','k0')})),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

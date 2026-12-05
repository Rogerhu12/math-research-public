"""Move the determinant-one tensor field using whole cap-to-cap pose derivatives and a fixed physical reference."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import linalg, sparse
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r939_reduce_the_two_actual_spindle_frame_connections_on_one_fixed_metric_with_gauss_exact_second_form_targets as lie

des,lib,tr=lie.des,lie.lib,lie.tr
gens=np.array([[[1.,0],[0,-1]],[[0.,1],[0,0]],[[0.,0],[1,0]]])


def hat(w):
    x,y,z=w
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])


def left_jac(w):
    a=np.linalg.norm(w)
    W=hat(w)
    b=(1-np.cos(a))/a**2 if a>1e-4 else .5-a*a/24
    c=(a-np.sin(a))/a**3 if a>1e-4 else 1/6-a*a/120
    return np.eye(3)+b*W+c*(W@W)


def scalar_basis(z,cfg):
    kn=lib.knots(dict(deform_end=6.26,deform_cells=cfg['return_cells']))
    return lib.material_basis(z['s'],z['u'],kn,cfg['return_angles'],[(0,0)])[0].tocsr()


def update(S,v):
    h=np.exp(v[:,0]);T=np.zeros_like(S)
    T[:,0,0]=h*(1+v[:,1]*v[:,2]);T[:,0,1]=h*v[:,1]
    T[:,1,0]=v[:,2]/h;T[:,1,1]=1/h
    return tr(T)@S@T


def factors(B,t,c):
    return B@np.einsum('k,kab->ba',lie.temporal(t),c.reshape(3,3,-1))


def ordered(z,top,it,src,cfg):
    E0,D0,b0,_=lie.moving_frame(z['jets'][0])
    E,D,b,_=lie.moving_frame(z['jets'][it]); inv=np.linalg.inv(D0)
    n=len(z['s'])
    whole=src is not None
    has=np.arange(n) if whole else np.unique(np.concatenate(top))
    if whole:
        with np.load(src) as tab:S=tab['S'];idx=tab['ids']
    else:
        Y=z['jets'][it][:,has];f0=lie.moving_frame(z['jets'][0][:,has])
        S,_,_=lie.gauss_target(Y,f0,z['s'][has],cfg);idx=None
    emap=np.zeros(n,dtype=int);emap[has]=np.arange(len(has))
    paths=[emap[np.asarray(x,dtype=int)] for x in top]
    return dict(s=z['s'][has],u=z['u'][has],t=float(z['times'][it]),Q=(E@tr(E0))[has],E0=E0[has],
                D0=D0[has],S0=(tr(inv)@b0@inv)[has],base=S.copy(),S=S.copy(),paths=paths,
                X0=z['jets'][0,0,has],Y=z['jets'][it,0,has],B=z['scalar'][has],ids=idx,it=it)


def omega(f,S):
    comp=(S-f['S0'])@f['D0']
    return f['E0'][:,:,0,None]*comp[:,1,None,:]-f['E0'][:,:,1,None]*comp[:,0,None,:]


def paths(f,S,derive=False):
    w=omega(f,S);Q=f['Q'];t=f['t'];B=f['B'];out=[];rows=[];dumps=[]
    for path in f['paths']:
        p=np.asarray(path);a=p[:-1];b=p[1:]
        dif=np.stack((f['s'][b]-f['s'][a],(f['u'][b]-f['u'][a]+np.pi)%(2*np.pi)-np.pi),axis=1)
        rv=(.5*(w[a]+w[b])@dif[:,:,None])[:,:,0]
        eR=Rotation.from_rotvec(rv).as_matrix();half=Rotation.from_rotvec(.5*rv).as_matrix()
        dx=(half@(f['X0'][b]-f['X0'][a])[:,:,None])[:,:,0]
        R=Q[p[0]].copy();x=f['Y'][p[0]].copy()
        if derive:
            # Differentiate the current tensor in three determinant-preserving directions.
            c=S[p];G=f['D0'][p];E=f['E0'][p]
            dS=tr(gens)[None]@c[:,None]+c[:,None]@gens[None]
            comp=dS@G[:,None]
            dW=E[:,None,:,0,None]*comp[:,:,1,None,:]-E[:,None,:,1,None]*comp[:,:,0,None,:]
            dWa=.5*(dW[:-1]@dif[:,None,:,None])[...,0]
            dWb=.5*(dW[1:]@dif[:,None,:,None])[...,0]
            bas=B[p].toarray()
            dim=3*B.shape[1];phi=np.zeros((3,dim));pos=np.zeros_like(phi)
        for k in range(len(a)):
            step=R@dx[k]
            if derive:
                dw=(dWa[k][:,:,None]*bas[k][None,None,:]+dWb[k][:,:,None]*bas[k+1][None,None,:]).transpose(1,0,2).reshape(3,-1)
                pos-=hat(step)@phi+R@hat(dx[k])@left_jac(.5*rv[k])@(.5*dw)
                phi+=R@left_jac(rv[k])@dw
            x+=step;R=R@eR[k]
        rot=Rotation.from_matrix(R@Q[p[-1]].T).as_rotvec()
        err=x-f['Y'][p[-1]]
        # Relative endpoint rotations and the actual terminal XYZ are both required.
        out.extend(np.r_[rot,err])
        dumps.append(dict(rot=rot.tolist(),translation=err.tolist(),Q=R.tolist(),X=x.tolist()))
        if derive:
            A=np.vstack((np.linalg.solve(left_jac(rot),phi),pos))
            rows.append(np.hstack([v*A for v in lie.temporal(t)]))
    return np.array(out),np.vstack(rows) if derive else None,dumps


def evaluations(frames,c,derive=False):
    rs=[];js=[];ds=[];peak=0.;curv=0.;area=0.
    for f in frames:
        v=factors(f['B'],f['t'],c)
        S=update(f['S'],v)
        e,J,d=paths(f,S,derive)
        rs.append(e);ds.append(d)
        if derive:js.append(J)
        curv=max(curv,float(abs(np.linalg.eigvalsh(S)).max()))
        area=max(area,float(abs(np.linalg.det(S)-np.linalg.det(f['S0'])).max()))
        peak=max(peak,float(np.max(abs(v),initial=0.)))
    r=np.concatenate(rs)
    blocks=r.reshape(-1,6);a=np.linalg.norm(blocks[:,:3],axis=1);b=np.linalg.norm(blocks[:,3:],axis=1)
    return dict(rms=float(np.mean(r*r)**.5),rotation=float(a.max()),position=float(b.max()),
                curvature=curv,det_error=area,max_increment=peak),r,np.vstack(js) if derive else None,ds


def tensor_solve(frames,cfg,out,report,save):
    n=9*frames[0]['B'].shape[1];zero=np.zeros(n);hist=[]
    base=evaluations(frames,zero)[0];kcap=base['curvature']+.025
    for stage in range(cfg['return_steps']):
        pre,r,J,development=evaluations(frames,zero,True)
        if stage==0:
            rng=np.random.default_rng(74017);q=rng.normal(size=n);q/=np.linalg.norm(q);h=2e-6
            a=evaluations(frames,h*q)[1];b=evaluations(frames,-h*q)[1];fd=(a-b)/(2*h)
            report['pose_derivative_relative']=float(np.linalg.norm(fd-J@q)/max(1e-12,np.linalg.norm(fd)))
            if report['pose_derivative_relative']>2e-5:raise ArithmeticError('whole path pose derivative')
        norms=np.maximum(np.linalg.norm(J,axis=0),.45)
        M=J/norms
        H=M.T@M+cfg['return_damp']**2*np.eye(n)
        x=-linalg.solve(H,M.T@r,assume_a='pos')/norms
        np.savez_compressed(out/f'whole-pose-{stage}.npz',J=J,residual=r,control=x)
        rec=dict(before=pre,trials=[]);report['tensor_steps'].append(rec);save()
        best=pre['rms'];pick=0
        for a in cfg['return_scales']:
            v=evaluations(frames,a*x)[0]
            rec['trials'].append(dict(scale=a,**v))
            if (v['rms']<best-2e-6 and v['rotation']<3.09 and v['position']<=pre['position']+.012
                         and v['curvature']<=kcap and v['max_increment']<.55):
                pick=a;best=v['rms'];rec['selected']=dict(scale=a,**v)
        save();print('SPINDLE_WHOLE_POSE_STEP',json.dumps(rec),flush=True)
        if not pick:break
        step=pick*x;hist.append(step)
        for f in frames:f['S']=update(f['S'],factors(f['B'],f['t'],step))
        np.save(out/'accepted-pose-controls.npy',np.stack(hist))
    return hist

def limit_rows(z,it,base,cfg):
    Y=z['jets'][it];C=z['whiten'];P=lib.cap.tangent(Y);w=lie.temporal(z['times'][it])
    K,V,_,I,N=lib.md.core.prev.shape.principal(Y)
    G=tr(P@C)@(P@C);lam,rot=np.linalg.eigh(G)
    B=z['basis'];out=[];rhs=[]
    def put(M,b):
        if len(b):
            out.append(sparse.hstack([q*M for q in w],format='csr'));rhs.append(np.asarray(b))
    def worst(x):
        return np.argsort(x)[-cfg['dual_count']:]
    for j,sign in ((0,-1),(1,1)):
        val=sign*(lam[:,j]-1);i=worst(val)
        v=(C[i]@rot[i,:,j,None])[:,:,0]
        pv=des.component(P,i,v);dB=des.differential(B,i,v)
        put(lib.columns(dB,2*sign*pv),base['e']-val[i]-.0004)
        val=sign*K[:,j];i=worst(val);v=V[i,:,j];a,b=v.T
        pv=des.component(P,i,v)
        second=a[:,None]**2*Y[3,i]+2*(a*b)[:,None]*Y[4,i]+b[:,None]**2*Y[5,i]
        tan=np.linalg.solve(I[i],tr(P[i])@second[:,:,None])[:,:,0]
        B2=lib.scale(B[3][i],a*a)+lib.scale(B[4][i],2*a*b)+lib.scale(B[5][i],b*b)-des.differential(B,i,tan)
        put(lib.columns(B2,sign*N[i])+lib.columns(des.differential(B,i,v),-2*val[i,None]*pv),
            base['k']-val[i]-.003)
    r=cfg['radius']
    X=np.vstack((Y[0],z['poles'][it]));Nall=np.vstack((N,z['pole_normals'][it]))
    pos=X+r*Nall;neg=X-r*Nall
    d,opp=cKDTree(neg).query(pos);g=2*r-d
    i=worst(g);j=opp[i];e=(pos[i]-neg[j])/d[i,None]
    M=sparse.csr_matrix((len(i),3*B[0].shape[1]))
    for ii,sign in ((i,-1),(j,1)):
        rows=np.flatnonzero(ii<len(P));k=ii[rows]
        if not len(k):continue
        tan=np.linalg.solve(I[k],tr(P[k])@e[rows,:,None])[:,:,0]
        h=lib.columns(B[0][k],sign*e[rows])+r*lib.columns(des.differential(B,k,tan),N[k])
        S=sparse.csr_matrix((np.ones(len(rows)),(rows,np.arange(len(rows)))),shape=(len(i),len(rows)))
        M=M+S@h
    put(M,base['ball']-g[i]-.000035)
    return sparse.vstack(out,format='csr'),np.concatenate(rhs)


def physical(zs,frames,cfg,out,report,save):
    J=sparse.load_npz('gaussprevious/actual-connection-system-0.npz')
    orig=np.load('gaussprevious/actual-connection-rhs-0.npy');b=orig.copy()
    first=0
    for f in frames:
        idx=f['ids'];delta=(f['S'][idx]-f['base'][idx])*cfg['connection_weights'][0]
        m=len(idx);b[first:first+4*m]+=delta.reshape(m,4).T.ravel()
        first+=10*m
    if first!=len(b):raise ArithmeticError('recovered connection matrix row ordering')
    baseline=report['previous_physics'];goal={k:max(a[k] for a in baseline[:2]) for k in ('e','k','ball')}
    pairs=[limit_rows(z,it,goal,cfg) for z in zs[:2] for it,t in enumerate(z['times']) if t>0]
    A=sparse.vstack([p[0] for p in pairs],format='csr');d=np.concatenate([p[1] for p in pairs])
    lens=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=1)).ravel()),1e-9)
    # A hard-inactive row with zero sensitivity has no effect. Log any constant violated row.
    nonzero=lens>1e-8
    report['constant_infeasible_rows']=int(np.sum((~nonzero)&(d<0)))
    A=A[nonzero];d=d[nonzero];lens=lens[nonzero]
    A=lib.scale(A,1/lens).toarray();d=d/lens
    normals=np.maximum(np.asarray(J.power(2).sum(axis=0)).ravel(),.18**2)
    M=(J.T@J).toarray()
    M+=np.diag(cfg['connection_regularization']**2*normals+1e-7)
    fac=linalg.cho_factor(M)
    x0=linalg.cho_solve(fac,J.T@b)
    Hin=linalg.cho_solve(fac,A.T)
    D=A@Hin;prior=A@x0-d
    # A small positive diagonal gives a finite quadratic penalty on any incompatible rows.
    D+=np.eye(len(d))*cfg['dual_relax']
    def dual(v):
        y=D@v
        return .5*(v@y)-prior@v,y-prior
    sol=minimize(dual,np.zeros(len(d)),method='L-BFGS-B',jac=True,bounds=[(0.,None)]*len(d),
                 options={'maxiter':cfg['dual_iterations'],'ftol':2e-13,'gtol':2e-8})
    x=x0-Hin@sol.x
    np.savez_compressed(out/'constrained-real-spatial-direction.npz',direction=x,rhs=b,dual=sol.x,
                        limits=d,normalizer=lens,final_violations=A@x-d)
    sparse.save_npz(out/'actual-physical-limit-rows.npz',sparse.csr_matrix(A))
    rec=dict(original_rows=J.shape[0],original_nnz=J.nnz,changed_rhs_norm=float(np.linalg.norm(b-orig)),
        active_geometry_rows=len(d),dual_iterations=int(sol.nit),dual_status=str(sol.message),
        largest_normalized_violation=float((A@x-d).max()),trials=[])
    report['physical_step']=rec;save()
    winner=0.;best=goal['e']+.35*goal['k']+3*goal['ball']
    for a in cfg['physical_scales']:
        vals=[lie.repair.maxima(lie.advance(z,x,a),cfg)[0] for z in zs[:2]]
        v=lie.repair.compact(vals);rec['trials'].append(dict(scale=a,**v))
        score=v['e']+.35*v['k']+3*v['ball']
        if (v['e']<=goal['e']+1e-5 and v['k']<=goal['k']+.0001 and v['ball']<=goal['ball']+.000003
                 and score<best-1e-6):
            winner=a;best=score;rec['selected']=dict(scale=a,**v)
    save();print('SPINDLE_RETURN_CONSTRAINED_WORLD',json.dumps(rec),flush=True)
    return x,winner


def run(cfg,out):
    report=dict(parent=47534442839,physical_parent=47533301168,tensor_steps=[],layouts=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    zs=[des.arrays(f'gaussprevious/gauss-developed-physical-spindle-{i}.npz') for i in range(5)]
    old=json.loads(Path('gaussprevious/summary.json').read_text())
    report['previous_physics']=[{k:v[k] for k in ('e','k','ball','k0')} for v in old['final']]
    groups=[]
    for i,z in enumerate(zs):
        z['scalar']=scalar_basis(z,cfg);z['basis']=lie.basis(z,cfg);z['whiten']=des.whiten(z['jets'][0])
        net=des.arrays(f'gaussprevious/material-network-{i}.npz')
        path=[net[f'path{k}'] for k in range(8)]
        f=[]
        for it in lie.select_times(z,cfg['connection_times'] if i<2 else [.25,.5,.75,1]):
            src=Path(f'gaussprevious/target-0-{i}-{it}.npz') if i<2 else None
            f.append(ordered(z,path,it,src,cfg))
        groups.append(f)
    training=groups[0]+groups[1]
    accepted=tensor_solve(training,cfg,out,report,save)
    x,winner=physical(zs,training,cfg,out,report,save)
    for i,(z,frames) in enumerate(zip(zs,groups)):
        if i>=2:
            for f in frames:
                for step in accepted:f['S']=update(f['S'],factors(f['B'],f['t'],step))
        zero=np.zeros(9*z['scalar'].shape[1])
        stats,r,_,paths_out=evaluations(frames,zero)
        if winner:
            z=lie.advance(z,x,winner)
        val=lie.repair.maxima(z,cfg)[0]
        rec=dict(layout=i,development=stats,physical=val,paths=paths_out)
        report['layouts'].append(rec)
        np.savez_compressed(out/f'pose-controlled-physical-spindle-{i}.npz',
                    **{k:v for k,v in z.items() if k not in ('basis','scalar','whiten')})
        for f in frames:
            np.savez_compressed(out/f'returned-tensor-{i}-{f["it"]}.npz',S=f['S'],s=f['s'],u=f['u'])
        save();print('SPINDLE_COMPLETE_RETURN_RESULT',json.dumps(dict(layout=i,
               development=stats,physical={k:val[k] for k in ('e','k','ball','k0')})),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

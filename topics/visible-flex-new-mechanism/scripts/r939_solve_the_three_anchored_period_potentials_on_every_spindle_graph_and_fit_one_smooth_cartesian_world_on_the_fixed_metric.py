"""Solve all finite position loops on both fixed caps before fitting a physical Cartesian correction."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r939_close_the_position_form_of_one_global_rotation_field_and_fit_its_two_material_derivatives_on_the_actual_spindle as rotor

prefix,lie,lib,des,roots=rotor.prefix,rotor.lie,rotor.lib,rotor.des,rotor.roots


def graph(z,it,tab,src,cfg):
    ids=tab.ravel();ix=np.arange(ids.size).reshape(tab.shape);Y=z['jets'][it][:,ids];Y0=z['jets'][0][:,ids]
    with np.load(src) as data:
        if not np.array_equal(data['ids'],ids) or float(data['t'])!=float(z['times'][it]):
            raise ValueError('old coframe does not use these material points')
        A=data['final_position_form'];D=data['final_derivative']
    # The value-only edge integration reads the basis handle but uses no basis values.
    f=dict(B=(),s=z['s'][ids],u=z['u'][ids],p=Y[1:3].transpose(1,0,2),
           h=Y[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3))
    hard=abs(f['s'])>=cfg['connection_hard']
    if np.max(abs((A-f['p'])[hard]))>2e-12:raise ArithmeticError('nonzero hard anchor form')
    left=[];right=[]
    for rs,us in cfg['potential_offsets']:
        df=ix if rs==0 else ix[:-rs]
        dt=ix if rs==0 else ix[rs:]
        left.append(df.ravel());right.append(np.roll(dt,-us,axis=1).ravel())
    left=np.concatenate(left);right=np.concatenate(right);m=len(left)
    val=rotor.edge(f,A,D,left,right,False)[0]
    delta=np.column_stack((f['s'][right]-f['s'][left],(f['u'][right]-f['u'][left]+np.pi)%(2*np.pi)-np.pi))
    P0=Y0[1:3].transpose(1,0,2);H0=Y0[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    v=np.einsum('eai,ea->ei',P0[left],delta);w=np.einsum('eai,ea->ei',P0[right],delta)
    aa=np.einsum('eabi,ea,eb->ei',H0[left],delta,delta)
    bb=np.einsum('eabi,ea,eb->ei',H0[right],delta,delta)
    # Hermite midpoint velocity for the fixed reference along each material segment.
    mid=.5*(v+w)+.125*(aa-bb)
    lengths=(np.linalg.norm(v,axis=1)+4*np.linalg.norm(mid,axis=1)+np.linalg.norm(w,axis=1))/6
    if np.min(lengths)<=1e-7:raise ArithmeticError('degenerate graph lengths')
    row=np.arange(m);E=sparse.csr_matrix((np.r_[-1/lengths,1/lengths],
           (np.r_[row,row],np.r_[left,right])),shape=(m,len(ids)))
    return dict(ids=ids,it=it,t=float(z['times'][it]),E=E,val=val/lengths[:,None],lengths=lengths,left=left,right=right,
                hard=hard,shape=tab.shape)


def potentials(g):
    D=g['E'][:,~g['hard']];n=D.shape[1];m=D.shape[0]
    L=sparse.vstack((D,-D),format='csr');U=sparse.hstack((L,-np.ones((2*m,1))),format='csr')
    y=[];fields=np.zeros((len(g['ids']),3));duals=[]
    for j in range(3):
        a=g['val'][:,j]
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=U,b_ub=np.r_[a,-a],
                 bounds=[(None,None)]*n+[(0,None)],method='highs')
        if not sol.success:raise ArithmeticError('finite-graph anchored primitive solve: '+str(sol.message))
        fields[~g['hard'],j]=sol.x[:n];w=sol.ineqlin.marginals[:m]-sol.ineqlin.marginals[m:]
        duals.append(w);mass=float(np.sum(abs(w)));obj=float(w@a)
        err=float(np.max(abs(g['E']@fields[:,j]-a)))
        if abs(obj-sol.fun)>2e-6 or abs(err-sol.fun)>2e-6 or mass>1.000002:
            raise ArithmeticError('anchored primal and dual do not agree')
        y.append(dict(eta=float(sol.fun),dual=obj,dual_mass=mass,divergence=float(np.max(np.abs(D.T@w))),
                      dual_support=int(np.sum(abs(w)>1e-8))))
    return y,fields,np.column_stack(duals)


def world_graph(z,f):
    V=f['E']@z['basis'][0][f['ids']]
    # Every point uses the same smooth space-time coefficients, including all hard rows.
    J=sparse.kron(sparse.eye(3),V,format='csr')
    return sparse.hstack([c*J for c in lie.temporal(f['t'])],format='csr')


def limits(zs,goal,cfg):
    pairs=[roots.limit_rows(z,it,goal,cfg) for z in zs[:3] for it,t in enumerate(z['times']) if t>0]
    S=sparse.vstack([p[0] for p in pairs],format='csr');r=np.concatenate([p[1] for p in pairs])
    lens=np.sqrt(np.asarray(S.power(2).sum(axis=1)).ravel());mask=lens>1e-8
    return S[mask],r[mask],int(np.sum((~mask)&(r<0)))


def restricted(J,b,C,limits,cfg,out,rep,save):
    # Only violated pointwise rows are promoted, but every returned coefficient is scanned against the full matrix.
    n=J.shape[1];active=set();pick=cfg['potential_cut_add']
    for side in (-1,1):
        v=side*(-b)
        for i in np.argsort(v)[-pick:]:active.add((int(i),side))
    best=float(abs(b).max());bestx=np.zeros(n);hist=[]
    for k in range(cfg['potential_cut_rounds']):
        ls=sorted(active);ii=np.array([v[0] for v in ls]);ss=np.array([v[1] for v in ls])
        W=lib.scale(J[ii],ss);A=sparse.vstack((sparse.hstack((W,-np.ones((len(ii),1)))),
                   sparse.hstack((C,sparse.csr_matrix((C.shape[0],1))))),format='csr')
        # Permit a reported baseline-relative relaxation on previously bad curvature/ball guards.
        rhs=np.r_[ss*b[ii],limits];bound=cfg['potential_control_box']
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=rhs,
            bounds=[(-bound,bound)]*n+[(0,None)],method='highs',
            options={'time_limit':cfg['potential_lp_seconds']})
        rec=dict(cuts=len(ls),status=int(sol.status),message=str(sol.message))
        hist.append(rec)
        if not sol.success:
            np.savez_compressed(out/f'period-unfinished-model-{k}.npz',ii=ii,sign=ss,rhs=rhs)
            break
        x=sol.x[:-1];rr=J@x-b;v=abs(rr);peak=float(v.max())
        rec.update(lower=float(sol.fun),actual=peak,max_safety_violation=float((C@x-limits).max()))
        np.savez_compressed(out/f'period-spatial-model-{k}.npz',ii=ii,sign=ss,x=x,rhs=rhs,slack=sol.slack,
                            dual=sol.ineqlin.marginals)
        if peak<best:best=peak;bestx=x
        fresh=np.flatnonzero(v>sol.fun+3e-6)
        if len(fresh):
            take=fresh[np.argsort(v[fresh])[-pick:]]
            last=len(active);active.update((int(i),1 if rr[i]>0 else -1) for i in take)
            if len(active)==last:break
        else:break
        rep['space']['cuts']=hist;save()
    rep['space']['cuts']=hist;save()
    return bestx,best
def world_step(zs,groups,cfg,out,rep,save):
    blocks=[];rhs=[]
    for z,fs in zip(zs[:2],groups[:2]):
        for f in fs:
            blocks.append(world_graph(z,f));rhs.append(f['val'].T.ravel())
    J=sparse.vstack(blocks,format='csr');b=np.concatenate(rhs)
    sparse.save_npz(out/'whole-graph-smooth-spatial-rows.npz',J);np.save(out/'whole-graph-spatial-rhs.npy',b)
    goal={k:max(d[k] for d in rep['baseline_physical'][:3]) for k in ('e','k','ball')}
    C,ub,constant=limits(zs,goal,cfg);ub=np.maximum(ub,0.)
    sparse.save_npz(out/'whole-graph-geometric-safeguards.npz',C);np.save(out/'whole-graph-geometry-limit.npy',ub)
    info=dict(shape=list(J.shape),nnz=J.nnz,baseline=float(abs(b).max()),safeguards=len(ub),
              bounded_constant_rows=constant,trials=[])
    rep['space']=info;save()
    x,pk=restricted(J,b,C,ub,cfg,out,rep,save);info['cut_best']=pk
    # The second direction minimizes the full weighted edge error and uses the same geometric half-spaces.
    wt=np.sqrt(.3+(abs(b)/max(1e-12,info['baseline']))**4*8)
    A=lib.scale(J,wt);norm=np.maximum(np.asarray(A.power(2).sum(axis=0)).ravel(),.1)
    mat=(A.T@A).toarray()+np.diag(cfg['potential_damping']**2*norm+1e-6)
    fac=rotor.linalg.cho_factor(mat);v0=rotor.linalg.cho_solve(fac,A.T@(wt*b))
    size=np.sqrt(np.asarray(C.power(2).sum(axis=1)).ravel());K=lib.scale(C,1/size).toarray();d=ub/size
    H=rotor.linalg.cho_solve(fac,K.T);S=K@H+cfg['dual_relax']*np.eye(len(d));r=K@v0-d
    def dual(v):
        a=S@v
        return .5*v@a-v@r,a-r
    sol=rotor.minimize(dual,np.zeros(len(d)),method='L-BFGS-B',jac=True,bounds=[(0,None)]*len(d),
                 options={'maxiter':cfg['dual_iterations'],'ftol':3e-13})
    xt=v0-H@sol.x;info['edge_dual_iterations']=int(sol.nit)
    np.savez_compressed(out/'complete-edge-directions.npz',minimax=x,weighted=xt,dual=sol.x)
    best=goal['e']+.31*goal['k']+3.3*goal['ball'];win=None
    for name,q in (('maximum',x),('weighted',xt)):
        if np.linalg.norm(q)<1e-12:continue
        for a in cfg['potential_world_scales']:
            current=lie.repair.compact([lie.repair.maxima(lie.advance(z,q,a),cfg)[0] for z in zs[:3]])
            score=current['e']+.31*current['k']+3.3*current['ball']
            rec=dict(direction=name,scale=a,edge_maximum=float(abs(a*(J@q)-b).max()),**current)
            info['trials'].append(rec)
            if (current['e']<=goal['e']+1e-5 and current['k']<=goal['k']+.00015 and
                    current['ball']<=goal['ball']+2e-6 and score<best-3e-7):
                best=score;win=a*q;info['selected']=rec
        save()
    print('WHOLE_GRAPH_SPATIAL_MODEL',json.dumps({k:v for k,v in info.items() if k!='trials'}),flush=True)
    return win


def run(cfg,out):
    rep=dict(parent=47537500370,graphs=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    prev=json.loads(Path('rotfilm/summary.json').read_text())
    rep['baseline_physical']=[{k:r['physical'][k] for k in ('e','k','ball','k0')} for r in prev['layouts']]
    save();groups=[];zs=[]
    for i in range(5):
        z=des.arrays(f'rotfilm/global-rotor-physical-spindle-{i}.npz')
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=lie.basis(z,cfg)
        fs=[];counts=[]
        for it in lie.select_times(z,cfg['rotation_times']):
            src=Path(f'rotfilm/actual-rotation-coframe-{i}-{it}.npz')
            with np.load(src) as old:
                tab=old['ids'].reshape(cfg['strip_dimensions'][i])
            f=graph(z,it,tab,src,cfg);fs.append(f)
            a,V,W=potentials(f)
            np.savez_compressed(out/f'period-potentials-{i}-{it}.npz',t=f['t'],ids=f['ids'],left=f['left'],
                 right=f['right'],length=f['lengths'],integrals=f['val']*f['lengths'][:,None],fixed=f['hard'],
                 anchored=V,dual_normalized=W)
            bound=float(np.sqrt(sum(x['eta']**2 for x in a)))
            rec=dict(layout=i,it=int(it),time=f['t'],edges=len(f['lengths']),nodes=len(f['ids']),
                hard=int(np.sum(f['hard'])),components=a,eta_euclidean=bound,
                graph_anchored_displacement=float(np.linalg.norm(V,axis=1).max()))
            rep['graphs'].append(rec);save();counts.append(rec)
        zs.append(z);groups.append(fs)
        print('WHOLE_GRAPH_POTENTIAL',json.dumps(dict(layout=i,final=counts[-1],
             all_peak=max(v['eta_euclidean'] for v in counts))),flush=True)
    dx=world_step(zs,groups,cfg,out,rep,save)
    if dx is not None:np.save(out/'accepted-period-physical-step.npy',dx)
    for i,(z,fs) in enumerate(zip(zs,groups)):
        peaks=[]
        for f in fs:
            J=world_graph(z,f);b=f['val'].T.ravel();before=float(abs(b).max())
            after=before if dx is None else float(abs(J@dx-b).max())
            peaks.append(dict(time=f['t'],before=before,after=after))
        if dx is not None:z=lie.advance(z,dx,1.)
        val=lie.repair.maxima(z,cfg)[0]
        rec=dict(layout=i,physical=val,edges=peaks);rep['final'].append(rec);save()
        np.savez_compressed(out/f'anchored-period-physical-spindle-{i}.npz',
              **{k:a for k,a in z.items() if k not in ('basis','whiten')})
        print('WHOLE_GRAPH_FINAL',json.dumps(dict(layout=i,edge=peaks[-1],
            physical={k:val[k] for k in ('e','k','ball','k0')})),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

"""Fit the actual source coefficients against the two material grids that rejected their previous contraction."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
import r940_combine_the_original_low_shoulder_coefficient_changes_and_the_later_quintic_graph_repairs_on_one_complete_moving_spindle as combined

measured,legacy,repair=combined.measured,combined.legacy,combined.repair
core,full=combined.core,combined.full


class SignedControls:
    """The already bounded absolute coefficients retain every original global Lipschitz certificate."""
    def __init__(self,node,j,keys):
        self.keys=[tuple(map(int,k)) for k in keys]
        if len(self.keys)!=len(set(self.keys)):raise ValueError('Repeated physical source')
        self.c=np.ones(len(self.keys));self.node=node
        self.was=node.__dict__.get('weights');base=node.weights
        self.lookup={}
        group={(i,k):id(f) for i,row in enumerate(r for r in node.stages if r[0]==j) for k,f in enumerate(row[1])}
        for i,k in enumerate(self.keys):self.lookup[group[k]]=i
        def weights(t):
            rows=[]
            for ff,owner,co in base(t):
                a=np.ones(len(co))
                for i,f in enumerate(ff):
                    while id(f) not in self.lookup and hasattr(f,'original'):f=f.original
                    idx=self.lookup.get(id(f))
                    if idx is not None:a[i]=self.c[idx]
                rows.append((ff,owner,co*a))
            return rows
        node.weights=weights

    def set(self,c):
        if len(c)!=len(self.c) or not np.isfinite(c).all() or abs(c).max()>1+2e-15:raise ArithmeticError('Signed physical coefficient exceeds the original bound')
        self.c=np.clip(c,-1,1)

    def close(self):
        if self.was is None:del self.node.weights
        else:self.node.weights=self.was


def top(a,n):
    return np.argsort(abs(a).max(axis=1))[-min(n,len(a)):]


def direction(z,read,limits,mode,trust):
    base=read(z);J=[np.empty((len(x),len(z))) for x in base]
    for i in range(len(z)):
        dz=np.zeros(len(z));dz[i]=.00018 if i==len(z)-1 or z[i]<.9997 else -.00018
        if z[i]<=-.9997:dz[i]=.00018
        v=read(z+dz)
        for jac,a,b in zip(J,base,v,strict=True):jac[:,i]=(b-a)/dz[i]
    active={0} if mode=='chords' else {0,1}
    rows=[];rhs=[]
    for k,(value,jac,lim) in enumerate(zip(base,J,limits,strict=True)):
        for sign in (-1.,1.):
            goal=(max(2.80855,float(abs(value).max())) if k in active else lim)
            # A shared unit epigraph represents absolute inverse length on both active blocks.
            factor=np.ones(len(value)) if k in active else np.zeros(len(value))
            rows.append(np.c_[sign*jac,-factor]);rhs.append(goal-sign*value)
    A=np.vstack(rows);b=np.concatenate(rhs);n=len(z)
    bounds=[(max(-trust,-1.-x),min(trust,1.-x)) for x in z]
    res=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,bounds=bounds+[(-.55,0.)],method='highs')
    if not res.success or res.x[-1]>=-2e-6:return None
    # Keep most of the predicted gain and use the smallest coordinate change that achieves it.
    I=np.eye(n);C=np.c_[A[:,:n],np.zeros((len(A),n))]
    sol=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.vstack((C,np.c_[I,-I],np.c_[-I,-I])),
                b_ub=np.r_[b-A[:,-1]*.94*res.x[-1],np.zeros(2*n)],bounds=bounds+[(0,2)]*n,method='highs')
    return (sol.x[:n] if sol.success else res.x[:n]),dict(prediction=float(res.x[-1]),rows=len(A),variables=n)


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(tag,**values):
        d=dict(event=tag,seconds=time.perf_counter()-tic,**values);events.append(d)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_SIGNED_SOURCE_REFIT',json.dumps(d,allow_nan=False),flush=True)
    j=3;pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    pc=dict(pc,original_graph_filter_amplitudes={'3':1.})
    M=combined.Movie(pc,src);t=M.ts[j]
    _,chain,idx=repair.map_nodes(M.parent,j);node=chain[idx]
    suffix=repair.Suffix(M,node,t)
    data=combined.read_np(src/'candidate-original-low-shoulder-controls-3.npz');keys=data['fields']
    source=combined.read_np(src/'upstream-input-at-every-original-physical-area-node-3.npz')
    qa,_,_,_,initial,area=measured.input_mesh(src,j)
    if not np.array_equal(source['q'],qa):raise ValueError('The original area grid changed')
    shell=combined.read_np(src/'real-upstream-revised-bare-shells-3.npz')
    ids={tuple(q):i for i,q in enumerate(shell['coordinate'])};take=np.array([ids[tuple(q)] for q in qa])
    bare=shell['W'][:,take];normal=shell['N'][take];kb=shell['K'][take]
    cases,sites,_,masks=repair.history.read_site(src,j)
    masks=measured.witnesses_in_grid(cases,sites,masks,qa)
    centers=np.unique(np.concatenate(masks))
    hit=repair.source_hit(source['W'],source['N'],node,j,t,{tuple(map(int,k)) for k in keys})
    union=np.unique(np.r_[hit,centers])
    rev=np.zeros(len(qa),int);rev[union]=np.arange(len(union))
    masks_local=[rev[mi] for mi in masks]
    marked=[]
    for gr in (4,5):
        m=combined.read_np(src/f'real-upstream-revised-world-3-{gr}.npz')
        u=combined.read_np(src/f'earlier-responsible-source-on-full-registered-material-layout-3-{gr}.npz')
        qm=np.column_stack([m['x'],m['u']])
        actual=repair.source_hit(u['W'],u['N'],node,j,t,{tuple(map(int,k)) for k in keys})
        if not np.array_equal(actual,u['hit']):raise ArithmeticError('The recovered middle material support changed')
        marked.append((m,u,qm,actual))
    W0=np.concatenate([source['W'][:,union]]+[u['W'][:,i] for m,u,qq,i in marked],axis=1)
    N0=np.vstack([source['N'][union]]+[u['N'][i] for m,u,qq,i in marked])
    coord=np.vstack([qa[union]]+[qq[i] for m,u,qq,i in marked])
    cuts=np.cumsum([len(union)]+[len(i) for m,u,qq,i in marked])
    ctrl=SignedControls(node,j,keys);z=np.r_[np.ones(len(keys)),0.]
    wh=cfg['maximum_independent_height']
    baseline_marks=[repair.tensor(m['W'],m['reference_G']) for m,*_ in marked]
    hot=[np.unique(np.r_[i,top(g,75),top(m['K'],80),np.arange(0,len(g),max(1,len(g)//90))])
         for (m,u,qq,i),g in zip(marked,baseline_marks,strict=True)]
    def material(z):
        ctrl.set(z[:-1])
        w,no,k=repair.evaluate(suffix,W0,N0,coord)
        return w,no
    def local(z):
        w,n=material(z);c=wh*z[-1];now=full.height(w,c)
        classes,_,_=core.area.forms(now,n)
        chords=repair.site_values(now[:,:cuts[0]],classes['N'][:cuts[0]],cases,masks_local)
        arr=[chords,classes['K'][:cuts[0]].ravel()]
        for k,((m,u,qq,at),h) in enumerate(zip(marked,hot,strict=True)):
            # Include all changed marked rows plus unchanged hot and background rows for the height degree of freedom.
            lookup={int(v):ii for ii,v in enumerate(h)}
            subset=full.height(m['W'][:,h],c);newN=m['N'][h].copy()
            loc=[lookup[int(ii)] for ii in at];sl=slice(cuts[k],cuts[k+1])
            subset[:,loc]=now[:,sl];newN[loc]=classes['N'][sl]
            state,_,_=core.area.forms(subset,newN)
            arr.extend((state['K'].ravel(),repair.tensor(subset,m['reference_G'][h]).ravel()))
        wb=bare.copy();wb[:,union]=w[:,:cuts[0]]
        arr.append(1e4*area(wb,c))
        return arr
    v0,n0=material(z)
    gaps=[float(np.max(abs(v0[:,:cuts[0]]-bare[:,union])/(1+abs(bare[:,union]))))]
    for k,(m,u,qq,at) in enumerate(marked):
        a=m['W'][:,at];v=v0[:,cuts[k]:cuts[k+1]]
        gaps.append(float(np.max(abs(v-a)/(1+abs(a)))))
    if max(gaps)>2e-7:raise ArithmeticError(('Actual combined middle baseline changed',gaps))
    v=local(z)
    limits=[float(abs(a).max()) for a in v]
    limits[1]=max(limits[1],2.80855)+.00020
    for k,((m,u,qq,i),g) in enumerate(zip(marked,baseline_marks,strict=True)):
        limits[2+2*k]=float(abs(m['K']).max())+.00012
        limits[3+2*k]=float(abs(g).max())+.00010
    limits[-1]=max(abs(v[-1]))+.01
    emit('new_joint_source_and_constraints',original_coefficients=len(keys),negative_multipliers_permitted=True,
         physical_bare_affected=len(hit),active_marked=[len(m[-1]) for m in marked],registered_rows=[len(s) for s in hot],
         six_jet_replay=gaps,limits=limits,original_signed_witness=float(abs(v[0]).max()))
    H=M.hard(t);roller=measured.rolling.RollingPairs()
    def complete(z):
        c=wh*z[-1];w,n=material(z);wb=bare.copy();nb=normal.copy()
        wb[:,union]=w[:,:cuts[0]];nb[union]=n[:cuts[0]]
        wb=full.height(wb,c);Y,_,_=core.area.forms(wb,nb)
        V=[];gp=[];kk=[float(abs(Y['K']).max())];metas=[]
        for k,(m,u,qq,i) in enumerate(marked):
            vv=m['W'].copy();ns=m['N'].copy();sl=slice(cuts[k],cuts[k+1])
            vv[:,i]=w[:,sl];ns[i]=n[sl];vv=full.height(vv,c)
            el,_,_=core.area.forms(vv,ns);V.append(dict(m,W=vv,N=el['N'],K=el['K']))
            gp.append(float(abs(repair.tensor(vv,m['reference_G'])).max()));kk.append(float(abs(el['K']).max()))
        X,N=H[:2];X=X.copy();a,d,h=full.base.old.initial.axial.profile(X[:,2],.25,.67)
        if np.any(a) or np.any(d):raise ArithmeticError('The proposed height can change a marked hard component internally')
        X[:,2]+=c*h
        P,un=legacy.fit.oriented_data(V,dict(W=wb,N=Y['N']),(X,N))
        mirror=np.array([1.,1.,-1.]);rr=roller.read(np.vstack([P,P*mirror]),np.vstack([un,un*mirror]),cfg['radius'])
        polar=repair.exact_values(wb,cases,masks)
        return dict(curvature=kk,gram=gp,bare_area=area(wb).tolist(),witness_peak=float(abs(repair.site_values(wb,Y['N'],cases,masks)).max()),
                    inverse=[a['maximum_inverse_radius'] for a in rr['signs']],penetration=[a['maximum_penetration'] for a in rr['signs']],
                    polars=[[a['source'],a['positive_error_exclusion'],a['zero_error_exclusion']] for a in polar]),(wb,Y,V,rr)
    baseline,_=complete(z);current=baseline
    emit('baseline',measure=baseline)
    tolerance={'curvature':.00020,'gram':.00015,'bare_area':1.2e-6,'inverse':.00060,'penetration':1.4e-6}
    accepted=0
    for kind,trust in [('chords',1.),('mixed',.75),('chords',.65),('mixed',.45),('chords',.33)]:
        res=direction(z,local,limits,kind,trust)
        if res is None:
            emit('no_direction',mode=kind,trust=trust);continue
        delta,model=res
        for amp in (1.,.52,.25,.10):
            q=np.clip(z+amp*delta,-1.,1.);m,fields=complete(q);reasons=[]
            for k,tol in tolerance.items():
                a=np.asarray(m[k]);b=np.asarray(baseline[k])
                if k=='bare_area':a=abs(a);b=abs(b)
                if np.any(a>b+tol):reasons.append(k)
            if m['witness_peak']>current['witness_peak']-2e-5:reasons.append('selected_chords')
            emit('true_middle_trial',mode=kind,amp=amp,model=model,measure=m,rejected=reasons)
            if reasons:continue
            z=q;current=m;accepted+=1
            w,Y,V,rr=fields
            np.savez_compressed(out/'accepted-original-middle-signed-coefficients-and-independent-height.npz',
                                index=j,time=t,fields=keys,multipliers=z[:-1],extra_height=wh*z[-1])
            np.savez_compressed(out/'accepted-signed-middle-bare-physical-area-3.npz',W=w,N=Y['N'],K=Y['K'],coordinate=qa)
            for k,d in enumerate(V):np.savez_compressed(out/f'accepted-signed-middle-registered-world-3-{k}.npz',**d)
            (out/'accepted-signed-middle-physical-rolling-pairs-3.json').write_text(json.dumps(rr,allow_nan=False))
            break
    ctrl.close()
    emit('complete',accepted=accepted,measure=current,remaining=[int(v[0]) for v in current['polars'] if v[1]],
         physical_coverage='27,852 closed-area points, both registered layouts, original hard donors and both reflected halves')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

"""Refit the actual upstream graph controls, preserving the measured material correspondence."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
import r940_change_the_actual_spindle_contact_tapers_against_every_recovered_shell_and_both_complete_current_material_layouts as fit
import r940_invert_the_actual_three_generations_of_compact_spindle_graphs_on_registered_cartesian_two_jets_and_recover_their_upstream_surface as recovery

import r940_compare_the_physical_area_of_the_initial_and_two_deformed_closed_spindles_by_nested_curved_material_cells_and_a_positive_height_root as bare_area

full,original,core,old,area=fit.full,fit.original,fit.core,fit.old,fit.area


def split_stages(M,t):
    depth=M.parent;tilted=depth.parent;horizontal=tilted.parent
    return [horizontal.layers(t)[0],tilted.layers(t)[0],depth.layers(t)[0]],horizontal.parent


class Strengths:
    def __init__(self,stages):
        self.items=[]
        for k,stage in enumerate(stages):
            for i,(field,c,b) in enumerate(stage):
                if np.any(c):
                    self.items.append((k,i))
        self.size=3*len(self.items)
        self.table={}
        for k,i in self.items:
            f,c,_=stages[k][i]
            self.table[k,i]=np.stack((-c,recovery.angular_smoothing(f,c,0)-c,recovery.angular_smoothing(f,c,1)-c))

    def updater(self,z):
        rows={k:co for k,co in zip(self.items,np.asarray(z).reshape(-1,3))}
        def apply(k,i,field,c):
            if (k,i) not in rows:return c
            return c+rows[k,i]@self.table[k,i]
        return apply


def fit_step(read,weights,mode):
    vals=read(weights);dim=len(weights)
    D=[np.empty((len(v),dim)) for v in vals]
    h=.00012
    for n in range(dim):
        d=np.zeros(dim);d[n]=h
        left,right=read(weights-d),read(weights+d)
        for J,a,b in zip(D,left,right):J[:,n]=(b-a)/(2*h)
    A=[];b=[];target=2.80855
    for i,(value,J) in enumerate(zip(vals,D)):
        peak=float(np.max(abs(value)))
        improve=(mode=='curvature' and i==0) or (mode=='metric' and i>0)
        allowed=max(peak,target if i==0 else 0.)+(0. if improve else (.00012 if i==0 else .00005))
        for sign in (-1,1):
            A.append(np.column_stack((sign*J,np.full(len(J),-1. if improve else 0.))))
            b.append(allowed-sign*value)
    for i,row in enumerate(weights.reshape(-1,3)):
        a=np.zeros((1,dim+1));a[0,3*i:3*i+3]=1
        A.append(a);b.append(np.array([1.-row.sum()]))
    A=np.vstack(A);b=np.concatenate(b)
    bound=[(max(-.55,-x),min(.55,1.-x)) for x in weights]+[(-.40,1e-8)]
    sol=linprog(np.r_[np.zeros(dim),1.],A_ub=A,b_ub=b,bounds=bound,method='highs')
    if not sol.success or sol.x[-1]>=-2e-6:return None
    target_epigraph=.96*sol.x[-1]
    B=np.c_[A[:,:dim],np.zeros((len(A),dim))]
    I=np.eye(dim)
    out=linprog(np.r_[np.zeros(dim),np.ones(dim)],
                A_ub=np.vstack((B,np.c_[I,-I],np.c_[-I,-I])),
                b_ub=np.r_[b-A[:,-1]*target_epigraph,np.zeros(2*dim)],
                bounds=bound[:-1]+[(0,1)]*dim,method='highs')
    return (out.x[:dim] if out.success else sol.x[:dim]),dict(peak=[float(abs(v).max()) for v in vals],
                prediction=float(sol.x[-1]),columns=dim,rows=len(A),sparse=bool(out.success))


def adjust(weights):
    # Rounding at an active simplex face retains the convex physical definition.
    z=np.asarray(weights).reshape(-1,3)
    if z.min()<-1e-9 or z.sum(axis=1).max()>1+1e-9:raise ArithmeticError('The optimizer left the control simplex')
    z=np.maximum(0.,z);return (z/np.maximum(1.,z.sum(axis=1,keepdims=True))).ravel()


def run(j,cfg,src,out,M,emit):
    t,H0,D,meshes,refs,_,_,_,_=original.read_start(cfg,src,j,M.parent)
    S=fit.sampled(src,j);outer,_=M.layers(t);stages,up=split_stages(M,t);strength=Strengths(stages);H=M.hard(t)
    profile=full.base.old.initial.axial.profile
    with np.load(src/f'bare-and-complete-physical-area-nodes-{j}.npz') as az:
        ag={k:az[k] for k in az.files}
    with np.load(src/'bare-and-complete-physical-area-nodes-0.npz') as a0:
        area_grid=bare_area.Sampling(None,a0['x'],a0['u'])
        index=a0['ids']
        if not np.array_equal(index,ag['ids']) or not np.array_equal(a0['x'],ag['x']) or not np.array_equal(a0['u'],ag['u']):
            raise ArithmeticError('The physical area nodes no longer share their actual bare parameters')
        area_grid.valid[index]=True;area_grid.W[0][:,index]=a0['W']
    with np.load(src/'physical-area-adaptive-material-partition.npz') as mesh_file:partition=mesh_file['final']
    area0=area_grid.cells(0,partition)
    q_area=np.column_stack((ag['x'][index//len(ag['u'])],ag['u'][index%len(ag['u'])]))
    Winc=recovery.before_contact_groups(ag['W'],outer,profile)
    returned=fit.replay(Winc,outer)
    er=float(np.max(abs(returned-ag['W'])/(1+abs(ag['W']))))
    if er>2e-8:raise ArithmeticError(('Failed the full anterior contact inversion on the area mesh',er))
    k_inc,n_inc=fit.shells.curvature(Winc,ag['N'])
    S=fit.shells.combine([S,dict(coordinate=q_area,W=Winc,N=n_inc,K=k_inc)])
    lookup={tuple(q):k for k,q in enumerate(S['coordinate'])}
    area_loc=np.array([lookup[tuple(q)] for q in q_area])
    def measured_area(W):
        area_grid.W[j][:,index]=W[:,area_loc]
        a=area_grid.cells(j,partition)
        return [float((a[k]-area0[k]).sum()/(core.HARD+area0[k].sum())) for k in ('curved','direct')]
    def log(event,**kw):emit(event,index=j,**kw)
    log('full_area_contact_inverse',area_points=len(index),union_points=len(S['N']),contact_replay_error=er)
    with np.load(src/f'full-focal-history-at-separated-contact-shell-witnesses-{j}.npz') as hist:
        uv=hist['UV'];oldhist=hist['prefix_3_X'];oldK=hist['prefix_3_K']
    # Locate the most extreme newly found global points on the true older movie.
    # All area nodes are already measured on the complete shape. Only these new
    # separated historical coordinates require a fresh upstream movie call.
    top=[]
    for k in np.argsort(np.max(abs(ag['K']),axis=1))[::-1]:
        if min(np.linalg.norm(q_area[k]-q) for q in uv)<1e-9:continue
        if all(np.linalg.norm(ag['W'][0,k]-ag['W'][0,i])>.027 for i in top):top.append(int(k))
        if len(top)==12:break
    qq=q_area[top];stack=[];node=M.parent
    while node is not None and all(node is not x for x in stack) and hasattr(node,'eval'):
        stack.append(node);node=getattr(node,'parent',None)
    traced={};owns=[]
    for d,node in enumerate(stack):
        own=node.__dict__.get('eval');owners_call=node.eval;owns.append(own)
        def watch(*args,_call=owners_call,_d=d,**kwargs):
            f=_call(*args,**kwargs)
            if np.shape(f.get('K'))==(len(qq),2):
                for key in ('X','K','N'):traced[f'prefix_{_d}_{key}']=f[key].copy()
                if 'acc' in f and 'T' in f:traced[f'prefix_{_d}_W']=full.base.core.pack(f).copy()
            return f
        node.eval=watch
    try:oldglobal=fit.shells.fresh_jets(M.parent,t,qq)
    finally:
        for node,own in zip(stack,owns):
            if own is None:del node.eval
            else:node.eval=own
    target=fit.replay(oldglobal['W'],outer)
    tr_err=float(np.max(abs(target-ag['W'][:,top])/(1+abs(ag['W'][:,top]))))
    if tr_err>1e-7:raise ArithmeticError(('Same bare material point missed its archived global area jet',tr_err))
    np.savez_compressed(out/f'earliest-measured-physical-ancestors-of-global-area-curvature-peaks-{j}.npz',
                        UV=qq,world=target,final_K=ag['K'][top],**traced)
    log('global_area_ancestry',top_coordinate=qq[0].tolist(),final=ag['K'][top[0]].tolist(),trace_error=tr_err,
        names=[type(n).__module__ for n in stack],same_worst_point={k:v[0].tolist() for k,v in traced.items() if k.endswith('_K')})
    ids=[np.argmin(np.linalg.norm(S['coordinate']-q,axis=1)) for q in uv]
    if np.max(abs(S['coordinate'][ids]-uv))>1e-11:raise ArithmeticError('A traced material point is missing')
    groups=[S['W']]+[d['W'] for d in D]+[w for w,*_ in meshes]
    bare=[];errors=[]
    for g,W in enumerate(groups):
        U=recovery.upstream(W,stages,profile)
        returned=recovery.forward(U,stages,full.height)
        err=np.max(abs(returned-W),axis=(1,2))
        rel=np.max(abs(returned-W)/(1+abs(W)),axis=(1,2))
        if np.max(rel)>3e-8:raise ArithmeticError(('True upstream inverse changed an original derivative',g,err,rel))
        bare.append(U);errors.append(dict(group=g,count=W.shape[1],absolute=err.tolist(),relative=rel.tolist()))
    uS=bare[0]
    sk,sn=fit.shells.curvature(uS[:,ids],S['N'][ids])
    xx=float(np.max(abs(uS[0,ids]-oldhist)));kk=float(np.max(abs(sk-oldK)))
    if xx>3e-10 or kk>2e-7:raise ArithmeticError(('The inverted historical source missed same-material earlier jets',xx,kk))
    if np.max(abs(uS[0,area_loc[top]]-traced['prefix_3_X']))>3e-9:
        raise ArithmeticError('The whole-area historical source disagrees with the physical chart inverse')
    ids=ids+area_loc[top].tolist()
    uv=np.vstack((uv,qq))
    trail={};cur=uS[:,ids];hint=S['N'][ids];signed=[];largest=0.
    for k,stage in enumerate(stages):
        for i,(field,c,b) in enumerate(stage):
            if np.any(c):
                cur,n,val,pieces,err=recovery.curvature_components(cur,field,c,hint,hint)
                trail[f'pieces_{k}_{i}']=pieces;trail[f'signed_{k}_{i}']=val;trail[f'cartesian_{k}_{i}']=cur[0].copy()
                largest=max(largest,err)
                row=np.unravel_index(int(np.argmax(abs(val))),val.shape)
                signed.append(dict(stage=k,group=i,witness=int(row[0]),ray=int(row[1]),curvature=float(val[row]),
                                   seven_contributions=pieces[row].tolist()))
            cur=full.height(cur,b)
    np.savez_compressed(out/f'exact-seven-term-curvatures-on-all-separated-shell-and-area-material-rays-{j}.npz',UV=uv,**trail)
    log('directional_hessian_sources',terms=['preexisting','first_first','first_second','second_second','first_depth','second_depth','depth_depth'],
         closing_error=largest,field_peaks=signed)
    np.savez_compressed(out/f'true-upstream-horizontal-graph-spindle-source-{j}.npz',coordinate=S['coordinate'],W=uS,
                        N=fit.shells.curvature(uS,S['N'])[1],upstream_stages=len(stages))
    d0=bare[1:1+len(D)];m0=bare[1+len(D):]
    log('upstream_recovered',groups=errors,same_14_position=xx,same_14_curvature=kk,
         original_groups=[len(q) for q in stages],active_controls=strength.items)
    w=np.zeros(strength.size);radius=cfg['radius']
    def mapping(W,z):
        return fit.replay(recovery.forward(W,stages,full.height,strength.updater(z)),outer)
    def score(z):
        sw=fit.replace_data(S,mapping(uS,z))
        marked=[dict(d,W=mapping(raw,z)) for d,raw in zip(D,d0)]
        mesh=[(mapping(raw,z),nm,side,fc) for raw,(_,nm,side,fc) in zip(m0,meshes)]
        V,hh,L,_=fit.prev.checked.physical(j,t,marked,H,mesh,0.,[],np.zeros(0),sw['W'][:,:1],sw['N'][:1])
        K,G,A=old.diag(V)
        pl=[area.pl(X,f)/ref['pl']-1 for (X,_,f),ref in zip(L,refs)]
        contacts=fit.earlier.measured.all_pairs.ordered_chords(V,dict(X=hh[0],N=hh[1]),radius)
        near,far=original.experiment.ball(contacts)
        values=dict(curvature=max(float(abs(sw['K']).max()),float(K.max())),signed=[float(sw['K'].min()),float(sw['K'].max())],
                    marked_peaks=K.tolist(),metric=G[-2:].tolist(),area=A[-2:].tolist(),bare_area=measured_area(sw['W']),polyhedral=list(pl),near=float(near),far=far.tolist())
        return values,V,sw,L,hh
    def spectrum(L):
        data=core.old.middle.systems(L,refs,cfg['loads'])
        return [float(max(d['ratios'])) for d in data],data
    a,v,s,L,hh=score(w)
    a['spectra'],_=spectrum(L)
    # The enlarged cloud includes the new global area nodes, so its two ball tests
    # are a different finite problem from the previously measured contact clouds.
    comparison=fit.cloud_measure(v,s,hh,radius)
    a['inverse']=comparison['maximum']['lower']
    a['full_rolling']=[g['gap_witness']['penetration'] for g in comparison['signs']]
    (out/f'baseline-upstream-and-global-area-rolling-cloud-{j}.json').write_text(json.dumps(comparison,allow_nan=False))
    log('baseline',measure=a)
    attempted=set()
    for step,mode in enumerate(('curvature','curvature','metric','curvature','metric','curvature','curvature')):
        if mode in attempted:continue
        attempted.add(mode)
        peak=fit.choose(s['K'],1250,260)
        last=[fit.choose(fit.wavelengths(d['W'],d['reference_G']),175,90) for d in v[-2:]]
        def small(z):
            return [fit.shells.curvature(mapping(uS[:,peak],z),S['N'][peak])[0].ravel()]+[
                fit.wavelengths(mapping(P[:,ii],z),d['reference_G'][ii]).ravel()
                for P,d,ii in zip(d0[-2:],D[-2:],last)]
        proposed=fit_step(small,w,mode)
        if proposed is None:
            log('no_direction',step=step,mode=mode)
            continue
        d,model=proposed;accepted=False;reasons=[]
        for alpha in (1.,.5,.22,.08):
            z=adjust(w+alpha*d)
            q,V,sw,mesh,hard=score(z)
            def le(k,tol,absolute=False):
                p1,p0=np.asarray(q[k]),np.asarray(a[k])
                return bool(np.all((abs(p1) if absolute else p1)<=(abs(p0) if absolute else p0)+tol))
            rejected=[]
            for k,tol,absolute in [('curvature',.00012,False),('metric',.00008,False),('area',3.e-6,True),
                                   ('polyhedral',3.e-6,True),('bare_area',1.2e-6,True),('near',.00012,False)]:
                if not le(k,tol,absolute):rejected.append(k)
            if np.any(np.asarray(q['far'])>np.maximum(a['far'],0)+3e-8):rejected.append('far')
            gain=(a['curvature']-q['curvature'] if mode=='curvature' else min(np.asarray(a['metric'])-q['metric']))
            if gain<4e-6:rejected.append('objective')
            if not rejected:
                cp=fit.cloud_measure(V,sw,hard,radius)
                q.update(inverse=cp['maximum']['lower'],full_rolling=[r['gap_witness']['penetration'] for r in cp['signs']])
                if q['inverse']>a['inverse']+.00018 or np.any(np.asarray(q['full_rolling'])>np.maximum(a['full_rolling'],0)+4e-8):rejected.append('full_rolling')
            if not rejected:
                q['spectra'],payload=spectrum(mesh)
                if np.any(np.asarray(q['spectra'])>np.asarray(a['spectra'])+.00007):rejected.append('spectra')
            reasons.append(dict(alpha=alpha,rejected=rejected,curvature=q['curvature'],metric=q['metric'],area=q['area'],far=q['far']))
            if rejected:continue
            a,v,s,L,hh,w=q,V,sw,mesh,hard,z;accepted=True;attempted.clear()
            for k,obj in enumerate(v):np.savez_compressed(out/f'real-upstream-revised-world-{j}-{k}.npz',**obj)
            for k,obj in enumerate(payload):np.savez_compressed(out/f'real-upstream-revised-mesh-{j}-{k}.npz',**obj)
            np.savez_compressed(out/f'real-upstream-revised-bare-shells-{j}.npz',**s)
            np.savez_compressed(out/f'accepted-upstream-graph-coefficient-changes-{j}.npz',time=t,index=j,
                                groups=strength.items,weights=w.reshape(-1,3),reference='unchanged initial metric')
            (out/f'true-full-chord-cloud-with-changed-inherited-graphs-{j}.json').write_text(json.dumps(cp,allow_nan=False))
            log('accepted',step=step,mode=mode,alpha=alpha,measure=a,model=model)
            break
        if not accepted:log('no_true_step',step=step,mode=mode,model=model,trials=reasons)
    log('complete',measure=a,weights=w.reshape(-1,3).tolist())


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=fit.shells.live.Movie(pc,src);events=[];tic=time.perf_counter()
    def emit(event,**kw):
        v=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(v)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_TRUE_UPSTREAM_CONTROL',json.dumps(v),flush=True)
    for j in (3,8):run(j,cfg,src,out,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

"""Use new unmarked lower-shoulder witnesses to repair the physical controls that created them."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog, brentq
import r940_identify_and_contract_the_original_spindle_primitives_that_move_a_certified_set_of_rolling_witness_points as repair
import r940_modify_the_original_spindle_graph_coefficients_that_generate_the_measured_transition_peaks_and_replay_all_later_physical_fields as legacy
import r940_read_both_signed_extrema_of_a_complete_spindle_contact_cloud_by_a_single_target_box_traversal as rolling

fit,core,full=legacy.fit,legacy.core,legacy.full


def emit(out,events,event,**values):
    row=dict(event=event,**values);events.append(row)
    (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
    print('REGISTERED_EARLY_POINT_SHAPE',json.dumps(row,allow_nan=False),flush=True)


def subset(q,ids):
    return q[ids]


def local_arrays(src,j,depth):
    cases,sites,expected,masks=repair.history.read_site(src,j)
    with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as a:
        if not np.array_equal(a['material'],sites):raise ArithmeticError('Point source ordering changed')
        tag=f'level_{depth+1}_'
        values={k[len(tag):]:a[k] for k in a.files if k.startswith(tag)}
        W=core.pack(values);N=values['N']
    return cases,sites,expected,masks,{tuple(q):(W[:,i],N[i]) for i,q in enumerate(sites)},W,N


def input_mesh(src,j):
    with np.load(src/'bare-and-complete-physical-area-nodes-0.npz') as a:
        x=a['x'];u=a['u'];ids=a['ids'];W0=a['W']
    with np.load(src/f'bare-and-complete-physical-area-nodes-{j}.npz') as a:
        if not np.array_equal(a['ids'],ids):raise ValueError('Different physical area rule')
        old=a['W'];N=a['N'];K=a['K']
    q=np.column_stack([x[ids//len(u)],u[ids%len(u)]])
    with np.load(src/'physical-area-adaptive-material-partition.npz') as a:L=a['final']
    reader=legacy.bare_area.Sampling(None,x,u);reader.valid[ids]=True;reader.W[0][:,ids]=W0
    initial=reader.cells(0,L)
    def area(W,c=0.):
        reader.W[j][:,ids]=W;now=reader.cells(j,L,c)
        return np.array([(now[k]-initial[k]).sum()/(core.HARD+initial[k].sum()) for k in ('curved','direct')])
    return q,old,N,K,W0,area


def witnesses_in_grid(cases,sites,masks,q):
    lookup={tuple(a):i for i,a in enumerate(q)}
    actual=np.array([lookup[tuple(a)] for a in sites],int)
    return [actual[ids] for ids in masks]


def top(a,limit):
    a=np.asarray(a)
    return np.argsort(a,kind='stable')[-min(len(a),limit):][::-1]


def local_bound(W,N,K,G,cases,masks,hood):
    chords=repair.site_values(W,N,cases,masks)
    cur=np.max(abs(K[hood]))
    return dict(chords=float(abs(chords).max()),neighborhood_curvature=float(cur),
                bare_gram=float(abs(repair.tensor(W,G)).max()),all_curvature=float(abs(K).max()))


def directions(controls,read):
    n=len(controls.keys);one=np.ones(n)
    old=read(one);jac=[np.empty((len(a),n)) for a in old]
    h=.00012
    for i in range(n):
        f=one.copy();f[i]-=h
        vals=read(f)
        for m,(y,y0) in enumerate(zip(vals,old,strict=True)):jac[m][:,i]=(y0-y)/h
    L=[]
    for target in ('chord','bending','mixed'):
        A=[];b=[]
        for k,(v,J) in enumerate(zip(old,jac,strict=True)):
            norm=max(1.,float(abs(v).max()))
            active=k<2 and (target=='mixed' or (target=='chord' and k==0) or (target=='bending' and k==1))
            for sg in (-1,1):
                A.append(np.column_stack([sg*J/norm,-np.ones(len(v)) if active else np.zeros(len(v))]))
                b.append((1.+(0 if active else .002))-sg*v/norm)
        ans=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=[(-1.,0.)]*n+[(-.75,0.)],method='highs')
        if ans.success and ans.x[-1]<-1e-6:L.append((target,np.clip(1+ans.x[:n],0.,1.)))
    # The simultaneous attenuation is included even when a single-plane local model misses a finite useful direction.
    L.append(('all_contributing_primitives',np.zeros(n)))
    return L


def local(j,M,src,out,events,cfg):
    t=M.ts[j];early,chain,depth=repair.map_nodes(M,j)
    node=chain[depth];suffix=repair.Suffix(M,node,t)
    cases,sites,expected,masks,known,original,N0=local_arrays(src,j,depth)
    q,old,norm,K,W0,area=input_mesh(src,j)
    indices=witnesses_in_grid(cases,sites,masks,q);centers=np.unique(np.concatenate(indices))
    distance=np.min(np.linalg.norm(old[0,:,None]-old[0,centers],axis=2),axis=1)
    local_ids=np.flatnonzero(distance<=cfg['patch_radius'])
    if len(local_ids)>cfg['max_local_points']:
        k=np.linspace(0,len(local_ids)-1,cfg['max_local_points'],dtype=int);local_ids=local_ids[k]
    ids=np.unique(np.r_[local_ids,centers,top(np.max(abs(K),axis=1),30),np.linspace(0,len(q)-1,128,dtype=int)])
    rows=np.full(len(q),-1,int);rows[ids]=np.arange(len(ids))
    mm=[rows[v] for v in indices];hood=np.flatnonzero(distance[ids]<=cfg['patch_radius'])
    W,N,fresh=repair.source_jet(node.parent,t,q[ids],known)
    for k,p in enumerate(q[ids]):known[tuple(p)]=(W[:,k],N[k])
    np.savez_compressed(out/f'early-physical-source-at-local-area-and-focal-controls-{j}.npz',ids=ids,q=q[ids],W=W,N=N)
    controls=repair.OriginalControls(node,j,t,original,N0,cfg['control_limit'])
    emit(out,events,'identified_original_fields',index=j,distinct_sources=len(sites),actual_neighborhood_points=len(hood),new_earlier_jets=fresh,
         original_controls=controls.audit,source_module=type(node).__module__)
    if not controls.keys:raise ArithmeticError('The physically responsible stage has no active registered primitive at the witness')
    baseW,n,k=repair.evaluate(suffix,W,N,q[ids])
    error=np.max(abs(baseW-old[:,ids])/(1+abs(old[:,ids])),axis=(1,2))
    if error.max()>3e-8:raise ArithmeticError(('A registered early baseline failed to replay the current whole surface',error))
    G0=W0[1:3,ids].transpose(1,0,2)@W0[1:3,ids].transpose(1,2,0)
    baseline=local_bound(baseW,n,k,G0,cases,mm,hood)
    area0=area(old)
    emit(out,events,'local_baseline',index=j,quantity=baseline,area=area0.tolist(),relative_six_jet=error.tolist())
    train=np.unique(np.r_[np.concatenate(mm),hood[top(np.max(abs(k[hood]),axis=1),65)],hood[::max(len(hood)//50,1)],top(abs(repair.tensor(baseW,G0)).max(axis=1),40)])
    rev=np.full(len(ids),-1,int);rev[train]=np.arange(len(train));m_train=[rev[r] for r in mm]
    tr_hood=np.flatnonzero(np.isin(train,hood));gt=G0[train]
    def read(f):
        controls.set(f);V,no,ku=repair.evaluate(suffix,W[:,train],N[train],q[ids[train]])
        return [repair.site_values(V,no,cases,m_train),ku[tr_hood].ravel(),repair.tensor(V,gt).ravel()]
    proposed=directions(controls,read);best=None;grids=[]
    for name,target in proposed:
        for amp in (1.,.42,.16):
            f=1-amp*(1-target)
            if any(np.array_equal(f,oldf) for oldf in grids):continue
            grids.append(f.copy());controls.set(f)
            V,no,ku=repair.evaluate(suffix,W,N,q[ids]);score=local_bound(V,no,ku,G0,cases,mm,hood)
            rel_ch=score['chords']/baseline['chords'];rel_k=score['neighborhood_curvature']/baseline['neighborhood_curvature']
            improvement=2.5*(1-rel_ch)+(1-rel_k)
            permitted=(rel_ch<.99998 and rel_k<1.01 and score['all_curvature']<=baseline['all_curvature']+.001 and
                       score['bare_gram']<=baseline['bare_gram']+.001 and improvement>.0001)
            if not permitted:continue
            exact=repair.exact_values(V,cases,mm)
            pol=[min(row['checks'].values(),key=lambda v:v['farthest_approx'])['farthest_approx'] for row in exact]
            candidate=dict(key=(min(pol),improvement),name=name,amp=amp,f=f.copy(),relative=[rel_ch,rel_k],score=score,polars=exact)
            if best is None or candidate['key']>best['key']:best=candidate
    controls.set(np.ones(len(controls.keys)))
    emit(out,events,'finite_local_trials',index=j,count=len(grids),directions=[v[0] for v in proposed],best=(None if best is None else
          {k:v for k,v in best.items() if k not in ('f','polars')}))
    if best is None:controls.close();return
    np.savez_compressed(out/f'candidate-original-low-shoulder-controls-{j}.npz',index=j,time=t,fields=controls.keys,attenuation=best['f'])
    # Every old area row is preserved until the actual changed original primitives can act there.
    U,units,fresh=repair.source_jet(node.parent,t,q,known)
    np.savez_compressed(out/f'upstream-input-at-every-original-physical-area-node-{j}.npz',W=U,N=units,q=q)
    chosen={key for key,f in zip(controls.keys,best['f'],strict=True) if f!=1.}
    hit=repair.source_hit(U,units,node,j,t,chosen)
    sanity=np.unique(np.r_[hit[::max(len(hit)//40,1)],centers,ids[::max(len(ids)//30,1)]])
    check,_,_=repair.evaluate(suffix,U[:,sanity],units[sanity],q[sanity])
    err=float(np.max(abs(check-old[:,sanity])/(1+abs(old[:,sanity]))))
    if err>3e-8:raise ArithmeticError(('The whole-area source baseline changed',err))
    marked=[]
    stages,_=legacy.split_stages(M,t)
    for layout in cfg['marked_layouts'][str(j)]:
        with np.load(src/f'actual-depth-strain-world-{j}-{layout}.npz') as a:
            D={k:a[k].copy() for k in ('x','u','W','N','reference_G')}
        with np.load(src/f'actual-contact-plateau-world-{j}-{layout}.npz') as a:
            mw=a['W'];mn=a['N']
        pre=legacy.recovery.upstream(D['W'],stages,full.base.old.initial.axial.profile)
        earlier=repair.Suffix(early,node,t);pieces=[];audits=[]
        for start in range(0,pre.shape[1],350):
            end=min(pre.shape[1],start+350)
            vv,aud=earlier.inverse(pre[:,start:end]);pieces.append(vv);audits.append(aud)
        inp=np.concatenate(pieces,axis=1);cross=np.cross(inp[1],inp[2]);cross/=np.linalg.norm(cross,axis=1)[:,None]
        qm=np.column_stack([D['x'],D['u']]);vv,nn,_=repair.evaluate(suffix,inp,cross,qm)
        sigma=np.where(np.einsum('ij,ij->i',nn,mn)>=0,1.,-1.);cross*=sigma[:,None]
        me=float(np.max(abs(vv-mw)/(1+abs(mw))))
        if me>5e-8:raise ArithmeticError(('The registered metric input failed its six-jet forward check',layout,me))
        h=repair.source_hit(inp,cross,node,j,t,chosen)
        np.savez_compressed(out/f'earlier-responsible-source-on-full-registered-material-layout-{j}-{layout}.npz',W=inp,N=cross,hit=h)
        marked.append((qm,inp,cross,h,mw,mn,D['reference_G']))
        emit(out,events,'recovered_registered_source',index=j,layout=layout,points=len(qm),could_change=len(h),signed_forward_error=me,
             largest_inverse_residual=max(x['position_residual'] for x in audits))
    H=M.hard(t);cloud=rolling.RollingPairs()
    def measure(V,no,ku,mats,shift):
        P=[V[0]];Ncloud=[no];grams=[];peaks=[float(abs(ku).max())]
        for (mw,mn,mk),row in zip(mats,marked,strict=True):
            P.append(mw[0]);Ncloud.append(mn);peaks.append(float(abs(mk).max()))
            grams.append(float(abs(repair.tensor(mw,row[-1])).max()))
        hp=H[0].copy();hn=H[1].copy()
        w,d,F=full.base.old.initial.axial.profile(hp[:,2],.25,.67)
        if np.any(w) or np.any(d):raise ArithmeticError('The true hard component meets the variable-height transition')
        hp[:,2]+=shift*F;P.append(hp);Ncloud.append(hn)
        P=np.vstack(P);Ncloud=np.vstack(Ncloud);mirror=np.array([1.,1.,-1.])
        rr=cloud.read(np.vstack([P,P*mirror]),np.vstack([Ncloud,Ncloud*mirror]),cfg['radius'])
        return dict(curvature=peaks,gram=grams,area=area(V).tolist(),inverse=[t['maximum_inverse_radius'] for t in rr['signs']],
                    penetration=[t['maximum_penetration'] for t in rr['signs']],source_pairs=rr,
                    witness_chord_peak=float(abs(repair.site_values(V,no,cases,indices)).max()))
    bm=[(m[4],m[5],core.area.forms(m[4],m[5])[0]['K']) for m in marked]
    base=measure(old,norm,K,bm,0.)
    emit(out,events,'complete_global_baseline',index=j,area_points=len(q),new_earlier_jets=fresh,
         over_all_changed_supports=len(hit),measure={k:v for k,v in base.items() if k!='source_pairs'})
    for amp in (1.,.45,.18,.063):
        f=1-amp*(1-best['f']);controls.set(f)
        V=old.copy();nnew=norm.copy()
        V[:,hit],nnew[hit],_=repair.evaluate(suffix,U[:,hit],units[hit],q[hit])
        # A single actual positive vertical deformation balances the two independently defined area rules.
        lo,hi=-.0025,.0025
        pair=lambda c:float(area(V,c).sum())
        root=brentq(pair,lo,hi,xtol=5e-15) if pair(lo)*pair(hi)<=0 else 0.
        V=full.height(V,root);facts,_,_=core.area.forms(V,nnew);nnew=facts['N'];ku=facts['K']
        mats=[]
        for qm,inp,nh,h,mw,mn,G in marked:
            now=mw.copy();n1=mn.copy()
            if len(h):now[:,h],n1[h],_=repair.evaluate(suffix,inp[:,h],nh[h],qm[h])
            now=full.height(now,root);d,_,_=core.area.forms(now,n1);mats.append((now,d['N'],d['K']))
        cur=measure(V,nnew,ku,mats,root)
        ex=repair.exact_values(V,cases,indices)
        rejected=[]
        for k,tol in [('curvature',.00020),('gram',.00015),('inverse',.00060),('penetration',1.4e-6)]:
            if np.any(np.array(cur[k])>np.asarray(base[k])+tol):rejected.append(k)
        if max(abs(np.asarray(cur['area'])))>max(abs(np.asarray(base['area'])))+1e-6:rejected.append('bare_area')
        if cur['witness_chord_peak']>=base['witness_chord_peak']-.00002:rejected.append('witness_chord')
        emit(out,events,'full_finite_trial',index=j,amp=amp,height=root,rejected=rejected,
             measure={k:v for k,v in cur.items() if k!='source_pairs'},
             position_obstructions=[(o['source'],o['positive_error_exclusion'],o['zero_error_exclusion']) for o in ex])
        if rejected:continue
        np.savez_compressed(out/f'measured-new-earlier-primitive-strengths-and-outside-height-{j}.npz',index=j,time=t,
                            fields=np.asarray(controls.keys),attenuation=f,extra_height=root)
        np.savez_compressed(out/f'measured-new-original-primitives-on-complete-bare-area-grid-{j}.npz',W=V,N=nnew,K=ku,coordinate=q)
        for idx,((mw,mn,mk),d) in enumerate(zip(mats,marked,strict=True)):
            np.savez_compressed(out/f'measured-new-original-primitives-on-registered-grid-{j}-{idx}.npz',W=mw,N=mn,K=mk,
                                coordinate=d[0],reference_G=d[-1])
        (out/f'complete-rolling-extrema-after-earlier-primitive-changes-{j}.json').write_text(json.dumps(cur['source_pairs'],allow_nan=False))
        break
    controls.close()


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=repair.movie.Movie(pc,src)
    for j in cfg['anchors']:local(j,M,src,out,events,cfg)
    emit(out,events,'complete',elapsed=time.perf_counter()-tic)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

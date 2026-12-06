"""Compose the accepted early coefficient contractions with measured later graph filters."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import time
import numpy as np

import r940_restore_the_earlier_physical_spindle_primitives_that_remove_the_terminal_position_obstruction_and_the_actual_area_height as early
import r940_correct_the_early_physical_spindle_coefficients_at_their_actual_position_only_obstructions_and_remeasure_the_bare_area_and_registered_metric as measured

legacy=measured.legacy
repair=measured.repair
fit=legacy.fit
core=measured.core
full=measured.full
Q=Fraction


def filtered_coefficients(field, co, weights, amplitude):
    """Exact convex combination of zero, the original field, and two zero-extended filters."""
    w=[Q(float(x)) for x in weights]
    if min(w)<0 or sum(w)>1+Q(1,10**12):
        raise ValueError('Invalid measured graph filter')
    w=[v*Q(float(amplitude))/max(1,sum(w)) for v in w]
    if not 0<=amplitude<=1:
        raise ValueError('The graph amplitude left its certified interval')
    v=np.array([Q(float(x)) for x in co],dtype=object).reshape(field.shape)
    padded=np.pad(v,1,mode='constant',constant_values=0)
    f0=(padded[:-2,1:-1]+2*v+padded[2:,1:-1])/4
    f1=(padded[1:-1,:-2]+2*v+padded[1:-1,2:])/4
    out=np.array((1-sum(w))*v+w[1]*f0+w[2]*f1,dtype=float).ravel()
    if abs(out).max()>abs(co).max():
        raise ArithmeticError('The stored physical graph exceeded its original global line-speed bound')
    return out


class Movie(early.Movie):
    def __init__(self,cfg,src,parent=None):
        super().__init__(cfg,src,parent)
        depth=self.parent.parent
        self.graph_objects=(depth.parent.parent,depth.parent,depth)
        self.saved_groups=tuple(tuple(o.groups) for o in self.graph_objects)
        self.changes={}
        active=cfg.get('original_graph_filter_amplitudes',{})
        for label,amp in active.items():
            j=int(label)
            with np.load(Path(src)/f'accepted-upstream-graph-coefficient-changes-{j}.npz') as a:
                if int(a['index'])!=j or float(a['time'])!=self.ts[j]:
                    raise ValueError('Graph controls have the wrong material anchor')
                w=a['weights']
                self.changes[j]=[(int(k),int(i),row.copy()) for (k,i),row in zip(a['groups'],w,strict=True) if np.any(row)]
        self.set_amplitudes({int(k):v for k,v in active.items()})

    def set_amplitudes(self,amps):
        if set(amps)!=set(self.changes):
            raise ValueError('Every retained graph family needs its own amplitude')
        for obj,original in zip(self.graph_objects,self.saved_groups,strict=True):
            obj.groups=list(original)
            obj.cache=None
        for j,items in self.changes.items():
            for k,i,w in items:
                obj=self.graph_objects[k]
                slots=[g for g,r in enumerate(self.saved_groups[k]) if r[0]==j]
                idx=slots[i]
                owner,f,co,*rest=self.saved_groups[k][idx]
                obj.groups[idx]=(owner,f,filtered_coefficients(f,co,w,amps[j]),*rest)
        self.parent.cache=None
        self._cache=None


def read_np(path):
    with np.load(path) as a:
        return {k:a[k].copy() for k in a.files}


def true_slice(W,N,q,job,ids):
    if len(ids):
        v,n,_=repair.evaluate(job,W[:,ids],N[ids],q[ids])
        return v,n
    return W[:,:0],N[:0]


def main(cfg,src,out):
    tic=time.perf_counter()
    log=[]
    def emit(tag,**data):
        row=dict(event=tag,seconds=time.perf_counter()-tic,**data)
        log.append(row)
        (out/'summary.json').write_text(json.dumps(log,allow_nan=False))
        print('REGISTERED_COMBINED_GRAPH_SHAPE',json.dumps(row,allow_nan=False),flush=True)

    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    pc=dict(pc,original_graph_filter_amplitudes={'3':1.,'8':0.})
    # Recover two independent copies of the few intervening spatial maps. One
    # retains the old controls for inverse coordinates, the other has the true new ones.
    old=repair.movie.Movie(pc,src)
    M=Movie(pc,src)
    j=8
    t=M.ts[j]
    _,old_chain,d=repair.map_nodes(old,j)
    up,chain,d1=repair.map_nodes(M.parent,j)
    old_up,_,_=repair.map_nodes(old,j)
    if d!=d1:raise ValueError('The earlier physical stage changed identity')
    oldnode,node=old_chain[d],chain[d]
    oldblock=repair.Suffix(old_up,oldnode,t)
    newblock=repair.Suffix(up,node,t)
    changed={tuple(k) for k,w in zip(M.ids,M.factors,strict=True) if w!=1}
    qarea,_,_,_,_,area=measured.input_mesh(src,j)
    bare=read_np(src/f'true-upstream-horizontal-graph-spindle-source-{j}.npz')
    q=bare['coordinate'];U=bare['W'].copy();N=bare['N'].copy()
    index={tuple(a):i for i,a in enumerate(q)}
    area_ids=np.array([index[tuple(a)] for a in qarea])
    row=read_np(src/f'upstream-input-at-every-original-physical-area-node-{j}.npz')
    if not np.array_equal(row['q'],qarea):raise ArithmeticError('The earlier physical area nodes were reordered')
    hit=repair.source_hit(row['W'],row['N'],oldnode,j,t,changed)
    if len(hit):
        U[:,area_ids[hit]],N[area_ids[hit]]=true_slice(row['W'],row['N'],qarea,newblock,hit)
    remaining=np.setdiff1d(np.arange(len(q)),area_ids)
    now,units,fresh=repair.source_jet(up,t,q[remaining])
    U[:,remaining]=now;N[remaining]=units
    np.savez_compressed(out/'combined-pregraph-actual-shell-and-area-source-8.npz',coordinate=q,W=U,N=N)
    emit('complete_union_source',points=len(q),area_points=len(area_ids),affected_area_points=len(hit),new_pregraph_points=fresh)

    t,_,D,meshes,refs,*_=legacy.original.read_start(cfg,src,j,old.parent)
    oldstages,_=legacy.split_stages(old,t)
    profile=full.base.old.initial.axial.profile
    def reconstruct(W,hint,uv,known=None):
        prior=legacy.recovery.upstream(W,oldstages,profile)
        K,units=fit.shells.curvature(prior,hint)
        if known is not None:
            raw=read_np(src/known)
            ids=raw['hit']
            if len(ids):
                prior[:,ids],units[ids]=true_slice(raw['W'],raw['N'],uv,newblock,ids)
            return prior,units,len(ids),0.
        count=0;err=0.
        for start in range(0,len(units),300):
            end=min(len(units),start+300)
            sl=slice(start,end)
            incoming,audit=oldblock.inverse(prior[:,sl])
            err=max(err,float(audit['position_residual']))
            n=np.cross(incoming[1],incoming[2]);n/=np.linalg.norm(n,axis=1)[:,None]
            ids=repair.source_hit(incoming,n,oldnode,j,t,changed)
            if len(ids):
                _,nold,_=repair.evaluate(oldblock,incoming[:,ids],n[ids],uv[sl][ids])
                n[ids]*=np.where((nold*units[sl][ids]).sum(axis=1)>=0,1.,-1.)[:,None]
                outw,outn=true_slice(incoming,n,uv[sl],newblock,ids)
                prior[:,start+ids]=outw;units[start+ids]=outn
                count+=len(ids)
        return prior,units,count,err

    inputs=[]
    for layout,dataset in enumerate(D):
        uv=np.column_stack((dataset['x'],dataset['u']))
        known=f'earlier-responsible-source-on-full-registered-material-layout-8-{layout}.npz' if layout in (6,7) else None
        uvw,un,count,er=reconstruct(dataset['W'],dataset['N'],uv,known)
        inputs.append((uvw,un))
        np.savez_compressed(out/f'combined-pregraph-registered-source-8-{layout}.npz',x=uv[:,0],u=uv[:,1],W=uvw,N=un,reference_G=dataset['reference_G'])
        emit('registered_input',layout=layout,changes_possible=count,inverse_residual=er,points=len(un))
    mi=[]
    for k,(mw,mn,side,faces) in enumerate(meshes):
        uv=np.broadcast_to([.41379,1.21832],(len(mn),2))
        a,n,c,er=reconstruct(mw,mn,uv)
        mi.append((a,n,side,faces))
        np.savez_compressed(out/f'combined-pregraph-closed-mesh-source-8-{k}.npz',W=a,N=n,side=side,F=faces)
        emit('mesh_input',layout=k,changes_possible=c,inverse_residual=er,points=len(n))

    check=read_np(src/'measured-new-original-primitives-on-complete-bare-area-grid-8.npz')
    original_m=[read_np(src/f'measured-new-original-primitives-on-registered-grid-8-{k}.npz') for k in range(2)]
    q3=read_np(src/'real-upstream-revised-bare-shells-3.npz')
    ij=np.unique(np.r_[np.linspace(0,len(q3['N'])-1,40,dtype=int),np.argmax(abs(q3['K']).max(axis=1))])
    m3=q3['coordinate'][ij]
    f3=M.eval(M.ts[3],m3[:,0],m3[:,1],True)
    err3=float(np.max(abs(core.pack(f3)-q3['W'][:,ij])/(1+abs(q3['W'][:,ij]))))
    if err3>1.e-7:raise ArithmeticError(('The middle graph family did not replay',err3))
    emit('confirmed_middle_graph_family',points=len(ij),scaled_all_six_jet_error=err3)
    cases,sites,expected,masks=repair.history.read_site(src,j)
    take=measured.witnesses_in_grid(cases,sites,masks,q)
    cloud=measured.rolling.RollingPairs()
    baseline=None;chosen=None
    for amp in (0.,1.,.60,.28,.11):
        M.set_amplitudes({3:1.,8:amp})
        stages,_=legacy.split_stages(M.parent,t)
        contact,_=M.parent.layers(t)
        dz,H,_=M.guarded_height(t)
        def forward(w):
            return full.height(fit.replay(legacy.recovery.forward(w,stages,full.height),contact),dz)
        sw=fit.replace_data(dict(coordinate=q,N=N),forward(U))
        marked=[dict(d,W=forward(w),N=n) for d,(w,n) in zip(D,inputs,strict=True)]
        ml=[(forward(w),n,side,fc) for w,n,side,fc in mi]
        V,hh,L,_=fit.prev.checked.physical(j,t,marked,H,ml,0.,[],np.zeros(0),sw['W'][:,:1],sw['N'][:1])
        if amp==0:
            err=float(np.max(abs(sw['W'][:,area_ids]-check['W'])/(1+abs(check['W']))))
            errm=[float(np.max(abs(v['W']-c['W'])/(1+abs(c['W'])))) for v,c in zip(V[-2:],original_m,strict=True)]
            if max(err,*errm)>2e-7:raise ArithmeticError(('The true earlier change did not reproduce its independent archived fields',err,errm))
            emit('baseline_replay',area=err,registered=errm)
        peaks,gm,ar=legacy.old.diag(V)
        pl=[legacy.area.pl(x,f)/r['pl']-1 for (x,n,f),r in zip(L,refs,strict=True)]
        spec=core.old.middle.systems(L,refs,cfg['loads'])
        p,n=fit.oriented_data(V,sw,hh)
        mirror=np.array([1.,1.,-1.])
        rr=cloud.read(np.vstack([p,p*mirror]),np.vstack([n,n*mirror]),cfg['radius'])
        result=dict(curvature=float(np.max(abs(sw['K']))),registered_K=peaks.tolist(),
                    gram=gm.tolist(),areas=ar.tolist(),bare_area=area(sw['W'][:,area_ids]).tolist(),pl=list(map(float,pl)),
                    spectra=[float(max(r['ratios'])) for r in spec],inverse=[r['maximum_inverse_radius'] for r in rr['signs']],
                    penetration=[r['maximum_penetration'] for r in rr['signs']],
                    signed_curvature=[float(sw['K'].min()),float(sw['K'].max())],
                    witness=float(abs(repair.site_values(sw['W'],sw['N'],cases,take)).max()))
        (out/f'combined-full-oriented-rolling-8-{amp}.json').write_text(json.dumps(rr,allow_nan=False))
        if amp==0:
            baseline=result
            emit('new_combined_baseline',measure=result)
            continue
        reject=[]
        for k,tol,useabs in [('registered_K',.0002,False),('gram',.00015,False),('areas',4e-6,True),
                               ('bare_area',1.2e-6,True),('pl',4e-6,True),('spectra',.0001,False),
                               ('inverse',.00065,False),('penetration',1.5e-6,False),('witness',.00015,False)]:
            near=np.asarray(result[k]);far=np.asarray(baseline[k])
            if useabs:near=abs(near);far=abs(far)
            if np.any(near>far+tol):reject.append(k)
        if result['curvature']>=baseline['curvature']-.0001:reject.append('whole_sample_curvature')
        emit('actual_combined_trial',amp=amp,rejected=reject,measure=result)
        if reject:continue
        chosen=amp
        np.savez_compressed(out/'accepted-combined-graph-filters.npz',anchors=[3,8],amplitudes=[1.,amp])
        np.savez_compressed(out/'accepted-combined-shell-and-area-8.npz',**sw)
        for k,v in enumerate(V):np.savez_compressed(out/f'accepted-combined-registered-world-8-{k}.npz',**v)
        for k,v in enumerate(spec):np.savez_compressed(out/f'accepted-combined-closed-mesh-8-{k}.npz',**v)
        break
    M.set_amplitudes({3:1.,8:chosen or 0.})
    uv=q[::max(1,len(q)//8)][:8]
    audit=[]
    for x in (M.ts[3],(M.ts[3]+M.ts[4])/2,(M.ts[7]+t)/2,t):
        f=M.eval(x,uv[:,0],uv[:,1],True)
        if not np.isfinite(core.pack(f)).all():raise ArithmeticError('The combined true movie failed at an intermediate time')
        audit.append([float(x),float(abs(f['K']).max())])
        if x==t and chosen:
            ii=[index[tuple(v)] for v in uv]
            err=float(np.max(abs(core.pack(f)-sw['W'][:,ii])/(1+abs(sw['W'][:,ii]))))
            if err>2e-7:raise ArithmeticError(('Whole time definition disagreed at the accepted anchor',err))
    emit('complete',terminal_amplitude=chosen,middle_amplitude=1.,time_checks=audit)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

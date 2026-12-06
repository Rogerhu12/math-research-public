"""Check the signed middle primitive change on every retained physical and material layout."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import r940_select_signed_changes_of_the_original_middle_spindle_primitives_with_both_actual_registered_curvature_and_metric_grids_inside_the_optimization as signed

combined=signed.combined
measured,legacy,repair=combined.measured,combined.legacy,combined.repair
core,full,fit=combined.core,combined.full,combined.fit


class Movie(combined.Movie):
    def __init__(self,cfg,src,parent=None):
        super().__init__(cfg,src,parent)
        _,chain,k=repair.map_nodes(self.parent,3)
        with np.load(Path(src)/'accepted-original-middle-signed-coefficients-and-independent-height.npz') as d:
            if int(d['index'])!=3 or float(d['time'])!=self.ts[3]:
                raise ValueError('Signed source fields do not refer to the third anchor')
            self.middle=signed.SignedControls(chain[k],3,d['fields'])
            self.middle_target=d['multipliers'].copy()
            self.middle_height=float(d['extra_height'])
        if abs(self.middle_height)>.0013+1e-15:raise ArithmeticError('Unsupported height correction')
        self.set_middle(cfg.get('middle_signed_original_amplitude',1.))

    def set_middle(self,amp):
        if not 0<=amp<=1:raise ValueError('Invalid middle source amplitude')
        self.middle_amp=float(amp)
        self.middle.set((1.-amp)+amp*self.middle_target)
        self._cache=None
        self._middlecache=None
        self.parent.cache=None

    def guarded_height(self,t):
        if self._middlecache is not None and self._middlecache[0]==t:return self._middlecache[1]
        old,H,oldgate=super().guarded_height(t)
        if not self.ts[2]<t<self.ts[4] or self.middle_amp==0:return old,H,oldgate
        u=(t-self.ts[2])/(self.ts[3]-self.ts[2]) if t<=self.ts[3] else (self.ts[4]-t)/(self.ts[4]-self.ts[3])
        P,rem=self.clearance(H[:2],1.49,.723,192,29)
        gate=float(full.base.smooth((P[:,2].min()-rem-.67)/.0005))
        d=self.middle_amp*self.middle_height*float(full.base.smooth(u))*gate
        if old!=0:raise ArithmeticError('Two distinct height changes overlap')
        X,N,*aux=H
        p,dp,integ=full.base.old.initial.axial.profile(X[:,2],.25,.67)
        if np.any(p) or np.any(dp):raise ArithmeticError('A hard component meets the height transition')
        X=X.copy();X[:,2]+=d*integ
        self._middlecache=t,(d,(X,N,*aux),gate)
        return self._middlecache[1]


def main(cfg,src,out):
    start=time.perf_counter();events=[]
    def emit(tag,**kw):
        row=dict(event=tag,seconds=time.perf_counter()-start,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_COMPLETE_SIGNED_MIDDLE',json.dumps(row,allow_nan=False),flush=True)
    j=3
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src);old=combined.Movie(pc,src)
    t=M.ts[j]
    up,chain,k=repair.map_nodes(M.parent,j)
    original,oldchain,k0=repair.map_nodes(old.parent,j)
    if k!=k0:raise ArithmeticError('Different incident physical stage')
    newblock=repair.Suffix(up,chain[k],t);oldblock=repair.Suffix(original,oldchain[k],t)
    changed={q for q,w in zip(M.middle.keys,M.middle_target,strict=True) if w!=1}
    qarea,_,_,_,_,area=measured.input_mesh(src,j)
    shell=combined.read_np(src/'true-upstream-horizontal-graph-spindle-source-3.npz')
    saved=combined.read_np(src/'real-upstream-revised-bare-shells-3.npz')
    accepted=combined.read_np(src/'accepted-signed-middle-bare-physical-area-3.npz')
    q=shell['coordinate'];indices={tuple(v):i for i,v in enumerate(q)}
    area_ids=np.array([indices[tuple(v)] for v in qarea])
    if not np.array_equal(q,saved['coordinate']) or not np.array_equal(qarea,accepted['coordinate']):
        raise ArithmeticError('Physical nodes changed order')
    _,_,D,meshes,refs,*_=legacy.original.read_start(cfg,src,j,old.parent)
    # The old upstream coordinates were recovered before the three graph filters.
    # Undo the original graph, using the unfiltered instance for this operation.
    raw=repair.movie.Movie(pc,src)
    oldstages,_=legacy.split_stages(raw,t)
    profile=full.base.old.initial.axial.profile
    def incoming(W,N,uv,tag,known=None,known_ids=None):
        count=len(N);u=np.empty_like(W);nn=np.empty_like(N);left=np.ones(count,bool)
        if known is not None:
            ii=np.arange(count) if known_ids is None else known_ids
            u[:,ii]=known['W'];nn[ii]=known['N'];left[ii]=False
        missing=np.flatnonzero(left);err=0.;hits=[]
        for ids in np.array_split(missing,max(1,(len(missing)+383)//384)):
            if not len(ids):continue
            a,audit=oldblock.inverse(W[:,ids]);err=max(err,float(audit['position_residual']))
            n=np.cross(a[1],a[2]);n/=np.linalg.norm(n,axis=1)[:,None]
            # The original ambient map is orientation preserving, so its inverse
            # preserves the orientation of the two tangent columns.
            raw_normal=np.cross(W[1,ids],W[2,ids])
            n*=np.where((raw_normal*N[ids]).sum(axis=1)>=0,1.,-1.)[:,None]
            u[:,ids]=a;nn[ids]=n
        for i in range(0,count,768):
            ids=np.arange(i,min(i+768,count))
            h=repair.source_hit(u[:,ids],nn[ids],oldchain[k],j,t,changed)
            hits.extend(ids[h].tolist())
        hits=np.array(hits,dtype=int)
        np.savez_compressed(out/f'signed-original-middle-source-{tag}.npz',W=u,N=nn,coordinate=uv,hit=hits)
        emit('retained_incident_jet',group=tag,points=count,new_inverse=len(missing),changed=len(hits),inverse_residual=err)
        return W,N,uv,hits,u[:,hits],nn[hits]
    def apply(data):
        W,N,uv,ids,u,nn=data
        W=W.copy();N=N.copy()
        if len(ids):W[:,ids],N[ids],_=repair.evaluate(newblock,u,nn,uv[ids])
        return W,N
    area_in=combined.read_np(src/'upstream-input-at-every-original-physical-area-node-3.npz')
    if not np.array_equal(area_in['q'],qarea):raise ArithmeticError('Earlier physical coordinates differ')
    sb=incoming(shell['W'],shell['N'],q,'shell',area_in,area_ids)
    marks=[];mi=[]
    for i,d in enumerate(D):
        uv=np.column_stack((d['x'],d['u']))
        W=legacy.recovery.upstream(d['W'],oldstages,profile)
        _,n=fit.shells.curvature(W,d['N'])
        data=combined.read_np(src/f'earlier-responsible-source-on-full-registered-material-layout-3-{i}.npz') if i in (4,5) else None
        marks.append(incoming(W,n,uv,f'material-{i}',data))
    for i,(W,N,side,fc) in enumerate(meshes):
        a=legacy.recovery.upstream(W,oldstages,profile);_,n=fit.shells.curvature(a,N)
        uv=np.broadcast_to([.41379,1.21832],(len(n),2))
        mi.append((incoming(a,n,uv,f'closed-{i}'),side,fc))
    cloud=measured.rolling.RollingPairs()
    cases,sites,_,masks=repair.history.read_site(src,j)
    masks=measured.witnesses_in_grid(cases,sites,masks,q)
    for amp in [0.,1.,.75,.5,.25]:
        M.set_middle(amp)
        stages,_=legacy.split_stages(M.parent,t);contact,_=M.parent.layers(t)
        dz,H,gate=M.guarded_height(t)
        def F(data):
            w,n=apply(data)
            w=full.height(fit.replay(legacy.recovery.forward(w,stages,full.height),contact),dz)
            return w,n
        w,n=F(sb);sh=fit.replace_data(dict(coordinate=q,N=n),w)
        m=[]
        for d,input in zip(D,marks,strict=True):
            v,n=F(input);m.append(dict(d,W=v,N=n))
        ml=[(*F(data),side,fc) for data,side,fc in mi]
        V,hh,L,_=fit.prev.checked.physical(j,t,m,H,ml,0.,[],np.zeros(0),w[:,:1],sh['N'][:1])
        p,n=fit.oriented_data(V,sh,hh);refl=np.array([1.,1.,-1.])
        roll=cloud.read(np.vstack([p,p*refl]),np.vstack([n,n*refl]),cfg['radius'])
        K,g,ar=legacy.old.diag(V)
        specs=core.old.middle.systems(L,refs,cfg['loads'])
        pl=[legacy.area.pl(x,fc)/r['pl']-1 for (x,n,fc),r in zip(L,refs,strict=True)]
        vals=dict(curvature=float(abs(sh['K']).max()),range=[float(sh['K'].min()),float(sh['K'].max())],registered_K=K.tolist(),gram=g.tolist(),areas=ar.tolist(),
                  bare_area=area(w[:,area_ids]).tolist(),pl=list(map(float,pl)),spectra=[float(max(r['ratios'])) for r in specs],
                  witness=float(abs(repair.site_values(w,sh['N'],cases,masks)).max()),
                  polars=[[r['source'],r['positive_error_exclusion'],r['zero_error_exclusion']] for r in repair.exact_values(w,cases,masks)],
                  inverse=[r['maximum_inverse_radius'] for r in roll['signs']],penetration=[r['maximum_penetration'] for r in roll['signs']])
        if amp==0:
            err=float(np.max(abs(w-saved['W'])/(1+abs(saved['W']))))
            if err>2e-7:raise ArithmeticError(('The combined parent changed',err))
            base=vals;emit('original_union',six_trace_error=err,measure=base);continue
        if amp==1:
            olderr=float(np.max(abs(w[:,area_ids]-accepted['W'])/(1+abs(accepted['W']))))
            if olderr>2e-7:raise ArithmeticError(('The signed area was not restored',olderr,dz,gate))
        reasons=[]
        for key,tol,absval in [('curvature',2e-4,False),('registered_K',2e-4,False),('gram',.00015,False),('areas',4e-6,True),('pl',4e-6,True),
                               ('bare_area',1.2e-6,True),('spectra',.0001,False),('inverse',.00065,False),('penetration',1.5e-6,False)]:
            now=np.asarray(vals[key]);was=np.asarray(base[key])
            if absval:now=abs(now);was=abs(was)
            if np.any(now>was+tol):reasons.append(key)
        if vals['witness']>=base['witness']-2e-5:reasons.append('source_chords')
        emit('candidate',amplitude=amp,height=dz,gate=gate,measure=vals,rejected=reasons)
        (out/f'complete-signed-middle-rolling-{amp}.json').write_text(json.dumps(roll,allow_nan=False))
        if reasons:continue
        np.savez_compressed(out/'accepted-complete-middle-amplitude.npz',amplitude=amp,extra_height=dz,time=t)
        np.savez_compressed(out/'accepted-complete-signed-middle-bare-world-3.npz',**sh)
        for i,d in enumerate(V):np.savez_compressed(out/f'accepted-complete-signed-middle-material-3-{i}.npz',**d)
        for i,d in enumerate(specs):np.savez_compressed(out/f'accepted-complete-signed-middle-spectrum-3-{i}.npz',**d)
        break
    else:
        M.set_middle(0.);amp=0.
    test=np.unique(np.r_[np.linspace(0,len(q)-1,13,dtype=int),np.concatenate(masks)])
    if amp:
        check=M.eval(t,q[test,0],q[test,1],True)
        err=float(np.max(abs(core.pack(check)-w[:,test])/(1+abs(w[:,test]))))
        if err>2e-7:raise ArithmeticError(('The final all-time reader changed the accepted image',err))
    else:err=None
    mid=[]
    for at in [(M.ts[2]+t)/2,(t+M.ts[4])/2,M.ts[8]]:
        ii=q[test[:3]]
        f=M.eval(at,ii[:,0],ii[:,1],True)
        if not np.isfinite(core.pack(f)).all():raise ArithmeticError('Nonfinite combined movie')
        mid.append([float(at),float(abs(f['K']).max())])
    emit('complete',middle_amplitude=amp,terminal_amplitude=1.,middle_six_trace_error=err,other_times=mid)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

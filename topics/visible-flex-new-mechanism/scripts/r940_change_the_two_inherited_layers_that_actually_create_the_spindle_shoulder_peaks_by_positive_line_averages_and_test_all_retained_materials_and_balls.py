"""Compare genuine source regularizations at two traced focal failures, with physical two-jet, material, area and rolling tests."""
from pathlib import Path
import json,sys,time

import numpy as np
from scipy.optimize import brentq
import r940_spread_a_compact_spindle_focal_field_along_a_true_line_segment_without_losing_positive_speed_and_recover_its_two_jet as spread
import r940_resolve_the_actual_two_dimensional_material_stencils_of_the_remaining_spindle_ball_pairs_and_apply_either_a_one_end_tilt_or_a_midpoint_flat_quadratic as checked

full,fit,core=spread.full,spread.fit,checked.core
area,earlier=checked.area,checked.earlier


def specification(live,sites,axis,scale):
    spec=[];center=sites
    for fs,owner,co in live:
        D=np.zeros((len(fs),3))
        for i,(f,c) in enumerate(zip(fs,co)):
            if not c:continue
            h=getattr(f,'rz',f.r);r=max(h,f.r)
            if f.C[2]-h<=.0499999 or f.C[2]+h+scale*r>=.60:continue
            if np.min(np.linalg.norm(center-f.C,axis=1))>r*(1+scale)+.008:continue
            v=f.v.copy() if axis!='vertical' else np.array([0.,0.,1.])
            if axis=='horizontal':v[2]=0.
            if axis=='azimuth':v=np.array([-f.C[1],f.C[0],0.])
            l=np.linalg.norm(v)
            if l<.01:continue
            if v[2]<0:v=-v
            D[i]=v*(scale*r/l)
        spec.append(D)
        center=fit.layer(np.stack([center]+[np.zeros_like(center)]*5),fs,co)[0]
    return spec


def average_root(states):
    tabs=[]
    for d in states[-2:]:
        W=d['W'];cross=np.cross(W[1],W[2]);mass=np.linalg.norm(cross,axis=1)
        nz=cross[:,2]/mass
        v=full.base.old.initial.axial.profile(W[0,:,2],.25,.67)[0]
        tabs.append((d,mass,1-nz*nz,v))
    def residual(c):
        values=[]
        for d,mass,w,b in tabs:
            a=c*b*(2+c*b)*w
            values.append(d['rules'][0]@(mass-d['dm']+mass*a/(1+np.sqrt(1+a)))/d['den'][0])
        return float(np.mean(values))
    if residual(-.02)*residual(.02)>0:return None
    return float(brentq(residual,-.02,.02,xtol=1e-15,rtol=3e-14))


def ball(ch):
    return max(w['reciprocal_radius'] for v in ch['near'] for w in v['signed'] if w),np.array([v['max_or_negative_search_cutoff'] for v in ch['far']])


def evaluate(cfg,src,out,j,M,emit):
    options=cfg['anchors'][str(j)];t,law,live,outer=spread.stages(M,j);H=M.hard(t)[:2]
    cap,rad=M.parent.parent.measure.old.field.lower_cap_clearance(H,1.49,.723,192,29)
    if np.min(cap[:,2])-rad<=.68:raise ValueError("The low-only directional averaging region approaches the upper hard cap")
    target=law.parent.parent if j==3 else law.parent
    registered={id(fs):original for index,fs,owner,original,groups in target.stages if index==j}
    if any(id(fs) not in registered for fs,owner,co in live):raise ArithmeticError("An active stage lost its registered whole-time coefficients")
    r=cfg['radius']
    d=area.read(src,options['patch']);W,N,K,uv=d['W'],d['N'],d['K'],d['coordinate']
    with np.load(src/options['trace']) as h:
        k=list(h['names']).index(type(target).__module__+'.Movie')
        index=h['full_indices'];past=h['W'][k-1];pn=h['N'][k-1]
    take=np.setdiff1d(np.arange(len(uv)),index)
    w=np.empty_like(W);n=np.empty_like(N);w[:,index]=past;n[index]=pn
    w[:,take],n[take]=spread.source(W[:,take],N[take],law,t,live,outer)
    replay=spread.replay(w,law,t,live,outer)
    source_error=float(abs(replay-W).max())
    if source_error>3e-8:raise ArithmeticError(("The actual candidate source is different",j,source_error))
    np.savez_compressed(out/f'recovered-incoming-true-two-jets-on-the-transverse-neighborhood-{j}.npz',coordinates=uv,W=w,N=n)
    peak=abs(K).max(axis=1);top=np.argsort(peak)[-95:]
    sites=w[0,top];hold=np.arange(len(w[0]))%7==4
    sample=np.unique(np.r_[top,np.flatnonzero(~hold)[::11],np.argsort(peak)[-450::2]])
    sample=sample[~hold[sample]]
    limit=float(peak.max());held=float(peak[hold].max());proposals=[]
    for axis in ('tangent','horizontal','vertical','azimuth'):
        for scale in (.22,.48,.86,1.22):
            spec=specification(live,sites,axis,scale)
            if not any(np.any(a) for a in spec):continue
            for mix in (.30,.70,1.):
                ls=spread.altered(live,spec,mix)
                ww=spread.replay(w[:,sample],law,t,ls,outer)
                score=float(abs(fit.geometry(ww,n[sample])[0]).max())
                proposals.append((score,axis,scale,mix,spec))
    proposals.sort(key=lambda row:row[0])
    choices=[];used=set()
    for score,axis,scale,mix,spec in proposals:
        if (axis,scale) in used:continue
        used.add((axis,scale));choices.append((score,axis,scale,mix,spec))
        if len(choices)==cfg['validated_directions']:break
    emit('actual_source_smoothing',index=j,source_error=source_error,previous_cached=len(index),new_inverses=len(take),sample=len(sample),
         original=limit,held=held,candidates=[list(x[:4]) for x in choices])
    if not choices:return
    D=[];mesh=[];refs=[];sources=[];ms=[];spec0=[];areas=[];pl=[]
    for k,(wf,mf) in enumerate(zip(options['world'],options['mesh'])):
        d=area.read(src,wf);m=area.read(src,mf);rf=area.read(src,cfg['reference'][k%2])
        d['rules']=area.weights(d['x'],d['u']);d['dm']=np.sqrt(np.linalg.det(d['reference_G']));d['den']=d['rules']@d['dm']+core.HARD
        d['gmax']=float(abs(core.physical(d['W'],d['N'],d['reference_G'])[3]).max())
        areas.append(d['rules']@(np.sqrt(np.linalg.det(d['G']))-d['dm'])/d['den'])
        ref=dict(upper=rf['P1'],lower=rf['CR'],pl=area.pl(rf['X'],rf['F']));refs.append(ref)
        pl.append(area.pl(m['X'],m['F'])/ref['pl']-1);spec0.append(max(m['ratios']))
        v,side=earlier.mesh_half(m);mesh.append((v['W'],v['N'],side,m['F']))
        local_source=spread.source(d['W'],d['N'],law,t,live,outer)
        mesh_source=spread.source(v['W'],v['N'],law,t,live,outer)
        for ww,expected in ((local_source[0],d['W']),(mesh_source[0],v['W'])):
            if abs(spread.replay(ww,law,t,live,outer)-expected).max()>3.e-8:raise ArithmeticError("Full layout source round trip failed")
        np.savez_compressed(out/f'incoming-supported-world-and-mesh-{j}-{k}.npz',x=d['x'],u=d['u'],W=local_source[0],N=local_source[1],mesh_W=mesh_source[0],mesh_N=mesh_source[1])
        D.append(d);sources.append(local_source);ms.append(mesh_source)
    K0=np.array([abs(d['K']).max() for d in D]);G0=np.array([d['gmax'] for d in D]);areas=np.array(areas);pl=np.array(pl)
    oldcontact=json.loads((src/options['contact']).read_text());near,far=ball(oldcontact)
    for score,axis,scale,mix,spec in choices:
        bounds=[spread.guard_bound(fs,registered[id(fs)],dis) for (fs,_,c),dis in zip(live,spec)]
        if max(bounds,default=0)>=1:
            emit('whole_space_bound',index=j,axis=axis,scale=scale,maximum=float(max(bounds)));continue
        for alpha in sorted({mix,.5*mix,.18*mix,.055*mix},reverse=True):
            ls=spread.altered(live,spec,alpha);pw=spread.replay(w,law,t,ls,outer)
            pk=abs(fit.geometry(pw,n)[0]).max(axis=1)
            if pk.max()>limit-.00012 or pk[hold].max()>held+.00005:continue
            temp=[dict(d,W=spread.replay(ww,law,t,ls,outer)) for d,(ww,nn) in zip(D,sources)]
            b=average_root(temp)
            if b is None:continue
            rawmesh=[(spread.replay(ww,law,t,ls,outer),nn,p[2],p[3]) for (ww,nn),p in zip(ms,mesh)]
            states,H2,m,(patch,pnormal,pk2)=checked.physical(j,t,temp,H,rawmesh,b,[],np.zeros(0),pw,n)
            kmax=np.array([abs(x['K']).max() for x in states]);gram=np.array([x['gmax'] for x in states]);ar=np.array([x['area'] for x in states])
            pv=np.array([area.pl(X,F)/ref['pl']-1 for (X,_,F),ref in zip(m,refs)])
            ok=(np.all(kmax<=np.maximum(K0,1/r)+.00035) and np.all(gram<=G0+.0006) and
                np.all(abs(ar[-2:])<=abs(areas[-2:])+.00004) and np.all(abs(pv[-2:])<=abs(pl[-2:])+.00004) and
                abs(pk2).max()<limit-.00012 and abs(pk2[hold]).max()<held+.00005)
            emit('true_material_and_area',index=j,axis=axis,scale=scale,amplitude=alpha,patch=float(abs(pk2).max()),curvature=kmax.tolist(),gram=gram.tolist(),passed=bool(ok))
            if not ok:continue
            updated=earlier.measured.all_pairs.ordered_chords(states,dict(X=H2[0],N=H2[1]),r);nr,fr=ball(updated)
            if nr>max(near,1/r)+.00002 or np.any(fr>np.maximum(0,far)+2e-9):
                emit('true_signed_balls',index=j,short=nr,far=fr.tolist(),passed=False);continue
            sys=core.old.middle.systems(m,refs,cfg['loads']);ss=np.array([max(z['ratios']) for z in sys])
            if np.any(ss>np.array(spec0)+.00015):continue
            cuts=np.cumsum([0,*[len(g) for g in spec]])
            np.savez_compressed(out/f'accepted-positive-line-averages-{j}.npz',index=j,time=t,sections=cuts,displacement=np.vstack(spec),amplitude=alpha,extra_axial=b,certified_gradient_bounds=[str(v) for v in bounds])
            for k,(s,v) in enumerate(zip(states,sys)):
                np.savez_compressed(out/f'line-averaged-complete-world-{j}-{k}.npz',**s)
                np.savez_compressed(out/f'line-averaged-complete-mesh-{j}-{k}.npz',**v)
            np.savez_compressed(out/f'line-averaged-dense-patch-{j}.npz',W=patch,N=pnormal,K=pk2,coordinate=uv)
            (out/f'line-averaged-complete-ordered-chords-{j}.json').write_text(json.dumps(updated))
            emit('accepted',index=j,axis=axis,scale=scale,amplitude=alpha,post_height=b,peak=float(abs(pk2).max()),held=float(abs(pk2[hold]).max()),short=nr,far=fr.tolist(),spectrum=ss.tolist())
            return


def main(cfg,src,out):
    start=time.perf_counter();rows=[]
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=full.Movie(pc,src)
    def emit(event,**data):
        row=dict(event=event,seconds=time.perf_counter()-start,**data);rows.append(row)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False))
        print('REGISTERED_SPINDLE_SOURCE_LINE_AVERAGE',json.dumps(row),flush=True)
    for j in (3,8):evaluate(cfg,src,out,j,M,emit)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

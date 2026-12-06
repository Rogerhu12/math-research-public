"""Vary the initial and terminal physical immersions and form the reference from the new initial tangents."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_join_the_actual_initial_spindle_and_all_eight_registered_immersions_on_common_material_quadratures_before_varying_the_reference as study

import r940_restore_both_the_forty_middle_spindle_source_controls_and_the_terminal_spatial_metric_change_as_one_moving_surface as middle

phys=study.physical
tm=phys.terminal
fit=tm.fit
core=tm.core
read=study.read
RAD=.356055


def tangent(W):
    return W[1:3].transpose(1,0,2)


def spectrum(d,r):
    T=tangent(d['W']);T0=tangent(r['W'])
    A=T@T.transpose(0,2,1);G=T0@T0.transpose(0,2,1)
    inv=np.linalg.inv(np.linalg.cholesky(G))
    lam,directions=np.linalg.eigh(inv@A@inv.transpose(0,2,1))
    v=directions.transpose(0,2,1)@inv
    return lam-1,v@T,v@T0


def other_common_metrics(rows,references,final):
    """A pairwise necessary error and the error for one convex mean of the actual metrics."""
    lo=float('inf');hi=0.;lower=0.;witness=None
    for k in (0,1):
        by_index={}
        for d,r,j,name in rows:
            if name!=f'new_{j}_{k}':continue
            initial=references.get(id(r),r)
            moving=final.get(id(d),d)
            by_index[0]=initial['G']
            by_index[j]=moving['G']
        mats=[by_index[j] for j in range(9)]
        mean=sum(mats)/9
        L=np.linalg.inv(np.linalg.cholesky(mean))
        for A in mats:
            vals=np.linalg.eigvalsh(L@A@L.transpose(0,2,1))
            lo=min(lo,float(vals.min()));hi=max(hi,float(vals.max()))
        for i,A in enumerate(mats):
            L=np.linalg.inv(np.linalg.cholesky(A))
            for j,B in enumerate(mats[:i]):
                vals=np.linalg.eigvalsh(L@B@L.transpose(0,2,1))
                distortion=np.maximum(vals[:,1],1/vals[:,0]);p=int(np.argmax(distortion))
                eps=(distortion[p]-1)/(distortion[p]+1)
                if eps>lower:lower=float(eps);witness=[k,i,j,p]
    return dict(any_reference_pairwise_lower=lower,active_layout_times_point=witness,
                global_arithmetic_mean_scale=(hi+lo)/2,arithmetic_mean_finite_error=(hi-lo)/(hi+lo))


def area(d,r):
    T=tangent(d['W']);V=tangent(r['W'])
    a=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    b=np.linalg.norm(np.cross(V[:,0],V[:,1]),axis=1)
    w=np.atleast_2d(d['weights'])
    return w@(a-b)/(w@b+core.HARD)


def area_derivative(d,fields):
    T=tangent(d['W']);den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    N=d['N'];w=np.atleast_2d(d['weights'])
    cols=[]
    for f in fields:
        ids,_,g,_=f.scalar(d['W'][0])
        h=g@f.e-(N[ids]@f.e)*(g*N[ids]).sum(axis=1)
        cols.append(w[:,ids]@(den[ids]*h))
    return np.stack(cols,axis=1)


def response(d,U,fields):
    X=d['W'][0]
    a=np.zeros((len(X),2,len(fields)))
    for i,f in enumerate(fields):
        ids,_,g,_=f.scalar(X)
        a[ids,:,i]=2*(U[ids]@f.e)*np.einsum('nki,ni->nk',U[ids],g)
    return a


def sampled(d,ids):
    out={'W':d['W'][:,ids],'N':d['N'][ids]}
    if 'weights' in d:out['weights']=np.atleast_2d(d['weights'])[:,ids]
    return out


def moved(d,fs,co):
    W,N=tm.apply(d['W'],d['N'],fs,co)
    G,_,_=core.area.forms(W,N)
    return dict(d,W=W,N=N,G=G['G'],K=G['K'],II=G['II'])


def field_data(fields,coeff):
    return dict(center=np.array([f.center for f in fields]),axis=np.array([f.e for f in fields]),
        direction=np.array([f.v for f in fields]),radius=np.array([f.r for f in fields]),
        degree=np.array([f.degree for f in fields]),co=coeff)


def proposals(pairs,hard,initial):
    fields=[];C=[]
    cap=cKDTree(hard['cover']);hardpoints=cKDTree(hard['X'])
    radius0=1.780275
    for d,r,idx,name in pairs:
        if not initial and idx!=8:continue
        error,V,U=spectrum(d,r)
        physical=r if initial else d
        directions=U if initial else V
        order=np.argsort(abs(error).max(axis=1))[::-1];count=0
        for k in order[:900]:
            x=physical['W'][0,k];n=physical['N'][k]
            room=min(x[2]-.0525,cap.query(x)[0]-float(hard['fill'])-.002,hardpoints.query(x)[0]-.001)
            if initial:room=min(room,radius0-np.linalg.norm(x)-.001)
            if room<.024 or any(np.linalg.norm(x-c)<.041 for c in C):continue
            v=tm.normalized(directions[k,np.argmax(abs(error[k]))])
            # The signed normal component gives a genuine normal variation of the image.
            for size in (.085,.18):
                radius=min(size,.94*room)
                if radius<.021:continue
                e=tm.normalized(v+.075*n)
                if not any(np.linalg.norm(f.center-x)<1e-9 and abs(f.r-radius)<1e-7 for f in fields):
                    fields.append(tm.Field(x,e,v,radius,1))
            C.append(x.copy());count+=1
            if count>=(4 if idx==8 else 2):break
        if len(fields)>=78:break
    return fields


def linear_fit(pairs,F0,S0,S8,hard0,hard8):
    f0=proposals(pairs,hard0,True);f8=proposals(pairs,hard8,False)
    if not f0 or not f8:raise ArithmeticError('One side has no protected positive-radius physical supports')
    n0=len(f0);n8=len(f8);n=n0+n8
    M=[];b=[]
    def lines(val,J,upper,goal):
        vv=val.ravel();B=J.reshape(len(vv),n)
        z=-np.ones(len(vv)) if goal else np.zeros(len(vv))
        for sign in (-1.,1.):
            M.append(np.c_[sign*B,z]);b.append(upper-sign*vv)
    for d,r,j,name in pairs:
        lam,U,U0=spectrum(d,r);deviation=abs(lam).max(axis=1)
        ids=np.unique(np.r_[np.argsort(deviation)[-160:],np.arange(0,len(deviation),max(1,len(deviation)//48))])
        R=sampled(r,ids);D=sampled(d,ids);val=lam[ids]
        jac0=-(val+1)[:,:,None]*response(R,U0[ids],f0)
        jac8=response(D,U[ids],f8) if j==8 else np.zeros((len(ids),2,n8))
        J=np.concatenate([jac0,jac8],axis=2)
        lines(val,J,float(deviation.max())+.00004,False)
        if j in (7,8):
            active=np.max(abs(J),axis=(1,2))>.002
            if active.any():
                lines(val[active],J[active],float(abs(val[active]).max()),True)
        w=np.atleast_2d(d['weights'])
        T=tangent(r['W']);den=w@np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)+core.HARD
        a0=area_derivative(r,f0)
        a8=area_derivative(d,f8) if j==8 else np.zeros((w.shape[0],n8))
        err=area(d,r)
        JA=np.concatenate((-(1+err[:,None])*a0,a8),axis=1)/den[:,None]
        # Preserve both signs of the signed quadrature error on each actual mesh.
        for sgn in (-1.,1.):
            M.append(np.c_[sgn*JA*1.e5,np.zeros(len(err))])
            b.append((abs(err)+2.5e-6-sgn*err)*1.e5)
    for field,fs,initial in [(F0,f0,True),(S0,f0,True),(S8,f8,False)]:
        curv,V,_,_=tm.field_rows(field['W'],field['N'])
        ab=abs(curv).max(axis=1);near=np.argsort(ab)[-320:]
        ids=[near,np.arange(0,len(ab),max(1,len(ab)//100))]
        for f in fs:
            inside=np.flatnonzero(np.sum((field['W'][0]-f.center)**2,axis=1)<f.r*f.r)
            if len(inside):ids.append(inside[np.argsort(ab[inside])[-20:]])
        ii=np.unique(np.concatenate(ids));d=sampled(field,ii);k=curv[ii]
        J=np.stack([tm.derivatives(f,d['W'][0],d['N'],k,V[ii],None,None)[0] for f in fs],axis=2)
        zero=np.zeros((len(ii),2,n8 if initial else n0))
        lines(k,np.concatenate((J,zero) if initial else (zero,J),axis=2),float(ab.max())+(.00012 if initial else .00025),False)
    A=np.vstack(M);rhs=np.concatenate(b)
    upper=np.column_stack((A[:,:n],-A[:,:n],A[:,-1]))
    lip0=np.r_[[f.lip for f in f0],np.zeros(n8)]
    lip8=np.r_[np.zeros(n0),[f.lip for f in f8]]
    upper=np.vstack([upper,np.r_[lip0,lip0,0.],np.r_[lip8,lip8,0.]])
    rhs=np.r_[rhs,.20,.20]
    obj=np.r_[np.full(2*n,2.e-5),1.]
    result=linprog(obj,A_ub=upper,b_ub=rhs,bounds=[(0.,.082)]*(2*n)+[(-.22,0.)],method='highs')
    info=dict(success=bool(result.success),message=result.message,rows=len(rhs),initial_fields=n0,terminal_fields=n8)
    if not result.success:return f0,f8,None,info
    co=result.x[:n]-result.x[n:2*n]
    if np.linalg.norm(co[:n0])<1.e-8 or np.linalg.norm(co[n0:])<1.e-8:
        # Retain the complete constraints and ask each endpoint to help one movable
        # terminal extremum. The two required signed changes are finite model rows.
        extra=[]
        for d,r,j,name in pairs[:2]:
            lam,U,U0=spectrum(d,r)
            J0=-(lam+1)[:,:,None]*response(r,U0,f0);J8=response(d,U,f8)
            need=(np.max(abs(J0),axis=2)>.02)&(np.max(abs(J8),axis=2)>.02)
            if not need.any():continue
            pos=np.unravel_index(np.argmax(np.where(need,abs(lam),-1)),lam.shape)
            sign=np.sign(lam[pos])
            for v in (np.r_[sign*J0[pos],np.zeros(n8)],np.r_[np.zeros(n0),sign*J8[pos]]):
                extra.append(np.r_[v,-v,0.])
        if extra:
            both=linprog(obj,A_ub=np.vstack([upper,np.asarray(extra)]),b_ub=np.r_[rhs,np.full(len(extra),-1.e-5)],
                         bounds=[(0.,.082)]*(2*n)+[(-.22,0.)],method='highs')
            info['both_shapes_selected']=bool(both.success)
            if both.success:
                result=both;co=result.x[:n]-result.x[n:2*n]
    info.update(prediction=-float(result.x[-1]),initial_DV=float(lip0@abs(co)),terminal_DV=float(lip8@abs(co)))
    return f0,f8,co,info


def main(cfg,src,out):
    start=time.perf_counter();events=[]
    def emit(event,**kw):
        row=dict(event=event,seconds=time.perf_counter()-start,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_ACTUAL_CHANGED_REFERENCE',json.dumps(row,allow_nan=False),flush=True)
    pairs=[];refs=[]
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    truebare=middle.Movie(pc,src)
    marked=study.material.MaterialMovie(study.material.MaterialMovie(truebare,src/'accepted-four-stage-parent.npz'),
                                        src/'accepted-independent-fifth-material-family.npz')
    checks=json.loads((src/'paired-nine-world-summary.json').read_text())
    orientation=next(row['material_orientation'] for row in checks if row['event']=='complete')
    R=[read(src/f'new-initial-certified-size-reference-{i}.npz') for i in (0,1)]
    for k,r in enumerate(R):
        r['weights']=tm.combined.legacy.area.weights(r['x'],r['u'])
        d=read(src/f'audited-terminal-actual-material-layout-8-{k+6}.npz');d['weights']=r['weights']
        pairs.append((d,r,8,f'original_terminal_{k}'));refs.append(r)
    for k in (0,1):
        r=read(src/f'paired-nine-time-world-0-{k}.npz');refs.append(r)
        for j in (8,7,6,5,4,3,2,1):
            d=read(src/f'paired-nine-time-world-{j}-{k}.npz')
            if not np.array_equal(d['x'],r['x']) or not np.array_equal(d['u'],r['u']):raise RuntimeError('Unpaired material meshes')
            if j==3:
                revised=study.evaluated(marked,truebare.ts[j],d['x'],d['u'],orientation)
                d=dict(d,**revised)
                np.savez_compressed(out/f'actual-forty-source-middle-material-layout-{k}.npz',**d)
            pairs.append((d,r,j,f'new_{j}_{k}'))
    checks=json.loads((src/'paired-nine-world-summary.json').read_text())
    for row in checks:
        if row['event']!='retained_registration':continue
        if row['time_index']==8 and not row['use_full_pair']:raise ArithmeticError('Retained terminal registration did not match the chosen uniform family')
        if row['time_index']==3 and row['use_full_pair']:
            k=row['layout'];d=read(src/f'accepted-six-layout-original-material-{k+4}.npz')
            ids=np.unique(np.r_[np.argmax(abs(d['K']).max(axis=1)),np.linspace(0,len(d['x'])-1,8,dtype=int)])
            test=study.evaluated(marked,truebare.ts[3],d['x'][ids],d['u'][ids],orientation)
            if np.max(abs(test['W']-d['W'][:,ids])/(1+abs(d['W'][:,ids])))>2.e-7:
                raise ArithmeticError('The revised middle map and its retained material layout differ')
            d['weights']=R[k]['weights'];pairs.append((d,R[k],3,f'original_middle_{k}'))
    H=[read(src/f'paired-physical-hard-points-{j}.npz') for j in (0,8)]
    S0=read(src/'new-initial-complete-curvature-working-field.npz')
    S8=read(src/'accepted-spatial-metric-and-curvature-bare-shell-8.npz')
    roller=tm.combined.measured.rolling.RollingPairs()
    def ball(d,s,h):
        P,N=fit.oriented_data(d,s,(h['X'],h['N']));mir=np.array([1.,1.,-1.])
        return roller.read(np.vstack((P,P*mir)),np.vstack((N,N*mir)),RAD)
    def metrics(d,r):
        v=spectrum(d,r)[0]
        return dict(peak=float(abs(v).max()),rms=float(np.sqrt((v*v).mean())),area=area(d,r).tolist())
    baseline={name:metrics(d,r) for d,r,j,name in pairs}
    b0=ball(refs,S0,H[0]);b8=ball([d for d,r,j,name in pairs if j==8],S8,H[1])
    def rolling_values(rows):
        return [(a['maximum_inverse_radius'],a['maximum_penetration']) for a in rows['signs']]
    cap0=float(abs(S0['K']).max());cap8=float(abs(S8['K']).max())
    emit('baseline',same_point=baseline,unrestricted_reference=other_common_metrics(pairs,{},{}),initial_k=cap0,terminal_k=cap8,initial_balls=rolling_values(b0),terminal_balls=rolling_values(b8))
    for j,rr in [(0,b0),(8,b8)]:(out/f'baseline-joint-reference-ordered-balls-{j}.json').write_text(json.dumps(rr))
    f0,f8,co,info=linear_fit(pairs,R[0],S0,S8,*H)
    emit('model',**info)
    if co is None:return
    n0=len(f0);c0=co[:n0];c8=co[n0:]
    np.savez_compressed(out/'proposed-joint-initial-physical-field.npz',**field_data(f0,c0))
    np.savez_compressed(out/'proposed-joint-terminal-physical-field.npz',**field_data(f8,c8))
    if np.linalg.norm(c0)<1.e-8 or np.linalg.norm(c8)<1.e-8:return
    for a in (1.,.62,.35,.18,.08,.035,.015):
        changed={id(r):moved(r,f0,a*c0) for r in refs}
        final={id(d):moved(d,f8,a*c8) for d,r,j,name in pairs if j==8}
        S=moved(S0,f0,a*c0);Y=moved(S8,f8,a*c8)
        measures={name:metrics(final.get(id(d),d),changed[id(r)]) for d,r,j,name in pairs}
        failures=[]
        for name,m in measures.items():
            old=baseline[name]
            if m['peak']>old['peak']+.00025:failures.append('positive_time_metric_'+name)
            if np.any(abs(np.asarray(m['area']))>abs(np.asarray(old['area']))+4.e-6):failures.append('relative_area_'+name)
        gain=min(baseline[n]['peak']-measures[n]['peak'] for n in baseline if n.startswith('original_terminal'))
        if gain<1e-6:failures.append('terminal_improvement')
        pk0=float(abs(S['K']).max());pk8=float(abs(Y['K']).max())
        if pk0>cap0+.00025 or pk0>1/RAD:failures.append('initial_focal')
        if pk8>cap8+.00050:failures.append('terminal_focal')
        for ds,orig in [(changed,refs),(final,[d for d,r,j,name in pairs if j==8])]:
            for d in orig:
                if abs(ds[id(d)]['K']).max()>abs(d['K']).max()+.0005:failures.append('layout_curvature')
        projection=np.max(abs(np.sum((S['W'][0]-S0['W'][0])*S0['N'],axis=1)))
        if projection<1.e-8:failures.append('initial_normal_change')
        if not failures:
            n0roll=ball([changed[id(r)] for r in refs],S,H[0])
            n8roll=ball([final[id(d)] for d,r,j,name in pairs if j==8],Y,H[1])
            for nrr,orr in ((n0roll,b0),(n8roll,b8)):
                if np.any(np.array(rolling_values(nrr))>np.array(rolling_values(orr))+[.00070,2.e-6]):failures.append('ordered_ball')
        emit('actual_trial',rate=a,new_gram=measures,initial_k=pk0,terminal_k=pk8,initial_normal_motion=float(projection),gain=gain,rejected=failures)
        if failures:continue
        for suffix,fields,coef in [('initial',f0,c0),('terminal',f8,c8)]:
            np.savez_compressed(out/f'accepted-joint-{suffix}-physical-field.npz',**field_data(fields,a*coef))
        for k,r in enumerate(refs):np.savez_compressed(out/f'accepted-joint-reference-{k}.npz',**changed[id(r)])
        for d,r,j,name in pairs:
            if j==8:np.savez_compressed(out/f'accepted-joint-actual-{name}.npz',**dict(final[id(d)],reference_G=changed[id(r)]['G']))
        for k,body in ((0,S),(8,Y)):np.savez_compressed(out/f'accepted-joint-physical-shell-{k}.npz',**body)
        for k,rr in ((0,n0roll),(8,n8roll)):(out/f'accepted-joint-ordered-balls-{k}.json').write_text(json.dumps(rr))
        emit('accepted',unrestricted_reference=other_common_metrics(pairs,changed,final),initial_balls=rolling_values(n0roll),terminal_balls=rolling_values(n8roll),continuous_reach_and_common_metric_certified=False)
        return
    emit('complete_without_acceptance')


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

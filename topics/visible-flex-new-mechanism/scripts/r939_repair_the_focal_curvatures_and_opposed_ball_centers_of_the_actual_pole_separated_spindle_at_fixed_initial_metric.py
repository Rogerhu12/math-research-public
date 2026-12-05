"""Change the three-dimensional spindle in response to real focal and opposed-ball extrema."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation, RotationSpline

import r939_enforce_joint_finite_metric_bands_on_the_actual_initial_spindle_and_two_whole_time_interior_fields as parent

des = parent.design
lib, tr, polar = des.lib, des.tr, des.polar


def rebuild_independent(cfg):
    history = des.arrays('polarhistory/free-polar-pose-path.npz')
    previous = des.arrays('designseed/moving-initial-and-velocity.npz')
    cap = polar.CapData()
    gauge = object.__new__(polar.Gauges)
    gauge.cap, gauge.end = cap, cfg['terminal_pole_gap']
    for attr, name in (('rg', 'global_frames'), ('rn', 'northern_frames'), ('heading', 'heading_frames')):
        setattr(gauge, attr, RotationSpline(history['times'], Rotation.from_matrix(history[name])))
    native = des.arrays('independent/three-section-middle-spindle-13.npz')
    body = polar.Body(native, gauge, cfg)
    saved = dict(times=native['times'], s=native['s'], u=native['u'])
    fields, poles, normals = [], [], []
    for it, time in enumerate(saved['times']):
        pose = des.clock_sample(time, history['clock'], history['pose'])
        coeff = des.clock_sample(time, history['clock'], history['interior'])
        raw, C, N = body.raw(it, pose)
        fields.append(body.system.jets(raw, coeff))
        poles.append(C)
        normals.append(N)
    saved.update(jets=np.stack(fields), poles=np.stack(poles), pole_normals=np.stack(normals))
    move = des.field(des.budget_basis(body, cfg), previous['anchor'])
    v = np.r_[1., previous['cap']]
    velocity = np.tensordot(body.columns(0, np.zeros(7), True), v, axes=(-1, 0)) + des.field(
                body.system.B, previous['velocity'])
    Y, C, N = zip(*des.whole(body, saved, history, move, previous['cap'], previous['velocity'],
                              cfg['design_join_end']))
    saved.update(jets=np.stack(Y), poles=np.stack(C), pole_normals=np.stack(N), velocity=velocity)
    layout = parent.Layout(saved, cfg)
    saved['jets'] = np.stack(layout.update(np.load('conefilm/accepted-spindle-finite-cones.npy')))
    P = lib.cap.tangent(saved['jets'][0])
    saved['G'] = tr(P) @ P
    return saved, body.cap_errors


def product(j, k):
    return np.stack([sum(a*j[i]*k[h] for i,h,a in row) for row in polar.PRODUCT])


def chain(j, f, df, ddf):
    s, u = j[1:3]
    return np.stack((f, df*s, df*u, df*j[3]+ddf*s*s, df*j[4]+ddf*s*u, df*j[5]+ddf*u*u))


def column(Y, s, t, mark):
    n = len(s)
    mode, radius = mark['mode'], mark['radius']
    dt = (t - mark['time']) / mark['duration']
    if t <= 0 or abs(dt) >= 1:
        return None
    q = Y[0] - mark['center']
    square = np.einsum('ij,ij->i', q, q)/radius**2
    ids = np.flatnonzero((square < 1) & (abs(s) < 6.290))
    if not len(ids):
        return None
    q = q[ids]
    X = Y[:, ids]
    z = np.einsum('ij,kij->ki', q, X)*2/radius**2
    z[0] = square[ids]
    for row,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        z[row] += 2*np.einsum('ij,ij->i', X[i], X[j])/radius**2
    h = 1-z[0]
    envelope = chain(z, h**4, -4*h**3, 12*h*h)
    if mode != 'ball':
        e = np.asarray(mark['axis'])
        lj = X @ e
        lj[0] = q @ e
        if mode == 'bend':
            lj = chain(lj, .5*lj[0]**2, lj[0], np.ones(len(ids)))
        envelope = product(envelope, lj)
    w = polar.radial_gate(abs(s[ids]), -np.sign(s[ids]), 1., 5.99, 6.290)
    ramp = min(1., t/.10)
    return ids, product(envelope, w)*((1-dt*dt)**3 * ramp**3 * (10 + ramp*(-15+6*ramp)))


def frame(z, it, cfg):
    Y=z['jets'][it]
    P=lib.cap.tangent(Y)
    K,V,_,I,N=lib.md.core.prev.shape.principal(Y)
    L=z['whiten']
    rates, eig=np.linalg.eigh(tr(P@L)@(P@L))
    X=np.vstack((Y[0],z['poles'][it]))
    normal=np.vstack((N,z['pole_normals'][it]))
    r=cfg['radius'];plus=X+r*normal;minus=X-r*normal
    dist, opp=cKDTree(minus).query(plus)
    return dict(Y=Y,P=P,K=K,V=V,I=I,N=N,X=X,normal=normal,rate=rates-1,ray=L@eig,
                dist=dist,opp=opp,plus=plus,minus=minus,gap=2*r-dist)


def maxima(z, cfg, keep=False):
    rows=[]; lots=[]
    for it,t in enumerate(z['times']):
        f=frame(z,it,cfg)
        row={}
        for name,values in (('e',abs(f['rate'])),('k',abs(f['K'])),('ball',f['gap'])):
            at=np.unravel_index(np.argmax(values), values.shape)
            i=int(at[0])
            row[name]=float(values[at])
            row[name+'_where']=[i,float(z['s'][i]),float(z['u'][i])] if i<len(z['s']) else [i,'pole']
        row['time']=float(t);rows.append(row)
        if keep:lots.append(f)
    return dict(e=max(p['e'] for p in rows),k=max(p['k'] for p in rows),
                ball=max(p['ball'] for p in rows),k0=rows[0]['k'],frames=rows), lots


def compact(stats):
    return {k:max(z[k] for z in stats) for k in ('e','k','ball','k0')}


def pick(zs, frames, cfg):
    pools={m:[] for m in ('bend','ball','metric')}
    for il,(z,fs) in enumerate(zip(zs,frames)):
        for it,(t,f) in enumerate(zip(z['times'],fs)):
            if t==0:continue
            for mode,field,vec in (('bend','K','V'),('metric','rate','ray')):
                ix,ax=np.unravel_index(np.argsort(abs(f[field]).ravel())[-100:][::-1],f[field].shape)
                for i,j in zip(ix,ax):
                    if abs(z['s'][i])>=6.27:continue
                    pv=f['P'][i]@f[vec][i,:,j];pv=pv/np.linalg.norm(pv)
                    pools[mode].append((abs(f[field][i,j]),il,it,i,mode,pv,
                                       f['N'][i] if mode=='bend' else pv))
            for a in np.argsort(f['gap'])[-45:][::-1]:
                b=f['opp'][a]
                if f['gap'][a]<3e-5 or f['dist'][a]<1e-8:continue
                direction=(f['plus'][a]-f['minus'][b])/f['dist'][a]
                for i in (a,b):
                    if i<len(z['s']) and abs(z['s'][i])<6.27:
                        pools['ball'].append((f['gap'][a],il,it,i,'ball',direction,direction))
    ans=[]
    for mode,items in pools.items():
        selected=[]
        for value,il,it,i,_,axis,d in sorted(items,key=lambda x:-x[0]):
            z=zs[il];t=float(z['times'][it]);x=z['jets'][it,0,i]
            if any(abs(t-p['time'])<.15 and np.linalg.norm(x-p['center'])<.43 for p in selected):
                continue
            selected.append(dict(mode=mode,time=t,center=x.tolist(),axis=axis.tolist(),
                 direction=d.tolist(),source=[il,it,int(i)],value=float(value),duration=cfg['hot_duration']))
            if len(selected)==cfg['hot_count'][mode]:break
        for p in selected:
            ans.extend(dict(p,radius=rr) for rr in cfg['hot_width'][mode])
    return ans

def bases(Y,s,t,marks):
    B=np.zeros((6,len(s),len(marks)))
    for j,m in enumerate(marks):
        out=column(Y,s,t,m)
        if out is not None:
            ids,jet=out
            B[:,ids,j]=jet
    return B


def conditions(z,it,f,marks,goals,cfg):
    nr=cfg['hot_active']
    n=len(z['s']);r=cfg['radius']
    active=[]
    for name,field in (('bend','K'),('metric','rate')):
        vals=f[field]
        for col,sense in ((0,-1),(1,1)):
            ids=np.argsort(sense*vals[:,col])[-nr:]
            active.append((name,col,sense,ids))
    ia=np.argsort(f['gap'])[-nr:]
    ia=ia[f['gap'][ia]>-1e-5]
    ib=f['opp'][ia]
    ids=np.unique(
                   np.concatenate([a[3] for a in active]+[ia[ia<n],ib[ib<n]]))
    direction=np.asarray([m['direction'] for m in marks])
    B=bases(f['Y'][:,ids],z['s'][ids],float(z['times'][it]),marks)
    rows=[];targets=[];cost=[]
    for mode,j,sign,i in active:
        loc=np.searchsorted(ids,i)
        v=(f['V'] if mode=='bend' else f['ray'])[i,:,j]
        a,b=v.T
        pv=des.component(f['P'],i,v)
        vB=B[1,loc]*a[:,None]+B[2,loc]*b[:,None]
        if mode=='metric':
            value=sign*f['rate'][i,j]
            row=2*sign*(pv@direction.T)*vB
        else:
            value=sign*f['K'][i,j]
            aa,ab,bb=a*a,2*a*b,b*b
            acc=(f['Y'][3,i]*aa[:,None]+f['Y'][4,i]*ab[:,None]+f['Y'][5,i]*bb[:,None])
            tg=np.linalg.solve(f['I'][i],tr(f['P'][i])@acc[:,:,None])[:,:,0]
            H=B[3,loc]*aa[:,None]+B[4,loc]*ab[:,None]+B[5,loc]*bb[:,None]
            H-=B[1,loc]*tg[:,0,None]+B[2,loc]*tg[:,1,None]
            row=sign*(f['N'][i]@direction.T)*H-2*value[:,None]*(pv@direction.T)*vB
        rows.append(row)
        targets.append(goals[mode]-value)
        cost.extend([cfg['hot_relax'][mode]]*len(value))
    if len(ia):
        if f['dist'][ia].min()<1e-8:raise ValueError('coincident opposed centers require a different linearization')
        e=(f['plus'][ia]-f['minus'][ib])/f['dist'][ia,None]
        row=np.zeros((len(ia),len(marks)))
        for idx,sgn in ((ia,-1),(ib,1)):
            rows_idx=np.flatnonzero(idx<n)
            if not len(rows_idx):continue
            i=idx[rows_idx];loc=np.searchsorted(ids,i)
            tg=np.linalg.solve(f['I'][i],tr(f['P'][i])@e[rows_idx,:,None])[:,:,0]
            tangent=B[1,loc]*tg[:,0,None]+B[2,loc]*tg[:,1,None]
            row[rows_idx]+=sgn*(e[rows_idx]@direction.T)*B[0,loc]+r*(f['N'][i]@direction.T)*tangent
        rows.append(row);targets.append(goals['ball']-f['gap'][ia]);cost.extend([cfg['hot_relax']['ball']]*len(ia))
    return np.vstack(rows),np.concatenate(targets),np.asarray(cost)


def choose(zs,fs,marks,old,stage,cfg,out):
    goals=dict(metric=old['e']-.001, bend=max(1/cfg['radius']-.01,old['k']-.09),
               ball=max(-.00015,old['ball']-.003))
    blocks=[conditions(z,it,f,marks,goals,cfg) for z,ff in zip(zs,fs) for it,f in enumerate(ff) if it]
    A,b,relax=map(np.concatenate,zip(*blocks))
    lim=np.array([cfg['hot_bounds'][m['mode']] for m in marks]);n=len(lim)
    from scipy import sparse
    A=sparse.csr_matrix(A);Z=sparse.csr_matrix(-relax[:,None]);B=sparse.hstack([A,Z]).tocsr()
    sparse.save_npz(out/f'linear-{stage}.npz',B)
    np.savez_compressed(out/f'linear-{stage}-rhs.npz',rhs=b,limits=lim)
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=B,b_ub=b,bounds=[*zip(-lim,lim),(-1,20)],method='highs')
    rec=dict(goals=goals,rows=len(b),columns=n,solver_status=int(sol.status))
    if not sol.success:return [],rec
    rec['slack']=float(sol.fun)
    eye=sparse.eye(n,format='csr')
    M=sparse.vstack((sparse.hstack((A,sparse.csr_matrix(A.shape))),sparse.hstack((eye,-eye)),
                     sparse.hstack((-eye,-eye))),format='csr')
    rhs=np.r_[b+relax*(sol.fun+2e-5),np.zeros(2*n)]
    least=linprog(np.r_[np.zeros(n),1/lim],A_ub=M,b_ub=rhs,
            bounds=[*zip(-lim,lim),*zip(np.zeros(n),lim)],method='highs')
    rec['least_status']=int(least.status)
    return ([('least',least.x[:n])] if least.success else [])+[('extreme',sol.x[:n])],rec


def displacement(z,marks,x):
    out=np.zeros_like(z['jets'])
    dir=np.asarray([m['direction'] for m in marks])
    for it,(Y,t) in enumerate(zip(z['jets'],z['times'])):
        for j in np.flatnonzero(abs(x)>1e-13):
            col=column(Y,z['s'],float(t),marks[j])
            if col is None:continue
            ids,J=col
            out[it][:,ids]+=J[:,:,None]*(x[j]*dir[j])
    if np.any(out[0]) or np.any(out[:,:,abs(z['s'])>=6.290]):
        raise ValueError('frozen initial surface or cap jets moved')
    return out


def shifted(z,d,a):
    return {**z,'jets':z['jets']+a*d}


def try_step(zs,stage,cfg,out,rep,save):
    rows,frames=zip(*(maxima(z,cfg,True) for z in zs))
    old=compact(rows);marks=pick(zs,frames,cfg)
    (out/f'marks-{stage}.json').write_text(json.dumps(marks,indent=2))
    options,rec=choose(zs,frames,marks,old,stage,cfg,out)
    rec.update(before=old,trials=[])
    rep['steps'].append(rec);save()
    merit=lambda d: d['e']+.4*max(0,d['k']-1/cfg['radius'])+3*max(0,d['ball'])
    best=merit(old);choice=None
    for name,x in options:
        np.save(out/f'coeff-{stage}-{name}.npy',x)
        dz=[displacement(z,marks,x) for z in zs]
        for a in cfg['hot_scales']:
            cur=compact([maxima(shifted(z,d,a),cfg)[0] for z,d in zip(zs,dz)])
            rec['trials'].append(dict(name=name,scale=a,**cur));save()
            if (cur['e']<=old['e']+.0004 and cur['k']<=old['k']+.00004 and
                    cur['ball']<=old['ball']+.000003 and merit(cur)<best-1e-6):
                best=merit(cur);choice=(marks,a*x)
                rec['selected']=dict(name=name,scale=a,**cur)
    if choice is not None:
        np.save(out/f'accepted-{stage}.npy',choice[1])
    save()
    print('SPINDLE_LOCAL_REPAIR_STEP',json.dumps(dict(stage=stage,models=[rec['solver_status'],
          rec.get('least_status')],before=old,selected=rec.get('selected'),rows=rec['rows'],
          mark_count=len(marks),slack=rec.get('slack'),trials=len(rec['trials']))),flush=True)
    return choice


def run(cfg,out):
    rep=dict(parent=47531319779,steps=[],before=[],after=[],independent_native_artifact=15934163327)
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    zs=[des.arrays(f'conefilm/physical-moving-initial-and-cap-film-{i}.npz') for i in range(4)]
    fifth,cap_errors=rebuild_independent(cfg)
    np.savez_compressed(out/'independent-parent-13.npz',**fifth)
    zs.append(fifth);rep['new_native_cap_jet_errors']=cap_errors
    rep['initial_reference_residuals']=[]
    for z in zs:
        P=lib.cap.tangent(z['jets'][0])
        mismatch=float(np.max(abs(tr(P)@P-z['G'])))
        rep['initial_reference_residuals'].append(mismatch)
        if mismatch>4e-13:raise ValueError('stored initial reference differs from actual first surface')
        z['whiten']=des.whiten(z['jets'][0])
        rep['before'].append(maxima(z,cfg)[0]);save()
    print('SPINDLE_LOCAL_REPAIR_BEFORE',json.dumps([{k:r[k] for k in ('e','k','ball','k0')} for r in rep['before']]),flush=True)
    history=[]
    for i in range(cfg['hot_steps']):
        chosen=try_step(zs[:3],i,cfg,out,rep,save)
        if chosen is None:break
        history.append(chosen)
        for z in zs[:3]:
            z['jets']+=displacement(z,*chosen)
    for i,z in enumerate(zs):
        if i>=3:
            for chosen in history:z['jets']+=displacement(z,*chosen)
        row=maxima(z,cfg)[0]
        rep['after'].append(row)
        np.savez_compressed(out/f'fixed-initial-local-spindle-{i}.npz',**{k:v for k,v in z.items() if k!='whiten'})
        save()
        print('SPINDLE_LOCAL_REPAIR_AFTER',json.dumps(dict(layout=i,**{k:row[k] for k in ('e','k','ball','k0')})),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

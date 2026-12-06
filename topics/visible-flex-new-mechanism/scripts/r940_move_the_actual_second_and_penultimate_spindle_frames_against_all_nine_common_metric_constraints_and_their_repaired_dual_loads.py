"""Change measured j2 and j7 material tensors using the complete nine-time common-center loads."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_restore_the_whole_spindle_movie_with_independent_material_and_spatial_corrections_at_the_two_controlling_positive_times as live
import r940_enclose_the_best_common_positive_tensor_and_recover_the_time_resolved_metric_loads_at_every_paired_nine_frame_spindle_point as center

rep=live.repair
fit,tm,read=rep.fit,rep.tm,rep.read
TW=2*np.pi


def basis(data,cloud):
    found={2:[],7:[]};out={2:[],7:[]}
    for j in (7,2):
        for k,(x,u,g,cur,D) in enumerate(data):
            # Actual primal-dual loads consume the real stationary tensors of each other frame.
            w=cur['dual_strength'][:,j]
            score=cur['lower_epsilon']*np.minimum(1.,np.maximum(0.,w))
            if j==7:
                err=abs(np.linalg.eigvalsh(np.linalg.inv(np.linalg.cholesky(g[:,0]))@g[:,7]@
                        np.linalg.inv(np.linalg.cholesky(g[:,0])).transpose(0,2,1))-1).max(axis=1)
                score=np.maximum(score,err*.58)
            added=0
            for i in np.argsort(score)[::-1]:
                if score[i]<.18:break
                C=np.array([x[i],u[i]/TW])
                if any(np.hypot(C[0]-p[0],(C[1]-p[1]+.5)%1-.5)<.048 for p in found[j]):continue
                radius=min(.082,.89*(C[0]-.0121),.89*(.9879-C[0]))
                if radius<.017:continue
                found[j].append(C);added+=1
                for r in (radius,.56*radius):
                    for e in np.eye(2):
                        for v in np.eye(2):out[j].append((True,rep.Label(C,e,v,r)))
                if j==7:
                    d=D[j];X=d['W'][0,i];n=d['N'][i];T=fit.tangent(d['W'])[i];S=cur['moving_time_stress'][i,j]
                    ct=T.T@S@T;v=np.linalg.eigh(ct)[1][:,np.argmax(abs(np.linalg.eigvalsh(ct)))]
                    h,a,b=cloud;space=min(a.query(X)[0]-h,b.query(X)[0],X[2]-.052)-.001
                    for rr in (.070,.155):
                        rr=min(rr,.93*space)
                        if rr>.023:
                            out[j].extend([(False,tm.Field(X,tm.normalized(v+.10*n),v,rr,1)),(False,tm.Field(X,n,v,rr,2))])
                if added==8:break
    return out


def solve(data,fields,S):
    js=(2,7);sizes={j:len(fields[j]) for j in js}
    n=sum(sizes.values());bounds=[];rhs=[];slices={2:slice(0,sizes[2]),7:slice(sizes[2],n)}
    def lines(d,v,limit,goal):
        b=v.ravel();a=d.reshape(-1,n)
        for sign in (1,-1):
            bounds.append(np.c_[sign*a,-float(goal)*np.ones(len(a))]);rhs.append(limit-sign*b)
    for x,u,g,cur,D in data:
        jac={j:rep.gradG(D[j],fields[j]) for j in js}
        peak=np.log((1+cur['upper_epsilon'].max())/(1-cur['upper_epsilon'].max()))
        for i in range(9):
            for j in range(i+1,9):
                if i not in js and j not in js:continue
                eps,lam,v=rep.pair.compare(g[:,i],g[:,j]);L=np.log(lam)
                ids=np.unique(np.r_[np.argsort(eps)[-130:],np.arange(0,len(x),max(1,len(x)//80))]);V=v[ids]
                der=np.zeros((len(ids),2,n))
                for side,frame in enumerate((i,j)):
                    if frame not in js:continue
                    dz=np.einsum('nki,nijl,nkj->nkl',V,jac[frame][ids],V)
                    der[:,:,slices[frame]]=(dz/lam[ids,:,None]) if side else -dz
                lines(der,L[ids],peak,True)
                # Retain the separate comparison to the actual chosen initial reference.
                if i==0:
                    lines(der*lam[ids,:,None],lam[ids]-1,float(abs(lam-1).max())+.00015,False)
        dg=jac[7];old=D[7];T=fit.tangent(old['W']);density=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        Ginv=np.linalg.inv(old['G']);a=(.5*density[:,None]*np.einsum('nij,njik->nk',Ginv,dg))
        for l,(lab,f) in enumerate(fields[7]):
            if lab:a[:,l]=0.
        weight=D[0]['weights']
        weight=np.atleast_2d(weight)
        if weight.shape[-1]!=len(x):weight=weight.T
        dA=weight@a
        den=weight@np.linalg.norm(np.cross(fit.tangent(D[0]['W'])[:,0],fit.tangent(D[0]['W'])[:,1]),axis=1)+live.core.HARD
        row=np.zeros((len(weight),n));row[:,slices[7]]=dA/den[:,None];lines(row,np.zeros(len(weight)),.000004,False)
    k,V,_,_=tm.field_rows(S['W'],S['N']);X=S['W'][0];amax=abs(k).max(axis=1)
    ids=np.argsort(amax)[-200:]
    for label,f in fields[7]:
        if not label:
            inside=np.flatnonzero(np.linalg.norm(X-f.center,axis=1)<f.r)
            if len(inside):ids=np.union1d(ids,inside[np.argsort(amax[inside])[-16:]])
    dz=np.zeros((len(ids),2,n))
    for ix,(label,f) in enumerate(fields[7]):
        if not label:dz[:,:,sizes[2]+ix]=tm.derivatives(f,X[ids],S['N'][ids],k[ids],V[ids],None,None)[0]
    lines(dz,k[ids],float(amax.max())+.0003,False)
    A=np.vstack(bounds);b=np.concatenate(rhs);A=np.c_[A[:,:n],-A[:,:n],A[:,-1]]
    for j in js:
        for label,budget in ((False,.15),(True,.42)):
            w=np.zeros(n);w[slices[j]]=[f.lip if flag==label else 0 for flag,f in fields[j]]
            A=np.vstack([A,np.r_[w,w,0]]);b=np.r_[b,budget]
    c=np.full(n,5.e-5)
    result=linprog(np.r_[c,c,1.],A_ub=A,b_ub=b,bounds=[(0,.10)]*(2*n)+[(-.25,0.)],method='highs')
    return ({j:(result.x[:n]-result.x[n:2*n])[slices[j]] for j in js} if result.success else None),dict(
        success=bool(result.success),rows=len(b),columns=sizes,improvement=-float(result.x[-1]) if result.success else None)


def measure(data,geom):
    metric=[];ref=[];matrices=[]
    for k,(x,u,g,cur,D) in enumerate(data):
        trial=g.copy()
        for j in (2,7):trial[:,j]=geom[k,j]['G']
        ranks=center.pairs(trial)
        allcen=[center.center(a) for a in trial]
        lo=np.asarray([a[1] for a in allcen]);hi=np.asarray([a[2] for a in allcen])
        L=np.linalg.inv(np.linalg.cholesky(trial[:,0]));vals=np.linalg.eigvalsh(L[:,None]@trial@L.transpose(0,2,1)[:,None])
        err=abs(vals-1).max(axis=(0,2))
        metric.append(dict(lower=float(lo.max()),upper=float(hi.max()),pairs=ranks[:3],fixed=err.tolist()))
        matrices.append(dict(x=x,u=u,all_material_tensors=trial,feasible_center=np.asarray([z[0] for z in allcen]),
            lower_epsilon=lo,upper_epsilon=hi,moving_time_stress=np.asarray([z[3] for z in allcen]),dual_strength=np.asarray([z[4] for z in allcen])))
    return metric,matrices


def main(cfg,src,out):
    tic=time.perf_counter();records=[]
    def emit(event,**kw):
        r=dict(event=event,seconds=time.perf_counter()-tic,**kw);records.append(r)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False));print('REGISTERED_NINE_TIME_ACTIVE_TENSOR_CHANGE',json.dumps(r,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=live.registered(pc,src)
    data=[]
    for i in (0,1):
        cur=read(src/f'nine-time-positive-common-tensor-primal-dual-{i}.npz');x,u,g=cur['x'],cur['u'],cur['all_material_tensors']
        D={j:read(src/fn) for j,fn in ((0,f'accepted-joint-reference-{i+2}.npz'),(2,f'paired-nine-time-world-2-{i}.npz'),
                                        (7,f'accepted-true-positive-time-world-7-{i}.npz'))}
        for j,d in D.items():
            if not np.array_equal(x,d['x']) or not np.array_equal(u,d['u']) or np.max(abs(g[:,j]-d['G']))>1.e-13:raise ArithmeticError('The retained common coordinates changed')
        data.append((x,u,g,cur,D))
    S=read(src/'accepted-positive-pair-physical-shell-7.npz');H=read(src/'actual-positive-pair-hard-clearance-7.npz')
    local=read(src/'accepted-true-positive-time-world-7-2.npz');cloud=float(H['fill']),cKDTree(H['cover']),cKDTree(H['X'])
    fields=basis(data,cloud);co,info=solve(data,fields,S);emit('model',**info)
    if co is None:return
    for j in (2,7):rep.serialized(out,j,rep.split_fields(fields[j],co[j]),'proposed')
    orig=[z[4][7] for z in data];roller=tm.combined.measured.rolling.RollingPairs()
    def rr(arr,near,sh):
        P,N=rep.world_cloud(arr,near,sh,H);r=roller.read(P,N,fit.RAD)
        return np.array([[a['maximum_inverse_radius'],a['maximum_penetration']] for a in r['signs']])
    rbase=rr(orig,local,S);shell=float(abs(S['K']).max())
    origcenter=[float(d[3]['upper_epsilon'].max()) for d in data]
    origfixed=[]
    for x,u,g,cur,D in data:origfixed.append({j:rep.risk(D[j],D[0]) for j in (2,7)})
    emit('baseline',tensor=origcenter,fixed=origfixed,rolling=rbase.tolist(),shell=shell)
    for it,(sp,lab) in enumerate(((1.,1.),(.5,1.),(.35,.7),(.15,.45),(0.,.7),(0.,.4))):
        parts={j:[(f,a*(lab if i else sp)) for i,(f,a) in enumerate(rep.split_fields(fields[j],co[j]))] for j in (2,7)}
        measured={};fresh=0
        for i,(x,u,g,cur,D) in enumerate(data):
            for j in (2,7):
                (fs,c),(ls,a)=parts[j]
                d=D[j]
                if len(a) and a.any():
                    d,n=rep.pull(d,M,M.ts[j],ls,a,out/f'visited-new-source-{it}-{j}-{i}.npz');fresh+=n
                if len(c) and c.any():d=fit.moved(d,fs,c)
                measured[i,j]=d
        scores,arrays=measure(data,measured);bad=[]
        for k,q in enumerate(scores):
            if q['upper']>origcenter[k]-.0003:bad.append('nine_time_center')
            if any(q['fixed'][j]>origfixed[k][j]+.00035 for j in (2,7)):bad.append('current_initial_metric')
        fs,c=parts[7][0]
        def move(d):return fit.moved(d,fs,c) if len(c) and np.any(c) else d
        ss=move(S);ks=float(abs(ss['K']).max());areas=[]
        for d in data:
            a=d[4][7];r=d[4][0];a=dict(a,weights=r['weights'])
            areas.extend((fit.area(move(a),r)-fit.area(a,r)).tolist())
        if ks>shell+.0005:bad.append('shell')
        if max(abs(np.asarray(areas)))>.000006:bad.append('area')
        balls=rr([move(d) for d in orig],move(local),ss)
        if np.any(balls>rbase+[.0008,1.5e-6]):bad.append('ordered_ball')
        emit('tested',rates=[sp,lab],fresh=fresh,tensors=scores,shell=ks,area_change=areas,rolling=balls.tolist(),failed=bad)
        if bad:continue
        for j in (2,7):rep.serialized(out,j,parts[j])
        for k,v in enumerate(arrays):np.savez_compressed(out/f'accepted-nine-time-center-and-active-metric-stresses-{k}.npz',**v)
        for (k,j),d in measured.items():np.savez_compressed(out/f'accepted-new-nine-time-material-surface-{j}-{k}.npz',**d)
        np.savez_compressed(out/'accepted-new-nine-time-penultimate-physical-shell.npz',**ss)
        emit('accepted',active={j:[int(np.count_nonzero(a)) for f,a in parts[j]] for j in (2,7)})
        return
    emit('no_accepted_step')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

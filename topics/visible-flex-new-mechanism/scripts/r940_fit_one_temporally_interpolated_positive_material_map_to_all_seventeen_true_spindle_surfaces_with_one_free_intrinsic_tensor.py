"""A first-order joint material model on seventeen retained immersions with one freely chosen reference at each material point."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
import clarabel
import r940_fit_a_real_penultimate_spindle_map_by_local_positive_tensor_cones_for_all_nine_frames_and_signed_focal_constraints as spatial

rep=spatial.rep
read=spatial.read
twopi=2*np.pi


def temporal(t,grid):
    values=np.zeros(len(grid)-1)
    if not grid[0]<=t<=grid[-1]:raise ValueError('Invalid time')
    i=min(np.searchsorted(grid,t,side='right')-1,len(grid)-2)
    s=(t-grid[i])/(grid[i+1]-grid[i]);w=s**3*(10+s*(-15+6*s))
    if i:values[i-1]=1-w
    values[i]=w
    return values


def overlap(points,radii):
    # Exclude only disjoint pairs, with exact binary-rational coordinates on the period-one angle circle.
    x=[tuple(Q(float(v)) for v in p) for p in points];r=[Q(float(t)) for t in radii]
    rows=[]
    for p,a in zip(x,r,strict=True):
        near=[]
        for i,(q,b) in enumerate(zip(x,r,strict=True)):
            y=abs(p[1]-q[1]);y=min(y,1-y)
            if (p[0]-q[0])**2+y*y<=(a+b)**2:near.append(i)
        rows.append(near)
    return rows


def columns(layouts):
    candidates=[]
    for d,g in layouts:
        for i in np.argsort(g['actual_error'])[::-1][:190]:
            candidates.append((float(g['actual_error'][i]),float(d['x'][i]),float(d['u'][i])/twopi))
    centers=[]
    for risk,x,u in sorted(candidates,reverse=True):
        if any(np.hypot(x-a,(u-b+.5)%1-.5)<.044 for a,b in centers):continue
        if min(x-.012,.988-x)<.022:continue
        centers.append((x,u))
        if len(centers)>=23:break
    fields=[]
    for x,u in centers:
        lower=min(x-.012,.988-x)
        for r in np.unique(np.minimum([.054,.122],.89*lower)):
            for e in np.eye(2):
                for v in np.eye(2):fields.append(rep.Label((x,u),e,v,r))
    return fields


def surface_name(j,k):
    if j==0:return f'accepted-joint-reference-{k+2}.npz'
    if j==4:return f'full-nine-time-actual-surface-2-{k}.npz'
    if j==6:return f'actual-forty-source-middle-material-layout-{k}.npz'
    if j==7:return f'latest-intermediate-seventeen-frame-spatial-world-{k}.npz'
    if j==14:return f'latest-seventh-time-complete-spatial-surface-{2+k}.npz'
    if j==16:return f'accepted-true-positive-time-world-8-{k}.npz'
    if j%2:return f'complete-new-time-spindle-material-and-fixed-metric-{j}-{k}.npz'
    return f'paired-nine-time-world-{j//2}-{k}.npz'


def select_sites(g,d,fields):
    risk=g['actual_error'];ids=list(np.argsort(risk)[-95:])
    ids.extend(np.linspace(0,len(risk)-1,41,dtype=int))
    for f in fields[::4]:
        ix=f.scalar(d['x'],d['u'])[0]
        if len(ix):ids.extend(ix[np.argsort(risk[ix])[-3:]])
    return np.unique(ids)


def model(layouts,allstates,fields,grid,target):
    m=len(fields);h=len(grid)-1;fvars=m*h
    ids=[select_sites(g,d,fields) for d,g in layouts]
    n=2*fvars+3*sum(map(len,ids))+1
    sparse_r=[];sparse_c=[];values=[];rhs=[];cones=[]
    def block(b,terms):
        k=len(rhs);rhs.extend(np.asarray(b).ravel())
        for row,col,val in terms:
            val=np.asarray(val);use=val!=0
            sparse_r.extend((k+np.broadcast_to(row,val.shape)[use]).ravel())
            sparse_c.extend(np.broadcast_to(col,val.shape)[use].ravel());values.extend(val[use].ravel())
    for i in range(fvars):
        for z in (1.,-1.):block([0.],[(0,np.array([i,fvars+i]),np.array([z,-1.]))])
        block([.13],[(0,fvars+i,np.array(1.))])
    near=overlap([f.center for f in fields],[f.r for f in fields])
    neighborhoods=sorted({tuple(row) for row in near})
    for a in range(h):
        for ix in neighborhoods:
            ix=np.asarray(ix,int);block([.44],[(0,fvars+a*m+ix,np.ones(len(ix)))])
    for sign in (-1.,1.):block([.28],[(0,n-1,np.array(sign))])
    cones.append(clarabel.NonnegativeConeT(len(rhs)))
    start=2*fvars;mult=(1+target)/(1-target)
    for (surface,g),frames,idx in zip(layouts,allstates,ids,strict=True):
        li=np.linalg.inv(np.linalg.cholesky(g['metric'][idx]))
        for j,(t,d) in enumerate(zip(g['times'],frames,strict=True)):
            weights=temporal(float(t),grid);active=np.flatnonzero(weights)
            F=spatial.cone(li@d['G'][idx]@li.transpose(0,2,1))
            if len(active):
                subset=dict(x=d['x'][idx],u=d['u'][idx],W=d['W'][:,idx])
                delta=rep.gradG(subset,[(True,f) for f in fields]).transpose(0,3,1,2)
                E=spatial.cone(li[:,None]@delta@li[:,None].transpose(0,1,3,2))
            for i,v in enumerate(F):
                y=start+3*i+np.arange(3)
                for scale,ysign in ((1.,-1.),(-mult,1.)):
                    terms=[(np.arange(3),y,np.full(3,ysign)),(0,n-1,np.array(-1.))]
                    for a in active:
                        terms.append((np.arange(3)[:,None],(a*m+np.arange(m))[None,:],scale*weights[a]*E[i].T))
                    block(-scale*v,terms);cones.append(clarabel.SecondOrderConeT(3))
        start+=3*len(idx)
    A=sparse.coo_matrix((values,(sparse_r,sparse_c)),shape=(len(rhs),n)).tocsc()
    b=np.asarray(rhs);q=np.zeros(n);q[-1]=1;q[fvars:2*fvars]=.00009
    setting=clarabel.DefaultSettings();setting.verbose=False;setting.max_threads=1;setting.max_iter=100;setting.time_limit=160.
    solver=clarabel.DefaultSolver(sparse.csc_matrix((n,n)),q,A,b,cones,setting).solve()
    z=np.asarray(solver.x);y=np.asarray(solver.z);slack=np.asarray(solver.s)
    c=z[:fvars].reshape(h,m);tolerance=Q(44,100)
    exact=max(sum(abs(Q(float(row[i]))) for i in ix) for row in c for ix in neighborhoods)
    return c,dict(status=str(solver.status),rows=A.shape[0],variables=n,nonzeros=A.nnz,points=list(map(len,ids)),target=target,
                 differential_bound=str(exact),inside_certificate=bool(exact<Q(1,2)),norm_primal=float(np.max(abs(A@z+slack-b))),
                 norm_dual=float(np.max(abs(q+A.T@y))),model_slack=float(z[-1])),dict(b=b,objective=q,primal=z,dual=y,slack=slack),A


def main(cfg,src,out):
    tic=time.perf_counter();layouts=[];allstates=[];audit=[]
    for k in (0,1):
        g=read(src/f'latest-intermediate-seventeen-frame-material-tensors-{k}.npz');frames=[]
        for j in range(17):
            d=read(src/surface_name(j,k))
            if not np.array_equal(g['x'],d['x']) or not np.array_equal(g['u'],d['u']):raise ArithmeticError(('Material layouts differ',j,k))
            T=spatial.fit.tangent(d['W']);Q0=T@T.transpose(0,2,1);er=float(np.max(abs(Q0-g['all_material_tensors'][:,j])/(1+abs(Q0))))
            audit.append(er)
            if er>2.e-10:raise ArithmeticError(('Changed source two-jet relative to the full seventeen-time tensor',j,k,er))
            d['G']=Q0;frames.append(d)
        allstates.append(frames);layouts.append((frames[0],g))
    fields=columns(layouts);grid=np.array(cfg['time_control_nodes'])
    baseline=[float(g['actual_error'].max()) for _,g in layouts]
    co,record,sol,A=model(layouts,allstates,fields,grid,max(baseline)-.072)
    record.update(actual_baseline=baseline,maximum_original_tensor_audit=max(audit),spatial_material_columns=len(fields),
                  nonzero_time_basis=len(grid)-1,elapsed_seconds=time.perf_counter()-tic)
    sparse.save_npz(out/'joint-material-model-on-all-seventeen-true-spindle-times.npz',A)
    np.savez_compressed(out/'joint-material-primal-dual-on-seventeen-times.npz',**sol)
    np.savez_compressed(out/'proposed-continuous-time-material-family-on-the-intermediate-spindle.npz',centers=[f.center for f in fields],
                        axes=[f.e for f in fields],directions=[f.v for f in fields],radii=[f.r for f in fields],coeff=co,time_controls=grid)
    (out/'summary.json').write_text(json.dumps(record,allow_nan=False))
    print('REGISTERED_SEVENTEEN_TIME_JOINT_MATERIAL_MODEL',json.dumps(record,allow_nan=False),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

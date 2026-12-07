"""True material corrections of the repaired physical capsule, with two full matrix inequalities per site."""
import time,json
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import register as reg
import joint
from capsule import data,alpha,DIST,ELL,H,R0
reg.NT=13
N=reg.N
def trace_inputs(t,phase):
    a,L,K,k=data(t);qs=[]
    for off in (2.01,1.75,1.50,1.25,.99,0.):
        s=L/2-off*ELL;qs.append(s-a*alpha(s,L,k))
    for vv in (.50*H,1.01*H):qs.append((L-a*K)/2+a*vv/R0)
    q,u=np.meshgrid(np.r_[-np.array(qs),qs]/DIST+.5,(np.arange(18)+phase)/18,indexing='ij')
    return np.stack([q.ravel(),u.ravel()],1)
def back(t,x,layers):
    # Solve each globally contractive inverse in the order opposite to evaluation of the source composition.
    raw=x.copy()
    for c in layers:
        cc=reg.blend(t,c);xx=raw.copy()
        for _ in range(44):
            y=raw-reg.shp(xx)[0]@cc
            if np.max(abs(xx-y))<1e-13:break
            xx=y
        raw=y
    return raw
def positions(t,layout,layers,phase):
    return np.r_[layout,trace_inputs(0.,phase),back(t,trace_inputs(t,phase+.37),layers)]
def matrix(w,w0):
    Q=w0[:,1:3];e,U=np.linalg.eigh(Q@Q.transpose(0,2,1))
    S=(U/np.sqrt(e)[:,None,:])@U.transpose(0,2,1)
    Z=S@w[:,1:3];G=Z@Z.transpose(0,2,1)
    return S,Z,G
def triplet(G):
    return np.stack([.5*(G[:,0,0]+G[:,1,1]),.5*(G[:,0,0]-G[:,1,1]),G[:,0,1]],1)
def loads(w,S,Z,B):
    dx,du=w[:,1],w[:,2]
    P=(Z,np.stack([Z[:,0],-Z[:,1]],1),Z[:,::-1])
    mats=[]
    for x in P:
        l=S@x;lx,lu=l[:,0],l[:,1]
        ax=np.sum(lx*w[:,3]+lu*w[:,4],axis=1);au=np.sum(lx*w[:,4]+lu*w[:,5],axis=1)
        d0=B[0].multiply(ax[:,None])+B[1].multiply(np.sum(lx*dx,1)[:,None])+B[2].multiply(np.sum(lu*dx,1)[:,None])
        d1=B[0].multiply(au[:,None])+B[1].multiply(np.sum(lx*du,1)[:,None])+B[2].multiply(np.sum(lu*du,1)[:,None])
        mats.append(sparse.hstack([d0,d1],format='csr'))
    j=sparse.vstack(mats,format='csr');m=len(w)
    return j[np.arange(3*m).reshape(3,m).T.ravel()]
def difference():
    n=len(reg.FREE);m=reg.KU
    a=np.zeros((n+1,n))
    for i in range(n):a[i,i]=1;a[i+1,i]=-1
    b=np.eye(m)-np.roll(np.eye(m),1,axis=1)
    P=sparse.vstack([reg.KX*sparse.kron(a,sparse.eye(m)),reg.KU*sparse.kron(sparse.eye(n),b)],format='csr')
    return sparse.block_diag([P,P],format='csr')
def direction(body,t,points,layers):
    w=body.world(t,points,layers);w0=body.raw(0.,points)
    S,Z,G=matrix(w,w0);h=triplet(G);m=len(G)
    A=loads(w,S,Z,reg.shp(points))
    ins=np.zeros((3*m,2));ins[::3,0]=1
    low=sparse.hstack([-A,sparse.csr_matrix(ins)],format='csr')
    ins[:]=0.;ins[::3,1]=-1
    high=sparse.hstack([A,sparse.csr_matrix(ins)],format='csr')
    rot=sparse.hstack([sparse.csr_matrix((3,2*N)),sparse.csr_matrix([[-1,-1],[0,0],[-1,1]])],format='csr')
    d=difference();dr=sparse.hstack([d,sparse.csr_matrix((d.shape[0],2))],format='csr')
    mat=sparse.vstack([low,high,rot,dr,-dr],format='csc')
    lim=.30;rhs=np.r_[h.ravel(),-h.ravel(),[0,2,0],np.full(2*d.shape[0],lim)]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m+1)]+[clarabel.NonnegativeConeT(2*d.shape[0])]
    sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=100;sett.tol_gap_abs=3e-8;sett.tol_gap_rel=3e-8;sett.tol_feas=2e-8
    obj=np.zeros(2*N+2);obj[-1]=1.;P=sparse.diags(np.r_[np.full(2*N,.6),0.,0.],format='csc')
    so=clarabel.DefaultSolver(P,obj,mat,rhs,cones,sett).solve()
    if so.x is None or str(so.status) not in ('Solved','AlmostSolved'):return np.zeros((N,2)),dict(status=str(so.status))
    coeff=np.asarray(so.x);v,up=coeff[-2:];step=coeff[:-2]
    hh=h+(A@step).reshape(-1,3);dev=np.linalg.norm(hh[:,1:],axis=1)
    raw=max(0.,float((v+dev-hh[:,0]).max()),float((hh[:,0]+dev-up).max()),1-v*up,float(abs(d@step).max())-lim)
    if raw>3e-6:raise ArithmeticError(('unscaled original matrix constraints',raw))
    return step.reshape(2,N).T,dict(status=str(so.status),w=up,v=v,violation=raw,sites=m)
def audit(body,layers,ts,pts,phase,keep=False):
    M=[];W=[];P=[];cw=[];em=[];wh=[];per=[]
    for t in ts:
        q=positions(t,pts,layers,phase);y=body.world(t,q,layers);y0=body.raw(0.,q);S,Z,G=matrix(y,y0)
        ev=np.linalg.eigvalsh(G);l=np.log(ev);j,i=np.unravel_index(np.argmax(abs(l)),l.shape)
        e=np.sqrt(np.mean(l[:len(pts)]**2));idx=int(np.argmax(np.max(abs(ev-1),axis=1)))
        per.append(dict(t=float(t),log=float(abs(l[j,i])),rel=float(np.max(abs(ev-1))),RMS=float(e),
             hot=q[j].tolist(),hot_source=reg.registered(t,q[j:j+1],layers)[0,0].tolist(),relative_hot=q[idx].tolist(),source_kind=('uniform' if j<len(pts) else 'transition')))
        if keep:
            W.append(y);P.append(q);M.append(np.stack([S[:,0,0],S[:,0,1],S[:,1,1]],axis=1));cw.append(reg.geo(y))
    return dict(worst_log=max(z['log'] for z in per),relative=max(z['rel'] for z in per),rms=float(np.sqrt(np.mean([z['RMS']**2 for z in per]))),states=per),W,P,M,cw
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    p=next(Path('prior').rglob('actual-complete-registered-capsule-and-whole-time-material-layers.npz'))
    body=reg.Body(p);times=np.linspace(0,1,reg.NT);check=np.linspace(0,1,25);tr=reg.grid(23,34,0);he=reg.grid(29,45,1)
    L=[];previous,*_=audit(body,L,check,he,.23);initial=previous;rec=[];last_report=[]
    for k in range(5):
        controls=np.zeros((reg.NT,N,2));dirinfo=[]
        for i in range(1,reg.NT):
            points=positions(times[i],tr,L,.64)
            if last_report:points=np.r_[points,last_report[2*i]['hot'][None] if isinstance(last_report[2*i]['hot'],np.ndarray) else [last_report[2*i]['hot']]]
            controls[i],di=direction(body,times[i],points,L);dirinfo.append(di)
        l0=reg.lipschitz(controls);factor=min(1.,.61/max(l0,1e-14));good=False;trials=[]
        for a in factor*np.array([1.,.65,.4,.22,.12,.06,.03]):
            trial=L+[a*controls];result,*_=audit(body,trial,check,he,.23)
            trials.append([float(a),result['worst_log'],result['relative'],result['rms']])
            if result['worst_log']<previous['worst_log']-2e-4 and result['relative']<previous['relative']-1e-4:
                L=trial;previous=result;good=True;break
        last_report=previous['states'];rec.append(dict(it=k,accepted=good,trials=trials,subproblems=dirinfo,accepted_lip=a*l0 if good else 0.))
        print('CAPSULE_FULL_MATRIX_STAGE',json.dumps(dict(it=k,accepted=good,trials=trials,worst_raw=max(d.get('violation',0) for d in dirinfo))),flush=True)
        if not good:break
    free=reg.grid(35,55,.57);held,W,P,M,geo=audit(body,L,np.linspace(0,1,49),free,.87,True)
    start,*_=audit(body,[],np.linspace(0,1,49),free,.87)
    arc=json.loads((p.parent/'summary.json').read_text())
    summ=dict(runtime=time.monotonic()-tic,initial=initial,steps=rec,held49=held,base49=start,geometry=geo,from_physical_scale=arc['repair'][-1],
       scope='Full Loewner cones above and below with reciprocal scalar bounds; every accepted map has a global analytic inverse. All metric and geometry outcomes are finite material/time audits.')
    (out/'summary.json').write_text(json.dumps(summ,indent=2)+'\n')
    np.savez_compressed(out/'complete-closed-physically-repaired-capsule-with-full-extreme-metric-material-controls.npz',
      coefficients=body.c,centers=body.centers,origin=body.origin,material_coefficients=np.array(L),KX=reg.KX,KU=reg.KU,control_times=times,
      held_times=np.linspace(0,1,49),held_material=np.stack(P),true_world_six=np.stack(W),initial_inverse_gram_root=np.stack(M))
    print('TRUE_COMPLETE_CAPSULE_MINIMAX',json.dumps(dict(runtime=summ['runtime'],accepted=len(L),baseline=[start['worst_log'],start['relative'],start['rms']],
      final=[held['worst_log'],held['relative'],held['rms']],actual_source=max(held['states'],key=lambda z:z['log']),
      geom=max(max(a[k] for k in ('focal','ordinary','opposite')) for a in geo))),flush=True)
if __name__=='__main__':main()

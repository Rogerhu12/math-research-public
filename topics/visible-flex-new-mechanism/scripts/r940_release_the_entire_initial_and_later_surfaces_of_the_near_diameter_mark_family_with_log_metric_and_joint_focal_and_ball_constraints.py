"""Free complete initial and positive-time XYZ with a diameter gauge and true changing material chord."""
import hashlib
import io
import json
import time
from pathlib import Path
import zipfile
import clarabel
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree,ConvexHull,distance
from ambient_basis import WholeAmbientBasis,farthest_indices
from geometry_rows import RawGeometryInequalities
from binary_log import BinaryLogMetric
from seed import shape

DBAR=4.346153
R=DBAR/10
MARGIN=.0025

def tb(h):
    h=np.asarray(h)
    return np.stack([np.ones_like(h),h,4*h*(1-h),4*h*(1-h)*(2*h-1)],axis=-1)

def far(X):
    ind=ConvexHull(X).vertices
    edges=distance.cdist(X[ind],X[ind])
    a,b=np.unravel_index(edges.argmax(),edges.shape)
    return float(edges[a,b]),int(ind[a]),int(ind[b])

def read():
    raw=Path('maps.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='74bf1f62fe59d04251405a8915708cd32ef35f90a8c7764a7443a0e62c0e0e17'
    arc=zipfile.ZipFile(io.BytesIO(raw))
    def fetch(end):
        n=next(k for k in arc.namelist() if k.endswith(end))
        return np.load(io.BytesIO(arc.read(n)),allow_pickle=False)
    return fetch('seven-diametral-pair-positions.npz'),fetch('all-projected-map-controls.npz')

class Model:
    def __init__(self,D,ctrl):
        self.base=D['W'];self.ref=ctrl['reference_six']
        self.marks=D['mark_indices'];self.ids=D['source_ids']
        centers=farthest_indices(self.ref[:,0],58)
        self.centers=self.ref[centers,0];self.origin=self.ref[:,0].mean(axis=0)
        def basis(w):
            return WholeAmbientBasis(w,self.centers,1.35,origin=self.origin,linear_scale=2.,background=.003)
        self.mat=[basis(w) for w in self.base]
        self.b=basis(self.ref);self.size=4*self.b.size*3
        self.shape=(4,self.b.size,3)
        self.tm=tb(np.linspace(0,1,len(self.base)))
        self.te=tb(np.linspace(0,1,13))
        self.last=None

    def subset(self,ids):
        q=object.__new__(WholeAmbientBasis)
        q.W=self.ref[ids];q.n=len(ids);q.size=self.b.size;q.shape=self.b.shape
        q.matrices=[m[ids] for m in self.b.matrices]
        return q

    def coef(self,Z,t):return np.einsum('tj,jkc->tkc',t,Z.reshape(self.shape))
    def matdiff(self,Z):
        C=self.coef(Z,self.tm)
        return np.stack([b.eval(c) for b,c in zip(self.mat,C)])
    def adj(self,L):
        tt=np.stack([b.transpose(z) for b,z in zip(self.mat,L)])
        return np.einsum('tj,tkc->jkc',self.tm,tt).ravel()
    def values(self,Z):return self.base+self.matdiff(Z)
    def pair(self,W):
        return W[1:].reshape(-1,6,3),np.broadcast_to(W[:1],W[1:].shape).reshape(-1,6,3)
    def metric(self,W):return BinaryLogMetric(np.stack(self.pair(W)))
    def macro(self,W):
        delta=W[[0,-1],self.marks[1],0]-W[[0,-1],self.marks[0],0]
        length=np.linalg.norm(delta,axis=1)
        return .6*DBAR+MARGIN+length[1]-length[0],delta/length[:,None],length
    def geo(self,Z,h=None):
        t=self.te if h is None else tb(h)
        return self.ref[None]+self.b.eval_times(self.coef(Z,t))
    def full(self,Z,h=None):
        vs=self.geo(Z,h);rows=[];bad=[];peak=0.
        for j,w in enumerate(vs):
            G,N,K=shape(w);X=w[:,0]
            d,jp=cKDTree(X).query(X+R*N);dp,jm=cKDTree(X).query(X-R*N)
            op,jo=cKDTree(X-R*N).query(X+R*N)
            score=np.maximum.reduce([R*np.max(abs(K),axis=1)-1,(R-d)/R,(R-dp)/R,(2*R-op)/R])
            v=float(score.max());hot=np.flatnonzero(score>2.e-6)
            if len(hot):
                hot=hot[np.argsort(score[hot])[-10:]]
                bad.extend(np.r_[hot,jp[hot],jm[hot],jo[hot]].tolist())
            data=dict(k=float(abs(K).max()),minimum_ball=float(min(d.min(),dp.min())),opposed=float(op.min()),max_positive=max(0.,v))
            if j==0:
                diam,i,k=far(X);di,ii,kk=far(X-R*N);di+=2*R
                v=max(v,(diam-DBAR)/DBAR,(di-DBAR)/DBAR)
                if max(diam,di)>DBAR+2e-7:bad.extend([i,k,ii,kk])
                data.update(diameter=diam,inside_diameter=di)
            rows.append(data);peak=max(peak,v)
        w=self.values(Z);macro,_,ll=self.macro(w)
        return dict(geometry=rows,geometry_violation=max(peak,float(macro)),macro=float((ll[0]-ll[1])/2),
                    initial_chord=float(ll[0]),end_chord=float(ll[1]),metric=self.metric(w).diagnostics()),np.unique(bad).astype(int)


class State:
    def __init__(self,m,Z,ids):
        self.m=m;self.Z=Z;self.ids=ids;self.b=m.subset(ids)
        self.W=m.values(Z);self.metric=m.metric(self.W)
        self.r=self.metric.residual().ravel()
        self.raw_macro,self.axis,_=m.macro(self.W)
        self.t=m.tm
        co=m.coef(Z,self.t)
        e=m.ref[None,ids]+self.b.eval_times(co)
        self.geom=[RawGeometryInequalities(w,radius=R,diameter_limit=DBAR if j==0 else None,
                            neighbors=1,rank_floor=0.) for j,w in enumerate(e)]
        self.raw=np.concatenate([p.residual() for p in self.geom]+[[self.raw_macro]])
    def j(self,d):
        x=self.m.matdiff(d);return self.metric.jvp(np.stack(self.m.pair(x))).ravel()
    def jt(self,l):
        q=self.metric.vjp(l.reshape(self.metric.residual().shape))
        loads=np.zeros_like(self.W);loads[1:]=q[0].reshape(loads[1:].shape)
        loads[0]=q[1].reshape(loads[1:].shape).sum(axis=0)
        return self.m.adj(loads)
    def a(self,d):
        c=self.m.coef(d,self.t);ve=self.b.eval_times(c)
        vm=self.m.matdiff(d)
        dd=vm[[0,-1],self.m.marks[1],0]-vm[[0,-1],self.m.marks[0],0]
        ma=float(self.axis[1]@dd[1]-self.axis[0]@dd[0])
        return np.concatenate([g.jvp(w) for g,w in zip(self.geom,ve)]+[[ma]])

def reduced_direction(st,last,trust):
    J=LinearOperator((len(st.r),st.m.size),matvec=st.j,rmatvec=st.jt,dtype=float)
    gn=lsmr(J,-st.r,damp=.06,atol=3e-5,btol=3e-5,maxiter=22)[0]
    gr=-st.jt(st.r);directions=[gn,gr]
    if last is not None:directions.append(last)
    for seed in (gn,gr):
        for j in range(4):
            for k in range(3):
                unit=np.zeros(st.m.shape)
                unit[j,:,k]=seed.reshape(st.m.shape)[j,:,k]
                directions.append(unit.ravel())
    U,S,V=np.linalg.svd(np.stack(directions,axis=1),full_matrices=False)
    U=U[:,S>max(S[0]*1e-7,1e-12)]
    size=U.shape[1]
    Jd=np.stack([st.j(u) for u in U.T],axis=1)
    A=np.stack([st.a(u) for u in U.T],axis=1)
    bound=-.80*st.raw
    keep=np.linalg.norm(A,axis=1)*trust*np.sqrt(size)>=bound-1e-10
    A=A[keep];bound=bound[keep]
    # Remove safe zero gradients. The full nonlinear audit still tests all sites independently.
    norm=np.linalg.norm(A,axis=1);keep=norm>1e-12
    A=A[keep]/norm[keep,None];bound=bound[keep]/norm[keep]
    matrix=sparse.csc_matrix(np.vstack([A,np.eye(size),-np.eye(size)]))
    b=np.r_[bound,np.full(2*size,trust)]
    H=sparse.csc_matrix(np.triu(Jd.T@Jd+.001*np.eye(size)))
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    settings.tol_feas=1e-8;settings.tol_gap_abs=1e-9;settings.tol_gap_rel=1e-8
    solver=clarabel.DefaultSolver(H,Jd.T@st.r,matrix,b,[clarabel.NonnegativeConeT(len(b))],settings)
    ans=solver.solve()
    if ans.x is None:return None,dict(status=str(ans.status))
    y=np.array(ans.x)
    d=U@y;raw=st.raw+st.a(d)
    return d,dict(status=str(ans.status),subspace=size,all_rows=len(st.raw),retained_rows=len(A),
         linear_max=float(raw.max()),predicted=.5*float(np.linalg.norm(st.r+Jd@y)**2),max_abs_reduced=float(abs(y).max()))

def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    D,ctrl=read();m=Model(D,ctrl);Z=np.zeros(m.size)
    train=np.unique(np.r_[farthest_indices(m.ref[:,0],430),ctrl['marks']])
    audit,_=m.full(Z)
    st=State(m,Z,train)
    rng=np.random.default_rng(3435588);d=rng.normal(size=Z.size);d/=np.linalg.norm(d)
    loads=rng.normal(size=st.r.size);lhs=float(st.j(d)@loads);rhs=float(d@st.jt(loads))
    dh=2e-6
    difference=(m.metric(m.values(Z+dh*d)).residual()-m.metric(m.values(Z-dh*d)).residual()).ravel()/(2*dh)
    er=float(np.linalg.norm(difference-st.j(d))/max(1.,np.linalg.norm(st.j(d))))
    assert abs(lhs-rhs)<3e-8 and er<3e-6,(lhs,rhs,er)
    initialized=audit
    records=[];last=None
    for it in range(24):
        st=State(m,Z,train);current=.5*float(st.r@st.r)
        step,qp=reduced_direction(st,last,.75)
        if step is None:break
        accepted=False;extra=[];tests=[]
        for h in (1.,.6,.32,.16,.08,.04,.02,.01,.004):
            z=Z+h*step;cost=m.metric(m.values(z)).value()
            if cost>=current-2e-10:continue
            result,bad=m.full(z)
            tests.append(dict(amplitude=h,cost=cost,violation=result['geometry_violation']))
            if result['geometry_violation']<=3e-6:
                Z=z;last=h*step;accepted=True;audit=result
                break
            extra.extend(bad.tolist())
        old=len(train);train=np.unique(np.r_[train,np.asarray(extra,dtype=int)])
        row=dict(step=it,training=old,next_training=len(train),current=current,qp=qp,trials=tests,accepted=accepted,
                 actual_metric=audit['metric'],macro=audit['macro'],initial_D=audit['geometry'][0]['diameter'])
        records.append(row);print('FLOATING_INITIAL_ACTUAL_JOINT',json.dumps(row),flush=True)
        if not accepted and len(train)==old:break
        if len(train)>2600:break
    final,bad=m.full(Z,np.linspace(0,1,37))
    allgeo=m.geo(Z,np.linspace(0,1,25));material=m.values(Z)
    summary=dict(runtime=time.monotonic()-tic,initial=initialized,final=final,complete_fine_outside=bad.tolist(),
        actual_initial_constant_control_norm=float(np.linalg.norm(Z.reshape(m.shape)[0])),
        adjoint=[lhs,rhs],centered_difference=er,steps=records,
        scale_choice='Dbar=4.346153, radius=.1Dbar, only initial world diameter constrained; initial metric free with every later embedding',
        scope='finite metric at all 1051 registered material sites and seven times, all 7244 Eulerian sites for geometry with thirteen-time trial checks and thirty-seven-time final independent checks')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'actual-free-initial-and-positive-time-34355-world-fields-and-diameter-pair.npz',
        coefficients=Z.reshape(m.shape),world_centers=m.centers,origin=m.origin,spatial_support=1.35,background=.003,
        temporal_material=material,temporal_geometry=allgeo,material_times=np.linspace(0,.3,7),geometry_times=np.linspace(0,.3,25),
        near_diameter_material_indices=m.marks,source_eulerian=m.ref,material_source_ids=m.ids,training= train,
        actual_geometry_initial=allgeo[0],Dbar=DBAR,rolling_radius=R)
    print('COMPLETE_VARIABLE_INITIAL_SOURCE_RETURN',json.dumps(dict(steps=len(records),accepted=sum(r['accepted'] for r in records),
         constant=summary['actual_initial_constant_control_norm'],start=initialized['metric'],end=final['metric'],
         full_violation=final['geometry_violation'],macro=final['macro'],initialD=final['geometry'][0]['diameter'])),flush=True)

if __name__=='__main__':
    main()

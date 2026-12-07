"""A shared material two-jet family with freely moving world sites and one endpoint chord inequality."""
import hashlib
import io
import json
from pathlib import Path
import sys
import time
import zipfile
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from ambient_basis import WholeAmbientBasis,farthest_indices
from metric_jacobian import CommonMetricResidual
from geometry_jacobian import CompleteGeometryResidual,ActualTemporalChordResidual
from seed import shape,bend,diag


def time_basis(h):
    return np.stack([h,4*h*(1-h),4*h*(1-h)*(2*h-1)],axis=-1)


def native_fields(D,h):
    return np.stack([bend(D['all_reference_six'],D['center'],D['frame'],float(D['kappa'])*x,float(D['gamma'])) for x in h])


class DiskFamily:
    def __init__(self,D,num_centers,support):
        self.D=D
        self.ref=D['all_reference_six']
        self.h=np.array([0,1/6,2/6,.5,4/6,5/6,1.])
        self.hb=time_basis(self.h)
        self.mark=D['marks']
        self.centers=self.ref[farthest_indices(self.ref[:,0],num_centers),0].copy()
        self.origin=self.ref[:,0].mean(axis=0)
        self.b=WholeAmbientBasis(self.ref,self.centers,support,origin=self.origin,linear_scale=2.,background=.002)
        self.base=D['W']
        self.direction_row=(self.b.matrices[0][self.mark[1]]-self.b.matrices[0][self.mark[0]]).toarray()[0]
        self.delta=self.base[-1,self.mark[1],0]-self.base[-1,self.mark[0],0]
        initial=self.ref[self.mark,0]
        self.limit=np.linalg.norm(initial[1]-initial[0])-.6*4.346153-.002
        self.zshape=(3,self.b.size,3)
        self.capacity=.435
        self.support=support

    def project(self,Z):
        Z=Z.reshape(self.zshape)
        row=self.direction_row
        d=self.delta+row@Z[0]
        length=np.linalg.norm(d)
        if length<=self.limit:return Z,None
        u=d/length
        C=Z.copy()
        C[0]+=np.outer(row,(self.limit-length)*u)/(row@row)
        return C,np.eye(3)-self.limit/length*(np.eye(3)-np.outer(u,u))

    def project_transpose(self,L,jac):
        if jac is None:return L
        ans=L.copy();a=self.direction_row
        ans[0]-=np.outer(a,jac@(a@L[0]))/(a@a)
        return ans

    def view(self,ids):
        return View(self,np.asarray(ids,int))

    def fields(self,Z,h=None):
        C,_=self.project(Z)
        if h is None:
            return self.base+self.b.eval_times(np.einsum('tj,jkc->tkc',self.hb,C))
        return native_fields(self.D,h)+self.b.eval_times(np.einsum('tj,jkc->tkc',time_basis(h),C))


class View:
    def __init__(self,m,ids):
        self.m=m;self.ids=ids;self.base=m.base[:,ids]
        self.b=object.__new__(WholeAmbientBasis)
        self.b.W=m.ref[ids];self.b.n=len(ids);self.b.size=m.b.size
        self.b.matrices=[a[ids] for a in m.b.matrices]
        self.b.shape=m.b.shape
        marked=np.array([np.flatnonzero(ids==p)[0] for p in m.mark])
        self.chord_nodes=np.unique(np.r_[farthest_indices(m.ref[ids,0],72),marked])

    def calc(self,Z):
        m=self.m
        C,jac=m.project(Z)
        temporal=np.einsum('tj,jkc->tkc',m.hb,C)
        W=self.base+self.b.eval_times(temporal)
        current=CommonMetricResidual(W)
        loads=.45*current.gradient()
        value=.45*current.value()
        T=W[:,:,1:3];E=T@np.swapaxes(T,-1,-2)-np.eye(2)
        nr=E.shape[0]*E.shape[1]
        # Both the fixed initial metric and the actual cross-time metric are priced.
        value+=.5*np.sum(E*E)/nr
        loads[:,:,1:3]+=2*(E@T)/nr
        geom_value=0.
        empty=np.empty((0,3))
        for j in range(1,len(W)):
            g=CompleteGeometryResidual(W[j],np.ones(len(self.ids)),empty,empty,radius=m.capacity,
                weights=dict(focal=.7,pencil=4.,rank=.35,ordinary=18.,opposite=20.,diameter=0.))
            vec=g.residual()
            # Ordinary and pencil residuals retain quadratic response near zero.
            # Smooth robustification of large rows controls isolated very large K in the seed.
            delta=.20
            hyp=np.sqrt(1+(vec/delta)**2)
            geom_value+=float(np.sum(vec**2/(hyp+1)))/6
            loads[j]+=g.vjp(vec/hyp)[0]/6
        value+=geom_value
        chord=ActualTemporalChordResidual(W[:,self.chord_nodes,0],radius=m.capacity,weight=9.)
        value+=chord.value()
        loads[:,self.chord_nodes,0]+=chord.vjp(chord.residual())
        coef_load=np.einsum('tj,tkc->jkc',m.hb,self.b.transpose_times(loads))
        reg=3e-6
        value+=.5*reg*float(np.sum(C*C));coef_load+=reg*C
        return value,m.project_transpose(coef_load,jac).reshape(-1)


def measure(m,Z,ids,h):
    W=m.fields(Z,h)[:,ids]
    rows=[];scores=np.zeros(len(ids))
    Ms=CommonMetricResidual(W)
    for w in W:
        G,N,K=shape(w)
        eig=np.linalg.eigvalsh(G)
        scores=np.maximum(scores,np.max(abs(eig-1),axis=-1))
        scores=np.maximum(scores,3*np.maximum(0,.435*np.max(abs(K),axis=-1)-1))
        scores=np.maximum(scores,2*np.maximum(0,.87-cKDTree(w[:,0]-.435*N).query(w[:,0]+.435*N)[0])/.435)
        rows.append(diag(w,.435))
    return dict(metric=Ms.diagnostics(),rows=rows),scores


def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    raw=Path('analytic.zip').read_bytes()
    cfg=json.loads(Path('settings.json').read_text())
    assert hashlib.sha256(raw).hexdigest()==cfg['archive_sha256']
    z=zipfile.ZipFile(io.BytesIO(raw))
    k=next(k for k in z.namelist() if k.endswith('selected-analytic-34355-body-and-unconstrained-seven-time-world-field.npz'))
    D=np.load(io.BytesIO(z.read(k)),allow_pickle=False)
    model=DiskFamily(D,64,1.30)
    Z=np.zeros(model.zshape).ravel()
    train=np.unique(np.r_[D['coarse_ids'][farthest_indices(model.ref[D['coarse_ids'],0],490)],model.mark])
    hold=np.unique(np.r_[D['independent_ids'],model.mark])
    rounds=[]
    for phase,budget in enumerate([65,75,80]):
        view=model.view(train)
        v0,grad=view.calc(Z)
        if phase==0:
            d=np.random.default_rng(8437).normal(size=Z.size);d/=np.linalg.norm(d)
            eps=2e-7
            fd=(view.calc(Z+eps*d)[0]-view.calc(Z-eps*d)[0])/(2*eps)
            test=dict(fd=float(fd),analytic=float(grad@d),absolute=float(abs(fd-grad@d)))
            print('FIELD_DERIVATIVE',json.dumps(test),flush=True)
            # Nearest and max branches are recomputed on both perturbations.
            if abs(fd-grad@d)>.015*max(1.,abs(fd)):raise ArithmeticError(test)
        it=[0]
        def callback(x):
            it[0]+=1
            if it[0]%15==0:
                print('ACCEPTED_COMMON_FIELD',phase,it[0],flush=True)
        result=minimize(view.calc,Z,method='L-BFGS-B',jac=True,callback=callback,
              options=dict(maxiter=budget,maxls=35,maxcor=15,ftol=3e-13,gtol=2e-8))
        Z=result.x
        projected,_=model.project(Z)
        Z=projected.ravel()
        h=np.linspace(0,1,13)
        meas,score=measure(model,Z,hold,h)
        pair=model.fields(Z)[:,model.mark,0]
        chord=np.linalg.norm(pair[:,1]-pair[:,0],axis=1)
        rec=dict(phase=phase,train=len(train),held=len(hold),iterations=int(result.nit),evaluations=int(result.nfev),
                 status=str(result.message),cost_initial=float(v0),cost_final=float(result.fun),
                 terminal_chord=float(chord[-1]),macro=float((chord[0]-chord[-1])/2),
                 held_odd_times=meas)
        rounds.append(rec)
        print('ACTUAL_UNCONSTRAINED_MARK_FAMILY',json.dumps(dict(phase=phase,counts=[len(train),len(hold)],
            cost=[float(v0),float(result.fun)],macro=rec['macro'],
            peakG=max(q['g'] for q in meas['rows']),peakK=max(q['k'] for q in meas['rows']),
            opposite=min(q['opposed'] for q in meas['rows']),status=rec['status'])),flush=True)
        np.savez_compressed(out/f'actual-coefficients-{phase}.npz',coefficients=projected,train_ids=train,
                            center_sites=model.centers,origin=model.origin,support=model.support,capacity=model.capacity)
        # Charge held-out geometric hot spots and their nearby material neighbors to the next real solve.
        new=hold[np.argsort(score)[-170:]]
        _,nn=cKDTree(model.ref[:,0]).query(model.ref[new,0],k=3)
        train=np.unique(np.r_[train,new,nn.ravel()])
    h=np.linspace(0,1,25);W=model.fields(Z,h)
    end=W[-1];full=diag(end,.435,True)
    initial=diag(model.ref,.435,True)
    summary=dict(runtime=time.monotonic()-tic,rounds=rounds,final_25time_endpoint=full,initial=initial,
       initial_geometry='fixed selected analytic normal graph, epsilon=2^-27',
       coefficient_definition='seed bend plus 3 smooth time modes of 64 compact ambient functions, applied in initial material world coordinates',
       chord_limit=float(model.limit),all_other_positions_and_all_normals_free=True)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'complete-relaxed-34355-sphere-and-all-registered-jets.npz',W=W,times=.30*h,
         all_reference_six=model.ref,coarse_ids=D['coarse_ids'],independent_ids=D['independent_ids'],
         coefficients=Z.reshape(model.zshape),center_sites=model.centers,origin=model.origin,support=model.support,
         marks=model.mark,seed_frame=D['frame'],seed_center=D['center'],seed_k=D['kappa'],seed_gamma=D['gamma'])
    print('FINAL_WHOLE_34355_END',json.dumps(dict(runtime=summary['runtime'],initial=initial,terminal=full)),flush=True)

if __name__=='__main__':
    main()

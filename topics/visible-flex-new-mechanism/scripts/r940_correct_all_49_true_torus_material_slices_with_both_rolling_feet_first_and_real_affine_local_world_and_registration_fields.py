"""Correct the third physical torus on common material stations, with geometry optimized first."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_reconstruct_the_entire_released_torus_at_the_same_materials_in_all_phases_and_test_which_comparison_metrics_are_physical as real

old = real.next_step
phase = real.phase
joint = real.joint
family = real.family
fit = real.fit
a = real.a
tr = real.tr
TARGET_RADIUS = .954
INITIAL_DIAMETER = 9.54


class Target:
    def __init__(self, prior, latest):
        self.original = old.Target(prior)
        self.correction = latest['target_controls'].reshape(-1, 3)

    def eval(self, z, derivatives=False):
        if derivatives:
            h, dh = self.original.eval(z, True)
        else:
            h = self.original.eval(z)
        lower = np.linalg.cholesky(h)
        design = fit.spline_all(z, 7, 5)[:3 if derivatives else 1]
        corr = np.eye(2) + fit.unpacked(design[0] @ self.correction)
        result = lower @ corr @ tr(lower)
        if not derivatives:
            return result
        inverse = np.linalg.inv(lower)
        grad = []
        for i in range(2):
            relative = inverse @ dh[:, i] @ tr(inverse)
            dL = np.tril(relative)
            dL[:, [0,1], [0,1]] *= .5
            first = lower @ dL @ corr @ tr(lower)
            grad.append(first + tr(first) + lower @ fit.unpacked(design[i+1] @ self.correction) @ tr(lower))
        return result, np.stack(grad, axis=1)


class Material(a.MaterialMap):
    def __init__(self, pins):
        super().__init__(pins)
        self.wave = np.repeat(np.array([(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(2,1),(1,2),
                                        (2,-1),(1,-2),(3,0),(0,3),(3,1),(1,3),(3,-1),(1,-3)]), 2, axis=0)
        self.offset = np.tile([0., np.pi/2], len(self.wave)//2)
        self.wn = 2*np.pi*np.linalg.norm(self.wave, axis=1)
        self.values = np.sin(2*np.pi*self.pins@self.wave.T+self.offset)/self.wn
        self.B = 1+abs(self.values[1]-self.values[0])*2*np.pi/abs(self.gap)


def spatial_pullback(obj,t,z):
    P = obj.prior
    controls = sum(w*obj.current['material_controls'][i] for i,w in real.time_weights(t,9))
    xi = z.copy()
    for _ in range(20):
        mapped,J = obj.mat.apply(xi,controls)
        residual = family.wrap(mapped-z)
        if np.max(abs(residual)) < 1e-13:
            break
        xi -= np.linalg.solve(tr(J), residual[:,:,None])[:,:,0]
    else:
        raise ValueError('inverse last registered material map')
    src = phase.undo(xi-float(t)*P['translation'], float(t)*float(P['shear_amplitude']), obj.pars)
    _, j1 = family.transport(src, float(t)*float(P['shear_amplitude']), *obj.pars)
    motion, j2 = family.transport(src,t,*obj.pars)
    _, j3, _ = family.chart.invert(family.ph.linear(obj.m.co,t),motion+family.ph.linear(obj.m.origins,t))
    return np.linalg.inv(J) @ np.linalg.inv(j1) @ j2 @ j3


def field(w, sites, pins, center):
    local = joint.basis(w,sites)
    markers = a.ball_basis(w,pins)
    # Each affine component is a genuine freely moving world strain. The physical
    # origin is fixed within each time knot and interpolation mixes entire fields.
    raw = w.copy()
    raw[:,0] -= center
    affine = []
    for j,k in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
        M = np.zeros((3,3))
        M[j,k] = 1
        M[k,j] = 1
        affine.append(raw@M)
    return np.concatenate((local,markers,np.stack(affine,axis=-1)),axis=-1)


class Rows:
    def __init__(self, size):
        self.size=size
        self.mats=[]
        self.b=[]
    def add(self, terms, b):
        b=np.asarray(b).reshape(-1)
        rr=[];cc=[];vv=[]
        for ix,value in terms:
            v=np.asarray(value)
            ix=np.atleast_1d(ix)
            u,w = np.nonzero(v)
            rr.extend(u);cc.extend(ix[w]);vv.extend(v[u,w])
        self.mats.append(sparse.csr_matrix((vv,(rr,cc)),shape=(len(b),self.size)))
        self.b.extend(b.tolist())


def geometry(r):
    return max(0., TARGET_RADIUS/min(r[:,:2].ravel())-1,
               r[0,2]/INITIAL_DIAMETER-1,
               1-abs(r[-1,3]-r[0,3])/(.6*INITIAL_DIAMETER))


def main():
    obj=real.Restore()
    raw=phase.read('same-materials-all-real-times-physical-reference.npz')
    z=raw['labels'];W=raw['world_six'];G=raw['gram']
    if len(W)!=49:raise ValueError(('incomplete parent',len(W)))
    target=Target(obj.prior,obj.current)
    H,dH=target.eval(z,True)
    if np.max(abs(H-raw['target']))/(1+abs(H).max())>1e-10:raise ValueError('target mismatch')
    L=np.linalg.inv(np.linalg.cholesky(H))
    times=[Fraction(j,48) for j in range(49)]
    D=np.array([spatial_pullback(obj,t,z) for t in times])
    G2=phase.measure(D@W[:,:,1:3])
    jac_error=np.max(abs(G2-G)/(1+abs(G)))
    if jac_error>1e-8:raise ArithmeticError(('restored material direction',jac_error))
    mat=Material(z[:2]);m=2*len(mat.wave);nt=13
    sites=[];pins=[];centers=[]
    for j in range(0,49,4):
        sites.append(joint.anchors(W[j],D[j],L))
        pins.append(W[j,:2,0].copy())
        centers.append(W[j,:,0].mean(axis=0))
    K=len(sites[0][0])+12
    block=K+m;offset=nt*block;nh=9*6*3;absix=offset+nh
    geo=absix+nt*m;eps=geo+1;nv=eps+1
    rows=Rows(nv)
    Bs=fit.design(z,9,6).toarray()
    reg=np.einsum('pai,pijk,pbj->pabk',L,a.shear_loads(z,mat,H,dH),L,optimize=True)
    least=[];curves=[];pinsensitivity=[];base_scores=[]
    for j,t in enumerate(times):
        weights=real.time_weights(t,nt);mi=[];wi=[];pieces=[]
        for k,weight in weights:
            wi.extend(range(k*block,k*block+K))
            mi.extend(range(k*block+K,(k+1)*block))
            pieces.append(weight*field(W[j],sites[k],pins[k],centers[k]))
        wi=np.array(wi);mi=np.array(mi);C=np.concatenate(pieces,axis=-1)
        least.append((wi,C));g=joint.sample_geometry(W[j]);base_scores.append(g)
        T=L@D[j]@W[j,:,1:3]
        M=T@tr(T);lam,U=np.linalg.eigh(M);logs=np.log(lam)
        DT=np.einsum('pai,pidk->padk',L@D[j],C[:,1:3],optimize=True)
        # Retain the worst fitted rays, then reprice all material points,
        # including the spatial hold-out, after each finite nonlinear move.
        train=np.r_[0,1,np.flatnonzero((np.arange(len(z))%7)!=2)]
        for h in range(2):
            for sign in (-1,1):
                ind=np.unique(np.r_[0,1,train[np.argsort(-sign*logs[train,h])[:55]],train[::51]])
                u=U[ind,:,h];v=np.einsum('pi,pij->pj',u,T[ind])
                world=2*np.einsum('pd,pi,pidk->pk',v,u,DT[ind],optimize=True)/lam[ind,h,None]
                change=-np.einsum('pi,pijk,pj->pk',u,reg[ind],u,optimize=True)
                b=-(Bs[ind,:,None]*np.column_stack((u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2))[:,None]).reshape(len(ind),-1)
                rows.add([(wi,sign*world),(mi,sign*np.column_stack([w*change for _,w in weights])),
                          (np.arange(offset,absix),sign*b),(eps,-np.ones((len(ind),1)))],-sign*logs[ind,h])
        _,_,cur,dk=joint.data.linear(W[j],C)
        for sign in (-1,1):
            vals=(sign*cur).ravel();ind=np.argsort(-vals)[:130]
            rows.add([(wi,TARGET_RADIUS*sign*dk.reshape(-1,len(wi))[ind]),(geo,-np.ones((len(ind),1)))],
                     1-TARGET_RADIUS*vals[ind])
        A,b,marks=old.points(W[j],C,j==0,lim=140)
        # Rolling rows use a dimensionless ratio, diameter rows are in world units.
        scale=np.concatenate([np.full(len(i),1/INITIAL_DIAMETER if nm=='diameter' else 1.)
                              for nm,i,_ in marks])
        rows.add([(wi,A*scale[:,None]),(geo,-np.ones((len(b),1)))],b*scale)
        if j in (0,48):
            v=W[j,0,0]-W[j,1,0]
            v=v/np.linalg.norm(v)
            d=np.zeros(nv);d[wi]=v@(C[0,0]-C[1,0]);pinsensitivity.append(d)
    base=np.array(base_scores);gm=geometry(base);ch=base[-1,3]-base[0,3]
    mref=.6*INITIAL_DIAMETER
    rows.add([(np.arange(nv),(np.sign(ch)*(pinsensitivity[0]-pinsensitivity[1])/mref)[None]),
              (geo,-np.ones((1,1)))],[abs(ch)/mref-1])
    for k in range(nt):
        ii=np.arange(k*block+K,(k+1)*block);jj=np.arange(absix+k*m,absix+(k+1)*m);I=np.eye(m)
        rows.add([(ii,I),(jj,-I)],np.zeros(m));rows.add([(ii,-I),(jj,-I)],np.zeros(m))
        rows.add([(jj,np.ones((1,m)))],[.32])
    old_log=np.log(np.linalg.eigvalsh(L[None]@G@tr(L)[None]));parent=float(abs(old_log).max())
    # Phase I first. The common tensor may move in this phase, while the
    # logarithmic metric deterioration is explicitly bounded.
    bounds=sum(([(-.014,.014)]*(K-12)+[(-.012,.012)]*6+[(-.007,.007)]*6+[(-.09,.09)]*m
                for _ in range(nt)),[])+[(-.05,.05)]*nh+[(0,.12)]*(nt*m)+[(0,None),(0,parent+.045)]
    A=sparse.vstack(rows.mats).tocsr();b=np.array(rows.b);cost=np.zeros(nv);cost[geo]=1
    first=linprog(cost,A_ub=A,b_ub=b,bounds=bounds,method='highs')
    if not first.success:raise ArithmeticError(('geometry phase I',first.message))
    bounds[geo]=(0,min(gm+1e-7,first.x[geo]+1e-8))
    cost[geo]=0;cost[eps]=1
    sol=linprog(cost,A_ub=A,b_ub=b,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(('two-phase complete torus solve',sol.message))
    rawc=sol.x[:offset].reshape(nt,block);hc=sol.x[offset:absix].reshape(-1,3)
    tried=[];accepted={};saved={}
    for aw,am in [(0,0),(.125,.125),(.25,.25),(.5,.5),(1,1),(.25,.125),(.5,.25),
                  (1,.25),(.25,0),(.5,0),(1,0),(0,.125)]:
        rad=[];rvals=[];actual=[]
        for j,t in enumerate(times):
            ids,C=least[j];u=W[j]+aw*(C@sol.x[ids]);actual.append(u)
            rad.append(joint.sample_geometry(u))
            cm=sum(w*rawc[k,K:].reshape(-1,2) for k,w in real.time_weights(t,nt))
            q,F=mat.apply(z,am*cm);h=target.eval(q);l=np.linalg.cholesky(h)
            b=fit.unpacked(fit.design(q,9,6)@hc)
            inv=np.linalg.inv(np.linalg.cholesky(F@l@(np.eye(2)+am*b)@tr(l)@tr(F)))
            y=inv@D[j]@u[:,1:3];rvals.append(np.log(np.linalg.eigvalsh(y@tr(y))))
        rad=np.array(rad);v=np.array(rvals);peak=float(abs(v).max());loss=float(geometry(rad))
        rec=dict(world=aw,material=am,log=peak,rms=float(np.mean(v**2)**.5),geometric_deficit=loss,
                 radius=float(rad[:,:2].min()),D0=float(rad[0,2]),macro=float(abs(rad[-1,3]-rad[0,3])/2),
                 worst_log=list(map(int,np.unravel_index(abs(v).argmax(),v.shape))))
        tried.append(rec)
        improves=(loss+1e-7 < gm and peak<=parent+.045) if gm>1e-6 else (loss<=1e-8 and peak<parent)
        rank=(loss,peak) if gm>1e-6 else (peak,loss)
        if (aw or am) and improves and (not accepted or rank<best):
            best=rank;accepted=rec
            saved.update(world_six=np.asarray(actual),material_controls=am*rawc[:,K:].reshape(nt,-1,2),
                         world_controls=aw*rawc[:,:K],target_controls=am*hc)
    out=dict(parent_log=parent,parent_geometry=gm,phaseI=float(first.x[geo]),predicted_log=float(sol.fun),
             restored_jacobian_error=float(jac_error),accepted=accepted,rows=A.shape[0],
             shape_count=nt*K,material_count=nt*m,target_count=nh,trials=tried)
    for k,f in enumerate(sites):
        for i,item in enumerate(f):saved[f'field_{k}_{i}']=item
    np.savez_compressed('the-full-same-material-torus-after-lexicographic-physical-and-tensor-steps.npz',
                        **saved,time=np.arange(49)/48,material=z,source_pullback=D,
                        pins=pins,affine_centers=centers,proposed_vector=sol.x)
    Path('true-49-phase-physical-and-material-torus-step-with-geometry-first.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()

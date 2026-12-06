"""Fit the terminal radial scalar to the actual curvature and area of a nested family of rings.

The material metric and the lower two-jet are fixed. All derivatives refer to
one C4 field on the entire initial cap including its regular pole chart.
"""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp
from scipy import sparse
from scipy.integrate import cumulative_trapezoid
import measure
from focus import h, surf
from harmonic import dot

RHO = .955

def local_price(rad, geometry):
    """Return angular geodesic curvature and its derivative in the six orthonormal jets."""
    t,e,kg,speed=geometry
    a=dot(rad[:,1:3],t)
    c=dot(rad[:,1:3],e)
    cond=1-a*a
    lam=cond-c*c
    if min(lam)<=0: raise ValueError('degenerate angular metric')
    sq=np.sqrt(lam)
    quad=np.column_stack((t[:,0]**2,2*t[:,0]*t[:,1],t[:,1]**2))
    convective=dot(rad[:,3:],quad)+kg*c
    factor=1/rad[:,0]-convective/cond
    val=(kg+c*factor)/sq
    da=val*a/lam-2*c*a*convective/(sq*cond**2)
    dc=val*c/lam+(factor-c*kg/cond)/sq
    dr=-c/(sq*rad[:,0]**2)
    dh=-c/(sq*cond)
    jac=np.column_stack((dr,da[:,None]*t+dc[:,None]*e,dh[:,None]*quad))
    return speed*val,jac*speed[:,None]

def area_density(rad):
    a=rad[:,0]
    sq=np.sqrt(1-np.sum(rad[:,1:3]**2,axis=1))
    if not np.all(np.isfinite(sq)): raise ValueError('degenerate angular area')
    val=sq/a**2
    jac=np.zeros_like(rad)
    jac[:,0]=-2*val/a
    jac[:,1:3]=-rad[:,1:3]/(a*a*sq)[:,None]
    return val,jac

def pull_to_psi(dual, multiplier):
    """Transpose the scalar product delta r=(psi/r) delta psi with full Hessians."""
    d=dual.copy()
    d[:,0]=dot(dual,multiplier)
    d[:,1]=dual[:,1]*multiplier[:,0]+2*dual[:,3]*multiplier[:,1]+dual[:,4]*multiplier[:,2]
    d[:,2]=dual[:,2]*multiplier[:,0]+dual[:,4]*multiplier[:,1]+2*dual[:,5]*multiplier[:,2]
    d[:,3:]=dual[:,3:]*multiplier[:,:1]
    return d

def grouped_jacobian(dual,operators,group):
    out=None
    for i in range(6):
        if np.max(np.abs(dual[:,i]))==0: continue
        row=group@(operators[i].multiply(dual[:,i,None]))
        out=row if out is None else out+row
    return out.toarray()

def radial(psi):
    return h.root(h.mul(psi,psi)+h.const(np.full(len(psi),RHO**2)))

class Rings:
    def __init__(self,ref,r0,area,xi):
        self.ref=ref
        self.area=area
        self.n=len(ref.s)
        self.ny=len(ref.y)
        self.ret=self.n*self.ny
        self.rows=np.arange(self.ret)
        raw=ref.raw.reshape(-1,6,3)
        speed=np.linalg.norm(raw[:,2],axis=1)
        T=raw[:,2]/speed[:,None]
        E=raw[:,1]-T*dot(raw[:,1],T)[:,None]
        Ey=np.linalg.norm(E,axis=1)
        E/=Ey[:,None]
        frame=ref.table[:self.ret,3:9].reshape(-1,2,3)
        self.geometry=(np.einsum('nij,nj->ni',frame,T),np.einsum('nij,nj->ni',frame,E),dot(raw[:,5],E)/speed**2,speed)
        ds=surf.cap.PERIOD/self.n
        row=np.arange(self.ret)//self.n
        self.lines=sparse.csr_matrix((np.full(self.ret,ds),(row,self.rows)),shape=(self.ny,self.ret))
        last=np.r_[np.arange(self.ret-self.n,self.ret),np.arange(self.ret,len(r0))]
        capw=area[last].copy()
        capw[:self.n]*=.5
        self.areas=sparse.csr_matrix((np.r_[speed*Ey*ds,capw],
            (np.r_[row,np.full(len(last),self.ny)],np.r_[self.rows,last])),shape=(self.ny+1,len(r0)))
        self.G0=self.lines@local_price(r0[:self.ret],self.geometry)[0]
        self.area0=self.areas@area_density(r0)[0]
        self.intmat=cumulative_trapezoid(np.eye(self.ny),ref.y,axis=0,initial=0.)
        self.delta=np.arange(0,self.ny,4)
        if self.delta[-1]!=self.ny-1:self.delta=np.r_[self.delta,self.ny-1]
        self.bins=np.unique(np.round(xi[:,0]/.040).astype(int),axis=0,return_inverse=True)[1]
        self.indices=np.argsort(self.bins,kind='stable')
        self.breaks=np.r_[0,np.flatnonzero(np.diff(self.bins[self.indices]))+1,len(r0)]

    def evaluate(self,psi,ops=None):
        rad=radial(psi)
        L,Lr=local_price(rad[:self.ret],self.geometry)
        den,Dr=area_density(rad)
        G=self.lines@L
        area=self.areas@den
        change=area-self.area0
        target=self.G0-self.G0[0]+G[0]+self.intmat@change[:-1]
        err=G-target
        cap=G[-1]-self.G0[-1]+change[-1]
        margins=np.diff(G)
        return_price=err[self.delta]
        defects=np.diff(return_price)
        # Include every station in the reported analysis and a separate cap row.
        rec=dict(maximum_nested_mismatch=float(max(abs(err))),cap_residual=float(cap),
            complete_area_minus_hard=float(cap-err[-1]),sampled_min_increment=float(min(margins)),
            sampled_falling_intervals=int(sum(margins<0)),largest_boundary=float(max(G)),
            signed_region_variation=float(sum(abs(defects))+abs(cap)),positive_support=float(min(rad[:,0]*np.sqrt(1-np.sum(rad[:,1:3]**2,axis=1)))))
        if ops is None:return rad,err,cap,G,rec
        mult=h.mul(psi,h.inv(rad))
        arr=self.areas
        jacG=grouped_jacobian(pull_to_psi(Lr,mult[:self.ret]),[M[:self.ret] for M in ops],self.lines)
        jacA=grouped_jacobian(pull_to_psi(Dr,mult),ops,arr)
        jac=jacG-jacG[:1]-self.intmat@jacA[:-1]
        jcap=jacG[-1]+jacA[-1]
        return rad,err,cap,G,rec,jac,jcap,jacG

    def active(self,p):
        grad=np.linalg.norm(p[:,1:3],axis=1)
        selected=[]
        for i,j in zip(self.breaks[:-1],self.breaks[1:]):
            ids=self.indices[i:j];idx=ids[np.argmax(grad[ids])]
            if grad[idx]>.76:selected.append(int(idx))
        return np.asarray(selected,dtype=int)

def scores(rings,err,cap,G):
    pick=rings.delta
    w=err[pick]
    cur=G[pick]
    diff=np.diff(w)
    inverted=np.minimum(np.diff(cur),0.)
    excess=np.maximum(cur-2*np.pi,0)
    return float(np.mean(w*w)+.65*np.mean(diff*diff)+cap*cap+.4*np.mean(inverted**2)+.1*np.mean(excess**2))

def fit(ref,xi,bound,r0,area,seed,out):
    mask,_=bound.lifts(xi,[],True)
    b=h.Basis(xi,mask,.115,bound)
    geom=Rings(ref,r0,area,xi)
    coeff=np.zeros(b.dim)
    W=area/max(sum(area),1.e-12)
    reg=sparse.eye(b.dim,format='csr')*1.e-6
    for op,v in zip(b.op,[1,.15,.15,.008,.016,.008]):
        reg+=v*(op.T@op.multiply(W[:,None]))
    pen=np.linalg.cholesky(reg.toarray()).T
    history=[];extra=set()
    for step in range(14):
        psi=seed+b.apply(coeff)
        rad,err,cap,G,rec,dr,dc,dG=geom.evaluate(psi,b.op)
        score=scores(geom,err,cap,G)
        rec.update(step=step,objective=score)
        history.append(rec)
        print('NESTED_RING_SOLVE',json.dumps(rec),flush=True)
        np.savez_compressed(out/'latest-complete-ring-iterate.npz',coeff=coeff,centers=b.cen,psi=psi,r=rad,labels=ref.labels,y=ref.y,G=G,tail_error=err)
        inds=geom.delta
        if step==0:
            v=np.random.default_rng(20261206).normal(size=b.dim)
            v/=np.linalg.norm(v)
            result=[geom.evaluate(psi+sgn*2.e-6*b.apply(v)) for sgn in (-1,1)]
            check=(result[1][1]-result[0][1])/4.e-6
            verr=max(abs(check-dr@v))
            cerr=abs((result[1][2]-result[0][2])/4.e-6-float(dc@v))
            rec.update(FD_all_nested=float(verr),FD_upper_cap=float(cerr))
            print('NESTED_RING_DERIVATIVES',verr,cerr,flush=True)
            if max(verr,cerr)>1.e-4:raise ArithmeticError('full ring analytic derivative mismatch')
        active=sorted(set(geom.active(psi).tolist())|extra)
        D=cp.Variable(b.dim)
        pred=err[inds]+dr[inds]@D
        cap_pred=cap+dc@D
        gp=G[inds]+dG[inds]@D
        n=len(inds)
        objective=cp.sum_squares(pred)/n+.65*cp.sum_squares(cp.diff(pred))/(n-1)+cp.square(cap_pred)
        objective+=.4*cp.sum_squares(cp.pos(-cp.diff(gp)))/(n-1)+.1*cp.sum_squares(cp.pos(gp-2*np.pi))/n
        objective+=.025*cp.sum_squares(pen@D)
        p=psi[active,1:3]
        P=cp.vstack([p[:,0]+b.op[1][active]@D,p[:,1]+b.op[2][active]@D])
        problem=cp.Problem(cp.Minimize(objective),[cp.norm(P,axis=0)<=1+1.e-10,cp.norm(pen@D,2)<=.42])
        problem.solve(solver='CLARABEL',max_iter=200)
        if D.value is None:break
        d=b.apply(D.value)
        if np.max(abs(d))<1.e-12:break
        trial_grad=np.linalg.norm(psi[:,1:3]+d[:,1:3],axis=1)
        for ix in np.argsort(trial_grad)[-180:]:
            if trial_grad[ix]>1:extra.add(int(ix))
        pick=None
        for alpha in (1.,.75,.5,.3,.175,.1,.05,.025,.0125,.00625,.003125,.0015625,.00078125,.000390625,.0001953125):
            new=psi+alpha*d
            if min(new[:,0])<=.10 or max(np.linalg.norm(new[:,1:3],axis=1))>1+3.e-9:continue
            _,e,sh,gp,stats=geom.evaluate(new)
            price=scores(geom,e,sh,gp)
            if price<score-1.e-9 and (pick is None or price<pick[0]):pick=(price,alpha)
        rec.update(active=len(active),reinforced=len(extra),subproblem=problem.status)
        if pick is None:
            rec['step_size']=0.
            if step>1 and history[-2].get('step_size')==0. and len(extra)==history[-2].get('reinforced'):break
        else:
            rec['step_size']=pick[1];coeff+=D.value*pick[1]
        (out/'ring-iterations.json').write_text(json.dumps(history,indent=2))
    psi=seed+b.apply(coeff);rad,err,cap,G,rec=geom.evaluate(psi)
    np.savez_compressed(out/'terminal-all-ring-scalar.npz',r=rad,psi=psi,coeff=coeff,centers=b.cen,
        labels=ref.labels,y=ref.y,G=G,G0=geom.G0,tail_error=err)
    return rad,dict(final=rec,history=history,regular_hard_error=np.max(abs((psi-seed)[:len(ref.s)]),axis=0).tolist())

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    ref=surf.Reference(.95)
    j,xi,r0,_=h.reference_fields(ref,None,'reference')
    bd=h.Boundary(ref.raw[0],ref.hard.j)
    area,meta=h.weights(xi,bd)
    dat=np.load('scalars/narrow.npz')
    seed=dat['psi']
    if not np.array_equal(dat['labels'],ref.labels):raise ValueError('material label mismatch')
    rad,rec=fit(ref,xi,bd,r0,area,seed,out)
    rec['original_independent_measure']=measure.stat(ref,area,r0,rad)
    (out/'nested-results.json').write_text(json.dumps(rec,indent=2))
    for hard in (False,True):
        name='nested-terminal-'+str(int(hard))
        actual=h.harmonic(ref,j,xi,r0,rad,bd,area,.115,hard,name,phase=.95)
        data=np.load(out/('harmonic-world-'+name+'.npz'))
        last=len(ref.s)*len(ref.y)
        axes=data['six'][last-len(ref.s):last:len(ref.s)//4,0]
        actual.update(width=float(np.ptp(axes[:,1])),diameters=[float(np.linalg.norm(axes[i]-axes[i+2])) for i in (0,1)])
        rec[name]=actual;print('NESTED_ACTUAL_WORLD',json.dumps(actual),flush=True)
        (out/'nested-results.json').write_text(json.dumps(rec,indent=2))
if __name__=='__main__':main()

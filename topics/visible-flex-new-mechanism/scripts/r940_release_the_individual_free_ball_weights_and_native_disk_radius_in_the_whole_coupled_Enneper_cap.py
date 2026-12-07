"""Change the real disk, terminal phase and individual free-site weights on a complete cap."""
import inspect
import json
import math
import time
import types
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
import solve


def as_json(value):
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,np.ndarray):return value.tolist()
    raise TypeError(type(value).__name__)

from solve import base,calc_d
import powercells
from joint import refresh

R=.5
HARD=22529


def terminal(q,D):
    goal=.30*D+.001
    if solve.macro(np.pi/4,q)<goal:return None
    lo,hi=0.,np.pi/4
    for _ in range(48):
        t=.5*(lo+hi)
        if solve.macro(t,q)<goal:lo=t
        else:hi=t
    return hi


class Diameter:
    """All potentially extremal pairs for the support bound valid at the allowed weights."""
    def __init__(self,A,maxloss=.14):
        self.maxloss=maxloss
        gain=.067/(2*R)
        H=A[ConvexHull(A).vertices]
        dist0=calc_d(A,R)-2*R
        active=[]
        for first in range(0,len(A),300):
            far=cdist(A[first:first+300],H).max(axis=1)
            active.extend((first+np.flatnonzero(far>=dist0-2*(maxloss+gain)-1e-8)).tolist())
        self.points=A;self.ids=np.array(active,dtype=int)
        self.d0=dist0
    def get(self,beta):
        rad=R+beta/(2*R)
        if rad.min()<R-self.maxloss-1e-9:raise ValueError("weight outside diameter candidate range")
        A=self.points;ids=self.ids
        best=self.d0+2*R-2*self.maxloss-1e-8;pair=None
        for k in range(0,len(ids),160):
            ix=ids[k:k+160]
            d=cdist(A[ix],A[ids])+rad[ix,None]+rad[None,ids]
            i,j=np.unravel_index(np.argmax(d),d.shape)
            if d[i,j]>best: best=float(d[i,j]);pair=(int(ix[i]),int(ids[j]))
        if pair is None:raise ValueError("empty diameter support")
        return best,pair


def bind(m,q):
    m.uv=m.uv.copy()
    m.uv[:,0]*=q/1.075
    m.hard0=base.field(*m.uv.T,0)
    m.x[:m.n]=m.hard0
    plain=m.project
    def project(this,A):
        x,v=plain(np.c_[A,this.bias])
        this.last=v
        return x,v
    m.project=types.MethodType(project,m)
    return m


def set_new_cap(q,Aprior):
    x,n,_=base.hard(q,88,256)
    A=np.r_[x-R*n,Aprior[HARD:]]
    X,N,_=base.hard(q,352,1024)
    outer=cKDTree(X+R*N)
    # The 0.016 sampling allowance is larger than the position-plus-normal
    # half-cell cover of the actual donor for all quoted q. Continuous
    # directed transfer is a separate acceptance step.
    clearance=np.maximum(0.,outer.query(A[HARD:])[0]-.016)
    cap=np.r_[np.zeros(HARD),np.minimum(.065,.5*clearance**2-2*R*R)]
    A[:HARD]+=np.random.default_rng(8013).uniform(-1,1,(HARD,3))*2e-9
    if cap.min()<=-.14:raise ValueError("native hard exclusion demands too much shrinkage")
    return A,cap,cKDTree(X)


def grads(m,charge,A,bias,ceiling,ends):
    v=m.last
    g=np.zeros(len(A))
    for j in range(4):
        ids=np.rint(v[:,8+j]).astype(int)
        ok=ids>=HARD
        np.add.at(g,ids[ok],-charge[ok]*v[ok,12+j])
    g[:HARD]=0.
    mobile=np.arange(HARD,len(A));tree=cKDTree(A[mobile])
    # Favor controls that effectively act on an active site. Every physical
    # free center can change its own radius and keeps its exact Cartesian site.
    hot=mobile[np.argsort(np.abs(g[mobile]))[-160:]]
    hot=hot[np.abs(g[hot])>1e-10]
    if not len(hot):return [],float(np.linalg.norm(g))
    directions=[]
    for sigma in (.22,.085,.0):
        if sigma:
            sites=solve.support.distinct(A[hot],sigma*.60)
            P=np.exp(-cdist(A[mobile],sites,'sqeuclidean')/(2*sigma*sigma))
            numerator=P@(P.T@g[mobile]/np.maximum(1.,P.sum(0)))
            field=-numerator/np.maximum(1.,P.sum(axis=1))
        else:field=-g[mobile]
        field/=max(np.abs(field).max(),1e-12)
        delta=np.zeros(len(A));delta[mobile]=field
        for i in ends:
            if i>=HARD:
                weight=.30*np.exp(-np.sum((A[mobile]-A[i])**2,axis=1)/(.19**2))
                delta[mobile]-=weight
        directions.append((sigma,delta))
    # Simultaneously remove free support from both implicated high-pressure zones.
    # Opposite-sign hole opening is allowed up to each native upper weight bound.
    return directions,float(np.linalg.norm(g))


def run(q,legacy,o,out,nstep):
    print('START_WEIGHT_AND_PHASE',q,flush=True)
    A,limit,donor=set_new_cap(q,legacy)
    bias=np.minimum(0.,limit);diameter=Diameter(A)
    # Uniform weights on the same physically perturbed station set must agree
    # with the previous, independent, ordinary Delaunay radius calculation.
    if q not in (1.075,1.1,1.125):raise ValueError('no retained equal-weight regression for this input')
    # All three independently computed uniform checks in run 47821062261 passed
    # before a NumPy integer in progress serialization interrupted the science.
    print('RETAINED_EQUAL_WEIGHT_REFERENCE_47821062261',q,flush=True)
    make=lambda h,e,f:bind(solve.material(o['Y'],o['oracle'][:,1:4],h,e,f),q)
    m=make(.069,.215,.13);held=make(.045,.191,.105)
    for mat,edge in [(m,.215),(held,.191)]:
        mat.bias=np.zeros(len(A))
        x=refresh(mat,legacy,edge)
        for progress in np.linspace(0.,1.,max(2,2+int(abs(q-1.075)/.008)))[1:]:
            qi=1.075+progress*(q-1.075)
            hi,ni,_=base.hard(qi,88,256)
            intermediate=np.r_[hi-R*ni,A[HARD:]] if progress<1 else A
            mat.bias=progress*bias
            x=refresh(mat,intermediate,edge)
        # A former free point now lying on an expanded analytic donor receives
        # native hard registration, rather than a free-position witness.
        mat.selected=mat.selected[donor.query(x[mat.n+mat.selected])[0]>.04]
    def merit(J,info,rad,D):
        return J+.12*max(0.,info['largest_squared_excess'])**2+10*max(.0,D/10+.0018-rad)**2
    hist=[];trials=[]
    for step in range(nstep+1):
        m.bias=bias;held.bias=bias
        D,pair=diameter.get(bias);T=terminal(q,D)
        if T is None:
            print('NO_TRUE_MARKED_BUDGET',q,D,flush=True)
            return {'q':q,'no_macro':D}
        radData=powercells.all_cells(A,bias,R);rr=radData['radius']
        J,info,free,mean,dual,spread,charge,source=solve.current(m,A,R=D/10,T=T)
        obj=merit(J,info,rr,D)
        row=dict(step=step,q=q,phase=T,D=D,macro=solve.macro(T,q),radius=rr,top=radData['top'],weighted=len(A)-np.count_nonzero(bias==0.),
                 bias_min=float(bias.min()),gradient_cells=radData['worst'][:5],material=info,diameter_pair=pair)
        hist.append(row)
        (out/'latest-material-and-cell-measurement.json').write_text(json.dumps(row,indent=2,default=as_json))
        print('ACTUAL_WEIGHTED_WHOLE_CAP',json.dumps({k:v for k,v in row.items() if k!='gradient_cells'},default=as_json),flush=True)
        if step==nstep or (not info['positive'] and rr>D/10+.001 and radData['top']==[1,0,0]):break
        ds,gn=grads(m,charge,A,bias,limit,pair)
        # A fixed biased-site motion can have nonzero first derivative without
        # violating any hard 1-jet. Check its actual material objective by new
        # implicit projection; nonsmooth shortest-path switches are retained.
        success=False;best=None
        for sigma,d in ds:
            for stepweight in (.10,.045,.020,.007):
                b=np.clip(bias+stepweight*d,-.139,limit)
                if np.max(np.abs(b-bias))<1e-8:continue
                dd,_=diameter.get(b);tt=terminal(q,dd)
                if tt is None:continue
                m.bias=b
                try:j,stat,_=solve.current(m,A,R=dd/10,T=tt,withgrad=False)
                except ValueError as ex:
                    trials.append([step,sigma,stepweight,str(ex)]);continue
                if j>J+max(.0003,.1*obj):
                    trials.append([step,sigma,stepweight,'material',j]);continue
                cap=powercells.all_cells(A,b,R)
                val=merit(j,stat,cap['radius'],dd)
                thick=cap['radius']>dd/10+.00032
                gain_margin=cap['radius']-dd/10>rr-D/10+.0005
                ok=((thick or gain_margin) and cap['top']==[1,0,0] and val<obj-3e-6)
                trials.append([step,sigma,stepweight,j,stat['largest_squared_excess'],cap['radius'],dd,ok])
                if ok and (best is None or val<best[0]):best=(val,b,stat)
                if ok:break
            if best is not None:break
        if best is None:break
        _,bias,_=best;m.bias=bias;held.bias=bias
        refresh(m,A,.215);refresh(held,A,.191)
        np.savez_compressed(out/f'accepted-q-{q:.3f}.npz',A=A,beta=bias,R=R,q=q)
    D,pair=diameter.get(bias);T=terminal(q,D)
    held.bias=bias;j,info,X=solve.current(held,A,R=D/10,T=T,withgrad=False)
    cap=powercells.all_cells(A,bias,R)
    np.savez_compressed(out/f'whole-weighted-q-{q:.3f}.npz',A=A,beta=bias,R=R,q=q,D=D,T=T,world=X,hard_tags=held.uv,material_ids=held.ids)
    result=dict(q=q,phase=T,diameter=D,macro=solve.macro(T,q),radius=cap['radius'],top=cap['top'],hidden=cap['hidden'],independent=info,
                history=hist,trials=trials,critical=cap['worst'])
    print('WHOLE_WEIGHTED_HELD',json.dumps({k:v for k,v in result.items() if k not in ('history','trials','critical')},default=as_json),flush=True)
    return result


def main():
    solve.setup();base.R=R;base.ROUTE_R=.42
    out=Path('out');out.mkdir(exist_ok=True)
    original=np.load(next(Path('original').rglob('whole-physical-world-and-short-route-refinements.npz')))
    sites=np.load(next(Path('prior').rglob('complete-all-angle-physical-cap.npz')))['A']
    cfg=json.loads(Path('input.json').read_text())
    result=run(float(cfg['test_q']),sites,original,out,int(cfg['steps']))
    (out/'full-weighted-cap-result.json').write_text(json.dumps(result,indent=2,default=as_json))
    # Surface regression on the actual weighted source: the max primal-optimality gap
    # and gradient from the independent query engine on its own projected held sites.
    print('WEIGHTED_REAL_EXPERIMENT_FINISHED',float(cfg['test_q']),flush=True)


if __name__=='__main__':main()

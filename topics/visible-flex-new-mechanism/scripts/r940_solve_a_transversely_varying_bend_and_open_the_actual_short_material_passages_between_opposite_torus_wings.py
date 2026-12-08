"""Change the physical interior of the folded torus and constrain both routes
between the true large-displacement marks, together with full sampled balls."""
import json
from functools import lru_cache
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.special import erf
import r940_bend_the_complete_short_nonplanar_torus_with_flattened_convex_sections_and_price_the_actual_large_wing_motion as raw

GQ,GW=np.polynomial.legendre.leggauss(16)
GQ=(GQ+1)/2
GW=GW/2
SIG=np.array([.85,1.8])
WORK=.655

@lru_cache(maxsize=32)
def reference(h,c,nt,nu):
    return raw.material(h,(0.,c,.28,0),nt,nu)[0]

def world(v,h,nt,nu):
    k0,a,b,opening,c=v
    X=reference(float(h),float(c),nt,nu);x,y,z=np.moveaxis(X,-1,0)
    w=np.array([a,b])
    q=lambda t: .5*k0+(1-np.exp(-.5*(t[...,None]/SIG)**2))@w
    primitive=lambda t: .5*k0*t+(t[...,None]-SIG*np.sqrt(np.pi/2)*erf(t[...,None]/(np.sqrt(2)*SIG)))@w
    qy=q(y)
    s=x[...,None]*GQ
    angle=h*(primitive(s)+s*qy[...,None])
    end=h*(primitive(x)+x*qy)
    xnew=x*(np.cos(angle)@GW)-z*np.sin(end)
    znew=x*(np.sin(angle)@GW)+z*np.cos(end)
    ynew=y+h*opening*np.tanh(y/1.3)**3
    return np.stack([xnew,ynew,znew],axis=-1),dict(min_det=float(np.min(1-z*h*(q(x)+qy))),
              max_turn=float(np.max(abs(end))),min_k=float(np.min(h*(q(x)+qy))),
              y_opening=float(opening*h))

def shortest_crossing_polygon(X,hand,nsections=12):
    nt,nu=X.shape[:2];idx=np.rint(np.arange(nsections+1)*(nt/(2*nsections))).astype(int)
    rings=X[hand*idx%nt];prev=np.linalg.norm(rings[1]-rings[0,0],axis=-1)
    for j in range(2,len(rings)-1):
        prev=np.min(prev[:,None]+cdist(rings[j-1],rings[j]),axis=0)
    return float(np.min(prev+np.linalg.norm(rings[-2]-rings[-1,0],axis=-1)))

def top(v,n=24):
    f=np.maximum(np.asarray(v).ravel(),0)
    return np.sort(np.partition(f,-n)[-n:])[::-1]/np.sqrt(n)

def price(v,h,nt,nu,bas):
    X,extra=world(v,h,nt,nu)
    Xt=raw.diff(X,0);Xu=raw.diff(X,1);Xt2=raw.diff(Xt,0);Xtu=raw.diff(Xt,1);Xu2=raw.diff(Xu,1)
    D=np.stack([Xt,Xu],axis=-2);G=D@D.swapaxes(-2,-1);W=np.cross(Xt,Xu)
    area=np.linalg.norm(W,axis=-1);N=W/area[...,None]
    dot=lambda a: np.sum(N*a,axis=-1)
    B=np.stack([dot(Xt2),dot(Xtu),dot(Xtu),dot(Xu2)],axis=-1).reshape(nt,nu,2,2)
    T=np.linalg.inv(np.linalg.cholesky(G))
    princ=np.linalg.eigvalsh(T@B@T.swapaxes(-2,-1))
    rel=np.linalg.eigvalsh(bas@G@bas.swapaxes(-2,-1))
    x=X.reshape(-1,3);n=N.reshape(-1,3);tree=cKDTree(x)
    out=x+WORK*n;inn=x-WORK*n
    bo=WORK-tree.query(out)[0];bi=WORK-tree.query(inn)[0];bp=2*WORK-cKDTree(out).query(inn)[0]
    macro=(6.4-np.linalg.norm(X[0,0]-X[nt//2,0]))/2
    routes=[shortest_crossing_polygon(X,hand) for hand in [-1,1]] if h==1. else []
    res=[top(abs(princ)-1/WORK),3*top(bo),3*top(bi),3*top(bp)]
    if h==1.:
        res.append(5*np.maximum(0,np.array([1.95-macro,6.56-min(routes)])))
    res.append(np.array([4*max(0,.22-extra['min_det']),max(0,extra['max_turn']-2.95),
        max(0,-extra['min_k']),.005*np.max(abs(np.log(rel))),.04*abs(np.log(np.mean(area)*raw.TAU**2/87.43104119178959))]))
    return np.concatenate(res),dict(**extra,h=h,macro=macro,route_prices=routes,
             kappa=float(max(abs(princ.min()),abs(princ.max()))),
             rolling_at_work=[float(-max(bo)),float(-max(bi)),float(-max(bp))],
             gram=[float(rel.min()),float(rel.max())]),X,D

def main():
    nt,nu=36,48
    _,bas=raw.initial(nt,nu);budget=[0];trace=[]
    v0=np.array([.66,-.08,.02,.48,.75]);lo=[.38,-.82,-.82,0.,.64];hi=[1.22,.82,.82,1.40,.94]
    phases=[.5,.80,1.]
    def objective(v):
        q=[price(v,h,nt,nu,bas)[:2] for h in phases]
        f=np.concatenate([a for a,b in q]+[.003*(v-v0)])
        trace.append(dict(v=v.copy().tolist(),cost=.5*(f@f),phases=[g for a,g in q]))
        budget[0]+=1
        return f
    fit=least_squares(objective,v0,bounds=(lo,hi),method='trf',max_nfev=48,
                      ftol=2e-6,xtol=2e-6,gtol=2e-6,diff_step=2.5e-4,x_scale=[.3,.3,.3,.6,.15])
    # Re-evaluate each actual phase on two denser grids, including the exact target radius.
    reports=[];saved={}
    for nt,nu,nph in [(72,96,9),(144,192,13)]:
        _,bas=raw.initial(nt,nu);rows=[]
        for h in np.linspace(0,1,nph):
            _,g,X,D=price(fit.x,float(h),nt,nu,bas)
            measured,_,__,N=raw.geometry(X,bas,full=True)
            g.update(true_focal=measured['focal'],target_balls=measured['balls'],diameter=measured['diameter_lower'],
                     area=measured['area'],volume=measured['volume'],critical=measured['critical'])
            if h==1.:
                g['registered_graph_path'],indices=raw.path(X,D)
                g['polygon_24_sections']=[shortest_crossing_polygon(X,hand,24) for hand in (-1,1)]
                saved['end_'+str(nt)]=X;saved['path_'+str(nt)]=indices;saved['end_normal_'+str(nt)]=N
            rows.append(g)
        reports.append(dict(grid=[nt,nu],phases=rows))
    result=dict(start=v0.tolist(),control=fit.x.tolist(),evaluations=budget[0],status=fit.status,
                message=fit.message,initial_objective=trace[0]['cost'],final_objective=fit.cost,reports=reports)
    with open('variable-real-fold-complete-active-shape-and-intrinsic-route-exchange.json','w') as f:json.dump(dict(summary=result,trace=trace),f)
    np.savez_compressed('held-complete-variable-fold-surfaces-and-registered-routes.npz',**saved)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()

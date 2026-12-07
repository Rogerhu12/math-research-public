"""Sharp normal-graph evaluation of the selected R=U=1/2 analytic sphere at small epsilon."""
import subprocess
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree


def signed_sharp(X,folder):
    with open(folder/'queries','w') as f:
        f.write(str(len(X))+'\n');np.savetxt(f,X,fmt='%.17g')
    subprocess.run(['staged/oracle','eval',str(folder/'sites'),str(folder/'queries'),str(folder/'answer')],check=True)
    return np.fromfile(folder/'answer',dtype=float).reshape(-1,16)


def one(X,A,neighbors,eps,y0,initial):
    k=min(len(A),24)
    while True:
        ds,idx=neighbors.query(y0,k=min(k+1,len(A)))
        if len(ds)==len(A):
            ids=idx;outer=np.inf
        else:
            ids=idx[:k];outer=ds[k]
        ref=A[ids[0]]
        offs=A[ids]-ref
        # Form squared-distance differences before division by epsilon; rounding does not depend on a large logit baseline.
        high=offs.astype(np.longdouble)
        bias=np.asarray(-.5*np.sum(high*(high+2*(ref.astype(np.longdouble)-y0.astype(np.longdouble))),axis=1)/eps,float)
        target=2*X-y0-ref
        def at(z):
            score=bias+offs@z
            highest=score.max()
            w=np.exp(score-highest);total=w.sum();w/=total
            a=w@offs;centered=offs-a
            cov=(centered*w[:,None]).T@centered
            residual=a-target+eps*z
            value=.5*eps*(z@z)-target@z+highest+np.log(total)
            return value,residual,cov,w,a
        z=initial.copy()
        for it in range(80):
            val,res,cov,w,a=at(z)
            norm=np.linalg.norm(res)
            if norm<2e-12:break
            dz=np.linalg.solve(cov+eps*np.eye(3),res)
            slope=float(res@dz)
            success=False
            for power in range(58):
                zz=z-dz*(.5**power)
                vv,rr,_,_,_=at(zz)
                if vv<=val-1.e-4*(.5**power)*slope or (vv<=val+1.e-13*max(1.,abs(val)) and np.linalg.norm(rr)<.995*norm):
                    z=zz;success=True;break
            if not success:break
        val,res,cov,w,a=at(z)
        move=eps*np.linalg.norm(z)
        far=max(0.,outer-move);near=ds[0]+move
        omitted=-np.inf if k+1>=len(A) else np.log(len(A)-k)-.5*(far**2-near**2)/eps
        if omitted> -47:
            k=min(len(A),k*2)
            continue
        y=y0+eps*z
        mean=ref+a
        good=w>0
        value=np.dot(X-mean,X-mean)+.5*np.trace(cov)-.25+eps*(w[good]@np.log(w[good]))
        ev,V=np.linalg.eigh(cov)
        H=(V*(2*(eps-ev)/(eps+ev))[None,:])@V.T
        return value,2*(y-X),H,mean,z,float(np.linalg.norm(res)),float(omitted),it+1


def graph(source,A,eps):
    folder=Path('result/sharp-work');folder.mkdir(parents=True,exist_ok=True)
    with (folder/'sites').open('w') as f:
        f.write(f'{len(A)} .5 .5\n');np.savetxt(f,A,fmt='%.17g')
    X=source.copy();history=[]
    for it in range(12):
        ans=signed_sharp(X,folder);g=ans[:,1:4];level=ans[:,0]
        peak=float(abs(level).max())
        history.append(dict(sharp_iteration=it,level=peak,max_duality_gap=float(ans[:,5].max())))
        if peak<1e-12:break
        g2=np.sum(g*g,axis=1)
        if g2.min()<.2:raise ArithmeticError(('sharp source far from selected surface',g2.min()))
        X-=np.clip(level/g2,-.025,.025)[:,None]*g
    if peak>1e-9:raise ArithmeticError(history)
    ref=X.copy();normal=g/np.linalg.norm(g,axis=1)[:,None]
    y0=ref+.5*g
    tree=cKDTree(A);shift=np.zeros(len(X));zs=np.zeros_like(X)
    values=np.empty(len(X));grad=np.empty_like(X);hess=np.empty((len(X),3,3));mu=np.empty_like(X)
    residual=np.empty(len(X));omitted=np.empty(len(X));counts=np.empty(len(X),int)
    for step in range(4):
        X=ref+shift[:,None]*normal
        for i in range(len(X)):
            values[i],grad[i],hess[i],mu[i],zs[i],residual[i],omitted[i],counts[i]=one(X[i],A,tree,eps,y0[i],zs[i])
        peak=float(abs(values).max());gt=np.sum(grad*normal,axis=1)
        rec=dict(normal_round=step,level=peak,stationarity=float(residual.max()),minimum_slope=float(gt.min()),
                 maximum_dual_iterations=int(counts.max()),maximum_omitted_log=float(omitted.max()))
        history.append(rec)
        print('CERTIFIED_GRAPH_NUMERIC_ROUND',rec,flush=True)
        if residual.max()>3e-8 or gt.min()<.86:raise ArithmeticError(rec)
        if peak<4e-12:break
        shift=np.clip(shift-values/gt,-2e-10,1e-6)
    if peak>2e-10:raise ArithmeticError(history)
    f=dict(gradient=grad,hessian=hess,value=values,mean=mu,mean_residual=residual,
           omitted_log_bound=omitted,status=['converged' if r<2e-11 else 'stationarity_under_3e-8' for r in residual])
    return X,f,history

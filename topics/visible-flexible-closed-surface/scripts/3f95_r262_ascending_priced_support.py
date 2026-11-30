"""Exchange active signed Gram rows for one actual compact crown displacement."""
import numpy as np
from scipy.optimize import linprog


def signed_rows(raw,jac):
    e,f,g=raw.T
    half=(e+g)/2
    delta=(e-g)/2
    radius=np.hypot(delta,f)
    theta=.5*np.arctan2(f,delta)
    rows=[]
    values=[]
    for sign in (-1.,1.):
        angle=theta+(np.pi/2 if sign<0 else 0.)
        co,si=np.cos(angle),np.sin(angle)
        weights=sign*np.column_stack((co*co,2*co*si,si*si))
        rows.append(np.einsum("ij,ijn->in",weights,jac,optimize=True))
        values.append(sign*half+radius)
    return np.concatenate(rows),np.concatenate(values)


def exchange(A,values,peak,cut=None,slack=None,batch=32,rounds=8):
    """Minimize marked linearized support by adding violated rows.

    Every candidate is scored on every supplied signed eigenvector row. A
    stopped exchange may yield a direction without proving the restricted
    optimum. Geometry and the nonlinear four- or eight-grid objective are
    independently reevaluated by the physical step consumer.
    """
    if not (peak>0 and A.ndim==2 and A.shape[0]==len(values) and batch>0 and rounds>0):
        raise ValueError("Invalid signed-physical linearization")
    count=A.shape[1]
    col=.012/np.maximum(1.,np.linalg.norm(A,axis=0)/np.sqrt(len(A)))
    current=values/peak
    design=A*(col/peak)
    all_rows=np.arange(len(current))
    order=np.argsort(-current,kind="stable")
    # Use levels across the whole initial ordering as well as all top rows.
    starter=np.r_[order[:batch],order[np.linspace(0,len(order)-1,min(batch,len(order)),dtype=int)]]
    kept=np.unique(starter)
    best=None
    best_peak=float(np.max(current))
    report=[]
    for iteration in range(rounds):
        lhs=np.column_stack((design[kept],-np.ones(len(kept))))
        rhs=-current[kept]
        if cut is not None and len(cut):
            lhs=np.r_[lhs,np.c_[cut*col,np.zeros(len(cut))]]
            rhs=np.r_[rhs,slack]
        problem=linprog(np.r_[np.zeros(count),1.],A_ub=lhs,b_ub=rhs,
                        bounds=[(-1.,1.)]*count+[(0.,1.000001)],method="highs",
                        options={"time_limit":25.})
        if not problem.success or problem.x is None:
            report.append(dict(round=iteration+1,rows=len(kept),status=int(problem.status)))
            break
        z=problem.x[:-1]
        level=float(problem.x[-1])
        score=current+design@z
        full_peak=float(np.max(score))
        report.append(dict(round=iteration+1,rows=len(kept),restricted=level,full_linear=full_peak))
        if full_peak<best_peak:
            best=col*z
            best_peak=full_peak
        if full_peak<=level+1.e-8:break
        missing=all_rows[~np.isin(all_rows,kept)]
        violated=missing[score[missing]>level+1.e-8]
        if not len(violated):break
        add=violated[np.argsort(-score[violated],kind="stable")[:batch]]
        kept=np.union1d(kept,add)
    return best,report


def physical(curvature,models,jets,obs,raw,jac):
    peak=max(q["gram"] for q in obs)
    A,v=signed_rows(raw,jac)
    groups=[curvature.loads(m,j) for m,j in zip(models,jets,strict=True)]
    cuts=np.concatenate([c for c,_,_ in groups])
    kvals=np.concatenate([k for _,k,_ in groups])
    slack=np.maximum(0.,curvature.RESERVE-kvals)
    return exchange(A,v,peak,cuts,slack)


def fixture():
    raw=np.array([[.07,.015,.01],[-.02,.04,.03],[.01,-.025,-.06],[.05,.002,-.04]])
    jac=np.array([[[.1,.2],[-.06,.04],[.01,.13]],
                  [[.2,-.18],[.1,.06],[-.24,.2]],[[-.12,-.14],[.02,-.08],[.17,.11]],
                  [[.2,.09],[-.14,.1],[.3,-.4]]])
    A,v=signed_rows(raw,jac)
    eps=1e-6
    for j in range(2):
        _,vp=signed_rows(raw+eps*jac[:,:,j],jac)
        _,vm=signed_rows(raw-eps*jac[:,:,j],jac)
        if np.max(np.abs((vp-vm)/(2*eps)-A[:,j]))>1e-9:
            raise ArithmeticError("A signed principal-support derivative has the wrong orientation")
    # At this fixture's small displacement scale the restricted row exchange
    # converges to the actual full linear program.
    d,rows=exchange(A,v,float(np.max(v)),batch=1,rounds=12)
    record=rows[-1]
    if d is None or np.max(v+A@d)>=np.max(v) or record["full_linear"]>record["restricted"]+2e-8:
        raise ArithmeticError("The restricted physical rows failed their independent full-row test")
    peak=float(np.max(v))
    sc=.012/np.maximum(1.,np.linalg.norm(A,axis=0)/np.sqrt(len(A)))
    full=linprog([0.,0.,1.],A_ub=np.c_[A*sc/peak,-np.ones(len(A))],b_ub=-v/peak,
                 bounds=[(-1.,1.),(-1.,1.),(0.,1.000001)],method="highs")
    if not full.success or abs(float(full.fun)-record["full_linear"])>2.e-8:
        raise ArithmeticError("The restricted fixture missed the independent all-row LP")
    return dict(rounds=rows,all_row_objective=float(full.fun),verified_signed_rows=len(v))


if __name__=="__main__":
    import json
    print(json.dumps(fixture(),allow_nan=False))

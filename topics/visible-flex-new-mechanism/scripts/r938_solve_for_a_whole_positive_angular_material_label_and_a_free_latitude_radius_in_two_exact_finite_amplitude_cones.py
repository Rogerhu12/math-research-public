"""Exact finite-amplitude material-angle and reciprocal-radius inequalities on a fixed physical foliation."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack


def frame(W, radial):
    """Return |dw|, <du,dw>/|dw| and du(*dw)/|dw| in the original position chart."""
    T, U = W[1:3]
    E = np.sum(T*T, axis=1)
    F = np.sum(T*U, axis=1)
    G = np.sum(U*U, axis=1)
    determinant = np.sum(np.cross(T,U)**2, axis=1)
    wx, wu = radial[1:3]
    if np.min(determinant) <= 0 or np.min(wx) <= 0:
        raise ValueError("The proposed latitude and the physical chart must both be regular")
    b = np.sqrt((G*wx**2-2*F*wx*wu+E*wu**2)/determinant)
    return b, (E*wu-F*wx)/(determinant*b), wx/(np.sqrt(determinant)*b)


def assemble(W, radial, angle, clock, angular_basis, scale_basis, batch=384):
    """Evaluate the actual covectors for theta=angle+angular_basis(w,angle) and 1/P=(1+B c)/P0."""
    b, a, h = frame(W,radial)
    w = radial[0]
    p, lapse, _, _ = clock.first(w)
    ntheta = angular_basis.count[1]
    scale = csr_matrix(scale_basis(w))
    nr = scale.shape[1]
    X, Y = [], []
    for start in range(0,len(w),batch):
        i = slice(start,min(len(w),start+batch))
        basis = angular_basis.design(w[i],angle[i],1)
        X.append(csr_matrix(p[i,None]*(b[i,None]*basis[1]+a[i,None]*basis[2])))
        Y.append(csr_matrix((p[i]*h[i])[:,None]*basis[2]))
    zero_radius = csr_matrix((len(w),nr))
    zero_angle = csr_matrix((len(w),ntheta))
    return dict(s2=(lapse*b)**2, x0=p*a, y0=p*h,
                X=hstack((vstack(X),zero_radius),format="csr"),
                Y=hstack((vstack(Y),zero_radius),format="csr"),
                D=hstack((zero_angle,scale),format="csr"))


def join(layouts):
    return {k:(np.concatenate([v[k] for v in layouts]) if k in ("s2","x0","y0")
               else vstack([v[k] for v in layouts],format="csr")) for k in layouts[0]}


def read(form,c):
    d = 1+form["D"]@c
    X = form["x0"]+form["X"]@c
    Y = form["y0"]+form["Y"]@c
    if d.min() <= 0 or Y.min() <= 0:
        return dict(orientation=False,min_radius_factor=float(d.min()),minimum_angle_component=float(Y.min()))
    s2 = form["s2"]
    xx, yy = X/d, Y/d
    trace = s2+xx**2+yy**2
    gap = np.hypot(s2-xx**2-yy**2,2*np.sqrt(s2)*xx)
    larger = (trace+gap)/2
    low = 1/larger
    high = larger/(s2*yy**2)
    error = np.maximum(high-1,1-low)
    return dict(orientation=True,lo=float(low.min()),hi=float(high.max()),gram=float(error.max()),
                worst=int(error.argmax()),min_radius_factor=float(d.min()),max_radius_factor=float(d.max()),
                lapse_obstruction=float(abs(1/s2-1).max()))


def radial_curvature(clock, x, B, B1, B2, ntheta, lower, upper, tangent=0.):
    """The exact lower cone and an affine sufficient upper bound on target curvature."""
    P, lapse, dP, dL = clock.first(x)
    K = clock.curvature(x)
    pre = csr_matrix((len(x),ntheta))
    D = hstack((pre,csr_matrix(B)),format="csr")
    D1 = hstack((pre,csr_matrix(B1)),format="csr")
    A = hstack((pre,csr_matrix(B2+(2*dP-dL)[:,None]*B1)),format="csr")
    lo = (K-lower)*lapse**2
    hi = (upper-K)*lapse**2
    t = np.broadcast_to(tangent,len(x))
    top = A + D.multiply(lo[:,None])
    upper_matrix = A-D1.multiply((4*t)[:,None])+D.multiply((2*t*t-hi)[:,None])
    return dict(D=D,D1=D1,top=top.tocsr(),lo=lo,upper=upper_matrix.tocsr(),upper_rhs=hi-2*t*t,
                lapse=lapse,K=K,A=A)


def curvature_read(g,c):
    d = 1+g["D"]@c
    first = g["D1"]@c
    K = g["K"]+((g["A"]@c)/d-2*(first/d)**2)/g["lapse"]**2
    return float(K.min()),float(K.max())


def _weighted(M,indices,factors):
    return M[indices].multiply(np.asarray(factors)[:,None]).tocsr()


def _worst(values,count):
    if len(values) <= count:
        return np.arange(len(values))
    return np.argpartition(values,-count)[-count:]


def cone_cuts(form,c,eps,count):
    s2 = form["s2"]
    m,M = 1/(1+eps),1/(1-eps)
    if min((s2-m).min(),(M-s2).min()) < -2e-14:
        return None
    a = np.sqrt(np.maximum(M-s2,0))
    b = np.sqrt(np.maximum(s2-m,0))
    d = 1+form["D"]@c
    X,Y = form["X"],form["Y"]
    x,y = form["x0"]+X@c,form["y0"]+Y@c
    hi = np.hypot(x,a*y/np.sqrt(M))
    lo = np.hypot(np.sqrt(m)*b*d,np.sqrt(m)*x)
    residuals = (hi-a*d,lo-b*y,np.sqrt(m)*d-y,y-np.sqrt(M)*d)
    matrices, rhs = [], []
    for k,r in enumerate(residuals):
        i = _worst(r,count)
        if k == 0:
            n = np.maximum(hi[i],1e-30)
            nx,ny = x[i]/n,a[i]**2*y[i]/(M*n)
            A = _weighted(X,i,nx)+_weighted(Y,i,ny)-_weighted(form["D"],i,a[i])
        elif k == 1:
            n = np.maximum(lo[i],1e-30)
            nd,nx = m*b[i]**2*d[i]/n,m*x[i]/n
            A = _weighted(form["D"],i,nd)+_weighted(X,i,nx)-_weighted(Y,i,b[i])
        elif k == 2:
            A = np.sqrt(m)*form["D"][i]-Y[i]
        else:
            A = Y[i]-np.sqrt(M)*form["D"][i]
        matrices.append(A)
        rhs.append(A@c-r[i])
    return vstack(matrices,format="csr"),np.concatenate(rhs),max(float(r.max()) for r in residuals)


def curvature_cuts(g,c,count):
    d = 1+g["D"]@c
    top = g["lo"]+g["top"]@c
    off = np.sqrt(2)*(g["D1"]@c)
    A = np.zeros((len(d),2,2))
    A[:,0,0],A[:,1,1],A[:,0,1],A[:,1,0] = top,d,off,off
    val,vec = np.linalg.eigh(A)
    i = _worst(-val[:,0],count)
    a,b = vec[i,0,0],vec[i,1,0]
    cut = -_weighted(g["top"],i,a*a)-_weighted(g["D"],i,b*b)-_weighted(g["D1"],i,2*np.sqrt(2)*a*b)
    j = _worst(g["upper"]@c-g["upper_rhs"],count)
    return (vstack((cut,g["upper"][j]),format="csr"),np.r_[g["lo"][i]*a*a+b*b,g["upper_rhs"][j]],
            max(float(-val[:,0].min()),float((g["upper"]@c-g["upper_rhs"]).max())))


def fit(form,epsilon,bounds,equality=None,curvature=None,start=None,rounds=20,cuts=45,tol=2e-8):
    """Exchange valid support planes of the true sampled cones. A positive residual is a finite diagnostic."""
    n = form["X"].shape[1]
    c = np.zeros(n) if start is None else np.array(start,copy=True)
    radial = abs(1/form["s2"]-1).max()
    if radial > epsilon+2e-13:
        return c,dict(status="fixed_radial_lapse",lapse_obstruction=float(radial),history=[])
    size = np.array(bounds,dtype=float)
    if len(size)!=n or np.any(size<=0):
        raise ValueError("Every finite coefficient needs a positive search scale")
    eq = None if equality is None else csr_matrix(np.r_[equality,0.,0.][None])
    I = eye(n,format="csr")
    zero = csr_matrix((n,1))
    base = vstack((hstack((I,zero,csr_matrix(-size[:,None]))),
                   hstack((-I,zero,csr_matrix(-size[:,None])))),format="csr")
    matrices,rhs = [base],[np.zeros(2*n)]
    history=[]
    best = np.array(c,copy=True)
    best_score = np.inf
    for j in range(rounds+1):
        groups = [cone_cuts(form,c,epsilon,cuts)]
        if groups[0] is None:
            return best,dict(status="fixed_radial_lapse",lapse_obstruction=float(radial),history=history)
        if curvature is not None:
            groups.append(curvature_cuts(curvature,c,cuts))
        err=max(g[2] for g in groups)
        stats=read(form,c)
        score=err
        history.append(dict(exchange=j,cone_residual=err,actual=stats))
        if score<best_score:
            best_score=score
            best=np.array(c,copy=True)
        if err<=tol and stats["orientation"] and stats["gram"]<=epsilon+tol:
            return c,dict(status="sampled_feasible",lapse_obstruction=float(radial),history=history)
        if j==rounds:break
        for A,b,v in groups:
            matrices.append(hstack((A,-np.ones((len(b),1)),csr_matrix((len(b),1))),format="csr"))
            rhs.append(b)
        sol=linprog(np.r_[np.zeros(n),1.,1e-7],A_ub=vstack(matrices,format="csr"),
                    b_ub=np.concatenate(rhs),A_eq=eq,b_eq=None if eq is None else [0.],
                    bounds=[(-t,t) for t in size]+[(0,None),(0,1)],method="highs")
        if not sol.success:
            history[-1]["lp_message"]=sol.message
            break
        history[-1]["linearized_slack"]=float(sol.x[-2])
        c=sol.x[:n]
        if sol.x[-2]>max(tol,1e-7) and j>0:
            history[-1]["positive_relaxation_slack"]=float(sol.x[-2])
            break
    return best,dict(status="sampled_cone_target_unreached",lapse_obstruction=float(radial),history=history)

"""Active signed eigenvalue rows and second-order costs for actual marked Cartesian fields."""
import numpy as np
from run138_continuous_ray import section
from run140_registered_pair_response import symmetric


def select(D, q, old, limit, band=5e-7):
    """Independently count *all* signed near-active observations before restricting the solve."""
    collections = []
    summaries = []
    per_group = max(1, limit // (6 * (len(D.bounds)-1)))
    eps = np.finfo(float).eps
    for group, (lo, hi) in enumerate(zip(D.bounds[:-1], D.bounds[1:])):
        cap = old[0] if group == 0 else max(old)
        part = q[lo:hi]
        center = .5 * (part[:, 0] + part[:, 2])
        radius = np.hypot(.5*(part[:, 0]-part[:, 2]), part[:, 1])
        for sign in (1, -1):
            wall = (sign*center + radius)/cap
            eligible = np.flatnonzero(wall >= 1.-band)
            best = int(np.argmax(wall))
            exact = int(np.count_nonzero(wall >= 1.-64*eps))
            selected = set()
            if len(eligible):
                selected.add(best)
                for strip in np.array_split(eligible, min(len(eligible), per_group)):
                    selected.add(int(strip[np.argmax(wall[strip])]))
            for k in sorted(selected):
                i = int(lo) + k
                gap = 2*float(radius[k])
                repeated = gap <= 64*eps*max(cap, float(np.max(np.abs(part[k]))))
                c, s = section(part[k], sign)
                collections.append(dict(i=i, group=group, sign=sign, cap=float(cap),
                    wall=float(wall[k]), gap=gap, repeated=repeated,
                    angle=(float(c), float(s)), address=[float(D.t[i]), float(D.u[i])]))
            i = int(lo) + best
            summaries.append(dict(group=group, sign=sign, count=len(wall), computed_peak=float(wall[best]),
                peak_index=i, material_address=[float(D.t[i]), float(D.u[i])],
                roundoff_active_count=exact, near_active_count=len(eligible), retained=len(selected)))
    return collections, summaries


def gradient(D, w, angle, columns):
    i = w["i"]
    c, s = angle
    A = c*D.V[i]+s*D.U[i]
    J = D.J[i]
    basis = [D.F.desc[int(j)] for j in columns]
    ph = D.ph[i:i+1]
    radial = D.F.br.angular(basis, ph, 0)[0].T @ A
    angular = D.F.br.angular(basis, ph, 1)[0].T @ A
    rows = np.zeros((D.F.W.shape[0],len(columns)))
    rows[D.lo[i]:D.lo[i]+6] = (2*w["sign"]/w["cap"])*(
        (c*J[0]+s*J[2])*D.dr[i,:,None]*radial
        +(c*J[1]+s*J[3])*D.r[i,:,None]*angular)
    return rows


def equalities(D, walls, columns):
    # At a repeated wall this conservative seed subspace kills the full first matrix.
    # The later true second-order separator accepts negative first eigenspaces directly.
    rows = []
    for w in walls:
        angles = [(1.,0.),(0.,1.),(2**-.5,2**-.5)] if w["repeated"] else [w["angle"]]
        rows.extend(gradient(D,w,a,columns) for a in angles)
    return rows


def forms(D, p, w, ix):
    dv, du = D.delta(p, ix)
    ev, eu = D.delta(w, ix)
    def linear(dr,dt):
        return np.stack((2*np.einsum("ij,ij->i",D.V[ix],dr),
            np.einsum("ij,ij->i",D.V[ix],dt)+np.einsum("ij,ij->i",D.U[ix],dr),
            2*np.einsum("ij,ij->i",D.U[ix],dt)),axis=1)
    return linear(dv,du), linear(ev,eu), np.stack((np.sum(dv*dv,axis=1),
        np.sum(dv*du,axis=1),np.sum(du*du,axis=1)),axis=1)


def matrix(v):
    return np.array([[v[0],v[1]],[v[1],v[2]]])


def separate_second(D, walls, columns, Jp, Jw, Hp):
    """True simple-branch rotation cost, or the critical eigenspace at a multiple root."""
    separated = []
    diagnostics = []
    eps = np.finfo(float).eps
    for k, wall in enumerate(walls):
        sg, cap = wall["sign"], wall["cap"]
        first = sg*matrix(Jp[k])/cap
        raw = sg*matrix(Hp[k])/cap
        second = raw + sg*matrix(Jw[k])/cap
        mixing = 0.
        if wall["repeated"]:
            values, U = np.linalg.eigh(first)
            slope = float(values[-1])
            tol = 1024*eps*max(1., float(np.max(np.abs(first))))
            if slope < -tol:
                diagnostics.append([wall["i"],sg,slope,None,"strict_first_order",0])
                continue
            # Positive first derivatives cannot be repaired by the acceleration at small positive time.
            # Record them explicitly while still separating the largest first eigenspace.
            keep = values >= slope-tol
            E = U[:,keep]
            vals, V = np.linalg.eigh(symmetric(E.T@second@E))
            angle = E@V[:,-1]
            dimension = int(keep.sum())
            state = "positive_first_order" if slope > tol else "critical_compression"
        else:
            angle = np.array(wall["angle"])
            perp = np.array([-angle[1],angle[0]])
            slope = float(angle@first@angle)
            tol = 1024*eps*max(1., float(np.max(np.abs(first))))
            if slope < -tol:
                diagnostics.append([wall["i"],sg,slope,None,"strict_first_order",1])
                continue
            mixing = float((perp@matrix(Jp[k])@angle)**2/(wall["gap"]*cap))
            dimension = 1
            state = "positive_first_order" if slope > tol else "simple"
        offset = float(angle@raw@angle)+mixing
        coefficient = float(angle@second@angle)+mixing
        row = gradient(D,wall,angle,columns)
        separated.append((coefficient,wall["i"],sg,angle,offset,row))
        diagnostics.append([wall["i"],sg,slope,coefficient,state,dimension])
    return separated, diagnostics


def acceleration(D, walls, columns, p, riesz, backend, cfg):
    blank = np.zeros_like(p)
    if not walls:
        return None, {"reason":"no retained signed walls"}
    ix = np.array([w["i"] for w in walls])
    Jp, J0, Hp = forms(D,p,blank,ix)
    W = blank
    directions = {}
    measurements = []
    best = None
    for cycle in range(cfg.exchange_rounds + 1):
        Jw = J0 if cycle==0 else forms(D,p,W,ix)[1]
        cuts, reads = separate_second(D,walls,columns,Jp,Jw,Hp)
        if not cuts:
            return None, {"reason":"every retained first derivative is strictly negative","rows":reads}
        assessed = max(x[0] for x in cuts)
        measurements.append([cycle,assessed,len(cuts)])
        if best is None or assessed < best[0]:
            best = (assessed, W.copy(), reads)
        if cycle == cfg.exchange_rounds or cfg.exhausted():
            break
        for value,i,sg,angle,bias,row in sorted(cuts,key=lambda x:-x[0]):
            key = (i,sg,tuple(float(z).hex() for z in np.outer(angle,angle).ravel()))
            if key not in directions and len(directions)<cfg.active:
                directions[key]=(row,bias)
        if not directions:
            break
        gradients = np.array([x[0] for x in directions.values()])
        intercept = np.array([x[1] for x in directions.values()])
        reps = riesz.inverse_rows(gradients).reshape(len(gradients),-1)
        K = symmetric(gradients.reshape(len(gradients),-1)@reps.T)
        diag = np.diag(K)
        positive = diag[diag>0.]
        if not len(positive):
            break
        scale = float(np.median(positive))
        strength = cfg.prox_strength[cycle%len(cfg.prox_strength)]*max(
            np.max(np.abs(intercept)), np.finfo(float).eps) * (1+cycle)
        lam, _ = backend.kernel.pairwise_simplex(K/scale,intercept,strength,max_iterations=18000)
        W = np.zeros_like(p)
        W[:,columns] = -(strength/scale)*(lam@reps).reshape(gradients.shape[1:])
    return (best[1] if np.any(best[1]) else None), {
        "observed_quadratic_upper":best[0],"rows":best[2],"exchanges":measurements,
        "row_columns":["true_index","signed_wall","first","second","branch","critical_dimension"],
        "qualification":"floating actual marked subset; all original grids are reread on the resulting path"}


def lower_kernel_upper_descent(D, walls, columns, p, riesz, kernel):
    upper = [w for w in walls if w["sign"]==1]
    if not upper:
        return p, {"observed_upper":0}
    lower = equalities(D,[w for w in walls if w["sign"]<0],columns)
    # Three fixed directions do not suffice to prove strict negativity at a repeated upper.
    # The exact largest eigenvalue of its first matrix is read below after every update.
    upper_inputs = equalities(D,upper,columns)
    A = np.array(upper_inputs)
    base = A.reshape(len(A),-1)
    reps = riesz.inverse_rows(A).reshape(len(A),-1)
    if lower:
        L = np.asarray(lower).reshape(len(lower),-1)
        LR = riesz.inverse_rows(np.asarray(lower)).reshape(len(lower),-1)
        cov = symmetric(L@LR.T)
        correction = np.linalg.pinv(cov,hermitian=True)@(L@reps.T)
        reps = reps-correction.T@LR
    K = symmetric(base@reps.T)
    scale = float(np.max(np.abs(K),initial=0.))
    if not scale:
        return None,{"reason":"upper descent kernel is zero"}
    lam,_ = kernel.pairwise_simplex(K/scale,np.zeros(len(K)),1.,max_iterations=18000)
    h = np.zeros_like(p)
    h[:,columns] = -(lam@reps).reshape(A.shape[1:])/scale
    ix = np.array([w["i"] for w in upper])
    jp,jh,_ = forms(D,p,h,ix)
    def slope(row,w):
        m = matrix(row)/w["cap"]
        v = np.array(w["angle"])
        return float(np.linalg.eigvalsh(m)[-1] if w["repeated"] else v@m@v)
    slopes = np.array([slope(v,w) for v,w in zip(jh,upper)])
    if np.max(slopes)>=0.:
        return None,{"observed_upper":len(upper),"maximum_auxiliary_upper_slope":float(max(slopes))}
    old = np.array([slope(v,w) for v,w in zip(jp,upper)])
    tau = max(0.,float(np.max(old/(-slopes)))) + 0.1*max(
        1e-12,float(np.max(np.abs(old)))/float(np.max(-slopes)))
    fixed = p + tau*h
    new = [slope(a+tau*b,w) for a,b,w in zip(jp,jh,upper)]
    return (fixed if max(new)<0 else None),{"observed_upper":len(upper),"tau":tau,
        "maximum_final_upper_slope":max(new),"maximum_auxiliary_upper_slope":float(max(slopes))}

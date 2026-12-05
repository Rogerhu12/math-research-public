"""Exact first variation of the finite primal/dual boundary obstruction and its small QP.
The boundary forms use actual continuous metric quadrature. No directed
continuum exclusion is asserted by these floating-point subproblems.
"""
import itertools
import numpy as np

def boundary_obstruction_stress(form,i,j):
    U,L=form.upper,form.lower
    di=float(U[i,i]-L[i,i]);dj=float(U[j,j]-L[j,j])
    if min(di,dj,U[i,i],U[j,j])<=0:raise ArithmeticError('Positive primal/dual diagonal gaps are required')
    total=float(U[i,j]+L[i,j]);den=float(np.sqrt(U[i,i]*U[j,j]))
    value=(abs(total)-np.sqrt(di*dj))/(2*den)
    if value<=0:raise ArithmeticError('The selected active boundary obstruction is not positive')
    ui=form.boundary_stress('upper',i,i);uj=form.boundary_stress('upper',j,j)
    li=form.boundary_stress('lower',i,i);lj=form.boundary_stress('lower',j,j)
    cross=form.boundary_stress('upper',i,j)+form.boundary_stress('lower',i,j)
    stress=np.sign(total)*cross/(2*den)
    stress-=(np.sqrt(dj/di)*(ui-li)+np.sqrt(di/dj)*(uj-lj))/(4*den)
    stress-=value*.5*(ui/U[i,i]+uj/U[j,j])
    return value,stress

def active_quadratic_step(H,g,C,b,tolerance=5e-10):
    """Enumerate the active sets of a strictly convex QP with at most eight rows."""
    H=(np.asarray(H)+np.asarray(H).T)/2;g=np.asarray(g);C=np.asarray(C);b=np.asarray(b)
    m=len(b)
    if m>8:raise ValueError('This exact small active-set enumeration expects at most eight linear rows')
    z0=np.linalg.solve(H,-g);R=np.linalg.solve(H,C.T);P=C@R
    best=None;inspected=0
    for mask in range(1<<m):
        active=np.flatnonzero([(mask>>i)&1 for i in range(m)]);inspected+=1
        if len(active):
            rhs=C[active]@z0-b[active];A=P[np.ix_(active,active)]
            mu=np.linalg.lstsq(A,rhs,rcond=1e-12)[0]
            if np.min(mu)<-tolerance:continue
            if np.max(abs(A@mu-rhs))>tolerance*max(1.,float(np.max(abs(rhs)))):continue
            z=z0-R[:,active]@mu
        else:mu=np.empty(0);z=z0
        violation=C@z-b
        if np.max(violation,initial=0.)>tolerance*max(1.,float(np.max(abs(b),initial=0.))):continue
        cost=float(.5*z@(H@z)+g@z)
        if best is None or cost<best[0]:best=(cost,z.copy(),active.copy(),mu.copy(),violation.copy())
    if best is None:raise ArithmeticError('The new finite normal directions cannot satisfy the requested linear boundary decrease')
    cost,z,active,mu,violation=best
    full=np.zeros(m);full[active]=mu
    stationarity=H@z+g+C.T@full
    return z,dict(active_rows=active.tolist(),multipliers=full.tolist(),enumerated_sets=inspected,
        linear_residual=(C@z).tolist(),requested_upper=b.tolist(),maximum_inequality_violation=float(np.max(violation,initial=0.)),
        stationarity_norm=float(np.linalg.norm(stationarity)),quadratic_value=cost,
        constrained_linear_step_is_not_a_finite_shape_or_continuum_certificate=True)

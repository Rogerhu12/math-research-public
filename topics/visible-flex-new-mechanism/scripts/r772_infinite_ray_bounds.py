"""Uniform B,D,B_r,D_r of the actual R734 rays all the way to either R764 cap.

Every old finite transfer comes from the original journal. The new scientific
units are whole-cell domination of partial fields and the remaining infinite
eigencone. Bounds are for physical f(cell zero outer edge)=1.
"""
from r726_closed_spinor_fourier import public
from r734_true_dyadic_tail import (
    I, D, B, L0, ONE, HALF, MID, monotone_trans, integral_power, matrix_norm
)
from r772_paid_true_ray import RATIOS, into_interval, matvec, values


ZERO = I(0)
NAMES = ('B','D','B_r','D_r')


def max_i(a,b):
    return I(max(a.hi,b.hi))


def envelope(length, side, mode, f_coord, z_coord):
    """Supremum for the *whole* true cell, including the thin moving layers."""
    rho = into_interval(RATIOS[side])
    k = mode**2
    largest = max_i(length,L0)
    minr, maxr = B-largest, B+largest
    f = (maxr/B)**k*f_coord
    ycoef = (B/minr)**k*z_coord/32
    # y<=ycoef L^4; W>=(L/2)^5/32. |d(log W)/dr_m| follows
    # from disjoint change strata and max S'=15/8 <2.
    wm = 8*largest**3
    m = 1+wm**2
    inverse_w = 1024/length**5
    yw = 1024*ycoef/length
    lograte = 10/length+2*B*monotone_trans(1024/length**2,'ln')/length**2
    wp_over_w = lograte/rho
    fr = (k*f/minr+yw)/rho
    frr = lograte*yw/(rho**2)
    u = maxr*ycoef*largest**4/(k-1)
    ur = wm*fr
    r = rho*minr
    b = (1+m)*fr*inverse_w/mode
    br = ((1+m)*(frr+fr*wp_over_w)*inverse_w+wm*wp_over_w*fr)/mode
    d = mode*f*inverse_w/r+(I(mode)-ONE/mode)*u/r
    dr = mode*(fr+f/r+f*wp_over_w)*inverse_w/r+(I(mode)-ONE/mode)*(ur+u/r)/r
    return b,d,br,dr


def finite_cell(ray,n):
    public()
    depth = ray.lines[n]['depth']
    state = ray.normalized_state(n)
    maxima = [I(state[0].norm()),I(state[1].norm())]
    used = 0

    def visit(part,lev,ix,state):
        nonlocal used
        key = ray.key(n)+f'_p{part}_h{lev}_i{ix}'
        raw = ray.paid(key)
        if raw is None:
            state = visit(part,lev+1,2*ix+1,state)
            return visit(part,lev+1,2*ix,state)
        m = values(raw)
        used += 1
        # Each old Peano leaf stored +- the uniform higher-order remainder.
        # Its first-order nonnegative moment grows with the subinterval.
        # Thus each absolute row bounds every partial of this same leaf.
        abs_m = tuple(I(v.norm()) for v in m)
        interior = matvec(abs_m,tuple(I(v.norm()) for v in state))
        for i in range(2):
            maxima[i] = max_i(maxima[i],interior[i])
        return matvec(m,state)

    for part in range(6,-1,-1):
        for ix in range(2**depth-1,-1,-1):
            state = visit(part,depth,ix,state)
            # The old accepted-depth prefix is available and can shrink the
            # dependency width from sequential interval-vector multiplication.
            old = ray.key(n)+f'_depth{depth}_p{part}_i{ix}_outward_prefix'
            exact = matvec(values(ray.paid(old)),ray.normalized_state(n))
            state = tuple(I(max(v.lo,w.lo),min(v.hi,w.hi)) for v,w in zip(state,exact))
    bounds = envelope(L0/(2**n),ray.side,ray.mode,*maxima)
    return dict(cell=n,source_peano_leaves=used,coordinate_hulls=[str(v.hi) for v in maxima],
                field_hulls={k:str(v.hi) for k,v in zip(NAMES,bounds)})


def infinite_cone(ray):
    public()
    j = ray.mode
    k = j*j
    cone = ray.cone
    n0 = ray.nstar
    stable = I(*cone['lam_stable'])
    ls = I(stable.norm())
    e = I(I(*cone['eigenbasis_error']).norm())
    b0 = I(256*k*(k-1))/B**2
    a = integral_power(HALF,MID,-5)
    b = b0*integral_power(MID,ONE,3)
    basis = (a/(stable-1+a*b),ONE,ONE,(16-stable)/a)
    det = basis[0]*basis[3]-basis[1]*basis[2]
    inv = tuple(v/det for v in (basis[3],-basis[1],-basis[2],basis[0]))
    start = ray.normalized_state(n0)
    component = I(matvec(inv,start)[0].norm())
    # In the true stable cone |unstable coordinate| <= |stable coordinate|.
    # K^2 C delta<.1 at n0 and decreases further. The integral estimate
    # for EVERY partial transfer is K exp(K^2 C delta)<2K.
    factor = 2*(1+a)*(1+b)*I(matrix_norm(basis))
    bounds = [ZERO]*4
    gamma = ONE/1024
    n = n0
    while True:
        cord = component*factor
        current = envelope(L0/(2**n),ray.side,j,cord,cord)
        bounds = [max_i(x,y) for x,y in zip(bounds,current)]
        contraction = ls+2*e
        if contraction.hi <= gamma.lo:
            break
        if n-n0 >= 32:
            raise ArithmeticError('The original stable rate did not establish the required true remainder.')
        component *= contraction
        # e_n bounds cond(P)16K u_n/(1-u_n), u_{n+1}=u_n/2.
        e /= 2
        n += 1
    # Each positive monomial in envelope is <= const * coord * L^-k,
    # k<=8, times at most one log(1024/L^2). The next log is <2 old.
    # Uniform contraction 1/1024 therefore bounds every deeper cell as well.
    return dict(first_cone_cell=n0,first_fast_cell=n,gamma=str(gamma.hi),
                actual_gamma_upper=str(contraction.hi),
                field_hulls={k:str(v.hi) for k,v in zip(NAMES,bounds)})


def whole_tail(ray,first,once):
    public()
    if not 0 <= first <= ray.nstar:
        raise ValueError('A verified positive dyadic cell boundary is required.')
    entries = []
    for n in range(first,ray.nstar):
        entries.append(once(ray.key(n)+'_new_all_partial_field_upper_v1',
                            lambda n=n:finite_cell(ray,n)))
    tail = once(ray.key(ray.nstar)+'_new_infinite_cone_upper_v1',lambda:infinite_cone(ray))
    hulls = {key:str(max(D(x['field_hulls'][key]) for x in entries+[tail])) for key in NAMES}
    return dict(side=ray.side,mode=ray.mode,first_positive_cell=first,
                finite_new_bound_units=len(entries),infinite=tail,field_hulls=hulls)

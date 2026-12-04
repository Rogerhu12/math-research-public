"""Actual paths on an elliptic sphere, and whole-surface lower bounds.

Upper paths join two straight projected deck segments to a sloped side path.
The comparison cylinder underestimates every physical path, on all deck shapes.
All final endpoints, arclengths, and the continuous entrance minimization use
ball arithmetic and integer bounds. Numerical arrays only choose witnesses.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.special import beta

SCALE = 10**8
A, C, RHO, ETA, MARK = 2.231, 1.225, .564, .0005, 1.003
B = math.sqrt(A*A-C*C)
SIDE = math.pi*RHO+ETA*beta(.25, .5)


def as_scaled_lower(x):
    return int((x*SCALE).lower().floor().unique_fmpz())


def true_parameters():
    a, c, rho, eta, mark = map(arb, ("2.231","1.225",".564",".0005","1.003"))
    b = (a*a-c*c).sqrt()
    wall = arb.pi()*rho+eta*arb.pi().sqrt()*arb(".25").gamma()/arb(".75").gamma()
    return a, b, c, rho, eta, mark, wall


def hard_points(M, sign):
    theta = 2*np.pi*np.arange(M)/M
    return np.vstack((np.column_stack((sign*C+MARK*np.cos(theta), MARK*np.sin(theta))),
                      [sign*C, 0]))


def certified_point(index, total, sign, par):
    _, _, c, _, _, mark, _ = par
    if index == total:
        return sign*c, arb(0)
    th = 2*arb.pi()*index/total
    return sign*c+mark*th.cos(), mark*th.sin()


def boundary_ball(index, n, par):
    a, b, *_ = par
    t = 2*arb.pi()*index/n
    return a*t.cos(), b*t.sin()


def distance(p, q):
    return ((p[0]-q[0])**2+(p[1]-q[1])**2).sqrt()


def polygon_distance(edge):
    prefix = np.r_[0, np.cumsum(edge)]
    forward = np.abs(prefix[:-1,None]-prefix[None,:-1])
    return np.minimum(forward, prefix[-1]-forward)


def graph_segments(start, finish, sign, height):
    """Straight projection, accurate preliminary integral on the actual graph."""
    direction = finish[None,:,:]-start[:,None,:]
    length = np.linalg.norm(direction, axis=2)
    if height == 0:
        return length
    result = np.zeros_like(length)
    nodes, weights = np.polynomial.legendre.leggauss(18)
    center = np.array([-sign*C, 0])
    for t, w in zip((nodes+1)/2, weights/2):
        point = start[:,None,:]+t*direction-center
        shape = np.maximum(1-np.sum(point**2,axis=2)/.85**2,0)
        rate = -8*height*shape**3*np.sum(point*direction,axis=2)/.85**2
        result += w*np.hypot(length, rate)
    return result


def bellman(head, leg, tail):
    part = np.stack([np.min(r[:,None]+leg,axis=0) for r in head])
    return np.stack([np.min(r[None,:]+tail,axis=1) for r in part])


def certify_lower(i0, i1, M, n, par):
    a, _, _, _, _, _, wall = par
    y = [boundary_ball(i,n,par) for i in range(n)]
    p = certified_point(i0,M,-1,par)
    q = certified_point(i1,M,+1,par)
    head = np.array([as_scaled_lower(distance(p,v)) for v in y], dtype=np.int64)
    tail = np.array([as_scaled_lower(distance(q,v)) for v in y], dtype=np.int64)
    edge = np.array([as_scaled_lower(distance(y[k],y[(k+1)%n])) for k in range(n)], dtype=np.int64)
    angular = polygon_distance(edge)
    wall_i = as_scaled_lower(wall)
    assert int(angular.max()) < 2*10**9 and 0 < wall_i < 3*10**8
    squares = angular**2+wall_i**2
    # A floating estimate of isqrt is used only after the integer comparison.
    roots = np.floor(np.sqrt(squares)).astype(np.int64)
    roots -= roots**2 > squares
    assert np.all(roots**2 <= squares)
    cost = int((head[:,None]+roots+tail[None,:]).min())
    # Each of the two continuous entry points moves at most pi*A/n.
    return arb(cost)/SCALE-4*a*arb.pi()/n


def segment_upper(p, q, sign, par, H, panels):
    _, _, c, *_ = par
    seg = distance(p,q)
    if H == 0 or seg == 0:
        return seg
    dx, dy = q[0]-p[0], q[1]-p[1]
    bump_c = -sign*c
    rad2 = arb(".85")**2
    hess = 8*H/rad2
    total = arb(0)
    for k in range(panels):
        t = arb(2*k+1)/(2*panels)
        x,y = p[0]+t*dx-bump_c, p[1]+t*dy
        u = arb.max(arb(0), 1-(x*x+y*y)/rad2)
        slope = abs(-8*H/rad2*u**3*(x*dx+y*dy))/seg
        total += (1+(slope+hess*seg/(2*panels))**2).sqrt()
    return seg*total/panels


def certify_side(j0, j1, n, par, panels):
    a,b,_,rho,eta,_,wall = par
    step = (j1-j0)%n
    if step > n/2:
        step -= n
    delta = 2*arb.pi()*step/n
    if step == 0:
        return wall
    arc = arb(0)
    # ds_E/d(beta)=g, dphi_normal/d(beta)=AB/g^2.
    # Bound g on each beta cell by its Lipschitz bound A.
    for k in range(panels):
        t = 2*arb.pi()*j0/n+delta*(2*k+1)/(2*panels)
        g = ((a*t.sin())**2+(b*t.cos())**2).sqrt()
        err = a*abs(delta)/(2*panels)
        gmin = arb.max(b,g-err)
        arc += g+err+(rho+2*eta)*a*b/gmin**2
    arc *= abs(delta)/panels
    # Parametrise the chosen outer-parallel arc at constant speed in tau.
    # Every wall parallel has length coefficient <= this outer parallel.
    return (wall**2+arc**2).sqrt()


def compare(n, M, lower_n, heights, out):
    ctx.prec=140
    par = true_parameters()
    be = 2*np.pi*np.arange(n)/n
    mid = be+np.pi/n
    edge = np.column_stack((A*np.cos(be), B*np.sin(be)))
    base_lens = np.linalg.norm(np.roll(edge,-1,axis=0)-edge,axis=1)
    ds = np.hypot(A*np.sin(mid),B*np.cos(mid))
    outer_lens = (ds+(RHO+2*ETA)*A*B/ds**2)*2*np.pi/n
    lower_leg = np.hypot(SIDE,polygon_distance(base_lens))
    upper_leg = np.hypot(SIDE,polygon_distance(outer_lens))
    top,bot = hard_points(M,-1),hard_points(M,1)
    lower = bellman(graph_segments(top,edge,-1,0),lower_leg,graph_segments(bot,edge,1,0))
    result=[]
    for shape, (ht,hb) in enumerate(heights):
        head=graph_segments(top,edge,-1,ht); tail=graph_segments(bot,edge,1,hb)
        upper=bellman(head,upper_leg,tail)
        rotate=np.r_[(np.arange(M)+M//2)%M,M]
        opposite=lower[np.ix_(rotate,rotate)]
        score=(opposite**2-upper**2)/(opposite**2+upper**2)
        # When one endpoint is a material pole any two phases are comparable.
        ring_cases=[("top_pole",(M,int(upper[M,:M].argmin())),(M,int(lower[M,:M].argmax()))),
                    ("bottom_pole",(int(upper[:M,M].argmin()),M),(int(lower[:M,M].argmax()),M))]
        z=tuple(map(int,np.unravel_index(score[:M,:M].argmax(),(M,M))))
        ring_cases.append(("simultaneous_halfturn",z,tuple(map(int,rotate[list(z)]))))
        witnesses=[]
        for kind, near, far in ring_cases:
            cost=head[near[0],:,None]+upper_leg+tail[near[1],None,:]
            j,k=map(int,np.unravel_index(cost.argmin(),cost.shape))
            p=certified_point(near[0],M,-1,par);q=certified_point(near[1],M,1,par)
            y=boundary_ball(j,n,par);v=boundary_ball(k,n,par)
            use=segment_upper(p,y,-1,par,arb(str(ht)),192)
            use+=certify_side(j,k,n,par,192)+segment_upper(q,v,1,par,arb(str(hb)),192)
            lo=certify_lower(*far,M,lower_n,par)
            eps=(lo**2-use**2)/(lo**2+use**2)
            witnesses.append(dict(kind=kind,near=near,far=far,wall_nodes=[j,k],lower=lo.str(24),
                                  upper=use.str(24),epsilon=eps.str(24),excludes_ppm=bool(eps>arb(".000001"))))
        np.savez_compressed(out/f"focal-elliptic-{n}-{M}-{shape}.npz",head=head,tail=tail,
                            lower=lower,upper=upper,halfturn_score=score,boundary=edge,
                            lower_leg=lower_leg,upper_leg=upper_leg,hard_top=top,hard_bottom=bot)
        result.append(dict(n=n,hard=M,continuous_lower_cells=lower_n,height=heights[shape],
                           witnesses=witnesses,feasible_pole_focal_upper=float(upper[M,M]),
                           calibration_pole_lower=float(2*A+(B/A)*SIDE)))
    return result


if __name__=="__main__":
    out=Path(sys.argv[1]); cfg=json.loads(Path(sys.argv[2]).read_text())
    rows=[]
    for grid in cfg["levels"]:
        finished=compare(*grid,cfg["heights"],out)
        rows.extend(finished)
        (out/"summary.json").write_text(json.dumps(rows,indent=2)+"\n")
        for row in finished:
            print("ELLIPTIC_FOCAL",json.dumps(row),flush=True)

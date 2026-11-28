"""The true horizontal second-order translation and physical axial height of each cap.

Uses the old signed beta only at CUT. The new moment is an integral with the
small, physical local height as a multiplier. No old signed beta schedule is run.
"""
from fractions import Fraction
from bisect import bisect_right
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,hull,sym
from r772_paid_true_ray import RATIOS,BASE_LENGTH,into_interval
from r776_signed_second_order_cells import material,true_leaves,signed_field
from r776_true_cut_from_infinity import eigendata,uniform_data
from r780_physical_cap_functionals import physical,endpoint
from r780_global_two_boundary_shape import beta0,other_low_positions,original_cap_beta


def quantities(s,r,w,pairs,x):
    rho=into_interval(RATIOS[s])
    # Integral of W from the actual cap, since W <= 8 x^3 throughout all mother cells.
    height=hull(ZERO,-s*2*rho*x**4)
    _,base,_=other_low_positions(r,w,pairs)
    return w,base+height*beta0(r,w,pairs)


def direct(rays,n,panels,once):
    s=rays[2].side;rho=into_interval(RATIOS[s]);l=BASE_LENGTH*Fraction(2)**(-n);L=into_interval(l)
    leaves={j:true_leaves(ray.paid,s,j,n,ray.lines[n]['depth']) for j,ray in rays.items() if j in (2,3)}
    anchors={j:signed_field(rays[j],n,z) for j,z in leaves.items()}
    edges={j:[q.left for q in z] for j,z in leaves.items()}
    knots=sorted({Fraction(1),*(x for z in edges.values() for x in z)})
    full=[ZERO,ZERO]
    for u,v in zip(knots,knots[1:]):
        states={j:row[bisect_right(edges[j],u)-1] for j,row in anchors.items()}
        for i in range(panels):
            a=u+(v-u)*i/panels;b=u+(v-u)*(i+1)/panels
            def step():
                t=hull(into_interval(a),into_interval(b));r,w,_=material(s,l,t)
                fs={j:physical(s,L,r,w,j,z) for j,z in states.items()};dr=-s*rho*L*into_interval(b-a)
                return [(dr*z).bounds() for z in quantities(s,r,w,fs,L*t)]
            val=once(f'r780_cap_means_{s}_{n}_{a}_{b}',step)
            full=[z+I(*x) for z,x in zip(full,val)]
    return [z.bounds() for z in full]


def majorant(rays,n):
    s=rays[2].side;rho=into_interval(RATIOS[s]);R=rho*B;L=L0/I(2)**n
    r=hull(rho*(B-L0),rho*(B+L0));w=I((L**5/1024).lo,(8*L**3).hi)
    pairs={}
    for j in (2,3):
        top,_=uniform_data(rays[j],n);k=j*j
        f=top*(I(r.hi)/R)**k
        fp=k*f/I(r.lo)+top*(R/I(r.lo))**k*32/(rho*L)
        pairs[j]=(sym(f.hi),sym(fp.hi))
    return [I(z.norm())*rho*L/2 for z in quantities(s,r,w,pairs,L)]


def cap_pose(rays,panels,depth,final,once):
    s=rays[2].side;gamma=ONE/1800
    N=max(rays[j].nstar for j in (2,3))
    while any(eigendata(rays[j],N)[2].hi>gamma.lo for j in (2,3)):N+=1
    def bound(n):
        row=once(f'r780_cap_zero_first_bound_{s}_{n}',lambda:[z.bounds() for z in majorant(rays,n)])
        return [I(*v) for v in row]
    top=bound(N)
    acc=[sym((top[0]*16/15).hi),sym((top[1]/(1-64*gamma**2)).hi)]
    for n in range(depth,N):
        acc=[u+sym(z.hi) for u,z in zip(acc,bound(n))]
    for n in range(depth-1,rays[2].first-1,-1):
        obs=once(f'r780_cap_zero_first_signed_{s}_{n}_{panels}',lambda n=n:direct(rays,n,panels,once))
        acc=[u+I(*v) for u,v in zip(acc,obs)]
    f=endpoint(rays,rays[2].first);beta=original_cap_beta(final,s)
    height=acc[0]
    U=acc[1]/(f[2][0]*f[3][0])-height*beta
    return dict(height=height.bounds(),horizontal_U=U.bounds(),
                actual_beta_from_cap=beta.bounds(),canonical_source='both original cut f=1')

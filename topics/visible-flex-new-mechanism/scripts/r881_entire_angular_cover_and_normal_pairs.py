"""All-angle, all nonlocal self-pairs, the hard disk, and the small exact reflected exterior."""
import json
from fractions import Fraction as Q
from functools import lru_cache
from r871_enneper_interval_equations import DEN,I,val,union
from r877_two_arc_and_long_negative_material import right_angle_kernel,cosine
from r881_exact_finite_fourier_middle_cauchy_circles import (
    raw,trig_box,canonical_hard_point,normal_residual,n2)
from r881_middle_circle_physical_tests import (
    TAU_MAX,CAP,ZTOP,upper,lower,pack,continuous_cell,diameter_cover)


def bounds_cell(node):
    q,i,n=node
    return q,Q(i,n),Q(i+1,n)


def halves(node):
    q,i,n=node
    return (q,2*i,2*n),(q,2*i+1,2*n)


def source_angle(node):
    q,a,b=bounds_cell(node)
    return q+a,q+b


def ring_margins(p,n,ring):
    r,z,nr,nz=ring;rp=n2(p[:2]).sqrt()
    margins=[]
    for sg in (-1,1):
        t=sg*TAU_MAX
        v=n2([p[0]+t*n[0],p[1]+t*n[1]]).sqrt()
        margins.append((v-r).sq()+(p[2]+t*n[2]-z).sq()-t*t)
        h=(r+t*nr)
        if h.lo* h.hi<=0:abs_h=union(0,max(-lower(h),upper(h)))
        else:abs_h=h if h.lo>0 else -h
        margins.append((rp-abs_h).sq()+(p[2]-z-t*nz).sq()-t*t)
    sep=(rp-r).sq()+(p[2]-z).sq()
    return sep.lo>0 and all(m.lo>0 for m in margins),margins


def reflected_rings(design,recorded):
    # Each original radial signed increment remains the genuine old R877 unit.
    N=len(recorded)
    Dplus,Uplus,A=map(raw,design["outer_cut_radius_and_derivatives"])
    _,dr,t0,t1,p=right_angle_kernel(A)
    pi_lo=Q(333,106);pi_hi=Q(355,113)
    halfpi=union(pi_lo/2,pi_hi/2)
    def angle(y):return t0+(t1-t0)*y*y*(3-2*y)+p*(dr*y*y*(y-1))
    def cos_box(box):
        mid=(lower(box)+upper(box))/2;e=(upper(box)-lower(box))/2
        return cosine(mid)+union(-e,e)
    D=Dplus
    # Reflect the actual new seven-piece dyadic height about its hard plane.
    C=Q(1,512);sim=Q.from_float(1.02)/Q.from_float(.22)
    Z=val(ZTOP)+union(0,sim*2*C**4)
    rings=[[union(Dplus,Q.from_float(1.02)),Z,union(-8*C**3,0),union(-1,-lower(Uplus))]]
    for j in reversed(range(N)):
        e=union(angle(Q(j+1,N)),angle(Q(j,N)))
        co=cos_box(e).meet(union(-1,1))
        si=cos_box(halfpi-e).meet(union(0,1))
        dz=si*(dr/N)
        rings.append([D+union(0,-co*(dr/N)),Z+union(0,dz),-si,-co])
        D=D-raw(recorded[j]);Z=Z+dz
    return [list(map(lambda w:w.pack(),r)) for r in rings]


def angular_cover(book,shape,tag,opt):
    leaves=[];undecided=[]
    for q in range(4):
        stack=[(q,0,1)]
        while stack:
            node=stack.pop()
            def compute():
                return pack(continuous_cell(shape,*bounds_cell(node)))
            res=book.once("continuous_entire_candidate_angle",[tag,*node],compute)
            if res["passed"]:
                leaves.append([node,res]);continue
            if node[2]>=opt["angular_limit"]:
                undecided.append([node,res])
                return {"passed":False,"first_unresolved":undecided,"paid_passed_leaves":leaves,
                        "unpaid_angular_frontier":stack+[(z,0,1) for z in range(q+1,4)]}
            stack.extend(reversed(halves(node)))
    D=diameter_cover([r for n,r in leaves])
    return {"passed":D["strictly_below_assumed_ceiling"],"diameter":D,"leaves":leaves,
            "all_azimuths_for_known_world_diameter":True}


def known_geometry(book,shape,tag,angular,rings,opt):
    rate=max(upper(raw(r["tangent_rate"])) for _,r in angular["leaves"])
    d0=lower(raw(shape.cut["D"]))
    def C(node):return shape.cell(*bounds_cell(node))
    @lru_cache(maxsize=8192)
    def core(rc,ac):
        j,n=rc;quad,a,b=bounds_cell(ac)
        return canonical_hard_point(union(Q(3*j,4*n),Q(3*(j+1),4*n)),trig_box(quad,a,b,3))
    def self_check(i,j):
        p,a=source_angle(i);q,b=source_angle(j)
        h=2*min(max(abs(p-b-k),abs(a-q-k)) for k in (-4,0,4))
        f=1-rate*h/2
        if f>0 and d0*f*f>TAU_MAX*rate:return True
        A,B=C(i),C(j)
        if "N" not in A or "N" not in B:return False
        delta=[x-y for x,y in zip(A["point"],B["point"],strict=True)]
        if n2(delta).lo<=0:return False
        vals=normal_residual(A["point"],A["N"],B["point"],TAU_MAX)
        vals+=normal_residual(B["point"],B["N"],A["point"],TAU_MAX)
        return all(v.lo>0 for v in vals)
    def core_check(i,rc,j):
        a=C(i);p,n=core(rc,j)
        if "N" not in a:return False
        delta=[x-y for x,y in zip(a["point"],p,strict=True)]
        closed=n2(delta)
        if closed.lo>val((2*TAU_MAX)**2).hi:return True
        if closed.lo<=0:return False
        vals=normal_residual(a["point"],a["N"],p,TAU_MAX)+normal_residual(p,n,a["point"],TAU_MAX)
        return all(v.lo>0 for v in vals)
    R=[list(map(raw,r)) for r in rings]
    def exterior_check(node,i):
        a=C(node)
        if "N" not in a:return False
        return ring_margins(a["point"],a["N"],R[i])[0]
    # Commit finite transactions before continuing with another initial block.
    # A depth-bound frontier is data, not a violation.
    def walk(kind,root):
        stack=[root];count=0
        while stack:
            cur=stack.pop();count+=1
            if kind=="self":
                i,j=cur
                if self_check(i,j):continue
                axis=0 if i[2]<=j[2] else 1
            elif kind=="core":
                i,r,j=cur
                if core_check(i,r,j):continue
                axis=min(range(3),key=lambda k:(i[2],2*r[1],j[2])[k])
            else:
                i,j=cur
                if exterior_check(i,j):continue
                axis=0
            v=cur[axis]
            k=(v[1] if len(v)==2 else v[2])
            if k>=opt["pair_limit"] or count>=opt["per_root_boxes"]:
                return {"passed":False,"checked":count,"unresolved":cur,"remaining":stack}
            if len(v)==2:
                j,n=v;new=((2*j,2*n),(2*j+1,2*n))
            else:new=halves(v)
            for part in reversed(new):stack.append(cur[:axis]+(part,)+cur[axis+1:])
        return {"passed":True,"checked":count}
    work=[]
    for i in range(4):
        for j in range(i,4):work.append(("self",((i,0,1),(j,0,1))))
        for j in range(4):work.append(("core",((i,0,1),(0,1),(j,0,1))))
        for j in range(len(R)):work.append(("exterior",((i,0,1),j)))
    done=0
    for kind,root in work:
        result=book.once("complete_or_frontier_normal_pair_transaction",json.loads(json.dumps([tag,kind,root])),lambda:walk(kind,root))
        done+=1
        if not result["passed"]:
            return {"passed":False,"first_unresolved":result,"type":kind,"root":root,
                    "remaining_normal_pair_roots":work[done:],"completed_root_count":done-1}
    return {"passed":True,"complete_known_pair_roots":done,"continuous_self_and_core_both_orders":True,
            "static_separation_all_phases":True,"reflected_exterior_at_zero_amplitude_both_orders":True,
            "small_outer_solution_requires_strict_open_margin_and_its_own_diameter":True,
            "future_connector_and_its_normal_pairs_untested":True}

"""All-real search for one true parabolic shared position field on every original grid."""
import heapq
import math
from fractions import Fraction
from itertools import count
import numpy as np
from run138_continuous_ray import contract, section, grid_ceiling, signed_peaks, search


def dot(a,b):
    return np.einsum("ij,ij->i",a,b)


def coefficients(D, q, P, W, legacy):
    dv, du = D.delta(P)
    ev, eu = D.delta(W)
    _,j,h = legacy.quadratics(D.V,D.U,dv,du)
    _,linear,h4 = legacy.quadratics(D.V,D.U,ev,eu)
    h3 = np.column_stack((2*dot(dv,ev),dot(dv,eu)+dot(ev,du),2*dot(du,eu)))
    return q,j,h+linear,h3,h4


def evaluate_polynomial(coeff,x):
    answer=coeff[-1].copy()
    for row in reversed(coeff[:-1]):
        answer *= x
        answer += row
    return answer


def power_two_enclosure(poly, baseline):
    # This is exact for the stored binary coefficients of the supporting quartic.
    p=[Fraction.from_float(float(x)) for x in poly]
    p[0]-=Fraction.from_float(float(baseline))
    if p[4]<=0:
        raise ArithmeticError("A fixed positive upper fourth-degree support is required")
    radius=1
    while p[4]*radius**4 <= sum(abs(p[k])*radius**k for k in range(4)):
        radius*=2
    return radius


def controls(poly,a,b):
    # For a dyadic interval the sole non-dyadic factor comes from binomial(4,2)=6.
    q=[Fraction.from_float(float(v)) for v in poly]
    scale=b-a
    local=[scale**j*sum(math.comb(i,j)*q[i]*a**(i-j) for i in range(j,5)) for j in range(5)]
    return [sum(Fraction(math.comb(k,j),math.comb(4,j))*local[j] for j in range(k+1)) for k in range(5)]


def split_rows(values):
    left=[];right=[]
    for row in values:
        levels=[row]
        for _ in range(4):
            previous=levels[-1]
            levels.append(tuple(a+b for a,b in zip(previous,previous[1:])))
        left.append(tuple(levels[k][0]<<(4-k) for k in range(5)))
        right.append(tuple(levels[4-k][-1]<<k for k in range(5)))
    return left,right


def envelope_boxes(polys,radius,budget,used_points):
    """Exact rational Bernstein lower bounds for the finite set of stored signed polynomials."""
    heap=[];serial=count();sampled={}
    def add(a,b,rows,denominator):
        lower=Fraction(max(min(r) for r in rows),denominator)
        heapq.heappush(heap,(lower,next(serial),a,b,rows,denominator))
        sampled[a]=Fraction(max(r[0] for r in rows),denominator)
        sampled[b]=Fraction(max(r[-1] for r in rows),denominator)
    for a,b in ((-radius,0),(0,radius)):
        endpoints=Fraction(a),Fraction(b)
        rows=[controls(poly,*endpoints) for poly in polys]
        d=math.lcm(*(v.denominator for row in rows for v in row))
        add(*endpoints,[tuple(int(v*d) for v in row) for row in rows],d)
    for _ in range(budget):
        lower,_,a,b,rows,d=heapq.heappop(heap)
        mid=(a+b)/2
        l,r=split_rows(rows)
        add(a,mid,l,16*d);add(mid,b,r,16*d)
        if min(sampled.values())-heap[0][0] < Fraction(1,10**13):
            break
    ranked=sorted(sampled,key=lambda x:(sampled[x],abs(x)))
    if len(ranked)==0:
        return None,[]
    best=ranked[0]
    fresh=[x for x in ranked if float(x) not in used_points]
    # In a flat model the known parent is a legitimate minimum; also use the interval
    # whose lower bound is smallest to discover a new physical separating support.
    low=heap[0]
    midpoint=(low[2]+low[3])/2
    probes=[float(best)]
    if fresh:probes.append(float(fresh[0]))
    if float(midpoint) not in used_points:probes.append(float(midpoint))
    return heap[0][0],list(dict.fromkeys(probes))


def search_curve(D, coeff, old, rounds, emit, label):
    q,j,k,l,h=coeff
    if not np.any(h):
        # If the acceleration is invisible it also has no higher or cross terms.
        return search(D,q,j,k,old,rounds,emit,label)
    supports={};actual={}
    def add(i,sg,c,s):
        key=(i,sg,float(c).hex(),float(s).hex())
        if key not in supports:
            cap=grid_ceiling(i,D.bounds,old)
            supports[key]=tuple(float(sg*contract(x[i],c,s)/cap) for x in coeff)
        return supports[key]
    def sampled(x):
        x=float(x)
        if x in actual:return actual[x]
        field=evaluate_polynomial(coeff,x)
        peaks,sites=D.scores(field)
        if not np.all(np.isfinite(peaks)):raise ArithmeticError("Nonfinite all-grid quartic measurement")
        signed=signed_peaks(field,D.bounds,old)
        for _,i,sg,c,s in signed:add(i,sg,c,s)
        value=max(peaks[0]/old[0],max(peaks)/max(old))
        actual[x]=(value,peaks,sites,[signed[0][1],signed[0][2]])
        return actual[x]
    parent=sampled(0.)[0]
    peak=.5*(h[:,0]+h[:,2])+np.hypot(.5*(h[:,0]-h[:,2]),h[:,1])
    i=int(np.argmax(peak));c,s=section(h[i],1)
    radius=power_two_enclosure(add(i,1,c,s),parent)
    gap=None;lower=None;reason="exchange-budget";iterations=0
    for i in range(rounds):
        iterations=i+1
        lower,probes=envelope_boxes(supports.values(),radius,64+24*i,actual)
        if lower is None:break
        fresh=0; old_count=len(supports)
        for x in probes:
            if x not in actual:
                sampled(x);fresh+=1
        best=min(row[0] for row in actual.values())
        gap=best-float(lower)
        if gap < -2e-9*max(1.,abs(best)):
            raise ArithmeticError("Stored supporting quartic lower bound exceeds actual measured maximum")
        if gap<=2e-9:
            reason="measured-bound-gap";break
        if not fresh and len(supports)==old_count and i+1==rounds:
            reason="separation-budget-with-unresolved-envelope"
    champion=min(actual,key=lambda x:(actual[x][0],abs(x)))
    if champion!=0 and actual[champion][0]<1-1e-8:
        for d in (2.,4.,8.,16.):sampled(champion/d)
    emit("Run140-physical-all-real-parabolic-exchange",direction=label,domain="all real parameters",
         baseline_peaks=old,exact_binary_enclosing_radius=str(radius),iterations=iterations,
         lower_for_stored_support_polynomials=str(lower),lower_float=float(lower) if lower is not None else None,
         best_actual=actual[champion][0],support_count=len(supports),stopping=reason,
         certificate_scope="exact arithmetic only for stored scalar support coefficients; physical grid fields and eigenvectors are measured in floating point",
         evaluations=[{"alpha":x,"normalized_max":v[0],"peaks":v[1],"controlling_observation":v[3]} for x,v in actual.items()])
    return [(max(v[1]),v[1][0],x,v[1],v[2]) for x,v in actual.items() if x and v[0]<1.-1e-8]

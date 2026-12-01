"""Exact vertex tests for free source normals of nearby thick shells, from outward physical chords."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def ceiling(f):
    return -((-f.numerator)//f.denominator)


def upper_length(a,scale):
    s=sum((scale*x)**2 for x in a)
    n=isqrt(s.numerator//s.denominator)
    return F(n+(F(n*n)<s),scale)


def outer_planes(chords,tau,epsilon,bits):
    # The common integer scaling does not change d.v <= b.
    scale=1<<bits
    result=[]
    for chord in chords:
        lo=[F(float(pair[0])) for pair in chord]
        hi=[F(float(pair[1])) for pair in chord]
        if any(a>b for a,b in zip(lo,hi,strict=True)):
            raise ValueError('invalid position-chord enclosure')
        center=[round(scale*(a+b)/2) for a,b in zip(lo,hi,strict=True)]
        d=[F(x,scale) for x in center]
        delta=sum(max(abs(x-y),abs(x-z)) for x,y,z in zip(d,lo,hi,strict=True))
        r=upper_length(d,scale)
        b=2*epsilon+delta+(r+delta+2*epsilon)**2/(2*tau)
        if any(center):
            result.append((tuple(center),ceiling(b*scale)))
    return result


def longest_vertex(chords,tau,epsilon,bits=70):
    if tau<=0 or epsilon<0:
        raise ValueError('positive thickness and nonnegative distance required')
    table=outer_planes(chords,F(tau),F(epsilon),bits)
    best=None
    best_witness=None
    tested=feasible=rank=0
    for ids in combinations(range(len(table)),3):
        (a,ba),(b,bb),(c,bc)=[table[i] for i in ids]
        bcross,ccross,across=cross(b,c),cross(c,a),cross(a,b)
        d=dot(a,bcross)
        if not d:continue
        rank+=1
        den=abs(d)
        # Antipodal feasible vertices have identical norms.
        for e,f in product((-1,1),repeat=2):
            z=tuple(ba*u+e*bb*v+f*bc*w for u,v,w in zip(bcross,ccross,across,strict=True))
            tested+=1
            if any(abs(dot(n,z))>h*den for n,h in table):continue
            feasible+=1
            numerator=dot(z,z)
            if best is None or numerator*best.denominator>best.numerator*d*d:
                best=F(numerator,d*d)
                best_witness=dict(active_rows=list(ids),signs=[1,e,f],vertex=[str(F(x,d)) for x in z])
    if rank and feasible==0:
        raise ArithmeticError('full-dimensional bounded nonempty rational slab intersection lacks a vertex')
    return dict(required_radius=str(F(tau)),old_to_new_distance=str(F(epsilon)),bits=bits,
        integer_planes=[dict(axis=list(n),width=b) for n,b in table],full_rank=bool(rank),
        nonsingular_triples=rank,tested_vertices_up_to_sign=tested,feasible_vertices_up_to_sign=feasible,
        largest_squared_norm=None if best is None else str(best),vertex=best_witness,
        excludes_every_thick_shell=best is not None and best<1)

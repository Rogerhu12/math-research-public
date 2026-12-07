"""Directed hard geometry and full-O(3) material motion in the one-high-port construction."""
from collections import Counter
import hashlib
import json
from math import isqrt
from pathlib import Path
import sys

Q = 1 << 18

def ceiling(n, d):
    return -((-n) // d)

def rational(n, d=1):
    return n * Q // d, ceiling(n * Q, d)

def neg(x):
    return -x[1], -x[0]

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def sub(x, y):
    return add(x, neg(y))

def product(x, y):
    values = [a * b for a in x for b in y]
    return min(values) // Q, ceiling(max(values), Q)

def divide(x, y):
    assert y[0] > 0
    return (min(a * Q // b for a in x for b in y),
            max(ceiling(a * Q, b) for a in x for b in y))

def square(x):
    low = max(0, x[0], -x[1])
    high = max(-x[0], x[1])
    return low * low // Q, ceiling(high * high, Q)

def root(x):
    return isqrt(max(0, x[0]) * Q), isqrt(max(0, x[1]) * Q) + 1

def norm(*coordinates):
    values = list(map(square, coordinates))
    return root((sum(v[0] for v in values), sum(v[1] for v in values)))

ONE, TWO, FOUR = (rational(i) for i in (1, 2, 4))

def chord_lower(length_lower):
    x = max(0, min(length_lower, rational(31415, 10000)[0]))
    x = (x, x)
    x2 = square(x)
    # 2*sin(x/2), through the negative seventh-order term; x <= 3.1415 < pi.
    tail = sub(ONE, divide(x2, rational(168)))
    tail = sub(ONE, product(divide(x2, rational(80)), tail))
    tail = sub(ONE, product(divide(x2, rational(24)), tail))
    return product(x, tail)[0]

def unit(x, y, d):
    assert x*x + y*y == d*d
    return rational(x,d), rational(y,d)


A, B = rational(37,20), rational(371,100)
S, C = rational(180,181), rational(19,181)
Z, HBASE = rational(337,100), rational(203,200)
H = add(HBASE,Z)
HCORE, RBASE, BCORE = rational(1,100),rational(201,200),rational(391,100)
DELTA = sub(RBASE,ONE)

def positive(x):
    return max(0,x[0]), max(0,x[1])

def extend(source, axis):
    q = [list(v) for v in source]
    lo,hi=q[axis]
    m=(lo+hi)//2
    left,right=list(source),list(source)
    left[axis],right[axis]=(lo,m),(m,hi)
    return tuple(left),tuple(right)

def split_proof(initial, check, budget=500000):
    todo=[initial]
    leaves=[]
    while todo:
        box=todo.pop()
        value,reason=check(box)
        if reason:
            leaves.append([box,reason,value])
            continue
        assert len(leaves)+len(todo)<budget, box
        axis=max(range(len(box)),key=lambda i:box[i][1]-box[i][0])
        assert box[axis][1]-box[axis][0]>2, (box,value)
        left,right=extend(box,axis)
        todo.extend([right,left])
    return leaves

def hard(box):
    x=product(A,box[0])
    zz=sub(H,product(S,x))
    upper_radius_squared=add(square(A),ONE)
    margins=[]
    for sign in (-1,1):
        shift=product(rational(sign),C)
        rho=root(sub(upper_radius_squared,square(sub(product(S,x),shift))))
        zcenter=add(zz,shift)
        nonbottom=norm(positive(sub(B,rho)),positive(sub(zcenter,sub(HBASE,rational(sign)))))
        bottom=add(zcenter,sub(HBASE,rational(sign)))
        margins.extend([nonbottom[0]-rational(43,20)[1],bottom[0]-rational(43,20)[1]])
        if sign<0:
            radial=add(rho,add(BCORE,DELTA))
            vertical=add(zcenter,add(HCORE,DELTA))
            containment=add(TWO,norm(radial,vertical))
            margins.append(rational(9999,1000)[0]-containment[1])
    m=min(margins)
    return m, "signed_centers_and_required_inside_balls" if m>0 else None

def pursuit(box):
    x,v,w=box
    av=add(A,v)
    rho=product(av,root(sub(ONE,square(product(S,x)))))
    horizontal=positive(sub(sub(B,w),rho))
    vertical=sub(Z,product(av,product(S,x)))
    near=add(norm(horizontal,vertical),divide(add(square(v),square(w)),TWO))
    margin=near[0]-rational(21,10)[1]
    return margin,"all_forward_both_ends" if margin>0 else None

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    hs=split_proof(((-Q,Q),),hard)
    ps=split_proof(((0,Q),(0,2*Q),(0,2*Q)),pursuit)
    cos_eta=rational(49,50)
    cos_half=sub(ONE,divide(product(sub(ONE,C),add(ONE,cos_eta)),TWO))
    sin_half=root(sub(ONE,square(cos_half)))
    proper=divide(product(product(TWO,product(A,B)),sin_half),root(add(add(square(A),square(B)),product(TWO,product(product(A,B),cos_half)))))
    d=add(Z,product(TWO,HBASE))
    improper=divide(product(product(TWO,B),d),norm(product(TWO,B),d))
    base_inside_diameter=add(TWO,product(TWO,norm(add(BCORE,DELTA),add(HCORE,DELTA))))
    inner_inside_diameter=add(TWO,product(TWO,A))
    assert max(base_inside_diameter[1],inner_inside_diameter[1])<rational(9999,1000)[0]
    assert proper[0]>rational(157,50)[1] and improper[0]>rational(43,10)[1]
    source=out/"all-directed-hard-geometry-and-continuation-leaves.jsonl"
    source.write_text("".join(json.dumps(v,separators=(",",":"))+"\n" for v in hs+ps))
    nonbottom_far=norm(B,add(Z,ONE))
    bottom_far=add(add(Z,product(TWO,HBASE)),ONE)
    required=add(A,root(rational(15)))
    assert min(nonbottom_far[0],bottom_far[0])>required[1]
    four_focus=norm(ONE,sub((min(nonbottom_far[0],bottom_far[0]),min(nonbottom_far[1],bottom_far[1])),A))
    assert four_focus[0]>4*Q
    summary=dict(four_focus_distance_lower_units=four_focus[0],scale=Q,real_signed_ball_separation_lower="43/20",inside_union_diameter_upper="9999/1000",
                 rigid_mark_displacement_lower_units=[proper[0],improper[0]],material_reference="same exact initial and terminal circles",
                 elementary_two_end_upper_expression_uniform_lower="21/10",hard_leaves=len(hs),pursuit_leaves=len(ps),
                 unresolved=0,table_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("ONE_PORT_TRUE_HARD_DATA",json.dumps(summary))

if __name__=="__main__":
    main(Path(sys.argv[1]))

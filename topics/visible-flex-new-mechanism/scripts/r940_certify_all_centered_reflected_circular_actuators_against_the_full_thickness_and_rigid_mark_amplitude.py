"""Test every centered reflected circular portal whose rigid marks could pay the required amplitude.

All interval endpoints are integer multiples of 1/Q. Subdivision takes place in a, b,
tan(beta/2), |H-h|, with the requested rolling radius normalized to one.
"""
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

p, q, y = unit(3,4,5), unit(5,12,13), unit(0,1,1)
r, w, x = unit(7,24,25), unit(4,3,5), unit(1,0,1)
rm, pm = (neg(r[0]),r[1]), (neg(p[0]),p[1])
# Each entry includes two genuine outward boundary directions and the path lengths in tenths.
rows = [(p,q,9,8), (y,y,9,9), (w,w,10,7), (y,rm,8,9), (p,r,9,8),
        (r,y,10,8), (rm,pm,8,7), (x,x,1,10), (p,p,8,8), (w,p,7,8),
        (y,y,11,9), (p,q,8,9)]
def prepare(row):
    e, f, v, t = row
    return e, f, rational(v,10), rational(t,10), rational(v*v+t*t,200)
DIRECTIONS = list(map(prepare,rows))
SITE_ABSCISSAE = [rational(j,4) for j in (0,1,-1,2,-2,3,-3,4,-4)]

def trig(t):
    t = (t,t)
    denominator = add(ONE,square(t))
    return divide(sub(ONE,square(t)),denominator), divide(product(TWO,t),denominator)

def cut(box):
    a, b, t, z = box
    if a[0] > b[1]:
        return "circle_order"
    clo, slo = trig(t[0])
    chi, shi = trig(t[1])
    c, s = (chi[0],clo[1]), (slo[0],shi[1])
    k, ac = product(a,s), product(a,c)
    if k[1] < 3*Q//2:
        return "rigid_mark_displacement"
    h_max = add(ONE,root(sub(rational(16),square(b))))
    far = norm(sub(b,ac),add(z,k))
    H_min = k
    if far[0] >= rational(22,7)[1]:
        H_min = add(k,sub(TWO,c))
    H_max = add(sub(FOUR,k),c)
    if H_min[0] > H_max[1]:
        return "forced_vertical_turn"
    if z[0] > max(sub(H_max,ONE)[1],sub(h_max,H_min)[1]):
        return "center_height_range"
    for fraction in SITE_ABSCISSAE:
        xx = product(a,fraction)
        horizontal_x = sub(product(c,xx),s)
        horizontal_y2 = product(square(a),sub(ONE,square(fraction)))
        rho = root(add(square(horizontal_x),horizontal_y2))
        vertical = sub(sub(z,product(s,xx)),add(ONE,c))
        if norm(sub(b,rho),vertical)[1] < 2*Q:
            return "opposite_open_balls"
    for e, f, v, t, error in DIRECTIONS:
        length = sub(sub(far,v),t)
        ai, bo = add(a,v), sub(b,t)
        dx = sub(product(product(ai,c),e[0]),product(bo,f[0]))
        dy = sub(product(ai,e[1]),product(bo,f[1]))
        dz = sub(z,product(product(s,ai),e[0]))
        if add(norm(dx,dy,dz),error)[1] < chord_lower(length[0]):
            return "paired_tangent_continuation"
    return None

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    todo = [((3*Q//2,4*Q), (3*Q//2,4*Q), (0,Q), (0,4*Q))]
    counts, visited, leaves, remaining = Counter(), 0, [], []
    while todo:
        box = todo.pop()
        visited += 1
        reason = cut(box)
        if reason is not None:
            counts[reason] += 1
            leaves.append([box,reason])
            continue
        scores = [(v[1]-v[0]) * (3 if i==2 else 1) for i,v in enumerate(box)]
        i = scores.index(max(scores))
        lo,hi = box[i]
        if hi-lo <= Q//4096 or visited > 9000000:
            remaining.append(box)
            continue
        mid = (lo+hi)//2
        left, right = list(box), list(box)
        left[i],right[i] = (lo,mid),(mid,hi)
        todo.extend([tuple(right),tuple(left)])
    tree = out/"exact-leaf-boxes-and-geometric-exclusions.jsonl"
    tree.write_text("".join(json.dumps(v,separators=(",",":"))+"\n" for v in leaves))
    summary = dict(Q=Q,visited=visited,leaves=len(leaves),counts=dict(counts),
                   unresolved=remaining,partition_sha256=hashlib.sha256(tree.read_bytes()).hexdigest())
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("RIGID_PORTAL_PARTITION",json.dumps(summary))
    assert not remaining and visited == 2*len(leaves)-1

if __name__=="__main__":
    main(Path(sys.argv[1]))

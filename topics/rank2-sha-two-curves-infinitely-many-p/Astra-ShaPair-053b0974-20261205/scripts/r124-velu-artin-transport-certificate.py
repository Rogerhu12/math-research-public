from collections import Counter
from itertools import product

def act(mat, z, p):
    a,b,c,d = mat
    u,v = (1,0) if z == p else (z,1)
    x,y = (a*u+b*v)%p, (c*u+d*v)%p
    if y:
        return (x*pow(y,-1,p))%p
    return p if x else -1

def matrix(g,p):
    a,b,c,d = g
    if p == 3:
        return (a+c-d,-b+c+d,b+c+d,a-c+d)
    return (a+27*b,-c-27*d,c-27*d,a-27*b)

def kernel(g,p):
    mat = matrix(g,p)
    return next(t for t in range(p+1) if act(mat,t,p) == -1)

rows = []
for a,b,d in product(range(1,15),range(-14,15),range(-14,15)):
    if a*a+b*b+d*d != 219:
        continue
    axes = [abs(a),abs(b),abs(d)]
    label = 0 if sorted(axes) == [5,5,13] else 1+axes.index(max(axes))
    m = (0,a,b,d)
    rows.append((label,kernel(m,3),kernel(m,73)))

assert len(rows) == 48
for h in range(4):
    r = [(a,b) for label,a,b in rows if label == h]
    assert sorted(Counter(a for a,b in r).values()) == [3]*4
    assert len(set(b for a,b in r)) == 12
assert Counter(Counter(b for _,a,b in rows).values()) == {1:24,2:12}
assert len(set((a,b) for _,a,b in rows)) == 48

fixed = {}
for a,b,c,d in product(range(-7,9,4),range(-8,9,2),
                       range(-8,9,2),range(-8,9,2)):
    if a*a+b*b+c*c+d*d == 73:
        g = (a,b,c,d)
        s = (b//2%2) ^ (2*(c//2%2)) ^ (3*(d//2%2))
        fixed[kernel(g,73)] = (s,matrix(g,3))
assert len(fixed) == 74
abel = (1,2,3,0)
def K(a,b):
    s,g = fixed[b]
    return s ^ abel[act(g,a,3)]
assert all(Counter(K(a,b) for label,a,b in rows if label == h)
           == {0:3,1:3,2:3,3:3} for h in range(4))

def matrices(p, want_square):
    squares = {j*j%p for j in range(1,p)}
    for a in (1,0):
        for b in (range(p) if a else (1,)):
            for c,d in product(range(p),repeat=2):
                det = (a*d-b*c)%p
                if det and (det in squares) == want_square:
                    yield (a,b,c,d)

# Precompute the twelve small actions and all 74 possible large images.
look = []
for g in matrices(3,True):
    look.append([[K(act(g,a,3),j)^K(a,b) for j in range(74)]
                 for _,a,b in rows])
assert len(look) == 12
old73 = [b for _,a,b in rows]
hist = [Counter(),Counter(),Counter()]
for mat in matrices(73,False):
    images = {b:act(mat,b,73) for b in set(old73)}
    tgt = [images[b] for b in old73]
    for table in look:
        counts = Counter(row[t] for row,t in zip(table,tgt))
        for j,(a,b) in enumerate(((2,3),(1,2),(1,3))):
            hist[j][counts[a]+counts[b]] += 1
assert hist[0] == hist[1] == hist[2]
D = hist[0]
assert (min(D),max(D),D[8],D[40],D[24],sum(D.values())) == (
        8,40,8,8,269600,2333664)

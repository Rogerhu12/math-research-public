"""Exact original marked angular test for p=131, ell=523. Python 3 stdlib.

Run as python3 SCRIPT. All field operations and traces are exact. Each
Cartan is checked, and its first nonzero certified angle, or its failure
at every allowed angle, is printed. No sampling or network is used.
"""
import hashlib
import json
from math import gcd, isqrt
from operator import mul

p, ell = 131, 523
N = p*p - 1
q2_order = ell*ell - 1


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def signed(a, b):
    a, b = a % p, b % p
    return min((a,b), ((-a) % p, (-b) % p))


def field_mul_raw(a, b):
    a1, a0 = divmod(a, ell)
    b1, b0 = divmod(b, ell)
    return (a0*b0-a1*b1) % ell + ell*((a0*b1+a1*b0) % ell)


def field_pow(a, n):
    result = 1
    while n:
        if n & 1:
            result = field_mul_raw(result, a)
        a = field_mul_raw(a, a)
        n >>= 1
    return result


def fs(a, b):
    return (a % ell - b % ell) % ell + ell*((a // ell - b // ell) % ell)


def fa(a, b):
    return (a % ell + b % ell) % ell + ell*((a // ell + b // ell) % ell)


def fm(a, b):
    return exp[(logs[a]+logs[b]) % q2_order] if a and b else 0


def fd(a, b):
    assert b
    return exp[(logs[a]-logs[b]) % q2_order] if a else 0


def pair_mul(x, y):
    return ((x[0]*y[0] - x[1]*y[1]) % p,
            (x[0]*y[1] + x[1]*y[0]) % p)


def pair_pow(x, n):
    result = (1, 0)
    while n:
        if n & 1:
            result = pair_mul(result, x)
        x = pair_mul(x, x)
        n >>= 1
    return result


def add(P, Q, A):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    z, t = Q
    if x == z:
        if fa(y, t) == 0:
            return None
        assert y == t
        slope = fd(fa(fm(3, fm(x, x)), A), fa(y, y))
    else:
        slope = fd(fs(t,y), fs(z,x))
    r = fs(fs(fm(slope, slope), x), z)
    return (r, fs(fm(slope, fs(x,r)), y))


def multiples(P, A):
    points = [None]
    for _ in range(p):
        points.append(add(points[-1], P, A))
    assert points[-1] is None and all(z is not None for z in points[1:-1])
    return points[:-1]


def basis(A, B):
    plus = minus = None
    for x in range(ell):
        f = (x*x*x + A*x + B) % ell
        if f == 0:
            continue
        sign = squares[f]
        if (sign == 1 and plus is not None) or (sign == -1 and minus is not None):
            continue
        y = pow(f if sign == 1 else -f % ell, (ell+1)//4, ell)
        if sign == -1:
            y *= ell
        assert fm(y,y) == f
        point = (x,y)
        point = add(point, point, A)
        point = add(point, point, A)
        if point is not None:
            if sign == 1:
                plus = point
            else:
                minus = point
        if plus is not None and minus is not None:
            return plus, minus
    raise ArithmeticError("No Frobenius eigenbasis found")


def tuple_factor(labels):
    a,b,c,d = labels
    pairs = ((a,b,1),(c,d,1),(a,c,-1),(b,d,-1))
    return sum(sign*(pow((u+v) % p, p-1-20, p)
                     + pow((u-v) % p, p-1-20, p)) for u,v,sign in pairs) % p


def safe_tuple():
    for a in range(4, (p+1)//2):
        labels = (a,1,2,3)
        if tuple_factor(labels):
            return labels
    raise ArithmeticError("No primitive rational tuple")


def trace(A, B):
    return -sum(squares[(x*x*x+A*x+B) % ell] for x in range(ell))


def models(j):
    if j == 0:
        return [(0,pow(real_generator,b,ell)) for b in range(gcd(6,ell-1))]
    if j == 1728 % ell:
        return [(pow(real_generator,a,ell),0) for a in range(gcd(4,ell-1))]
    h = j * pow((1728-j) % ell, -1, ell) % ell
    return [(3*h % ell, 2*h % ell)]


def measure(j, A, B):
    plus, minus = basis(A,B)
    plus_mult, minus_mult = multiples(plus,A), multiples(minus,A)
    assert all(x[1] < ell for x in plus_mult[1:])
    assert all(x[1] % ell == 0 for x in minus_mult[1:])
    coords = [-1]*(p*p)
    for a in range(p):
        for b in range(p):
            if a or b:
                coords[a*p+b] = add(plus_mult[a],minus_mult[b],A)[0]
    assert len({coords[a*p+b] for a,b in reps}) == N//2
    colors = [0]*(p*p)
    for a,b in reps:
        x,y,z,t = [coords[(a*n % p)*p + (b*n % p)] for n in labels]
        assert len({x,y,z,t}) == 4
        color = (logs[fs(x,y)] + logs[fs(z,t)]
                 - logs[fs(x,z)] - logs[fs(y,t)]) % p
        colors[a*p+b] = colors[((-a) % p)*p + ((-b) % p)] = color
    # Frob on the two chosen eigenspaces is diag(1,-1).
    assert all(colors[a*p+((-b) % p)] == (-colors[a*p+b]) % p for a,b in reps)
    hits, zeros = [], []
    for c in range(1, (p+1)//2):
        image_colors = [colors[a*p+(c*b % p)] for a,b in reps]
        for k in angles:
            real, imag = weights[k]
            x = sum(map(mul,real,image_colors)) % p
            y = sum(map(mul,imag,image_colors)) % p
            if x or y:
                hits.append((c,k,x,y))
                break
        else:
            zeros.append(c)
    assert len(hits)+len(zeros) == (p-1)//2
    print(json.dumps({"kind":"model","j":j,"A":A,"B":B,"plus":plus,
                      "minus":minus,"colors_sha256":hashlib.sha256(bytes(colors)).hexdigest(),
                      "first_witness_c_k_real_imag":hits,"all_angles_zero_c":zeros},
                     separators=(",",":")), flush=True)
    return len(hits), len(zeros)


assert prime(p) and prime(ell) and ell == 4*p-1 and ell % 12 == 7
assert q2_order == 2**3*3**2*29*131
assert p % 4 == ell % 4 == 3
assert 854513 == 131*6523
generator = next(x for x in range(ell,ell*ell)
                 if all(field_pow(x,q2_order//r) != 1 for r in (2,3,29,131)))
logs, exp = [-1]*(ell*ell), []
v = 1
for i in range(q2_order):
    assert logs[v] == -1
    logs[v] = i
    exp.append(v)
    v = field_mul_raw(v,generator)
assert v == 1
real_generator = exp[ell+1]
assert 0 < real_generator < ell and all(pow(real_generator,(ell-1)//r,ell) != 1
                                         for r in (2,3,29))
squares = [-1]*ell
for x in range(1,ell):
    squares[x*x % ell] = 1
squares[0] = 0
reps = sorted({signed(a,b) for a in range(p) for b in range(p) if a or b})
assert len(reps) == N//2
labels = safe_tuple()
# j=-k, j=4 modulo six. For k<2N/3-(p+1), linear coefficient
# contributes only v>1+S. Conjugate j' has no shallow quadratic term.
angles = [k for k in range(20, N, p-1)
          if k % 6 == 2 and 3*(k+p+1) < 2*N]
assert 6650 in angles
angles = [6650] + [k for k in angles if k != 6650]
# The scalar weight of every k is 20, so the same primitive tuple works.
weights = {}
for k in angles:
    weight = [pair_pow(r,k) for r in reps]
    weights[k] = ([v[0] for v in weight], [v[1] for v in weight])
print(json.dumps({"kind":"setup","p":p,"ell":ell,"field_generator":generator,
                  "tuple":labels,"tuple_factor":tuple_factor(labels),"angles":angles},
                 separators=(",",":")),flush=True)
count = hits = zeros = 0
for j in range(ell):
    for A,B in models(j):
        assert (4*A**3+27*B**2) % ell != 0
        if trace(A,B) == 0:
            good, missing = measure(j,A,B)
            hits += good
            zeros += missing
            count += 1
assert count and hits+zeros == count*((p-1)//2)
print(json.dumps({"kind":"summary","trace_zero_models":count,"cartans_per_model":65,
                  "certified_nonzero":hits,"no_witness_in_family":zeros},
                 separators=(",",":")),flush=True)


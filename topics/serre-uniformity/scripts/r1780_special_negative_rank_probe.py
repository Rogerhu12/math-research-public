#!/usr/bin/env python3
"""R1780. Fixed 47,59,83. Run only in the public GitHub Actions workflow."""
from itertools import combinations
from math import comb
import json

from r1223_actual_cm_cross_gram_probe import (
    Fp2, poly_add, poly_derivative, poly_mul, poly_scale, r_power, trim,
)
from r1233_actual_whole_mw_cm_flag_probe import (
    bpoly, coef, dop, mm, mv, periods, ppower, rank, sinv, smul, spower, transpose,
)


def sub(a, b, p):
    return poly_add(a, poly_scale(b, -1, p), p)


def divrem(a, b, p):
    a, b = trim(a), trim(b)
    assert b != [0]
    q = [0] * max(1, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, p)
    while a != [0] and len(a) >= len(b):
        shift, scalar = len(a) - len(b), a[-1] * inv % p
        q[shift] = scalar
        a = sub(a, [0] * shift + poly_scale(b, scalar, p), p)
    return trim(q), a


def bezout(a, b, p):
    r, s = a, b
    u, v, w, x = [1], [0], [0], [1]
    while s != [0]:
        q, rem = divrem(r, s, p)
        r, s = s, rem
        u, w = w, sub(u, poly_mul(q, w, p), p)
        v, x = x, sub(v, poly_mul(q, x, p), p)
    assert r != [0]
    z = pow(r[-1], -1, p)
    r, u, v = (poly_scale(t, z, p) for t in (r, u, v))
    assert poly_add(poly_mul(a, u, p), poly_mul(b, v, p), p) == r
    return r, u, v


def kernel(matrix, p):
    work = [row[:] for row in matrix]
    pivots = []
    for col in range(len(work[0])):
        i = len(pivots)
        hit = next((j for j in range(i, len(work)) if work[j][col]), None)
        if hit is None:
            continue
        work[i], work[hit] = work[hit], work[i]
        z = pow(work[i][col], -1, p)
        work[i] = [u*z % p for u in work[i]]
        for j, row in enumerate(work):
            if j != i and row[col]:
                work[j] = [(u-row[col]*v) % p for u,v in zip(row, work[i])]
        pivots.append(col)
    basis = []
    for free in sorted(set(range(len(work[0]))) - set(pivots)):
        v = [0] * len(work[0])
        v[free] = 1
        for i, pivot in enumerate(pivots):
            v[pivot] = -work[i][free] % p
        assert not any(mv(matrix, v, p))
        basis.append(v)
    return basis


def trace_row(target, g, n, p):
    # All three marked branches, including the quadratic/cubic non-split cases.
    modulus = [(-4096) % p, 768 % p, (60-108*target) % p, 1]
    def mul(a, b):
        return divrem(poly_mul(a, b, p), modulus, p)[1]
    def power(a, exponent):
        if exponent < 0:
            common, a, _ = bezout(a, modulus, p)
            assert common == [1]
            exponent = -exponent
        out = [1]
        while exponent:
            if exponent % 2:
                out = mul(out, a)
            a = mul(a, a)
            exponent //= 2
        return out
    z = [0, 1]
    den = mul(power(sub(z, [16], p), 2), poly_add(z, [32], p))
    pref = mul(mul(sub(z, [1], p), power(z, 2-g)), power(den, -1))
    two_z_one = poly_add([1], poly_scale(z, 2, p), p)
    value = mul(mul(sub([4], z, p), power(two_z_one, 2)),
                power(poly_scale(z, 27, p), -1))
    vz = [power(value, i) for i in range(n//2+1)]
    row = []
    for j in range(n):
        even, odd = [0], [0]
        for i in range(j//2+1):
            even = poly_add(even, poly_scale(vz[i], comb(j, 2*i), p), p)
            if 2*i+1 <= j:
                odd = poly_add(odd, poly_scale(vz[i], comb(j, 2*i+1), p), p)
        mixed = poly_add(even, poly_scale(mul(two_z_one, odd), pow(3,-1,p), p), p)
        element = poly_scale(mul(pref, mixed), pow(2,-j,p), p)
        trace = sum(coef(mul(element, power(z, d)), d) for d in range(3)) % p
        newton = [3, -modulus[2], modulus[2]**2-2*modulus[1]]
        assert trace == sum(x*y for x,y in zip(element, newton)) % p
        row.append(trace)
    return row


def cartier(p, n, m):
    q0 = comb(m,n) % p
    q = [q0*comb(n,j)**2*pow(comb(2*n+2+j,j),-1,p) % p for j in range(n+1)]
    assert q[-1] == 1 and sum(q) % p == -q0 % p
    h = poly_mul(r_power(4*n+2,p), ppower(q,p-3,p), p)
    ac = [[coef(h,p*i+4*n+4-j) for j in range(n+1)] for i in range(n)]
    bc = [[coef(h,p*i-j) for j in range(n)] for i in range(n+1)]
    assert rank(ac,p) == rank(bc,p) == n
    return q, ac, bc


def check_marked(p, n, m, q, ac, bc, basis):
    # Independently transport each actual special input through BOTH first-PD arrows.
    f = Fp2(p)
    qprime = poly_derivative(q,p)
    def data(s):
        c = f.pow(s,3)
        r = f.sub(f.one,c)
        ap = f.add(f.poly(q,c),f.mul(f.mul(f.c(3),c),f.poly(qprime,c)))
        return r, ap
    nodes = []
    for i in range(p):
        for j in range(p):
            s = (i,j)
            if f.mul(s,f.poly(q,f.pow(s,3))) == f.zero:
                nodes.append(s)
    assert len(nodes) == 3*n+1 and (0,0) in nodes
    pdata = []
    for s in nodes:
        t = f.pow(s,p)
        r, ap = data(s)
        rt, apt = data(t)
        bs = f.mul(f.c(2),f.mul(f.pow(r,n+2),ap))
        square = f.mul(bs,bs)
        assert square != f.zero and square[1] == 0
        # (1233.3) at the actual conjugate; cancel only the common factor -m.
        factor = f.div(f.mul(f.c(2),f.mul(rt,apt)),f.mul(square,ap))
        pdata.append((s,t,factor))
    for v in basis:
        middle = mv(bc,v,p)
        end = mv(ac,middle,p)
        for source, image, in_shift, out_shift in ((v,middle,2,0),(middle,end,0,2)):
            dsource = dop(bpoly(source,in_shift),p)
            target = bpoly(image,out_shift)
            for s,t,factor in pdata:
                assert f.poly(target,t) == f.mul(factor,f.poly(dsource,s))
    return nodes


def profiles(p,k,q):
    # Input R(b^3)=B^j. Period and Abel rows are BOTH on the same B=1-X chart.
    n, half, sixth = k-1, pow(2,-1,p), pow(6,-1,p)
    f,g = [1],[1]
    for j in range(1,k+1):
        f.append(f[-1]*(j-1+sixth)**2*pow(j*(j-1+4*sixth),-1,p) % p)
        g.append(g[-1]*(j-1+half)**2*pow(j*(j-1+8*sixth),-1,p) % p)
    v = spower(smul(g,sinv(f,k,p),k,p),3,k,p)
    weight = smul(spower(f,-half % p,k,p),spower(g,-5*half % p,k,p),k,p)
    a1 = sum(q) % p
    periods_literal = periods(q,p,n)[1]
    rows = []
    for j in range(n):
        weight_j = smul(weight,r_power(j,p),k,p)
        assert weight_j[k] == a1*periods_literal[j] % p
        # Divide the polynomial in y by its universal factor y BEFORE taking minors.
        rows.append([3*pow(4,-1,p)*comb((p-1)//2,3*i)
                     *smul(weight_j,spower(v,i,k,p),k,p)[k-i] % p
                     for i in range(1,k)])
    return rows, periods_literal


def profile_on(rows, v, p):
    return trim(mv(transpose(rows),v,p))


def det3(rows, cols, p):
    u,v,w = [[row[i] for i in cols] for row in rows]
    out = [0]
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        out = poly_add(out,poly_mul(u[i],sub(poly_mul(v[j],w[k],p),
                                             poly_mul(v[k],w[j],p),p),p),p)
    return out


def minor_certificate(rows, p):
    out, steps = [], []
    current = [0]
    for cols in combinations(range(len(rows[0])),3):
        minor = det3(rows,cols,p)
        if minor == [0]:
            continue
        out.append({"columns":cols,"coefficients":minor})
        if current != [1] and (current == [0] or divrem(minor,current,p)[1] != [0]):
            new,u,v = bezout(current,minor,p)
            steps.append({"index":len(out)-1,"old":current,"old_weight":u,
                          "minor_weight":v,"gcd":new})
            current = new
    if current != [0]:
        assert all(divrem(entry["coefficients"],current,p)[1] == [0] for entry in out)
    origin = 0
    while len(current)>1 and current[0]==0:
        current = current[1:]
        origin += 1
    return {"nonzero_minors":out,"bezout_chain":steps,
            "gcd":[0]*origin+current,"origin_order":origin,"away_from_origin":current}


def one_prime(p):
    assert p in (47,59,83)
    g,k,m = (p+1)//12,(p+1)//6,(p-1)//2
    n = k-1
    targets = list(range(2,g+1))
    trace = [trace_row(z,g,n,p) for z in targets]
    assert rank(trace,p) == g-1
    basis = kernel(trace,p)
    assert len(basis)==g
    validation_targets = [g+1,g+2,g+3]
    for z in validation_targets:
        extra = trace_row(z,g,n,p)
        assert not any(mv(basis,extra,p))
    q,ac,bc = cartier(p,n,m)
    q2 = mm(ac,bc,p)
    nodes = check_marked(p,n,m,q,ac,bc,basis)
    jets,period = profiles(p,k,q)
    assert rank([mv(transpose(jets),v,p) for v in basis],p) == g
    vectors = [basis]
    for j in range(2):
        vectors.append([mv(q2,v,p) for v in vectors[-1]])
        assert rank(vectors[-1],p)==g
        assert not any(any(mv(trace,v,p)) for v in vectors[-1])
    rows = [[profile_on(jets,v,p) for v in layer] for layer in vectors]
    real_period = [mv(layer,period,p) for layer in vectors]
    full_period = [period]
    for j in range(2):
        full_period.append(mv(transpose(q2),full_period[-1],p))
    certified = minor_certificate(rows,p)
    return {"p":p,"g":g,"old_B_nodes":nodes,"Qj":q,
            "negative_special_trace_targets":targets,"trace":trace,
            "extra_trace_targets":validation_targets,"negative_special_basis":basis,
            "Q2_negative":q2,"restricted_M_powers_images":vectors[1:],
            "negative_profile_over_y_rows":rows,"minors":certified,
            "L_Qeven012_on_special":real_period,"special_period_rank":rank(real_period,p),
            "L_Qeven012_full":full_period,"full_period_rank":rank(full_period,p),
            "full_rank_dplus2_no_nonzero_geometric_common_root_by_abel":
                certified["away_from_origin"]==[1],
            "full_rank_dplus2_impossible_by_constant_period":rank(full_period,p)==3}


if __name__ == "__main__":
    for prime in (47,59,83):
        print(json.dumps(one_prime(prime),sort_keys=True,separators=(",",":")),flush=True)

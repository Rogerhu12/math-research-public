"""Directed local Green shells and third angular trace for the positive continuum."""
import argparse
import base64
import bisect
import decimal
import gzip
import hashlib
import io
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


UNIT = 1 << 100
ALPHA = Q(6890507429876859, 9007199254740992)
L, A, R = Q(9, 10), Q(55, 32), Q(25, 8)
X = Q("2e-7")
D = decimal.Decimal
decimal.getcontext().prec = 55


def sha(b):
    return hashlib.sha256(b).digest()


def pinned(path, digest):
    b = Path(path).read_bytes()
    assert sha(b).hex() == digest
    return b


def ceil(x):
    return -(-x.numerator // x.denominator)


def upper(x):
    return ceil(UNIT * x)


def mul(a, b):
    return (a*b + UNIT-1)//UNIT


def sqrtup(x):
    return Q(1+math.isqrt(x.numerator*UNIT**2//x.denominator), UNIT)


def exp_pair(x):
    # Decimal.exp is correctly rounded. Widen the rational input and both outputs.
    assert x >= 0
    w = D(x.numerator)/D(x.denominator)
    lo = Q((-w.next_plus()).exp().next_minus())
    hi = Q((-w.next_minus()).exp().next_plus())
    return min(UNIT, upper(hi)), min(UNIT, UNIT-(UNIT*lo).__floor__())


def native_lower(row, key):
    c, _, h = row["bounds"][key]["lower"].strip("[]").split()
    val = Q(c)-Q(h)
    assert val > Q(".86") and Q(h) < Q("1e-30")
    return Q((val*UNIT).__floor__(), UNIT)


def donors(path):
    raw = pinned(path, "658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab")
    assert len(raw) == 19396957
    chain = bytes(32)
    result = []
    n = 0
    prev = None
    for line in raw.splitlines():
        marker = b" R150_PRIMITIVE_MOMENT "
        if marker not in line:
            continue
        obj = json.loads(line.split(marker,1)[1])
        p = obj["record"]
        z = base64.b64decode(p["base64"],validate=True)
        data = gzip.decompress(z)
        assert sha(z).hex()==p["gzip_sha256"] and len(data)==p["bytes"] and sha(data).hex()==p["sha256"]
        idx, _, _, a, b, seg, _, _, _, g, _ = json.loads(data)
        chain=sha(chain+sha(data))
        a,b=Q(a),Q(b)
        assert idx==n==obj["ordinal"] and chain.hex()==obj["chain"] and (prev is None or prev==a) and a<b
        assert len(g)==3 and all(type(x) is int and x>=0 for x in g)
        prev=b; n+=1
        if seg==1:
            result.append((a,b,[Q(v,2**112) for v in g]))
    assert n==4656 and len(result)==1347 and result[0][0]==L and prev==R
    assert chain.hex()=="fa8f3f56dd91cb7ea7368d779dae9669a44049c75650f95a1d16776b2d6a6e50"
    return result


def cubic(path):
    raw = pinned(path, "314a6846ef2b5a257ddf20068332d105a7707b5aef27026f30477a47984eec4c")
    saved=np.load(io.BytesIO(gzip.decompress(raw)),allow_pickle=False)
    nodes=list(map(Q,saved["radial_nodes"]))
    coeff=saved["piece_coefficients"]
    assert len(nodes)==761 and coeff.shape==(4,760,65) and nodes[0]<L and nodes[-1]==R
    qvals=[]
    for k,(l,r) in enumerate(zip(nodes,nodes[1:])):
        h=r-l
        assert h>0
        mag=[]
        for j in range(65):
            c3,c2,c1,c0=map(lambda t:abs(Q(t)),coeff[:,k,j])
            mag.append(c0+h*(c1+h*(c2+h*c3)))
        u=ALPHA*sum(mag[:32])+Q("5e-18")
        v=ALPHA*sum(mag[32:])+Q("5e-18")
        if r>L:
            assert v<Q(".05")
        qvals.append(max(2*u,u*u+Q("1.334")*v+Q(".231")*v*v))
    return nodes,qvals


def trace(orders,don):
    row=next(x for x in orders["observations"] if Q(x["radial_interval"][0])==Q(27,16))
    a,b,c,d=map(Q,row["weighted_physical_orders"])
    starts=list(map(Q,row["starts_in_original_radius"]))
    assert len(starts)==4 and starts[3]<=A
    g0=max(j[0] for l,r,j in don if r>starts[1]-Q("1e-24"))
    g1=max(j[1] for l,r,j in don if r>starts[2]-Q("1e-24"))
    v0,v1=Q("3.20")*a,Q("3.20")*b
    v2=(Q("3.20")*Q(".683")*c+Q("4.14")*g0*v1/Q("2.10"))/Q(".682")+Q("2e-10")
    scale=max(Q("3.20"),v2/(c-Q("1e-24")))
    extra=Q("2.062")*9*440*Q(".057")*X*v2+2*((Q("5.55")*g1+8*Q(".057")*g0)*v1+12*X*g0*v2)/Q("2.10")
    top=30*Q("24.4")*X+50*440*X**2
    assert Q("2.062")*top<Q(".001")
    aff=Q("3.5e-14")*144**2*12
    assert aff**2<Q("1e-8")**2*Q("1.95")*Q(".682")
    v3=(scale*Q(".683")*d+extra)/Q(".682")+Q("1e-8")
    rinv=sqrtup(1/Q("2.10"))
    n0,n1,n2,n3=(x*rinv for x in (v0,v1,v2,v3))
    h2=(Q("2.025")+3*Q("24.4")*X)*n2+Q("3.20")*Q(".683")*c*rinv/Q("2.062")
    h3=(Q("2.025")+top)*n3+scale*Q(".683")*d*rinv/Q("2.062")+9*440*Q(".057")*X*n2
    radial=14*(h3+n3+3*n2+h2)+scale*Q(".683")*d*sqrtup(Q(14))/2
    radial+=(Q("5.55")*g1+8*Q(".057")*g0)*n1+12*X*g0*n2+Q(".454")*Q(".334")*g0*n3
    return sqrtup(n2*n3/(R-A)+2*n3*radial)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("native","orders","primitive","part004"):
        ap.add_argument(name)
    opt=ap.parse_args()
    native=json.loads(gzip.decompress(pinned(opt.native,"ad6efc2a226131245ff4197a0b5da2843578224368a340f7a50d383c03a1819b")))
    orders=json.loads(pinned(opt.orders,"43a40084c4ffbcbce6ad59aabfff31363a88a8cd733ca7a608b1a70f271a5a64"))
    don=donors(opt.primitive)
    nodes,qvals=cubic(opt.part004)
    rows=native["reference_rows"]
    cb=[Q(rows[0]["interval"][0])]+[Q(z["interval"][1]) for z in rows]
    gb=[don[0][0]]+[b for _,b,_ in don]
    assert len(rows)==949 and cb[0]==gb[0]==L and cb[-1]==gb[-1]==R
    assert all(cb[i]==Q(z["interval"][0]) for i,z in enumerate(rows))
    rates=[(native_lower(z,"D_rate"),native_lower(z,"C_rate")) for z in rows]
    grid=sorted({L,A,R,*gb,*cb,*[n for n in nodes if L<n<R]})
    cells=[]
    for l,r in zip(grid,grid[1:]):
        i,j,k=(bisect.bisect_right(knots,l)-1 for knots in (cb,gb,nodes))
        assert r<=min(cb[i+1],gb[j+1],nodes[k+1])
        q=qvals[k]*X+Q("6.001")*Q("2.022")*(X**2+Q("2e-9")**2)
        cells.append((r-l,*rates[i],q,don[j][2][0]))
    start=grid.index(A)
    left=Q("1.06e-7")
    back_weight=Q("6.01")+(42+Q("6.01")*Q("1.39"))*Q(".824")
    front_weight=42+Q("6.01")*Q("1.39")
    low=[upper(back_weight*Q("5.5e-12")+Q("36.5")*Q("6.553e-10")+Q("1e-10"))]*(len(cells)-start)
    bins=[1,2,4,8,15,27,49,65]
    for a,b in zip(bins,bins[1:]):
        m=4*a
        ratio=Q(b-1,a)
        mult=sqrtup(Q(2*(b-a)))
        for direction in (0,1):
            # Fixed m|rate| exponential, weighted source and exact one-cell scalar comparison.
            reverse=direction==0
            ids=range(len(cells)-1,-1,-1) if reverse else range(len(cells))
            W=back_weight if reverse else front_weight
            amp=mul(upper(W*mult),upper(left)) if not reverse else 0
            for ix in ids:
                h,dr,cr,q,g0=cells[ix]
                rate=dr if reverse else cr
                coeff=Q("1.431") if reverse else Q("4.900")
                fo=Q(".365") if reverse else Q(".32")
                source=upper(W*mult*(ratio*coeff*q+fo*g0/(m*rate)))
                e,mine=exp_pair(m*rate*h)
                nxt=mul(e,amp)+mul(mine,source)
                if ix>=start:
                    low[ix-start]+=max(amp,nxt)
                amp=nxt
    high=trace(orders,don)
    tail=sqrtup((Q("6.01")**2+42**2)/2048)*high/64**2
    bound=Q(max(low),UNIT)+tail
    print("cells", len(cells), "lower_endpoint", A, "h5/2", float(high), "low", float(Q(max(low),UNIT)), "tail",float(tail),"pointwise",float(bound))
    assert bound<Q("5.6e-7")


if __name__=="__main__":
    main()

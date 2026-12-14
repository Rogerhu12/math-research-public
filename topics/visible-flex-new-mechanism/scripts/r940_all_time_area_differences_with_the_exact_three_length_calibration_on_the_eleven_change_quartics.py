"""Area ranges relative to the actual first pose on the physical
three-length calibration over every quartic link. All imported moments
are enclosed intervals. Keep the cofactor independent of the pose.
"""
from flint import arb as A,ctx
import json,hashlib
from pathlib import Path
ctx.prec=160
zero=A(0);one=A(1);UNIT=A(0,1)

def hull(row):
    h=row[0]
    for x in row[1:]:h=h.union(x)
    return h

def bisect(row):
    a=[];b=[]
    while row:
        a.append(row[0]);b.append(row[-1])
        row=[(x+y)/2 for x,y in zip(row,row[1:])]
    return a,b[::-1]

def children(rows,n):
    if not n:
        yield rows
    else:
        q=[bisect(row) for row in rows]
        for side in range(2):
            yield from children([p[side] for p in q],n-1)

def main():
    total=json.loads(Path("mirror-polynomial-moments.json").read_text())
    total=[[[[A(v) for v in row] for row in comp] for comp in edge] for edge in total]
    assert len(total)==3 and all(len(edge)==2 for edge in total)
    assert all(len(comp)==71 and all(len(row)==9 for row in comp) for edge in total for comp in edge)
    data=[json.loads(Path("area"+str(j)+".json").read_text()) for j in range(2)]
    assert sorted(j for p in data for j in p['angles'])==list(range(240))
    assert sum(p['changed'] for p in data)==960
    n=2+3*9*71
    assert all(len(p['integrals'])==n for p in data)
    T=[sum((A(l).union(A(r)) for l,r in entries),zero)
        for entries in zip(*(p['integrals'] for p in data))]
    old=[row[0][0][0]+row[1][0][0] for row in total]
    ratio=((one+A('.00007475'))/(one-A('.00007475'))).sqrt()
    slack=(ratio-one)**2/2
    targets=[A('2.286702'),A('2.286702'),A('1.534398')]
    radius=A('.000036')
    C=A(11)
    margin=C*radius**2
    minimum=A(1);maximum=A(0);worst=A(0);first=None
    def enclosure(terms):
        L=[];share=[]
        for i in range(3):
            l,r=terms[2*i:2*i+2]
            z=hull([x+y for x,y in zip(l,r)])
            length=(old[i]+z)/2-old[i]*slack*(one+UNIT)/2
            p=hull(l)/length*((ratio+1/ratio)/2+UNIT*(ratio-1/ratio)/2)
            assert length>0 and p>0 and p<1
            L.append(length);share.append(p)
        a,b,d=share
        u,v,w=[(q/l).log() for q,l in zip(targets,L)]
        z=(d*u/a+(1-d)*v/b-w)/(d*(1-a)/a+(1-d)*(1-b)/b)
        x=(u-(1-a)*z)/a;y=(v-(1-b)*z)/b
        return [x,y,z],min(q.lower() for q in share+[1-q for q in share])
    delta=A('.000222')
    assert ratio*ratio*(2*radius).exp()<one+delta
    spread,area=T[:2]
    err=(delta*spread+delta**2*area/(2*(one-delta))).upper()
    upper=area.upper()*(one+delta)
    print("REMAINDER","spread",str(spread),"area upper",str(upper),"loss",str(err),flush=True)
    def price(rows):
        angles,share=enclosure(rows[:6])
        p=rows[6:]
        z=hull([u+v+w for u,v,w in zip(*p)])
        return z+sum((hull(row)*((2*(alpha+UNIT*margin)).exp()-one) for row,alpha in zip(p,angles)),zero)

    bounds=[]
    for k in range(71):
        u=2+27*k
        terms=[v[k] for edge in total for v in edge]+[T[u+j:u+27:3] for j in range(3)]
        if k==0:first=price([[v[0]] for v in terms])
        if k==38:
            right=[bisect(row)[1] for row in terms]
            high=price([[bisect(row)[0][-1]] for row in right])
        if k==53:low=price([[v[0]] for v in terms])
        bounds.append(hull([price(y)-first for y in children(terms,7)])+UNIT*2*err)
    lo=min(range(71),key=lambda k:float(bounds[k].lower()))
    hi=max(range(71),key=lambda k:float(bounds[k].upper()))
    charge=max(abs(v).upper() for v in bounds).upper()
    gap=high-low+UNIT*2*err
    lower=(gap.lower()/(2*upper)).lower()
    print("RANGE",lo,str(min(v.lower() for v in bounds)),hi,str(max(v.upper() for v in bounds)),
           "charge",str(charge),"per 340",str(charge/A('.00034')),flush=True)
    print("GAP",str(high),str(low),str(gap),"ppm floor",str(lower*10**6),flush=True)
    raw=json.dumps(dict(bounds=[(str(q.lower()),str(q.upper())) for q in bounds],
          gap=str(gap),lower=str(lower),charge=str(charge)),separators=(',',':')).encode()
    Path("calibrated-range.json").write_bytes(raw)
    print("RANGE_HASH",hashlib.sha256(raw).hexdigest(),flush=True)

if __name__=='__main__':main()
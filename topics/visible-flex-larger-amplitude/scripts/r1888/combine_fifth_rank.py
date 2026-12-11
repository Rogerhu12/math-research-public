"""Combine the seven original Cauchy envelopes without re-evaluating geometry."""
import json
from pathlib import Path
from flint import arb,ctx
ctx.prec=175
D=[json.loads(next(Path('parts',str(i)).glob('*')).read_text()) for i in range(7)]
orders=D[0]['orders'];raw=[[arb(s) for s in obj['outputs']] for obj in D]
mid=arb(422)/100000000;h=arb(246)/100000000;R=arb(1)/64;strip=arb(1)/16;n=640
qerr=[2*m/((strip*n).exp()-1) for m in raw[5]]
derr=[32*M*(h/(R-h))**5*R/(R-h) for M in raw[6]]
xn=[arb(j-2)/2 for j in range(5)];series=[]
for j,o in enumerate(orders):
    yy=[raw[k][j]+arb(0,qerr[j].upper()) for k in range(5)];co=[yy[0]]
    for m in range(1,5):
        yy=[(yy[k+1]-yy[k])/(xn[k+m]-xn[k]) for k in range(len(yy)-1)];co.append(yy[0])
    series.append(co)
out=[];unresolved=[]
for k in range(128):
    x=(-1+arb(2*k)/128).union(-1+arb(2*(k+1))/128);row=[]
    for j,co in enumerate(series):
        p=co[-1]
        for i in reversed(range(4)):p=p*(x-xn[i])+co[i]
        p+=arb(0,derr[j].upper())
        if not p.is_finite():raise ValueError(('invalid',j,k))
        row.append(p)
    signed=[orders[i] for i,p in enumerate(row) if p>0 or p<0]
    if not signed:unresolved.append(k)
    out.append(dict(part=k,orders=signed,values=[str(p) for p in row]))
result=dict(orders=orders,unresolved=unresolved,qError=[str(z) for z in qerr],dError=[str(z) for z in derr],
    entire=[str(raw[0][j].union(raw[4][j])) for j in range(len(orders))],ranges=out)
print('UNIFORM_FIXED_BOOST_FIFTH_RANK',len(unresolved),out[0],out[-1],flush=True)
Path('uniform-fifth-rank.json').write_text(json.dumps(result))

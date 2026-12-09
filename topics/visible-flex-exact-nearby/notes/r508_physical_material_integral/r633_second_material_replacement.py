"""The full distributional charge for changing the quadratic test coefficient on 18 elements."""
import argparse
import hashlib
import io
import json
from fractions import Fraction as F
from math import comb, isqrt
from zipfile import ZipFile

import numpy as np

SMOOTH='7323d79f4ef01e686c8cb260d9d1640dd57f913dda0ab103defa5594c5ea3a3c'
BAND='e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528'
RAW='4abf34c088b02738c5cc81f940294878221b609c7844274a212bf8430faf33c1'
ENERGY=F('7.158933e-10')**2
PATCHES=[(3031, ('1.532128','.387472','.813438931','1.147581116','.015745872','2.8448169e-7','6.5433806e-8')),
         (3076, ('1.573121','.388912','.820368438','1.141109708','.018610249','2.8132653e-7','6.5182765e-8'))]


def take(path,name,sha):
    with ZipFile(path) as z:
        p,=[k for k in z.namelist() if k.split('/')[-1]==name]
        b=z.read(p)
    if hashlib.sha256(b).hexdigest()!=sha:raise ValueError('different input '+name)
    return b


def up(x,n=22):
    return F(-(-F(x)*10**n).__floor__(),10**n)


def sqrt_up(x):
    z=isqrt((x.numerator*10**60)//x.denominator)
    return F(z+int(z*z*x.denominator<x.numerator*10**60),10**30)


def material_rows(z,width):
    # Signed degree-six Bernstein controls in the original, unnormalized cosine convention.
    def leg(k,i):
        return sum((F((-1)**(k-j)*comb(k,j)**2*comb(6-k,i-j),comb(6,i))
                    for j in range(k+1) if 0<=i-j<=6-k),F(0))
    shapes=[[F(6-i,6),F(i,6)]+[(leg(k,i)-leg(k-2,i))/(2*k-1) for k in range(2,7)] for i in range(7)]
    raw=[[F(float(x)) for x in row] for row in z]
    controls=[[sum(c*x for c,x in zip(row,col)) for col in zip(*raw)] for row in shapes]
    def differentiate(ctl):
        m=F(len(ctl)-1)/width
        return [[m*(y-x) for x,y in zip(lo,hi)] for lo,hi in zip(ctl,ctl[1:])]
    dt=differentiate(controls);dd=differentiate(dt)
    def angle(ct,d):
        return up(max(sum(abs(v)*(3*j)**d for j,v in enumerate(c)) for c in ct))
    return dict(value=angle(controls,0),qt=angle(dt,0),qa=angle(controls,1),qtt=angle(dd,0),
                qta=angle(dt,1),qaa=angle(controls,2),left=dt[0],right=dt[-1])


def chi_at(t,knots):
    a,b,c,d=knots
    u=max(F(0),min(F(1),(t-a)/(b-a),(d-t)/(d-c)))
    return u*u*(3-2*u)


def knapsack(prices,energy):
    total=F(0);spent=F(0)
    for weight,capacity in sorted(prices,reverse=True):
        e=min(energy-spent,capacity);total+=weight*e;spent+=e
        if spent==energy:break
    return total


def main(smooth,bands):
    with np.load(io.BytesIO(take(smooth,'smooth.npz',SMOOTH)),allow_pickle=False) as a:
        assert a['mask'].all()
        first=int(a['first']);nodes=list(map(lambda v:F(float(v)),a['nodes']))
        z=a['polynomials'][:,0]
    band={x['cell']:x for x in map(json.loads,take(bands,'two-band-material-returns.jsonl',BAND).splitlines())}
    raw={x['cell']:x for x in map(json.loads,take(bands,'raw-path-all.jsonl',RAW).splitlines())}
    body=[[],[]];jumps=[F(0),F(0)];result=[]
    for start,geometry in PATCHES:
        w,u,J,W,K,hs,ha=map(F,geometry)
        grad2=(hs**2+ha**2)*w*w*F('1.00001')**2
        nd=nodes[start-first:start-first+10]
        knots=[nd[k] for k in (0,3,6,9)]
        previous=None;local=[[],[]];fees=[F(0),F(0)];measure=[F(0),F(0)];records=[]
        for index in range(start,start+9):
            i=index-start;l,r=nd[i:i+2]
            controls=[material_rows(z[index-first,:,:,q],r-l) for q in range(2)]
            parts=raw[index]['parts'];physical=band[index]['physicalPieces'];alpha=F(1)+F(raw[index]['alpha']['alphaDelta'])
            def difference(v):return alpha*max(F(v['deltaU']),F(v['pathDeltaU']))
            if F(parts[0][0])!=l or F(parts[-1][1])!=r or F(physical[0]['l'])!=l or F(physical[-1]['r'])!=r:
                raise ValueError('different original cell intervals')
            if previous:
                for q in range(2):
                    ds=[v-w0 for v,w0 in zip(controls[q]['left'],previous[0][q]['right'])]
                    jl=sqrt_up(sum(v*v*(F(1,2) if j else F(1)) for j,v in enumerate(ds)))
                    weight=min(previous[1],difference(parts[0][3])*F(physical[0]['a']))
                    fees[q]+=chi_at(l,knots)*weight*grad2*jl
            previous=controls,difference(parts[-1][3])*F(physical[-1]['a'])
            width=F(0);cell=[]
            for x,y,label,v in parts:
                for p in physical:
                    left=max(F(x),F(p['l']));right=min(F(y),F(p['r']))
                    if right<=left:continue
                    width+=right-left;chi=max(chi_at(left,knots),chi_at(right,knots))
                    # No original cell crosses either plateau endpoint.
                    if l<knots[1]<r or l<knots[2]<r:raise ValueError('cutoff split missing')
                    A,B,C=map(F,(p['a'],p['b'],p['cRaw']))
                    V=J*(2*K+3*F(p['force'])/W)
                    bt=u*(A+C)+V*F('1.54')*w
                    ba=2*u*B+V*F('.72')*w
                    delta=difference(v)
                    for q,t in enumerate(controls):
                        divergence=A*t['qtt']+2*B*t['qta']+C*t['qaa']+bt*t['qt']+ba*t['qa']
                        weight=up(chi*delta*divergence,13)
                        capacity=(right-left)*grad2
                        local[q].append((weight,capacity))
                        cell.append((q,label,float(weight)))
                # Coincident physical sub-endpoints have zero measure.
            if width!=r-l:raise ValueError('incomplete joint physical cover')
            records.append(dict(cell=index,wiener=[str(t['value']) for t in controls],
                                six=[[str(t[k]) for k in ('value','qt','qa','qtt','qta','qaa')] for t in controls],
                                pieceWeight=[[q,label,w0] for q,label,w0 in cell]))
        for q in range(2):
            body[q]+=local[q];jumps[q]+=fees[q]
        result.append(dict(start=start,jumps=[str(up(f)) for f in fees],records=records,
                           regular=[str(up(knapsack(t,ENERGY))) for t in local]))
    totals=[dict(body=str(up(knapsack(body[q],ENERGY))),jumps=str(up(jumps[q])),
                 all=str(up(knapsack(body[q],ENERGY)+jumps[q]))) for q in range(2)]
    print(json.dumps(dict(totals=totals,inputs=[SMOOTH,BAND,RAW],patches=result),sort_keys=True))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('smooth');p.add_argument('bands')
    a=p.parse_args();main(a.smooth,a.bands)

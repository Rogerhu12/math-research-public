"""Real complete angular prices for the second physical primitive at R580."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from r508_material_scalar import Ball, Scalar, ballstack, dot_matrix, root_table

def interval(lo, hi):
    return Ball.endpoints(np.nextafter(lo, -np.inf), np.nextafter(hi, np.inf))

def clipped(value, lo, hi):
    lower, upper = value.hull()
    lower = np.maximum(np.nextafter(lower, -np.inf), lo)
    upper = np.minimum(np.nextafter(upper, np.inf), hi)
    if np.any(lower > upper):
        raise ValueError("inconsistent scalar enclosure")
    return interval(lower, upper)

def evaluate(coefficients, value):
    answer = coefficients[-1]
    for c in reversed(coefficients[:-1]):
        answer = answer * value + c
    return answer

def scalar_values(data, i, left, right):
    v, p, size, acc = data.data(i)
    time = interval(left, right)
    d = time - data.times[i]
    x = d / size
    vv = (evaluate([c / ((j+1)*(j+2)) for j,c in enumerate(acc)], x) * d + p)*d+v
    pp = evaluate([c/(j+1) for j,c in enumerate(acc)], x)*d+p
    width = Ball(6.)-Ball(5.05)
    if left >= 6.:
        vv = vv + data.ca*((time-6.)*width/140+width*width/280)-data.cb*(width*width/2520)
        pp = pp + data.ca*(width/140)
    elif right > 5.05:
        if left < 5.05 or right > 6.:
            raise ValueError("bubble boundary")
        t = (time-5.05)/width
        for vec, co in ((data.ca,[0,0,0,1,-3,3,-1]),(data.cb,[0,0,0,-1,5,-9,7,-2])):
            vv = vv+vec*(width*width*evaluate([Ball(0.),Ball(0.)]+[Ball(c)/((j+1)*(j+2)) for j,c in enumerate(co)],t))
            pp = pp+vec*(width*evaluate([Ball(0.)]+[Ball(c)/(j+1) for j,c in enumerate(co)],t))
    return vv,pp

def basis(orders, n):
    c,s=root_table(n)
    j=np.arange(orders)[:,None]
    slots=(j*np.arange(n)[None,:])%n
    radius=np.nextafter(np.pi/n+1e-14, np.inf)
    rad=np.minimum(2.,radius*j)*(1+1e-13)+1e-298
    C=Ball(c.c[slots],c.r[slots]+rad)
    S=Ball(s.c[slots],s.r[slots]+rad)
    c=Ball(c.c,c.r+radius*(1+1e-13))
    s=Ball(s.c,s.r+radius*(1+1e-13))
    a=Ball(.43)
    A=(1+a*a)/(1-a*a);B=(2*a)/(1-a*a)
    dy=3*(A+B*c);ddy=-3*B*s*dy
    dddy=-3*B*(c*dy*dy+s*ddy)
    f1=-S*j;f2=-C*(j*j);f3=S*(j*j*j)
    return [C,f1*dy,f2*(dy*dy)+f1*ddy,
            f3*(dy*dy*dy)+3*f2*dy*ddy+f1*dddy]

def inputs(data, exterior, aligned):
    for path, expected in ((exterior,'c716a90b7d1a5bfe8fb4e883f64fbc3e1a0935a33c5e4c0bca3fbfb8eb204638'),
                           (aligned,'5d7d6568676470e16719608a7f25b578661e21c4cb50cc1be0e13de1467fe806')):
        if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError("different R580 clock data")
    e=json.loads(exterior.read_text())
    out=[(c['l'],c['r'],c['w'],c['u'],c['i']) for c in e]
    for side, rows in enumerate(json.loads(aligned.read_text())):
        root=interval(*rows[0]['root'])+Ball(0., rows[0]['rootShift'])
        lo=min(c['l'] for c in e);hi=max(c['r'] for c in e)
        aa,bb=(float(root.hull()[0])-2e-12,lo) if not side else (hi,float(root.hull()[1])+2e-12)
        if max(abs(aa-np.mean(rows[0]['root'])),abs(bb-np.mean(rows[0]['root'])))>.00085:
            raise ValueError("germ coverage")
        ww=[min(c['w'][0] for c in rows)*(1-1e-8), max(c['w'][1] for c in rows)*(1+1e-8)]
        if max(c['dlogW'] for c in rows)>5e-9:
            raise ValueError("metric ratio")
        uu=[min(c['u'][0][0]+c['deltaU'][0][0] for c in rows)-1e-12,
            max(c['u'][0][1]+c['deltaU'][0][1] for c in rows)+1e-12]
        cuts=[aa,*data.times[(data.times>aa)&(data.times<bb)],bb]
        for l,r in zip(cuts,cuts[1:]):
            out.append((l,r,ww,uu,int(np.searchsorted(data.times,l,'right'))-1))
    out.sort()
    if any(a[1]!=b[0] for a,b in zip(out,out[1:])):
        raise ValueError("physical-time gap")
    return out

def run(folder, exterior, aligned, n):
    data=Scalar(folder/'meta.json',folder/'jets.bin')
    mats=basis(data.jets.shape[1],n)
    rows=inputs(data,exterior,aligned)
    out=np.zeros(3)
    for l,r,wr,ur,i in rows:
        if l<data.times[i] or r>data.times[i+1]:
            raise ValueError("scalar piece")
        v,p=scalar_values(data,i,l,r)
        vals=ballstack([v,p])
        F=[dot_matrix(vals,mm) for mm in mats]
        v=F[0].at(0)+Ball(0.,1.36e-8);p=F[0].at(1)+Ball(0.,6.7e-7)
        a=F[1].at(0)+Ball(0.,4.2e-8);pt=F[1].at(1)+Ball(0.,.0001)
        aa=F[2].at(0)+Ball(0.,.0001);p2=F[2].at(1)+Ball(0.,.007201)
        a3=F[3].at(0)+Ball(0.,.007201)
        w=interval(*wr);u=interval(*ur);w2=w*w
        W=clipped(2*v-(p*p+a*a)/w2,.627,4.426)
        b=clipped(1-(aa+u*p)/w2,.386,7.61)
        M=clipped((pt-u*a)/w2,-1.144,1.144)
        bt=-(a3+u*pt)/w2; Mt=(p2-u*aa)/w2
        G=p*M/b-a
        dG=pt*M/b+p*(Mt-M*bt/b)/b-aa
        sw=W.sqrt();scale=(b/(W*sw)).sqrt()
        ell=G/(w*sw)
        vals=[ell,scale*(2*ell*ell+dG/(w2*b)),scale*ell]
        out=np.maximum(out,[np.max(h.mag()) for h in vals])
    return dict(physicalRows=len(rows),closedAngles=n,ell=out[0],ellDerivativeCombination=out[1],weightedEll=out[2])

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('data',type=Path)
    parser.add_argument('exterior',type=Path);parser.add_argument('aligned',type=Path)
    parser.add_argument('--angles',type=int,default=512);args=parser.parse_args()
    print(json.dumps(run(args.data,args.exterior,args.aligned,args.angles),sort_keys=True))

"""Certify a material patch of the original B metric for the Gauss inverse test."""
import json
import math
from pathlib import Path

from flint import arb, ctx
import coupled as src


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),arb(0))


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def jets(base, poly, spl, c, d):
    rows={key:list(values) for key,values in src.translated(poly,c,d)}
    native=base(c,d)
    for col,key in enumerate([key for key in src.labels if key[1]<=25]):
        v=rows.setdefault(key,[arb(0)]*6)
        for j in range(6):
            v[j]+=native[j,col]
    for K,L,data in spl:
        mat=src.spline(K,L,data,c,d)
        for coord in range(3):
            for i in range(L):
                key=(coord,2*i+(coord!=2))
                v=rows.setdefault(key,[arb(0)]*6)
                for j in range(6):
                    v[j]+=mat[j,coord*L+i]
    coeff={}
    for key,v in rows.items():
        def centered(order):
            a=[v[j]*math.prod(range(j-order+1,j+1))/d**order for j in range(order,len(v))]
            return a[0]+arb(0,sum((abs(z) for z in a[1:]),arb(0)))
        coeff[key]=[centered(j) for j in range(3)]
    return coeff


def main():
    ctx.prec=640
    base=src.native(0,0.)
    poly=src.reverse(src.spectral_position(0,0.,src.load_inputs()))
    spl=[src.shape(0,*e) for e in src.raw_layers()[0]]
    qmax=arb(24)/1000
    levels=[.001,.002,.004,.008,.016,.032,.048,.064]
    points=[src.q(x) for x in [0.,*levels]]
    for knots in [[src.q(x) for x in src.xk]]+[k for k,_,_ in spl]:
        points.extend(x for x in knots if x>0 and x<src.q(levels[-1]))
    import functools
    def compare(x,y):
        if x<y:return -1
        if x>y:return 1
        if x is y or x==y:return 0
        raise ValueError("overlapping distinct knots")
    points.sort(key=functools.cmp_to_key(compare))
    raw=[]
    for x in points:
        if not raw or raw[-1]<x:raw.append(x)
    sub=[]
    for left,right in zip(raw,raw[1:]):
        count=max(1,math.ceil(float(right-left)/.00014))
        for i in range(count):
            sub.append((left+(right-left)*i/count,left+(right-left)*(i+1)/count))
    ang=[]
    for j in range(24):
        # q in [j*qmax/12,(j+1)*qmax/12].
        q=qmax*(2*j+1)/48+arb(0,qmax/48)
        ang.append([( (m*q).cos(),(m*q).sin()) for m in range(211)])
    stats=[dict(k=100.,radial=100.,angular=100.,boxes=0) for _ in levels]
    for ix,(left,right) in enumerate(sub):
        assert left<right
        coeff=jets(base,poly,spl,(left+right)/2,(right-left)/2)
        for trig in ang:
            derivatives=[[arb(0) for _ in range(3)] for _ in range(5)]
            for (h,m),(v,x,y) in coeff.items():
                c,s=trig[m]
                tr,dt=(s,m*c) if h==1 else (c,-m*s)
                derivatives[0][h]+=x*tr
                derivatives[1][h]+=v*dt
                derivatives[2][h]+=y*tr
                derivatives[3][h]+=x*dt
                derivatives[4][h]-=v*m*m*tr
            X,Y,XX,XY,YY=derivatives
            n=cross(X,Y)
            E,G,det=dot(X,X),dot(Y,Y),dot(n,n)
            if not (det>0 and E>0 and G>0):
                raise ValueError("lost the regular chart")
            K=(dot(n,XX)*dot(n,YY)-dot(n,XY)**2)/det**2
            vals=[-K,(det/G).sqrt(),(det/E).sqrt()]
            if trig is ang[0] and (ix<6 or ix%30==0):
                print('LOCAL_K',float(left),str(K),flush=True)
            for edge,row in zip(levels,stats):
                if float(right)<=edge+1e-14:
                    row['boxes']+=1
                    for name,w in zip(['k','radial','angular'],vals):
                        row[name]=min(row[name],float(w.lower())-1e-10)
    out=[]
    for edge,row in zip(levels,stats):
        geom=min(row['radial']*(edge-1e-12),row['angular']*(.024-1e-12))
        m=.33*row['k']; best=None
        if m>0 and geom>0:
            for i in range(1,68):
                a=i*1e-4
                # sinc lower bound of the original marked chord.
                dim=a*(1-(2.529*a)**2/6)
                # tanh layer integral via sin x>=2x/pi; exact mirror-angle bound.
                rot=.001*a+.4*1.75968/(4*64**2)
                inverse=m*dim-rot
                trace=m*geom-1.079*a
                key=min(inverse,trace)
                if best is None or key>best[0]:best=[key,a,inverse,trace]
        out.append(dict(edge=edge,**row,material_radius=geom,window=best))
    print('B_GAUSS_INVERSE',json.dumps(out),flush=True)
    Path('B-gauss-inverse.json').write_text(json.dumps(out,indent=2))
    assert any(a['window'] and a['window'][0]>0 for a in out)


if __name__=='__main__':
    main()

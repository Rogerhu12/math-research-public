"""An exact normal tube for the full flattened and gripped meridian root brackets."""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import argparse
import json
s=importlib.util.spec_from_file_location('tube',Path(__file__).with_name('3f95_short_waist_normal_tube.py'))
T=importlib.util.module_from_spec(s);s.loader.exec_module(T)
q,add,sub,mul,sq,inv,rt,ab,S=T.q,T.plus,T.sub,T.mul,T.sq,T.inv,T.root,T.ab,T.S

def powi(v,n):
    a=q(1)
    for _ in range(n):a=mul(a,v)
    return a

def rows(count):
    w=Q(3,25);delta=Q(9,200);a=Q(3,4);c=Q(5,4);f1=1-delta+2*delta**2/7
    for ch in range(6):
        upper=ch<3
        if ch in (1,4):
            z=mul(c,f1 if upper else -f1)
            count_flat=max(8,count//8)
            for i in range(count_flat):
                k=count_flat-1-i if upper else i
                yield q(1+w*k/count_flat)[0],q(1+w*(k+1)/count_flat)[1],z,z,q(0),q(1 if upper else -1),q(w/count_flat),q(1),q(0)
            continue
        outer=ch in (0,5);ori=1 if ch in (2,5) else -1
        side=1 if outer else -1;R=1+w if outer else 1
        bs=(Q(-389,1000),Q(-387,1000)) if outer else (Q(200,1000),Q(204,1000))
        b=(q(bs[0])[0],q(bs[1])[1])
        xs=sorted({Q(i,count) for i in range(count+1)}|{delta})
        spans=list(zip(xs,xs[1:]));spans=spans if ori==1 else spans[::-1]
        for l,h in spans:
            v=(q(l)[0],q(h)[1]);v2=sq(v);sw=rt(sub(2,v2));iw=inv(sw)
            y=mul(side,mul(v,sw));yp=mul(2*side,mul(sub(1,v2),iw))
            ypp=mul(side,add(mul(-4,mul(v,iw)),mul(2,mul(v,mul(sub(1,v2),powi(iw,3))))))
            r=add(R,add(mul(a,y),mul(b,powi(y,6))));ry=add(a,mul(6,mul(b,powi(y,5))))
            rv=mul(ry,yp);rvv=add(mul(ry,ypp),mul(30,mul(b,mul(powi(y,4),sq(yp)))))
            if h<=delta:
                # F, F', F'' have monotone nonnegative ranges in this window.
                def trip(t):
                    x=t/delta
                    return (delta**2*(x**5-x**6+2*x**7/7),delta*(5*x**4-6*x**5+2*x**6),2*x**3*(10-15*x+6*x**2))
            else:
                def trip(t):return (t*t-delta*t+2*delta**2/7,2*t-delta,Q(2))
            F,fp,fpp=[(q(l0)[0],q(h0)[1]) for l0,h0 in zip(trip(l),trip(h))]
            z=mul(c if upper else -c,sub(f1,F));zv=mul(-c if upper else c,fp);zvv=mul(-c if upper else c,fpp)
            sp=rt(add(sq(rv),sq(zv)))
            kval=mul(sub(mul(rv,zvv),mul(zv,rvv)),inv(mul(sp,sq(sp))))
            nr=mul(ori,zv);nz=mul(-ori,rv)
            yield r[0],r[1],z,z,nr,nz,mul(sp,h-l),sp,kval

def prove(n=384):
    data=list(rows(n));rad=Q(3,8);K=Q(8,3)
    assert all(Q(ab(t[-1]),S)<K for t in data)
    rmin=min(t[0] for t in data);d2=max(add(sq((t[0],t[1])),sq(t[2]))[1] for t in data)
    assert Q(rmin,S)>rad and 4*Q(d2,S)<Q(367,100)**2
    part=[0]
    for t in data:part.append(part[-1]+t[6][1])
    full=part[-1];total=len(data)
    # KL<3/2<pi/2 allows the midpoint chord (Schur) plus endpoint tangent comparison.
    lim=(Q(3,2)/K*S).__floor__();rr=q(rad);dd=q(4*rad*rad)[1]
    paid=[0,0,0];bad=[]
    for j,(l,h,z,_,nr,nz,_,sp,_) in enumerate(data):
        for k,(rl,rh,zz,*_) in enumerate(data):
            if j<=k:short=min(part[k+1]-part[j],full-part[k]+part[j+1])
            else:short=min(part[j+1]-part[k],full-part[j]+part[k+1])
            if short<=lim:paid[0]+=1;continue
            x=sub((rl,rh),(l,h));y=sub(zz,z);d=add(sq(x),sq(y))[0]
            if d>=dd:paid[1]+=1;continue
            p=ab(add(mul(nr,x),mul(nz,y)))
            if 2*rr[1]*p>d*sp[0]:bad.append((j,k))
            else:paid[2]+=1
    if bad:raise ArithmeticError(('unresolved',len(bad),bad[:10],len(data)))
    return dict(cells=total,pairs=paid,K_upper=max(ab(t[-1]) for t in data)/S,
                radius_lower=rmin/S,D_upper_display=2*(d2/S)**.5,D_cert='367/100',
                reach='3/8',strict_ratio=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=384)
    print(json.dumps(prove(p.parse_args().n)))

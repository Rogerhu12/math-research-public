"""Directed true material-point diagnostics for one packet field and the actual 48-phase g."""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('jc',HERE/'3f95_strong_packet_successor_gram.py')
J=importlib.util.module_from_spec(sp);sp.loader.exec_module(J)
C=J.C;P=J.P;I=P.I
Z=I(0);ONE=I(1)


def polyadd(p,q):
    z=p[:] if len(p)>=len(q) else p[:]+[Z]*(len(q)-len(p))
    for i,v in enumerate(q):z[i]=z[i]+v
    return z

def times(p,f):return [v*f for v in p]
def conv(p,q):
    r=[Z]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        if a.l==a.h==0:continue
        for j,b in enumerate(q):
            if b.l!=0 or b.h!=0:r[i+j]=r[i+j]+a*b
    return r

def integral(p):return [Z]+[v/Q(i+1) for i,v in enumerate(p)]
def at(p,z):
    a=Z
    for c in reversed(p):a=a*z+c
    return a

def partial(coeff,bs,a,entry,local,ps,K=8):
    # Exact increasing local integration on each positive or reflected packet.
    g,u,ua=entry
    for l0,length,ints in ps:
        if local<=l0:break
        smax=min(Q(1),(local-l0)/length);L=length*C.W
        p=P.conv([Q(1)],[i*c for i,c in enumerate(ints[0]) if i])
        powers=[[Q(1)]]
        for k in range(K+2):powers.append(P.conv(powers[-1],p))
        q=P.conv(p,[4*(1-p[0])]+[-4*v for v in p[1:]])
        qt=[I(z) for z in q];f=[]
        b,ba,baa=bs
        for odd in (0,1):
            tr=[]
            for d in range(3):
                w=[]
                for k in range(odd,K+1,2):
                    if k<d:continue
                    fct=(-1)**((k-odd)//2)*coeff**k*a**(k-d)/factorial(k-d)
                    w=polyadd(w,times([I(c) for c in powers[k]],fct))
                tail=I(C.TH**(K+1)/factorial(K+1-d))
                w[0]+=I(-tail.h,tail.h);tr.append(w)
            trq=[conv(qt,v) for v in tr]
            f.append([polyadd(tr[0],times(trq[0],b)),
                      polyadd(polyadd(tr[1],times(trq[1],b)),times(trq[0],ba)),
                      polyadd(polyadd(polyadd(tr[2],times(trq[2],b)),times(trq[1],2*ba)),times(trq[0],baa))])
        P1=[];P2=[]
        for i in range(2):
            v,v1,v2=f[i]
            gv=polyadd([g[1][i]],times(integral(v1),L))
            ga=polyadd([g[2][i]],times(integral(v2),L))
            P1=polyadd(P1,conv(gv,v));P2=polyadd(polyadd(P2,conv(ga,v)),conv(gv,v1))
            for k,pv in enumerate((v,v1,v2)):g[k][i]=g[k][i]+L*at(integral(pv),smax)
        u+=L*at(integral(P1),smax);ua+=L*at(integral(P2),smax)
    return g,u,ua


def native(x,y,ct,st,m,q,ps):
    if y<0:
        v,w=native(x,-y,ct,st,m,q,ps)
        return (v[0],-v[1],v[2]),(-w[0],w[1],-w[2])
    a,ap,app=P.get_a(x);sqrt3=I(3).sqrt()
    cos=[ct,(-ct-sqrt3*st)/2,(-ct+sqrt3*st)/2]
    pos=[P.packet_trig(-c,a,m,q,K=14) for c in cos]
    den=[sum((v[2][j] for v in pos),Z) for j in range(3)]
    n=[I(3)-sum((v[0][0] for v in pos),Z)]+[-sum((v[0][j] for v in pos),Z) for j in (1,2)]
    b=n[0]/den[0];ba=(n[1]-b*den[1])/den[0];baa=(n[2]-b*den[2]-2*ba*den[1])/den[0]
    g=[[Z,Z] for _ in range(3)];u=ua=Z
    k=int(y/C.W);s=y/C.W-k
    # Complete negative half then full positive packets before the selected one.
    for j,sgn in [(2,-1),(1,-1),(0,-1)]+[(j,1) for j in range(k)]:
        t=pos[j]
        for i in range(2):
            base,qt=t[i],t[i+2];sym=(sgn if i else 1)*C.W
            d0=(base[0]+b*qt[0])*sym
            d1=(base[1]+b*qt[1]+ba*qt[0])*sym
            d2=(base[2]+b*qt[2]+2*ba*qt[1]+baa*qt[0])*sym
            u+=(g[1][i]+d1/2)*d0;ua+=(g[2][i]+d2/2)*d0+(g[1][i]+d1/2)*d1
            for r,v in enumerate((d0,d1,d2)):g[r][i]+=v
    g,u,ua=partial(cos[k]*C.TH,(b,ba,baa),a,(g,u,ua),s,ps)
    l,wd,prim=next(z for z in ps if z[0]<=s<=z[0]+z[1])
    poly=[i*c for i,c in enumerate(prim[0]) if i];p=P.at(poly,(s-l)/wd);v=cos[k]*C.TH*p
    co=si=Z;N=14
    for j in range(N+1):
        val=(-1)**(j//2)*(a*v)**j/factorial(j)
        if j%2:si+=val
        else:co+=val
    er=I(C.TH**(N+1)/factorial(N+1));co+=I(-er.h,er.h);si+=I(-er.h,er.h)
    lam=1+b*4*p*(1-p);Y,Zy=lam*co,lam*si
    return (1-app*u-ap**2*ua,ap*g[1][0],ap*g[1][1]),(-ap*(g[1][0]*Y+g[1][1]*Zy),Y,Zy)


def correction(z,x,y,ct,st):
    tx,ty=map(J.qs,(z['tx'],z['ty']));c=z['C']
    t=[ONE];v,w=ONE,Z
    for j in range(int(z['modes'])):
        v,w=v*ct-w*st,w*ct+v*st;t.extend((v,w))
    out=[]
    for ab in ((1,0),(0,1)):
        i0,wx=J.local_basis(tx[1:-1] if ab[0] else tx,x,5-ab[0])
        j0,wy=J.local_basis(ty[1:-1] if ab[1] else ty,y,5-ab[1])
        def raw(i,j,h,l):
            if 3<=i<len(tx)-9 and 3<=j<len(ty)-9:return Q.from_float(float(c[i-3,j-3,h,l]))
            return Q(0)
        vv=[Z]*3
        for ii,a1 in enumerate(wx):
            for jj,a2 in enumerate(wy):
                i=i0+ii;j=j0+jj
                rate=5/(tx[i+6]-tx[i+1] if ab[0] else ty[j+6]-ty[j+1])
                for k,tt in enumerate(t):
                    for d in range(3):
                        old=raw(i,j,k,d);new=raw(i+ab[0],j+ab[1],k,d)
                        vv[d]+=a1*a2*rate*(new-old)*tt
        out.append(vv)
    return out


def fp(v,w):
    dot=lambda a,b:sum((i*j for i,j in zip(a,b)),Z)
    return [dot(v,v),dot(v,w),dot(w,w)]

def proof(path,x,y,ct,st):
    assert Q(27,250)<x<Q(187,500) and abs(y)<3*C.W and ct**2+st**2==1
    m,q=P.moments(16);ps=C.pieces();g=[Z]*3
    cc=I(Q(1,2))
    for j in range(4):cc=((1+cc)/2).sqrt()
    ss=(ONE-cc**2).sqrt();co,si=ONE,Z
    for j in range(48):
        X=native(x,y,co,si,m,q,ps)
        for k,v in enumerate(fp(*X)):g[k]+=v/48
        co,si=co*cc-si*ss,si*cc+co*ss
    ct,st=I(ct),I(st);v,w=native(x,y,ct,st,m,q,ps)
    with np.load(path,allow_pickle=False) as z:dv,dw=correction(z,x,y,ct,st)
    f=fp([a+b for a,b in zip(v,dv)],[a+b for a,b in zip(w,dw)])
    r=[a-b for a,b in zip(f,g)]
    # Rational directions dense enough to detect the selected material point.
    best=0;ray=None
    for n in range(-200,201):
        t=Q(n,200)
        for a,c,u,h,j in ((r[0],r[2],g[0],g[2],0),(r[2],r[0],g[2],g[0],1)):
            f=(a+2*t*r[1]+t*t*c)/(u+2*t*g[1]+t*t*h)
            v=max(f.l,-f.h)
            if v>best:best=v;ray=[j,str(t)]
    return dict(field=J.filehash(path),material=[str(x),str(y)],phase=[ct.l,st.l],unit=P.D,
            reference=[[v.l,v.h] for v in g],residual=[[v.l,v.h] for v in r],
            true_lower=best,approx=float(Q(best,P.D)),ray=ray)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('position',type=Path);p.add_argument('--x',type=Q,default=Q('0.1181174'));p.add_argument('--y',type=Q,default=Q('0.0066932'))
    p.add_argument('--cos',type=Q,default=Q(63,65));p.add_argument('--sin',type=Q,default=Q(16,65))
    a=p.parse_args();print(json.dumps(proof(a.position,a.x,a.y,a.cos,a.sin)))


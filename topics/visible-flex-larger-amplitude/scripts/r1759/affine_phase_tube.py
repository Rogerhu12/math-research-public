"""Directed enclosures for both complete endpoint normal tubes of one frozen sphere."""
import json
import os
from pathlib import Path
import numpy as np
from flint import arb as A, arb_series as Series, ctx

ctx.prec=160
ctx.cap=15
order=10
aa=lambda x:A(x).union(A(float(x)))
a,w,b,v=map(aa,('0.6773437499999999','.69234375','-.62734375','2.5965625'))
L=aa('.78')
e8=aa('.000035')
s=e=distort=None


def coeff(z, alljets=False):
    rt=s.sqrt()
    W=(-2*rt*z).exp()
    t=(1-W)/(1+W)
    h=4*W/(1+W)**2
    x=z/w
    X=(-x*x).exp()
    y=z/v
    Y=(-y*y).exp()
    f=a*(1-X)+b*(1-Y)
    fp=2*a*x*X/w+2*b*y*Y/v
    fpp=2*a*(1-2*x*x)*X/w**2+2*b*(1-2*y*y)*Y/v**2
    delta=fpp-4*t/rt*fp+fp*fp
    d=(16+12*s)/30
    D=d*h+64*delta/60
    B=h/2-t*t/s+d*h/4+delta/60
    if not alljets:return D,B
    lc=h.log()/2
    h2=(f+2/s*lc).exp()
    h8=(8/s*lc).exp()
    p=1-(16/s+3)*t*t
    return D,B,[(2,h2,h2*(fp-2*t/rt)),
                (8,h8*p,h8*(-8*t/rt*p-2*(16/s+3)*rt*t*h))]


def jet(U,v,d):
    c=[v,d]
    for k in range(order):
        c.append(sum(U[i]*c[k-i] for i in range(k+1))/((k+1)*(k+2)))
    return c


def series(H,Hp,G,Gp,I,U,V):
    h=jet(U,H,Hp); g=jet(V,G,Gp)
    ig=(Series(g).inv())**2
    i=[I]+[ig[k]/(k+1) for k in range(order)]
    return [h,[k*h[k] for k in range(1,len(h))],g,
            [k*g[k] for k in range(1,len(g))],i]


def advance(y,h,point):
    zero=A(0)
    interval=zero.union(h)
    D0,B0=coeff(Series([y,1]))
    D,B=coeff(Series([y+interval,1]))
    def rough(V,f,fp):
        m=max(A(1),abs(V[0]).upper())
        E=(h*m).exp()-1
        slack=A(0,(E*max(abs(f).upper(),abs(fp).upper())).upper())
        return f+slack,fp+slack
    hh,hp=rough(D,*point[:2])
    gg,gp=rough(D-B,*point[2:4])
    if not gg>0:
        raise ArithmeticError('positive G denominator in remainder')
    lo=series(*point,D0,D0-B0)
    hi=series(hh,hp,gg,gp,zero,D,D-B)
    def bound(z):
        ans=[]
        for c,d in zip(lo,hi):
            p=d[order]
            for k in range(order-1,-1,-1):p=p*z+c[k]
            if not p.is_finite():raise ArithmeticError('nonfinite ODE enclosure')
            ans.append(p)
        return ans
    return bound(h),bound(interval)


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)


class I:
    __array_priority__=1000
    def __init__(self,l,h=None):
        if h is None and isinstance(l,I):self.l,self.h=l.l,l.h
        elif h is None and isinstance(l,A):
            if not l.is_finite():raise ArithmeticError('indeterminate Arb conversion')
            self.l,self.h=down(float(l.lower())),up(float(l.upper()))
        else:
            self.l=np.asarray(l,dtype=float)
            self.h=self.l if h is None else np.asarray(h,dtype=float)
    def __add__(a,b):
        b=I(b);return I(down(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-I(b)
    def __rsub__(a,b):return I(b)+-a
    def __mul__(a,b):
        b=I(b)
        p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return I(down(np.minimum(np.minimum(p,q),np.minimum(r,s))),
                 up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        if np.any((b.l<=0)&(b.h>=0)):raise ArithmeticError('zero interval divisor')
        return a*I(down(1./b.h),up(1./b.l))
    def sq(a):
        m=np.where((a.l<=0)&(a.h>=0),0,np.minimum(abs(a.l),abs(a.h)))
        n=np.maximum(abs(a.l),abs(a.h))
        return I(np.maximum(0,down(m*m)),up(n*n))
    def sqrt(a):
        if np.any(a.l<0): raise ArithmeticError('negative sqrt lower bound')
        return I(np.maximum(0,down(np.sqrt(a.l))),up(np.sqrt(a.h)))


def factors(R,V,ar,ir,u,v,upv,vp,r,Z,rows):
    # R=1/H, V=1/G, ar=angular and vertical amplitudes already scaled below.
    base=[r,v-u,(v-u)**2+vp-upv,Z,L*R**2,-2*u*L*R**2]
    ans=[]
    for m,fG2,fpG2,fppG2 in rows:
        f,fp,fpp=fG2*V**2,fpG2*V**2,fppG2*V**2
        h=f*R; hy=(fp-u*f)*R
        hyy=(fpp-2*u*fp+(u*u-upv)*f)*R
        p=(u-(1-A(1)/(m*m))*v)*fG2-fpG2/(m*m)
        py=(u-v)*(fpG2-u*fG2)
        pyy=(v*(u-v)+upv-vp)*(fpG2-u*fG2)+(u-v)*(fppG2-u*fpG2-upv*fG2)
        over=[fG2*V*R**2,(fpG2-u*fG2)*V*R**2,
              (fppG2-2*u*fpG2+(u*u-upv)*fG2)*V*R**2]
        ans.append((m,[h,hy,hyy,p*R/L,py*R/L,pyy*R/L]+over))
    return list(map(I,base)),[(m,list(map(I,z))) for m,z in ans]


def physical(y,box):
    H,Hp,G,Gp,J=box
    if not H>0 or not G>0:raise ArithmeticError('fundamental solution positivity')
    D,B,fields=coeff(y,True)
    u,v=Gp/G,Hp/H
    rows=[(m,f*G**2,fp*G**2,(D-m*m*B)*f*G**2) for m,f,fp in fields]
    return factors(1/H,1/G,None,None,u,v,D-B-u*u,D-v*v,H/G,L*J,rows)


def tail(y,point):
    H,Hp,G,Gp,J=point
    k=1/s.sqrt()
    # y>=96, |delta| < .001 sech^2 by the Gaussian polynomial estimates.
    hmax=4*(-2*s.sqrt()*y).exp()
    Dmax=((16+12*s)/30+A('.002'))*hmax
    pert=(1/s+A(2))*hmax
    u0=min((Gp/G).lower(),(k*k-pert).sqrt().lower())
    u1=max((Gp/G).upper(),k.upper())
    v1=max((Hp/H).upper(),Dmax.sqrt().upper())
    assert H>0 and Hp>0 and G>0 and Gp>0 and u0>v1
    interval=lambda h:A(0).union(h)
    u=u0.union(u1)
    v=interval(v1)
    r=interval((H/G).upper())
    R=interval((1/H).upper())
    V=interval((1/G).upper())
    Z=L*(J+interval((1/(2*u0*G*G)).upper()))
    upv=(k*k-pert).union(k*k)-u*u
    vp=interval(Dmax)-v*v
    cg=max(G.upper(),(Gp/k).upper())*(-k*y).exp()
    a2=(a+b+A('.0001')).exp()*((2/s)*A(2).log()).exp()*cg**2
    a8=((8/s)*A(2).log()-6*k*y).exp()*cg**2
    sym=lambda x:A(0,x.upper())
    h2=interval(a2)
    p2=sym((2*k+A('.001'))*a2)
    pp2=sym((4*k*k+A('.001'))*a2)
    pm=4+16/s
    h8=sym(pm*a8)
    p8=sym((8*k*pm+2*(16/s+3)*s.sqrt())*a8)
    pp8=sym((64*k*k+A('.001'))*pm*a8)
    return factors(R,V,None,None,u,v,upv,vp,r,Z,[(2,h2,p2,pp2),(8,h8,p8,pp8)])


def angles(n):
    ang={}
    for m in (2,8):
        cs=[];sn=[]
        for j in range(n):
            theta=A(j).union(j+1)*A.pi()*m/(2*n)
            h,c=theta.sin_cos()
            cs.append(I(c));sn.append(I(h))
        def pack(a):return I(np.array([x.l for x in a]),np.array([x.h for x in a]))
        ang[m]=(pack(cs),pack(sn))
    return ang


def query(data,ang,etas):
    (r,ry,ryy,Z,zy,zyy),modes=data
    # scaled derivative vectors (horizontal/r, vertical/r^2).
    zero=I(0)
    worst=[]; viable=np.ones(len(etas),dtype=bool)
    for sign in [-1,1]:
        xx,xy,z=I(1),zero,Z
        ux,uy,uz=ry,zero,zy
        vx,vy,vz=zero,I(1),zero
        ax,ay,az=ryy,zero,zyy
        bx,by,bz=zero,ry,zero
        gx,gy,gz=I(-1),zero,zero
        absup=lambda x:I(np.maximum(abs(x.l),abs(x.h)))
        y_h=[I(0) for _ in range(6)]
        y_hr=[I(0) for _ in range(6)]
        for m,(h,hy,hyy,p,py,pyy,hr,hyr,hyyr) in modes:
            amp=I(e if m==2 else e8)*sign
            C,S=ang[m]
            if m==8: C,S=I(-1.,1.),I(-1.,1.)
            C,S=C*amp,S*amp
            for sums,hs,h1,h2 in [(y_h,h,hy,hyy),(y_hr,hr,hyr,hyyr)]:
                term=[(1+I(1)/m)*absup(hs),(1+I(1)/m)*absup(h1),
                      (I(m)-I(1)/m)*absup(hs),(1+I(1)/m)*absup(h2),
                      (I(m)-I(1)/m)*absup(h1),(m*m-1+I(m)-I(1)/m)*absup(hs)]
                for j in range(6):sums[j]=sums[j]+absup(amp)*term[j]
            n=I(m)-I(1)/m
            xx,xy,z=xx+h*C,xy-h*S/m,z+r.sq()*p*C
            ux,uy,uz=ux+hy*C,uy-hy*S/m,uz+py*C
            vx,vz=vx-n*h*S,vz-m*p*S
            ax,ay,az=ax+hyy*C,ay-hyy*S/m,az+pyy*C
            bx,bz=bx-n*hy*S,bz-m*py*S
            gx,gy,gz=gx-(m*m-1)*h*C,gy-n*h*S,gz-m*m*p*C
        delta=I(distort)
        vbound=delta*(I(1415)/1000)
        unit=I(-1.,1.)
        def transf(a,b,c,xh,xv,j):
            hw=(delta*(absup(xh)+y_h[j])+vbound*absup(r*xv))*unit
            zv=vbound*y_hr[j]*unit
            return a+hw,b+hw,c+zv
        px=r*xx
        py=r*xy
        hp=(delta*absup(r)*(1+y_h[0])+vbound*absup(Z))*unit
        px,py,z=px+hp,py+hp,z+vbound*y_h[0]*absup(r)*unit
        ux,uy,uz=transf(ux,uy,uz,ry,zy,1)
        vx,vy,vz=transf(vx,vy,vz,I(1),I(0),2)
        ax,ay,az=transf(ax,ay,az,ryy,zyy,3)
        bx,by,bz=transf(bx,by,bz,ry,I(0),4)
        gx,gy,gz=transf(gx,gy,gz,I(1),I(0),5)
        cx,cy,cz=vy*uz-vz*uy,vz*ux-vx*uz,vx*uy-vy*ux
        hh=r.sq()*(cx.sq()+cy.sq())
        NN=hh+cz.sq()
        if np.min(NN.l)<=0: return False,viable&False,'rank'
        N=NN.sqrt()
        G11=ux.sq()+uy.sq()+(r*uz).sq()
        G12=ux*vx+uy*vy+r.sq()*uz*vz
        G22=vx.sq()+vy.sq()+(r*vz).sq()
        B11=cx*ax+cy*ay+cz*az
        B12=cx*bx+cy*by+cz*bz
        B22=cx*gx+cy*gy+cz*gz
        D2=px.sq()+py.sq()+z.sq()
        goodD=float(np.max(D2.h))
        if not np.isfinite(goodD) or not goodD<2.56:return False,viable&False,'diameter'
        for sgn in (-1,1):
            l=N*G11*I(25)/8+sgn*B11
            m=N*G12*I(25)/8+sgn*B12
            n=N*G22*I(25)/8+sgn*B22
            det=l*n-m.sq()
            if not (np.all(np.isfinite(det.l)) and np.all(l.l>0) and np.all(det.l>0)):
                return False,viable&False,'curvature'
        for j,eta in enumerate(etas):
            numer=r*(px*cx+py*cy)+eta*z*cz
            test=numer*N-I(8)/25*(hh+eta*cz.sq())
            viable[j]&=bool(np.all(np.isfinite(test.l)) and np.all(test.l>0))
    return bool(np.any(viable)),viable,'weighted support'


def main():
    global s,e,distort
    word=os.environ['AFFINE_PHASE_TUBE']
    s=aa('.12')
    e=aa('.323')
    distort=A('.001') if word=='one_thousandth' else A('.00025')
    grids={n:angles(n) for n in [96,384,1024]}
    etas=[.25,.375,.5,.75,1.,1.25,1.5,2.,3.,4.]
    alive=np.ones(len(etas),dtype=bool);count=0;depth=0
    def cell(y,h,point,nest):
        nonlocal alive,count,depth
        fail='Taylor'
        try:
            nxt,box=advance(y,h,point)
            data=physical(y+A(0).union(h),box)
            for n,grid in grids.items():
                ok,mask,fail=query(data,grid,etas)
                if ok and np.any(alive&mask):
                    alive&=mask;count+=1;depth=max(depth,nest)
                    return nxt
        except ArithmeticError as exc:fail=str(exc)
        if nest>=10:raise ArithmeticError('unresolved '+fail+' y='+str(y)+' dy='+str(h))
        mid=cell(y,h/2,point,nest+1)
        return cell(y+h/2,h/2,mid,nest+1)
    y=A(0);state=list(map(A,[1,0,1,0,0]));ok=False
    note=''; certified_tail=False
    try:
        for end,den in [(4,64),(10,32),(32,16),(96,16)]:
            h=A(1)/den
            while y<end:
                state=cell(y,h,state,0);y+=h
            print('CERT_TO',str(y),[str(x) for x in state],flush=True)
        data=tail(y,state)
        for n,grid in grids.items():
            check,mask,note=query(data,grid,etas)
            if check and np.any(mask&alive):
                alive&=mask;certified_tail=True;break
        ok=certified_tail
    except ArithmeticError as exc:note=str(exc)
    out=dict(word=word,complete=ok,certified_polar_tail=certified_tail,why=note,
             compact_y=str(y),accepted_slabs=count,subdivision=depth,
             weights=[eta for eta,v in zip(etas,alive) if v],last=[str(z) for z in state])
    print('PHASE_FAMILY_TUBE',json.dumps(out),flush=True)
    Path('phase_family_tube.json').write_text(json.dumps(out)+'\n')
if __name__=='__main__':main()

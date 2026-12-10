"""Directed boxes for the prescribed spatial waist, three degrees and the positive area at a common pole."""
from pathlib import Path
import json,sys
import numpy as np
def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
    __array_priority__=1000
    def __init__(self,x,y=None):
        if isinstance(x,I):self.l=x.l;self.h=x.h
        else:self.l=np.asarray(x,float);self.h=np.asarray(x if y is None else y,float)
    def __add__(self,r):
        r=I(r);return I(dn(self.l+r.l),up(self.h+r.h))
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,r):return self+-I(r)
    def __rsub__(self,r):return I(r)+-self
    def __mul__(self,r):
        r=I(r);a=self.l*r.l;b=self.l*r.h;c=self.h*r.l;d=self.h*r.h
        return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def __truediv__(self,r):
        r=I(r);assert np.all((r.l>0)|(r.h<0))
        return self*I(dn(1/r.h),up(1/r.l))
    def __rtruediv__(self,r):return I(r)/self
    def __getitem__(self,k):return I(self.l[k],self.h[k])
    def sq(self):
        return I(np.maximum(0,dn(np.where(self.l>0,self.l*self.l,np.where(self.h<0,self.h*self.h,0.)))),up(np.maximum(self.l*self.l,self.h*self.h)))
    def sqrt(self):
        assert np.min(self.h)>=0;return I(np.maximum(0,dn(np.sqrt(np.maximum(0,self.l)))),up(np.sqrt(self.h)))
    def clip(self):return I(np.clip(self.l,0.,1.),np.clip(self.h,0.,1.))
    def hull(self,r):return I(np.minimum(self.l,r.l),np.maximum(self.h,r.h))
def decimal(q):
    x=float(q);return I(dn(x),up(x))
def pos(x):return I(np.maximum(0,x.l),np.maximum(0,x.h))
def choose(t,a,b):
    return I(np.where(t.h<=.5,a.l,np.where(t.l>=.5,b.l,np.minimum(a.l,b.l))),
             np.where(t.h<=.5,a.h,np.where(t.l>=.5,b.h,np.maximum(a.h,b.h))))
def trig(x):
    # |x|<=pi/2. Terms through degrees 34 and 35, absolute remainder <1e-32.
    y=-x.sq();c=I(1);sc=c;s=x;ss=s
    for j in range(1,18):
        c=c*y/((2*j)*(2*j-1));sc=sc+c;s=s*y/((2*j)*(2*j+1));ss=ss+s
    err=I(-1e-30,1e-30);return ss+err,sc+err
def exp2(x):
    # Every argument lies in [-.001,2.201]. Taylor remainder of order 34 is below 3e-27.
    p=I(1);s=p
    for j in range(1,35):p=p*x/j;s=s+p
    return s+I(-4e-27,4e-27)
def sm(t):
    t=t.clip();return t*t*t*(10+t*(-15+6*t)),30*t.sq()*(1-t).sq(),60*t*(1-t)*(1-2*t)
def amplitude(t,eps):
    t=t.clip();x=I(np.minimum(t.l,1-t.h),np.minimum(.5,np.maximum(np.minimum(t.l,1-t.l),np.minimum(t.h,1-t.h))))
    x=I(x.l,np.where((t.l<=.5)&(t.h>=.5),.5,x.h));x=I(dn(x.l),up(x.h))
    z=(x/eps).clip();f=(eps*z.sq().sq()*(2.5+z*(-3+z))+pos(x-eps))/(1-eps)
    return choose(t,f,1-f),sm(z)[0]/(1-eps)
def isum(v):
    x=v
    while x.l.size>1:x=x[::2]+x[1::2]
    return x[0]
def prefix(v):
    l=np.r_[0,np.cumsum(v.l)];h=np.r_[0,np.cumsum(v.h)]
    # Sequential summation and all partial sums have absolute error below this enclosure.
    n=v.l.size;S=max(1.,float(np.max(np.maximum(abs(v.l),abs(v.h)))))
    err=up(4*n*n*2**-52*S)
    return I(dn(l-err),up(h+err))
def vecdot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def bound(v):return [float(np.min(v.l)),float(np.max(v.h))]
def fullpair(x,y,parity):
    # sign pair in quadrants 0,1,2,3 includes the reversal of the angular material clock.
    def combine(v,sg):
        a=[(v if q%2==0 else v[::-1])*k for q,k in enumerate(sg)]
        return I(np.concatenate([x.l for x in a]),np.concatenate([x.h for x in a]))
    return combine(x,parity[0]),combine(y,parity[1])
def degree(v,w):
    xl=np.minimum(v.l,np.roll(v.l,-1));xh=np.maximum(v.h,np.roll(v.h,-1))
    yl=np.minimum(w.l,np.roll(w.l,-1));yh=np.maximum(w.h,np.roll(w.h,-1))
    sep=np.maximum(np.maximum(xl,-xh),np.maximum(yl,-yh));assert sep.min()>0
    x=(v.l+v.h)*.5;y=(w.l+w.h)*.5
    # Cross one fixed half-axis at the cell-center polygon. Use dyadic integer coordinates
    # obtained by inward rounding the midpoint; the extreme adjacent-cell tubes had positive separation.
    scale=2**38;xi=np.rint(x*scale).astype(np.int64);yi=np.rint(y*scale).astype(np.int64)
    assert sep.min()>4/scale
    z=0
    for i in np.flatnonzero((yi>0)!=(np.roll(yi,-1)>0)):
        j=(int(i)+1)%len(xi);det=int(xi[i])*int(yi[j])-int(yi[i])*int(xi[j])
        if yi[i]<=0<yi[j] and det>0:z+=1
        if yi[j]<=0<yi[i] and det<0:z-=1
    return dict(degree=z,coordinate_separation=float(sep.min()))
def all_components(v,signs):
    zz=[]
    for i in range(3):
        rows=[(v[i] if q%2==0 else v[i][::-1])*ss[i] for q,ss in enumerate(signs)]
        zz.append(I(np.concatenate([o.l for o in rows]),np.concatenate([o.h for o in rows])))
    return zz
def enclose_exposure(N,Y,dN,dY):
    mirror=[[1,1,1],[-1,1,1],[-1,-1,1],[1,-1,1]]
    der=[[v*(-1)**q for v in s] for q,s in enumerate(mirror)]
    def tree(vec,par):
        v=all_components(vec,par);o=[v]
        while v[0].l.size>1:
            v=[t[::2].hull(t[1::2]) for t in v];o.append(v)
        return o[::-1]
    normals=tree(N,mirror);centers=tree(Y,mirror);nf=tree(dN,der);yf=tree(dY,der)
    m=len(normals)-1;total=2**m;stack=[(0,np.array([0]),np.array([0]))]
    count=near=far=leaves=0;delta=np.inf;witness=None
    while stack:
        lev,i,j=stack.pop();M=2**lev;count+=len(i)
        sep=np.minimum((i-j)%M,(j-i)%M);bits=np.ceil(np.log2(sep+1)).astype(int)
        done=np.zeros(len(i),bool)
        for h in np.unique(bits):
            ii=np.flatnonzero((bits==h)&(sep<=M//4))
            if not len(ii):continue
            u=i[ii]>>h;v=j[ii]>>h
            n=[a[u].hull(a[v]) for a in nf[lev-h]];y=[a[u].hull(a[v]) for a in yf[lev-h]]
            kk=vecdot(n,y).l;keep=kk>0;done[ii[keep]]=True;near+=int(keep.sum())
            if np.any(keep):delta=min(delta,float(dn(.5*kk[keep].min())))
        i=i[~done];j=j[~done]
        if not len(i):continue
        n=[a[i] for a in normals[lev]];v=[a[i]-a[j] for a in centers[lev]];gap=vecdot(n,v)
        neg=np.flatnonzero(gap.h<0)
        if len(neg):
            a=neg[0];witness=[lev,int(i[a]),int(j[a]),float(gap.h[a])];break
        keep=gap.l>0;far+=int(keep.sum())
        i=i[~keep];j=j[~keep]
        if not len(i):continue
        if lev==m:leaves+=len(i);continue
        u=(2*i[:,None]+[0,0,1,1]).ravel();v=(2*j[:,None]+[0,1,0,1]).ravel()
        for off in range(0,len(u),8192):stack.append((lev+1,u[off:off+8192].copy(),v[off:off+8192].copy()))
    return dict(passed=witness is None and leaves==0,negative=witness,remaining=leaves,visited=count,near=near,far=far,near_coefficient=delta)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    n=cfg['quarter_cells'];Q=I(np.pi,np.nextafter(np.pi,np.inf))/2;dt=Q/n
    a=dt*I(np.arange(n),np.arange(n)+1);si,co=trig(a)
    rb,w,t,lam,eps,zamp,qb,r,pad,H=[decimal(c) for c in ('.345','.27','.335','2.2','.13','.115','.115','.2948','.015','2.25')]
    S,Sd=amplitude((a-(Q-w-t))/t,eps)
    ex=exp2(lam*S);den=exp2(lam)-1;f=(ex-1)/den;fd=lam*ex*Sd/(t*den)
    M=decimal('.8845')/isum(f*(si-co)*dt);major=rb+M*isum(f*si*dt);minor=major-decimal('.8845')
    rho=rb+M*f;dr=M*fd;vend=Q-w-pad;F,dF,ddF=sm(a/vend)
    p=-zamp*si*(1-F);p1=-zamp*(co*(1-F)-si*dF/vend);p2=zamp*(si*(1-F)+2*co*dF/vend+si*ddF/vend.sq())
    G=1+p.sq();A=G+p1.sq();vel=rho*G.sqrt();C=isum(vel*dt)/Q
    XX=major-prefix(rho*si*dt);YY=prefix(rho*co*dt);zz=prefix((-rho*p*dt)[::-1])[::-1]
    X=[v[:-1].hull(v[1:]) for v in (XX,YY,zz)]
    kf=A.sqrt()/(rho*G*G.sqrt());dk=(p*p1+p1*p2)/A-dr/rho-3*p*p1/G
    sb=-qb/kf;cb=(1-sb.sq()).sqrt();k=kf*cb;m=-sb*dk/(vel*cb)-(p+p2)/(rho*A)
    T=[-si/G.sqrt(),co/G.sqrt(),p/G.sqrt()]
    u=(G/A).sqrt();v=-p*p1/G
    nF=[(-co-v*si)*u,(-si+v*co)*u,p1/G*u];B=cross(T,nF)
    N=[-cb*nF[i]+sb*B[i] for i in range(3)];V=[sb*nF[i]+cb*B[i] for i in range(3)]
    P=X[:2]+[X[2]-H];aa=vecdot(P,T);bb=vecdot(P,V);sig=vecdot(P,N);d=-P[2];q=qb*C
    Y=[C*T[i] for i in range(3)];omega=[C*(k*V[i]-m*T[i])-q*N[i] for i in range(3)]
    Z=cross(omega,P);tt=[Y[i]-Z[i] for i in range(3)]
    if 'translation_level' in cfg:
        # Here the unshifted vertical moment equals the polar vertical moment, but both
        # horizontal affordable quantities must use t at the fixed spatial origin.
        O=cross(omega,X);t0=[Y[i]-O[i] for i in range(3)]
        fz=t0[2];g2=-t0[0];g1=t0[1]-H*omega[0]
        lo=decimal(cfg['translation_level'][0]);hi=decimal(cfg['translation_level'][1])
        first=(fz.h>=lo.l)&(fz.l<=hi.h)
        rad=np.flatnonzero(first);assert len(rad)>0
        cut=n//4;assert fz.h[0]<lo.l and fz.h[-1]<lo.l and fz.l[cut]>hi.h
        group1=rad[rad<cut];group2=rad[rad>cut]
        assert len(group1)>0 and len(group2)>0
        def enclose_group(ii):
            return dict(normal_angle=bound(a[ii]),lower_intercept=bound(g2[ii]),upper_intercept=bound(g1[ii]),
                        height_slope=bound(omega[1][ii]),cells=int(len(ii)))
        first,last=enclose_group(group1),enclose_group(group2)
        lower=up(last['lower_intercept'][1]-first['lower_intercept'][0])
        upper=up(last['upper_intercept'][1]-first['upper_intercept'][0])
        res=dict(first=first,last=last,negative_at_minimum_height=float(lower),negative_at_common_pole=float(upper),
                 interval=cfg['translation_level'],passed=bool(lower<0 or upper<0),alpha_midpoint=bound(a[cut]),
                 middle_value=bound(fz[cut]),n=n)
        (out/'two-separated-crossing-sets-on-the-same-spatial-rim.json').write_text(json.dumps(res))
        print(json.dumps(res),flush=True)
        return
    vu=-C*aa/d;U=-(C*V[2]+q*d)/sig
    room=4*isum((C*vel*dt)*(m*aa*(C*d+C*T[2]*aa-q*d*bb)-k*(C*V[2]+q*d)*aa.sq())/(d*sig.sq()))
    # Along arclength, a'=1-(q/C)b-k sigma. At each marked axis a=0 by two spatial mirrors.
    da=1-qb*bb-k*sig;unc=np.flatnonzero(aa.h>=0)
    assert np.all(np.where(unc<n//2,da.h[unc]<0,da.l[unc]>0))
    if np.any(unc<n//2):assert np.max(da.h[:max(unc[unc<n//2])+1])<0
    if np.any(unc>=n//2):assert np.min(da.l[min(unc[unc>=n//2]):])>0
    # The exterior 2-form on Z=(omega,t) removes derivatives of m by integration on the whole closed curve.
    # With Z=A+mB, its integral equals the integral of A wedge A' +2m B wedge A' +m^2 B wedge B'.
    W0=[C*k*V[i]-q*N[i] for i in range(3)];W1=[-v for v in Y]
    kd=kf.sq()*dk/k
    Tp=[vel*(-qb*V[i]-k*N[i]) for i in range(3)]
    Vp=[vel*(qb*T[i]-m*N[i]) for i in range(3)]
    Np=[vel*(k*T[i]+m*V[i]) for i in range(3)]
    Xp=[vel*v for v in T]
    D0=[C*(kd*V[i]+k*Vp[i])-q*Np[i] for i in range(3)]
    D1=[-C*v for v in Tp]
    CA=cross(W0,X);BA=cross(W1,X)
    Ad=cross(D0,X);Bd=cross(D1,X);AP=cross(W0,Xp);BP=cross(W1,Xp)
    AA=W0+[Y[i]-CA[i] for i in range(3)];BB=W1+[-v for v in BA]
    AD=D0+[C*Tp[i]-Ad[i]-AP[i] for i in range(3)]
    BD=D1+[-Bd[i]-BP[i] for i in range(3)]
    chain=[[I(0) for d0 in range(6)] for e0 in range(6)]
    signs=[(1,1,1,1,1,1),(-1,1,1,1,-1,-1),(-1,-1,1,-1,-1,1),(1,-1,1,-1,1,-1)]
    for i in range(6):
        for j in range(i+1,6):
            c=sum((-1)**o*s[i]*s[j] for o,s in enumerate(signs))
            if c==0:continue
            v=AA[i]*AD[j]-AA[j]*AD[i]+2*m*(BB[i]*AD[j]-BB[j]*AD[i])+m.sq()*(BB[i]*BD[j]-BB[j]*BD[i])
            chain[i][j]=isum(v*dt)*(c/2);chain[j][i]=-chain[i][j]
    MM=chain
    SC=(MM[0][3]+MM[1][4]+MM[2][5])/2;ar=-MM[3][4]
    wc=[-MM[1][2],MM[0][2],-MM[0][1]];ell=[H*wc[i]+MM[2][i+3]-(SC if i==2 else 0) for i in range(3)]
    yy=[X[i]-r*N[i] for i in range(3)]
    bw=H*SC-ar-vecdot(yy,ell)-r*sum(v.sq() for v in ell).sqrt()
    bs=SC-vecdot(yy,wc)-r*sum(v.sq() for v in wc).sqrt()
    rr=decimal('.30');yr=[X[i]-rr*N[i] for i in range(3)]
    maincenter=2*(rr+sum(v.sq() for v in yr).sqrt())
    donor=[]
    for hh in (decimal('2.25')-rr,decimal('-.50')+rr):
        Yp=[yr[0],yr[1],yr[2]-hh]
        donor.append(dict(normal_support=bound(vecdot(N,Yp)),max_diameter=bound(2*rr+sum(v.sq() for v in Yp).sqrt())))
    res=dict(chain_origin_area=bound(ar),chain_origin_S=bound(SC),least_ball_S=bound(bs),height_ball_slack=bound(bw),
             centered_body_diameter=bound(maincenter),donor_prices=donor,major=bound(major),minor=bound(minor),C=bound(C),q=bound(q),radii=bound(rho),seat_surplus=bound(2*w*(rb+M)-C*Q),
             allowed_K=[float(np.max((-k/r-m.sq()/(1+r*k)).h)),float(np.min((k/r-m.sq()/(1-r*k)).l))],
             parabolic_focal=bound(r*(k+m.sq()/k)),pole_support=bound(sig-r*(1-N[2])),north_chord=bound(sum(z.sq() for z in P).sqrt()),
             pole_ball_diameter=bound(2*r+(sum((P[i]-r*N[i]+(r if i==2 else 0)).sq() for i in range(3))).sqrt()),
             conjugate_area=bound(room),long_U=bound(U[0]),short_U=bound(U[-1]),exceptional_distance_cells=int(len(unc)),
             G=degree(*fullpair(tt[0],tt[1],[[1,1,-1,-1],[1,-1,-1,1]])),
             F=degree(*fullpair(omega[2]-1,tt[2],[[1,1,1,1],[1,-1,1,-1]])),
             conjugate=degree(*fullpair(vu,U+1,[[1,-1,1,-1],[1,1,1,1]])),n=n)
    print(json.dumps(dict(first_jet=res)),flush=True)
    res['ordered_center_contacts']=enclose_exposure(N,yr,Np,[Xp[i]-rr*Np[i] for i in range(3)])
    (out/'directed-three-degrees-shape-and-common-pole-area.json').write_text(json.dumps(res))
    print(json.dumps(res),flush=True)
if __name__=='__main__':main()

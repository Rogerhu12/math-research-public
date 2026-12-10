"""Directed initialization of the exact circular-sector beta waist in its true unit-asymptotic coordinate."""
import math
import numpy as np
from flint import arb,arb_series,ctx
ctx.prec=160
def Q(a,b=1):return arb(a)/b
def inside(x):return float(x.mid())
def U(x):
    v=float(x.upper())
    if not math.isfinite(v):raise ArithmeticError("non-finite interval bound")
    return v+2e-13*(1+abs(v))
def E(x):return U(x.rad())+1e-14*(1+abs(inside(x)))
def pw(x,n):
    if n==0:return 1+0*x
    y=pw(x,n//2);return y*y*x if n%2 else y*y
def val(x,seg,d=None,scale=1):
    s=x.sin();c=x.cos();q=(arb.pi()/2-Q(41,200)-x)/Q(1,25)
    if seg==2:f=1+0*x
    else:
        I=pw(s,110)*sum(math.comb(54+j,j)*pw(c,2*j) for j in range(5))
        f=I if seg==0 else 1+(I-1)*pw(q,4)*(35-84*q+70*q*q-20*q*q*q)
    if d is None:return [f*(s-c)]
    R=(Q(63,200)+d*f)*scale;gal=(1+R*R/4).sqrt();p=R/(2*gal);q=1/gal
    return [gal,R*s,R*c,-p*s,p*c,q]
def initialize(N,cfg):
    scale=Q(cfg.get("scale_num",1),cfg.get("scale_den",1));t=arb.pi()/2;knots=[arb(0)];segments=[]
    for j,(a,b,m) in enumerate([(arb(0),t-Q(49,200),cfg['bulk']),(t-Q(49,200),t-Q(41,200),cfg['blend']),(t-Q(41,200),t,cfg['flat'])]):
        for i in range(1,m+1):knots.append(a+(b-a)*i/m);segments.append(j)
    def quad(i,d=None):
        a,b=knots[i:i+2];j=segments[i];h=b-a;left=val(a,j,d,scale);right=val(b,j,d,scale);mid=val((a+b)/2,j,d,scale);jet=val(arb_series([a.union(b),arb(1)],prec=5),j,d,scale)
        def coeff(x,k):return x[k] if k<len(x) else arb(0)
        n=1 if d is None else 3
        integrals=[h*(l+4*m+r)/6+arb(0,U(abs(coeff(v,4))*h**5/120)) for l,m,r,v in zip(left[:n],mid[:n],right[:n],jet[:n])]
        return integrals,jet,left,right
    d=Q(1769,2000)/sum(quad(i)[0][0] for i in range(len(segments)))
    assert d>3.63 and d<3.64,d
    meta=[];Qx=[arb(0)];Ax=[arb(0)];By=[arb(0)];W1=W2=0.
    for i,j in enumerate(segments):
        inc,jet,left,right=quad(i,d);g=jet[0];AA=jet[3:6]
        def cf(x,k):return x[k] if k<len(x) else arb(0)
        v=[cf(z,1)/g[0] for z in AA];e=[(2*cf(z,2)-g[1]*f)/g[0]**2 for z,f in zip(AA,v)]
        # Centered derivative formulas keep the large cancelling beta-CDF and cutoff polynomials out of the absolute hull.
        ang=knots[i].union(knots[i+1]);si=ang.sin();co=ang.cos();tq=(t-Q(41,200)-ang)/Q(1,25)
        I=pw(si,110)*sum(math.comb(54+a,a)*pw(co,2*a) for a in range(5))
        bn=2*math.prod(range(55,60))//math.factorial(4)
        Ip=bn*pw(si,109)*pw(co,9);Ipp=bn*pw(si,108)*pw(co,8)*(109*co*co-9*si*si)
        if j==0:S=arb(1);Sp=Spp=arb(0)
        elif j==2:S=Sp=Spp=arb(0)
        else:
            def smooth(q):return pw(q,4)*(35-84*q+70*q*q-20*q*q*q)
            S=smooth(tq) if tq.mid()<.5 else 1-smooth(1-tq)
            Sp=-3500*pw(tq,3)*pw(1-tq,3);Spp=262500*pw(tq,2)*pw(1-tq,2)*(1-2*tq)
        rr=scale*(Q(63,200)+d*(1+(I-1)*S));der=scale*d*(Ip*S+(I-1)*Sp);der2=scale*d*(Ipp*S+2*Ip*Sp+(I-1)*Spp)
        gg=(1+rr*rr/4).sqrt();ggp=rr*der/(4*gg);cs=rr/(2*gg);sn=1/gg
        cp=der/(2*pw(gg,3));sp=-rr*der/(4*pw(gg,3))
        cpp=der2/(2*pw(gg,3))-3*cp*ggp/gg;spp=-(der*der+rr*der2)/(4*pw(gg,3))-3*sp*ggp/gg
        v=[x/gg for x in (cp,-cs,sp)];e=[(e-ggp*f)/pw(gg,2) for e,f in zip((cpp-cs,-2*cp,spp),v)]
        W1=max(W1,U(sum(abs(x).upper()**2 for x in v).sqrt()));W2=max(W2,U(sum(abs(x).upper()**2 for x in e).sqrt()))
        meta.append(left[3:6]);Qx.append(Qx[-1]+inc[0]);Ax.append(Ax[-1]+inc[1]);By.append(By[-1]+inc[2])
    if cfg.get("scale_num",1)==cfg.get("scale_den",1):assert 89.640<W2<150 and 5<W1<8,(W1,W2)
    else:assert 0<W2<400 and 0<W1<20,(W1,W2)
    print("Directed analytic first and second waist-vector bounds",W1,W2,flush=True)
    meta.append(right[3:6]);xq=Qx[-1];L=4*xq;raw=[];width=0.;vrad=0.;xrad=0.;prad=0.;maxstep=0.
    for k in range(4):
        order=range(len(meta)) if k%2==0 else range(len(meta)-1,-1,-1)
        for i in order:
            if k>0 and (i==0 if k%2==0 else i==len(meta)-1):continue
            g=(k*xq+Qx[i]) if k%2==0 else ((k+1)*xq-Qx[i])
            sx=(1,-1,-1,1)[k];sy=(1,1,-1,-1)[k]
            ac,bc,sc=meta[i];vs=[sy*ac,sx*bc,sc];pos=[sx*(Ax[-1]-Ax[i]),sy*By[i],arb(0)]
            raw.append([inside(g),*[inside(t) for t in vs+pos]])
            xrad=max(xrad,E(g));vrad=max(vrad,U(sum(Q(str(E(t)))**2 for t in vs).sqrt()));prad=max(prad,U(sum(Q(str(E(t)))**2 for t in pos).sqrt()))
    table=np.asarray(raw);length=inside(L);grid=length*np.arange(N)/N;maxstep=float(np.max(np.diff(table[:,0])))+2*xrad;assert np.min(np.diff(table[:,0]))>0
    point_error=xrad+E(L)+1e-12
    A=np.stack([np.interp(grid,table[:,0],table[:,i]) for i in (1,2,3)],axis=1);B=A.copy();B[:,2]*=-1
    X=np.stack([np.interp(grid,table[:,0],table[:,i]) for i in (4,5,6)],axis=1)
    etaA=vrad+W1*point_error+W2*maxstep**2/8+1e-12
    etaX=prad+2*point_error+2*W1*maxstep**2/8+1e-12
    return A,B,X,dict(width=length,length_error=E(L),A0=etaA,X0=etaX,W1=W1,W2=W2,waist_radius_parameter=[float(d.lower()),float(d.upper())],interpolation_maxstep=maxstep,shape_field_error=vrad,position_field_error=prad,initial_abscissa_err=point_error)

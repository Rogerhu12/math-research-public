"""Directed initialization with a bracketed true 4.24 seat transition root."""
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
def val(x,seg,d,scale):
    s=x.sin();c=x.cos();shift=Q(21,106)
    f=Q(161,500)+Q(27,1000)*pw(s,6)
    if seg==2:rho=Q(106,25)+0*x
    elif seg==0:rho=f
    else:
        q=(arb.pi()/2-shift-x)/(d-shift)
        S=pw(q,4)*(35-84*q+70*q*q-20*q*q*q)
        rho=Q(106,25)*(1-S)+f*S
    if scale is None:return rho*(s-c)
    R=rho*scale;gal=(1+R*R/4).sqrt();p=R/(2*gal);q=1/gal
    return [gal,R*s,R*c,-p*s,p*c,q]
def transition():
    # Taylor integration on the actual three pieces. The only scalar to be inverted
    # is the monotone difference of intercepts.
    T=arb.pi()/2;delta=Q(21,106)
    def balance(d):
        f=-Q(1769,2000)
        for j,(a,b) in enumerate([(arb(0),T-d),(T-d,T-delta),(T-delta,T)]):
            m=12;width=(b-a)/m
            for i in range(m):
                lo=a+i*width;hi=a+(i+1)*width;mid=(lo+hi)/2;h=width/2
                def jet(x):return val(arb_series([x,arb(1)],prec=17),j,d,None)
                P=jet(mid);B=jet(lo.union(hi))
                f+=2*sum(P[k]*pw(h,k+1)/(k+1) for k in range(0,16,2))+arb(0,2*abs(B[16])*pw(h,17)/17)
        return f
    lo,hi=Q(3268,10000),Q(3275,10000)
    assert balance(lo)<0 and balance(hi)>0
    for j in range(42):
        z=(lo+hi)/2;s=balance(z)
        if s>0:hi=z
        elif s<0:lo=z
        else:break
    assert (hi-lo)<Q(1,10**12),(lo,hi)
    return lo.union(hi)
def initialize(N,cfg):
    scale=Q(cfg.get("scale_num",1),cfg.get("scale_den",1));t=arb.pi()/2;d=transition();knots=[arb(0)];segments=[]
    for j,(a,b,m) in enumerate([(arb(0),t-d,cfg['bulk']),(t-d,t-Q(21,106),cfg['blend']),(t-Q(21,106),t,cfg['flat'])]):
        for i in range(1,m+1):knots.append(a+(b-a)*i/m);segments.append(j)
    def quad(i,d=None):
        a,b=knots[i:i+2];j=segments[i];h=b-a;left=val(a,j,d,scale);right=val(b,j,d,scale);mid=val((a+b)/2,j,d,scale);jet=val(arb_series([a.union(b),arb(1)],prec=5),j,d,scale)
        def coeff(x,k):return x[k] if k<len(x) else arb(0)
        n=1 if d is None else 3
        integrals=[h*(l+4*m+r)/6+arb(0,U(abs(coeff(v,4))*h**5/120)) for l,m,r,v in zip(left[:n],mid[:n],right[:n],jet[:n])]
        return integrals,jet,left,right
    meta=[];Qx=[arb(0)];Ax=[arb(0)];By=[arb(0)];W1=W2=0.
    for i,j in enumerate(segments):
        inc,jet,left,right=quad(i,d);g=jet[0];AA=jet[3:6]
        def cf(x,k):return x[k] if k<len(x) else arb(0)
        v=[cf(z,1)/g[0] for z in AA];e=[(2*cf(z,2)-g[1]*f)/g[0]**2 for z,f in zip(AA,v)]
        W1=max(W1,U(sum(abs(x).upper()**2 for x in v).sqrt()));W2=max(W2,U(sum(abs(x).upper()**2 for x in e).sqrt()))
        meta.append(left[3:6]);Qx.append(Qx[-1]+inc[0]);Ax.append(Ax[-1]+inc[1]);By.append(By[-1]+inc[2])
    assert 0<W2<4000 and 0<W1<120,(W1,W2)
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
    return A,B,X,dict(width=length,length_error=E(L),A0=etaA,X0=etaX,W1=W1,W2=W2,transition_bracket=[float(d.lower()),float(d.upper())],interpolation_maxstep=maxstep,shape_field_error=vrad,position_field_error=prad,initial_abscissa_err=point_error)

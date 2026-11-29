"""Outward Peano-series enclosure on the W040 branch's two-pulse R329 extension."""
import argparse
import json
import math
import importlib.util
from pathlib import Path
from fractions import Fraction as Q

from mpmath import iv

PINF=math.inf

def dn(x):return math.nextafter(x,-PINF)
def up(x):return math.nextafter(x,PINF)
def add(x,y):return (dn(x[0]+y[0]),up(x[1]+y[1]))
def neg(x):return (-x[1],-x[0])
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    v=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1])
    return (dn(min(v)),up(max(v)))
def div(x,y):
    if y[0]<=0<=y[1]:raise ValueError('division by an unresolved interval')
    return mul(x,(dn(1/y[1]),up(1/y[0])))
def point(x):return (x,x)
def rat(q):
    v=float(q)
    return (dn(v),up(v))
def maxabs(x):return max(-x[0],x[1])
def union(x,y):return (min(x[0],y[0]),max(x[1],y[1]))
def sq(x):
    return (0 if x[0]<=0<=x[1] else dn(min(x[0]**2,x[1]**2)),up(maxabs(x)**2))
def sqrt(x):
    if x[0]<0:raise ValueError('unresolved radicand')
    return dn(math.sqrt(x[0])),up(math.sqrt(x[1]))
zero=point(0.);one=point(1.)
def scale(x,v):return mul(x,point(v))
def mat(A,B):
    return [add(mul(A[2*i],B[j]),mul(A[2*i+1],B[2+j])) for i in range(2) for j in range(2)]
def apply(A,y):
    return [add(mul(A[2*i],y[0]),mul(A[2*i+1],y[1])) for i in range(2)]
def phi(A,h):
    # Peano-Baker series: interval matrix powers cover all ordered products,
    # even when point matrices at different times do not commute.
    I=[one,zero,zero,one]
    D=[mul(v,h) for v in A]
    uppernorm=up(max(up(maxabs(D[0])+maxabs(D[1])),up(maxabs(D[2])+maxabs(D[3]))))
    if uppernorm>=.12:raise ValueError('increase panels')
    s=I;p=I;partial=I
    for k in range(1,7):
        p=[div(v,point(float(k))) for v in mat(p,D)]
        s=[add(x,y) for x,y in zip(s,p)]
        partial=[add(x,union(zero,y)) for x,y in zip(partial,p)]
    # 1/(1-norm/8) bounds all terms after order six relative to the first omitted.
    rem=div(div(mul(mul(mul(sq(point(uppernorm)),sq(point(uppernorm))),sq(point(uppernorm))),point(uppernorm)),
                point(5040.)),sub(one,div(point(uppernorm),point(8.))))[1]
    fuzz=(-rem,rem)
    return [add(v,fuzz) for v in s],[add(v,fuzz) for v in partial]


def start():
    iv.dps=65
    k=iv.sqrt(72);r=iv.mpf(27)/20;e=iv.mpf(8)/10**11
    co=iv.cos(k*iv.ln(r));si=iv.sin(k*iv.ln(r))
    F=e*r**9*co/2
    S=-(iv.mpf(55)/10**6*r**-17)*r/2*e*r**8*k*si
    wrap=lambda z:(dn(float(z.a)),up(float(z.b)))
    return [wrap(F),wrap(S)]


def sw(t):return t**3*(10-15*t+6*t*t)
def swp(t):return 30*t*t*(1-t)**2


def certify(n):
    r0,r1=Q(27,40),Q(26,25);width=(r1-r0)/2
    base=lambda r:Q(55,10**6)*(2*r)**-17
    wb=base(r0)
    cuts=list(map(Q,['0','.08','.29','.54','.76','1']))
    Y=start()
    maxes={k:0. for k in ('F','Fprime','Fsecond','U','Uprime','Usecond','slope','slopeDerivative','heightSlope','heightHessian','radiusCorrection','radiusSlopeCorrection','radiusHessian','gram')}
    real=math.inf;maxwidth=0.
    for cell in range(2):
        low=Q(0) if cell==0 else Q(3,10**6)*12**cell-wb
        hi=Q(25,1000)*Q(21,10)**cell
        nex=Q(3,10**6)*12**(cell+1)-wb
        vals=[low,low,hi,hi,nex,nex]
        for j in range(5):
            L=width*(cuts[j+1]-cuts[j]);ra=r0+width*(cell+cuts[j]);p0=vals[j];delta=vals[j+1]-p0
            for k in range(n):
                a,b=Q(k,n),Q(k+1,n)
                rl,rh=ra+L*a,ra+L*b
                rr=(rat(rl)[0],rat(rh)[1])
                wlo=base(rh)+min(p0+delta*sw(a),p0+delta*sw(b))
                whi=base(rl)+max(p0+delta*sw(a),p0+delta*sw(b))
                w=(rat(wlo)[0],rat(whi)[1])
                slopes=[delta*swp(t)/L for t in [a,b]+([Q(1,2)] if a<=Q(1,2)<=b else [])]
                wp=(rat(-17*base(rl)/rl+min(slopes))[0],rat(-17*base(rh)/rh+max(slopes))[1])
                ref=point(math.sqrt(w[0]*w[1]))
                A=[div(v,rr) for v in [point(9.),div(ref,w),scale(div(w,ref),-72.),point(-8.)]]
                out,rng=phi(A,rat(rh-rl))
                y0=[Y[0],div(Y[1],ref)]
                mid=apply(rng,y0);yn=apply(out,y0)
                F,S=mid[0],mul(mid[1],ref)
                Y=[yn[0],mul(yn[1],ref)]
                Fp=div(add(scale(F,9.),div(S,w)),rr)
                Fpp=neg(div(mul(wp,S),mul(sq(w),rr)))
                U=scale(S,.125);Up=neg(mul(w,Fp));Upp=neg(div(scale(mul(wp,F),9.),rr))
                gu=rat(Q(32,9));gf=point(4.5);eu=rat(Q(5,9))
                gg=add(mul(gu,sq(U)),mul(gf,sq(F)))
                x=div(gg,sq(rr))
                y=div(add(mul(gu,mul(U,Up)),mul(gf,mul(F,Fp))),rr)
                ee=add(mul(eu,sq(Up)),scale(sq(Fp),.5))
                # Cancellation-resistant radius derivative corrections.
                h=mul(rr,sqrt(sub(one,x)))
                hp=div(sub(one,y),sqrt(sub(one,x)))
                ap=div(add(sub(x,scale(y,2)),sq(y)),mul(sub(one,x),add(hp,one)))
                hpp=div(sub(sub(scale(ap,-2),sq(ap)),add(mul(gu,add(sq(Up),mul(U,Upp))),mul(gf,add(sq(Fp),mul(F,Fpp))))),h)
                dvr=add(neg(ee),div(sub(sub(scale(y,2.),sq(y)),x),sub(one,x)))
                ratio=add(one,div(dvr,sq(w)))
                real=min(real,ratio[0])
                if ratio[0]<=0:
                    raise ValueError(f'Increase enclosure resolution; W²/w² unresolved at {float(rl)}; width {maxwidth}')
                W=mul(w,sqrt(ratio))
                Wp=div(sub(sub(sub(mul(w,wp),mul(eu,mul(Up,Upp))),scale(mul(Fp,Fpp),.5)),mul(hp,hpp)),W)
                ch=div(dvr,add(W,w))
                ah=neg(div(gg,add(h,rr)))
                # Exact angular means cancel. Each residual uses absolute majorants
                # on true trigonometric coefficients; no angle grid is used.
                E=add(scale(add(mul(ap,Up),mul(ch,Fp)),2.),zero)
                Eb=up(maxabs(E)+up(.5*up(up(maxabs(Up)**2)+up(maxabs(Fp)**2))))
                # In G the coefficient of the first mode vanishes for all h.
                Gb=up(.5*up(up((8/3*maxabs(U))**2)+up((3*maxabs(F))**2))/(rr[0]**2))
                Hb=up((up(8/3*maxabs(ap)*maxabs(U))+up(maxabs(ah)*maxabs(Up)/3)
                        +up(3*maxabs(ch)*maxabs(F))+up(8/3*maxabs(Up)*maxabs(U))+up(3*maxabs(Fp)*maxabs(F)))/rr[0])
                es={'F':F,'Fprime':Fp,'Fsecond':Fpp,'U':U,'Uprime':Up,'Usecond':Upp,'slope':w,'slopeDerivative':wp,'heightSlope':W,'heightHessian':Wp,'radiusCorrection':ah,'radiusSlopeCorrection':ap,'radiusHessian':hpp}
                for key,ivv in es.items():maxes[key]=max(maxes[key],maxabs(ivv))
                maxes['gram']=max(maxes['gram'],up((max(Eb,Gb)+Hb)*(1+2e-14)+1e-290))
                maxwidth=max(maxwidth,Y[0][1]-Y[0][0])
    return dict(panelsPerPart=n,terminalVertical=Y[0],maxVerticalWidth=maxwidth,meanRadicandRatioLower=real,envelopes=maxes)


def with_lift(rec,data,coeff):
    import numpy as np
    sf=Path(__file__).with_name("3f95_short_exact_port.py")
    sp=importlib.util.spec_from_file_location("r330_exact_jet",sf);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    rows=json.loads(Path(data).read_text())['rows']
    with np.load(coeff) as z:
        c=m.exact_correction([rows[-2][3],rows[-1][3]],tuple(z[k] for k in ['delta','derivative','second']),Q(27,20))
    c[0,2,0]=Q(0)
    v=np.empty((3,3),dtype=object)
    for i,b in np.ndindex(v.shape):
        v[i,b]=sum(abs(c[i,j,k])*Q(1,2)**(1-i)*(3*k+int(j!=2))**b for j,k in np.ndindex(c.shape[1:]))
    H=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)]]
    L=Q(18,1000)
    lift=np.empty((3,3),dtype=object)
    for a in range(3):
        for b in range(3):lift[a,b]=sum(sum(map(abs,h))*L**(i-a)*v[i,b] for i,h in enumerate(H))
        H=[[i*x for i,x in enumerate(h) if i] for h in H]
    # Convert every already-outward binary endpoint into its exact dyadic value.
    e={k:Q(w) for k,w in rec['envelopes'].items()}
    r=Q(27,40)
    j0=e['radiusCorrection']+2*e['U'];j1=e['radiusSlopeCorrection']+2*e['Uprime'];j2=e['radiusHessian']+2*e['Usecond']
    jac=j1+4*j0/r+lift[1,0]+lift[0,1]/r
    mix=4*j1/r+4*j0/r**2
    hess=max(j2,16*j0/r**2+j1/r)+mix
    zrr=e['heightHessian']+e['Fsecond']
    zra=3*(e['Fprime']/r+e['F']/r**2)
    zaa=9*e['F']/r**2+(e['heightSlope']+e['Fprime'])/r
    extra_hess=max(lift[2,0],lift[0,2]/r**2+lift[1,0]/r)+lift[1,1]/r+lift[0,1]/r**2
    hess+=max(zrr,zaa)+zra+extra_hess
    dr,da=lift[1,0],lift[0,1]/r
    # The normalized radii tangents of the unlifted shell have norm <1.002.
    # In the operator perturbation use the maximum diagonal plus the cross entry.
    gram=e['gram']+2*Q('1.002')*max(dr,da)+max(dr*dr,da*da)+Q('1.002')*(dr+da)+dr*da
    assert e['gram']<Q('6.783e-8') and (1+e['slope']**2)*(1+e['gram'])<Q('1.002')**2
    assert jac<Q('.000001') and hess<Q('2.65') and gram<Q('8e-8')
    # R332 old tail slope includes the physical graph-coordinate scaling.
    global_hess=Q('3.76')/Q('.5')
    assert global_hess>hess and (1-Q('.000001'))**2/global_hess>Q('.1329')
    disp=lambda x: math.nextafter(float(x),math.inf)
    return dict(liftBounds=[[disp(z) for z in line] for line in lift],physicalHorizontalDerivativeError=disp(jac),
               physicalCartesianHessian=disp(hess),fullContinuousGram=disp(gram),filledDiskReachLower=.1329)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--panels',type=int,default=1024)
    ap.add_argument('--data',type=Path);ap.add_argument('--coeff',type=Path)
    a=ap.parse_args();res=certify(a.panels)
    if a.data is not None:res['fullLiftAndGeometry']=with_lift(res,a.data,a.coeff)
    print(json.dumps(res,indent=2))

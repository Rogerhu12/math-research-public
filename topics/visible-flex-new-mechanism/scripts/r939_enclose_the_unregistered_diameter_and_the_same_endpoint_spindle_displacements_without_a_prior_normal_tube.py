"""Directed whole-domain endpoint support of the explicit radial-moment and spindle sphere; no reach assumption."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from flint import arb,ctx


Q=1<<24
T=1<<21
POS=1<<22


def frac(x):
    return F.from_float(float(x))


def av(x):
    x=x if isinstance(x,F) else frac(x)
    return arb(x.numerator)/x.denominator


def amap(fn,v):
    return np.array([fn(x) for x in v.ravel()],dtype=object).reshape(v.shape)


def lower_int(x,scale):
    v=int(float(x)*scale)
    if not abs(x-arb(v)/scale)<arb(2)/scale:raise ArithmeticError('integer enclosure')
    return v


def raw_controls(z,it):
    # The sampled binary Fourier coefficients, dyadic radial knots, and the selected knot groups define the map.
    sb=z['s'];ss=[frac(v) for v in sb];weights=z['weights']
    width=float(z['width']);macro=[0]
    for i in range(1,len(sb)-1):
        if sb[i]-sb[macro[-1]]>=width and sb[-1]-sb[i]>=.6*width:macro.append(i)
    macro.append(len(sb)-1)
    arr=z['cartesian_trace'][it]
    a=amap(frac,np.stack([arr.real,arr.imag],axis=-1))
    X,V,K=a
    upper_core=frac(z['pole'])-frac(z['inner'])*frac(z['S'])
    lower_core=frac(z['pole'])-frac(z['outer'])*frac(z['S'])
    mode=np.array(list(range(len(weights))),dtype=object)
    coeff=[];points=[];L=F(0);M=F(0)
    def packed(v):
        nonlocal L,M
        w=v*np.array([int(q) for q in weights],dtype=object)[:,None,None]
        L=max(L,sum(abs(w.ravel())))
        M=max(M,sum((np.sum(abs(w),axis=(1,2))*mode**2)))
        a=amap(lambda p:int(p*Q),w)
        return np.array(a,dtype=np.int64)
    for i,l in zip(macro[:-1],macro[1:]):
        H=ss[l]-ss[i]
        y,d=X[i],V[i];ys=[y];ds=[d]
        for k in range(i,l):
            h=ss[k+1]-ss[k]
            y=y+h*d+h*h*(2*K[k]+K[k+1])/6
            d=d+h*(K[k]+K[k+1])/2
            ys.append(y);ds.append(d)
        DP=X[l]-y;DV=H*(V[l]-d)
        knots=[]
        for k in range(i,l+1):
            t=(ss[k]-ss[i])/H
            x=ys[k-i]+t**3*(10-15*t+6*t*t)*DP+t**3*(-4+7*t-3*t*t)*DV
            v=ds[k-i]+(30*t*t*(1-t)**2*DP+t*t*(-12+28*t-15*t*t)*DV)/H
            acc=K[k]+(60*t*(1-t)*(1-2*t)*DP+t*(-24+84*t-60*t*t)*DV)/(H*H)
            knots.append((x,v,acc))
        for k in range(i,l):
            if ss[k]>upper_core or ss[k+1]<-upper_core:continue
            h=ss[k+1]-ss[k]
            x,v,acc=knots[k-i];y,vv,aa=knots[k+1-i]
            vs=[x,x+h*v/5,x+2*h*v/5+h*h*acc/20,y-2*h*vv/5+h*h*aa/20,y-h*vv/5,y]
            bc=[packed(x) for x in vs];coeff.extend(bc)
            if abs(ss[k])<=lower_core:points.append(bc[0])
            if abs(ss[k+1])<=lower_core:points.append(bc[-1])
    return np.array(coeff),np.array(points),L,M


def ffcloud(A,nang):
    kk=A.shape[1]
    exact=[[arb(2*j*k)*arb.pi()/nang for j in range(nang)] for k in range(kk)]
    ph=np.array([[[lower_int(x.cos(),T),lower_int(-x.sin(),T)] for x in row] for row in exact],dtype=np.int64)
    # Each query is an exact integer dot product. The scale and range assertions also bound every partial sum.
    if kk>100 or np.abs(A).max()>128*Q:raise OverflowError('input Fourier range')
    bound=np.abs(A).sum(axis=(1,3),dtype=np.int64).max()
    if int(bound)*(T+2)>=2**62:raise OverflowError('Fourier dot budget')
    y=A.transpose(0,2,1,3).reshape(-1,2*kk)@ph.transpose(0,2,1).reshape(2*kk,nang)
    return np.floor_divide(y,Q*T//POS).reshape(len(A),3,nang).transpose(0,2,1).reshape(-1,3)


def cap_points(z,it,side,nr,na,npiece):
    S=av(float(z['S']));outer=av(float(z['outer']));inner=av(float(z['inner']))
    idx=0 if side<0 else 1
    h,k,yaw=[av(x) for x in z[f'h_phase_yaw_{idx}'][it]]
    raw=[av(x) for x in z[f'quat_{idx}'][it]]
    x,y,v,w=raw;d=sum(q*q for q in raw)
    R=[[1-2*(y*y+v*v)/d,2*(x*y-v*w)/d,2*(x*v+y*w)/d],
       [2*(x*y+v*w)/d,1-2*(x*x+v*v)/d,2*(y*v-x*w)/d],
       [2*(x*v-y*w)/d,2*(y*v+x*w)/d,1-2*(x*x+y*y)/d]]
    C=[av(x) for x in z[f'C_{idx}'][it]]
    co=(k+yaw).cos();si=(k+yaw).sin()
    if not (S>1 and S<1.01 and h>.82 and h<1.18 and outer<.861):raise ArithmeticError('cap curvature domain')
    # On this whole cap, sqrt(1-h^2 sin^2 eta)>.43 and curvature max < 3/S.
    minimum=(1-(h*outer.sin())**2).sqrt()
    if not minimum>arb('.43'):raise ArithmeticError('elliptic domain')
    second_bound=h*h/minimum+h**4/(4*minimum**3)
    eint=S*outer**3*second_bound/(24*npiece**2)
    result=[];actual=[]
    for i in range(nr+1):
        theta=outer*i/nr;st,ct=theta.sin(),theta.cos()
        for j in range(na):
            u=2*side*arb.pi()*j/na-k
            eta=(st*u.cos()).asin()
            fl=eta/npiece
            integral=fl*sum((1-(h*(fl*(2*a+1)/2).sin())**2).sqrt() for a in range(npiece))
            angle=(st*u.sin()/ct).atan()/h
            X=S*integral;Y=S*h*eta.cos()*angle.sin();Z=S*h*(eta.cos()*angle.cos()-1)
            xyz=[co*X-si*Y,si*X+co*Y,Z]
            q=[lower_int(c+sum(a*b for a,b in zip(row,xyz)),POS) for c,row in zip(C,R)]
            result.append(q)
            if theta<inner:actual.append(q)
    error=4*arb(1)/POS+eint
    # Vector chord interpolation in the angular and radial variable.
    sag=(3*S*(outer/nr)**2+4*S*(2*arb.pi()/na)**2)/8
    return result,actual,error+sag,error


def dirnet(n):
    domain=np.arange(-n,n+1)
    return np.unique(np.array([np.roll([n,x,y],k) for x in domain for y in domain for k in range(3)]),axis=0)


def integer_width(x,ds):
    if abs(x).max()>16*POS or abs(ds).max()>1024:raise ArithmeticError('support dot budget')
    d2=np.sum(ds*ds,axis=1)
    high,low=np.full(len(ds),-2**60,dtype=np.int64),np.full(len(ds),2**60,dtype=np.int64)
    for k in range(0,len(x),1100):
        z=x[k:k+1100]@ds.T
        high=np.maximum(high,z.max(axis=0));low=np.minimum(low,z.min(axis=0))
    a=high-low
    w=max(F(int(k)**2,int(g)*POS**2) for k,g in zip(a,d2))
    return av(w).sqrt()


def certificate(z,nang=128,nr=22,cap_na=96,nq=25,net=14):
    ctx.prec=120;dirs=dirnet(net)
    tables=[]
    for it in [0,-1]:
        B,P,L,M=raw_controls(z,it)
        if it==0:Y=ffcloud(B,nang)
        else:Y=ffcloud(P,nang)
        # Per-component interpolation error. True trig quantization error <=2/T.
        fer=2*(arb(1)/POS+arb(2*B.shape[1])/Q+2*(av(L)+arb(2*B.shape[1])/Q)/T)
        fsag=(2*arb.pi()/nang)**2*av(M)/8
        pts=[Y];err=fer+(fsag if it==0 else 0)
        ce=[]
        for sg in [-1,1]:
            q,v,du,dl=cap_points(z,it,sg,nr,cap_na,nq)
            pts.append(np.array(q if it==0 else v,dtype=np.int64));ce.append(du if it==0 else dl)
        for other in ce:err=(err+other+abs(err-other))/2
        width=integer_width(np.vstack(pts),dirs)
        if it==0:
            cosine=(1-arb(1)/(2*net**2)).sqrt()
            diam0=(width+2*err)/cosine
        else:diam1=width-2*err
        tables.append(dict(fourier_l1=str(av(L)),second_angular=str(av(M)),fourier_rounding=str(fer),
                           angular_sag=str(fsag),position_error=str(err),sample_support=str(width),
                           support_vectors=len(dirs),cloud_size=sum(len(x) for x in pts)))
    def pole_dist(it):
        C=[list(map(av,z[f'C_{i}'][it])) for i in [0,1]]
        return sum((a-b)**2 for a,b in zip(*C)).sqrt()
    mat=abs(pole_dist(-1)-pole_dist(0))/2
    return dict(initial_upper=str(diam0),final_lower=str(diam1),hausdorff_lower=str((diam1-diam0)/2),
                material_lower=str(mat),material_margin=str(mat-3*diam0/10),tables=tables)

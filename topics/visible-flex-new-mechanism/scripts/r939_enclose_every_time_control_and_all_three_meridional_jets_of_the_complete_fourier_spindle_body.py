"""Directed rectangular control coefficients of the exact time-cubic/radial-quintic Fourier core."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from flint import arb

Q=1<<28
W=1<<27


def frac(x):
    return F.from_float(float(x))


def av(x):
    x=F(x)
    return arb(x.numerator)/x.denominator


def fractions(a):
    return np.array([frac(q) for q in np.ravel(a)],dtype=object).reshape(a.shape)


def spline_controls(stations):
    t=list(map(frac,stations));n=len(t);h=np.array([b-a for a,b in zip(t,t[1:])],dtype=object)
    assert all(x>0 for x in h)
    e=np.array([[F(i==j) for j in range(n)] for i in range(n)],dtype=object)
    A=np.zeros((n,n),dtype=object);A[0,0]=A[-1,-1]=1
    rhs=np.zeros((n,n),dtype=object)
    for i in range(1,n-1):
        a,b=h[i-1],h[i]
        A[i,i-1:i+2]=[a,2*(a+b),b]
        rhs[i]=6*((e[i+1]-e[i])/b-(e[i]-e[i-1])/a)
    for i in range(1,n):
        ratio=F(A[i,i-1])/A[i-1,i-1]
        A[i,i]-=ratio*A[i-1,i]
        rhs[i]-=ratio*rhs[i-1]
    M=np.zeros_like(rhs)
    M[-1]=rhs[-1]
    for i in range(n-2,-1,-1):
        M[i]=(rhs[i]-A[i,i+1]*M[i+1])/F(A[i,i])
    bc=[]
    for i,d in enumerate(h):
        left=(e[i+1]-e[i])/d-d*(2*M[i]+M[i+1])/6
        right=(e[i+1]-e[i])/d+d*(M[i]+2*M[i+1])/6
        bc.append([e[i],e[i]+d*left/3,e[i+1]-d*right/3,e[i+1]])
    bc=np.array(bc,dtype=object)
    assert all(x==1 for x in bc.sum(axis=-1).ravel())
    return bc


def quant(a):
    v=np.array([int(x*Q) for x in a.ravel()],dtype=np.int64).reshape(a.shape)
    assert np.max(np.abs(v))<1<<35
    return v


def radial(z,it):
    sb=z['s'];s=list(map(frac,sb));weights=z['weights'].astype(int)
    lim=frac(z['pole'])-frac(z['inner'])*frac(z['S'])
    group=[0];width=float(z['width'])
    for i in range(1,len(s)-1):
        if sb[i]-sb[group[-1]]>=width and sb[-1]-sb[i]>=.6*width:group.append(i)
    group.append(len(s)-1)
    a=z['cartesian_trace'][it]
    X,V,K=fractions(np.stack([a.real,a.imag],axis=-1))*weights[None,None,:,None,None]
    fields=[[],[],[]];cells=[]
    for first,last in zip(group[:-1],group[1:]):
        span=s[last]-s[first];y,d=X[first],V[first];ys=[y];vs=[d]
        for i in range(first,last):
            h=s[i+1]-s[i]
            y=y+h*d+h*h*(2*K[i]+K[i+1])/6
            d=d+h*(K[i]+K[i+1])/2
            ys.append(y);vs.append(d)
        dp=X[last]-y;dv=span*(V[last]-d)
        ends=[]
        for i in range(first,last+1):
            u=(s[i]-s[first])/span
            y=ys[i-first]+u**3*(10-15*u+6*u*u)*dp+u**3*(-4+7*u-3*u*u)*dv
            v=vs[i-first]+(30*u*u*(1-u)**2*dp+u*u*(-12+28*u-15*u*u)*dv)/span
            a=K[i]+(60*u*(1-u)*(1-2*u)*dp+u*(-24+84*u-60*u*u)*dv)/span**2
            ends.append((y,v,a))
        for i in range(first,last):
            if s[i]>lim or s[i+1]<-lim:continue
            h=s[i+1]-s[i]
            a,v,b=ends[i-first];y,w,e=ends[i+1-first]
            row=[a,a+h*v/5,a+2*h*v/5+h*h*b/20,y-2*h*w/5+h*h*e/20,y-h*w/5,y]
            for j in range(3):
                fields[j].append(quant(np.stack(row)))
                if j<2:row=[(5-j)*(q-p)/h for p,q in zip(row,row[1:])]
            cells.append(i)
    return np.array(cells),[np.stack(q) for q in fields]


def temporal(raw,T):
    # raw is the exact radial coefficient times Q truncated towards zero at each source time.
    A=np.array([int(x*W) for x in T.ravel()],dtype=np.int64).reshape(-1,T.shape[-1])
    vals=raw.reshape(len(raw),-1)
    if int(abs(A).sum(axis=1).max())*int(abs(vals).max())>=1<<62:
        raise OverflowError('time dot product')
    q=(A@vals)//W
    # For each Fourier mode and coordinate, raw rounding, temporal weight rounding and final floor.
    per=np.max(abs(raw),axis=(1,2))
    na=int(abs(A).sum(axis=1).max())
    error=(1+(na+W-1)//W)+(np.sum(per+1,axis=0)+W-1)//W
    return q.reshape(*T.shape[:2],*raw.shape[1:]),error


def derivative_bound(a,err,angular_order=0,den=1):
    # Bounds the vector norm of a time-radial Bernstein convex combination at all angular arguments.
    # 'a' is an actual scaled integer table; no rounding occurs in this summation.
    m=np.arange(a.shape[-3],dtype=np.int64)**angular_order
    batch=abs(a).reshape(-1,*a.shape[-3:])+err[None]
    if int(batch.max())*int(max(1,m.max()))*batch.shape[-3]*2>=1<<61:
        raise OverflowError('Fourier variation')
    comp=(batch*m[None,:,None,None]).sum(axis=(1,3))
    maxima=comp.max(axis=0)
    return sum(av(F(int(v),Q))**2 for v in maxima).sqrt()/av(den)


def caps(z,T,alpha):
    S=frac(z['S']);theta=av(alpha);times=list(map(frac,z['times']))
    pose=[];lo=F(100);hi=F(-100);cap_abs=arb(0)
    for side in (0,1):
        h=T@fractions(z[f'h_phase_yaw_{side}'][:,0])
        lo=min(lo,min(h.ravel()));hi=max(hi,max(h.ravel()))
        quat=fractions(z[f'quat_{side}'])
        center=fractions(z[f'C_{side}'])
        pose.append((T@center,T@quat))
    out=[]
    for a in [lo,hi]:
        for sn in [arb(0),theta.sin()**2]:
            eta=av(a)*((1-sn)/(1-av(a)**2*sn)).sqrt()/av(S)
            out.extend([eta,1/(av(S)**2*eta)])
    K=max(out,key=float)
    assert all(v<arb('1.10') for v in out)
    # Project the two complete disks onto the time-cell pole chord. Each is contained in its intrinsic arclength ball.
    basic=[];projected=[]
    for i in range(len(times)-1):
        v=pose[1][0][i]-pose[0][0][i]
        mid=(v[0]+3*v[1]+3*v[2]+v[3])/8
        norm=sum(av(x)**2 for x in mid).sqrt()
        n=[av(x)/norm for x in mid]
        chord=av(min(sum(mid[j]*w[j] for j in range(3)) for w in v))/norm
        L=av(S)*theta
        basic.append(chord-2*L)
        directed=[]
        for side in (0,1):
            qu=pose[side][1][i]
            box=[]
            for col in qu.T:
                low,high=min(col),max(col)
                box.append(arb(av((low+high)/2),av((high-low)/2)))
            x,y,zq,w=box
            denom=sum(a**2 for a in box)
            if not denom>0:raise ArithmeticError('quaternion interval')
            c=(n[0]*(2*x*zq+2*y*w)+n[1]*(2*y*zq-2*x*w))/denom+n[2]*(1-2*(x*x+y*y)/denom)
            low=int(np.floor(4096*float(c.lower())))-1;high=int(np.ceil(4096*float(c.upper())))+1
            if not (c>av(F(low,4096)) and c<av(F(high,4096))):raise ArithmeticError('cosine bounds')
            low=max(F(-1),F(low,4096));high=min(F(1),F(high,4096))
            if high<low:raise ArithmeticError('inconsistent polar normal')
            near=0 if low<=0<=high else min(abs(low),abs(high))
            loss=L*(1-av(near)**2).sqrt()+arb('1.10')*L*L/2*av(max(F(0),high if side else -low))
            directed.append(loss)
        p=chord-sum(directed)
        projected.append((p+basic[-1]+abs(p-basic[-1]))/2)
    return dict(h_range=[str(av(lo)),str(av(hi))],k_upper='1.10',
                k_corner_enclosures=[str(v) for v in out],pole_to_cap_intrinsic=str(av(S)*theta),
                opposite_disk_gap_coarse=[str(q) for q in basic],opposite_disk_gap_projected=[str(q) for q in projected],
                all_opposite_caps_separated=all(v>arb('1.432') for v in projected),
                all_proved_time_intervals=len(basic))

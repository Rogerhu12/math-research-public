"""Directed physical Fourier moments at specified dyadic meridional times."""
import math
from math import isqrt
from pathlib import Path
import base64
import json
import numpy as np
from r508_material_scalar import Ball, Scalar, dot_matrix

P=1<<160
EPS=2.0**-48

def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def half(a):return a[0]//2,-((-a[1])//2)
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//P,-((-max(z))//P)
def sqrt(a):return isqrt(a[0]*P),isqrt(a[1]*P)+1

def roots(n):
    if n<4 or n&(n-1):raise ValueError('power of two required')
    c,s=(0,0),(P,P)
    for _ in range(2,n.bit_length()-1):
        old=c
        c=sqrt(half(add((P,P),old)));s=sqrt(half(add((P,P),neg(old))))
    x,y=(P,P),(0,0);v=np.empty(n,dtype=complex)
    for j in range(n//4):
        for k,(a,b) in enumerate(((x,y),(neg(y),x),(neg(x),neg(y)),(y,neg(x)))):
            if max(a[1]-a[0],b[1]-b[0])>=P//(1<<120):raise ArithmeticError('root width')
            v[j+k*n//4]=complex((a[0]+a[1])/(2*P),(b[0]+b[1])/(2*P))
        x,y=add(mul(x,c),neg(mul(y,s))),add(mul(y,c),mul(x,s))
    return v


class Basis:
    def __init__(self,n):
        self.n=n;self.root=r=roots(n)
        co=Ball(r.real,3e-16);si=Ball(r.imag,3e-16);a=Ball(.43)
        den=1.+a*a-2*a*co
        # z=(exp(i phi)-a)/(1-a exp(i phi)), evaluated on the real circle.
        cy=((1.+a*a)*co-2*a)/den;sy=(1.-a*a)*si/den
        w=cy.c+1j*sy.c;ew=(cy.r+sy.r)*(1.+8*EPS)
        power=np.ones(n,complex);err=np.zeros(n)
        C=[];S=[];E=[]
        for j in range(97):
            C.append(power.real.copy());S.append(power.imag.copy());E.append(err.copy())
            power=power*w
            err=(err+(1+err)*(ew+8*EPS))*(1+8*EPS)+1e-280
        j=np.arange(97)[:,None]
        self.v=Ball(np.array(C),np.array(E));self.dy=Ball(-j*np.array(S),j*np.array(E))
        self.dyy=-Ball(j*j)*self.v
        self.J=3*(1+a*a+2*a*cy)/(1-a*a)
        self.JJ=-6*a*sy*self.J/(1-a*a)
        ix=np.arange(25)[:,None]*np.arange(n)[None,:]%n
        self.physical=Ball(r.real[ix],3e-16)
        self.rev=np.array([int(format(k,'0%db'%(n.bit_length()-1))[::-1],2) for k in range(n)])
    def fft(self,b,kmax,analytic,odd=False):
        x=b.c[self.rev].astype(complex)
        for q in range(1,self.n.bit_length()):
            h=1<<(q-1);n=2*h;y=x.reshape(-1,n)
            left=y[:,:h].copy(); right=y[:,h:]*self.root[::self.n//n][:h].conjugate()
            y[:,:h]=(left+right)*.5;y[:,h:]=(left-right)*.5
        out=x[:kmax+1]
        # At each normalized butterfly the exact twiddle has norm one. A
        # complex product and two real additions cost at most 16 IEEE eps.
        err=(np.mean(b.r)+32*EPS*self.n.bit_length()*np.max(np.abs(b.c)))*(1.+(self.n+8)*EPS)
        if self.n<4096 or kmax>708:raise ValueError('unpriced Fourier alias')
        return Ball(-out.imag if odd else out.real,err+1e-23*analytic)
    def eval(self,b,c):
        return dot_matrix(Ball(b.c[None,:],np.broadcast_to(b.r,b.c.shape)[None,:]),c).at(0)


def exp_negative(x):
    # x has nonpositive centers in [-32,0]. Constant argument plus rounding:
    # Taylor to degree 26 on [-1/2,0], then six squares.
    v=Ball(x)/64;term=Ball(np.ones_like(x));s=term
    for j in range(1,27):
        term=term*v/j;s=s+term
    s=Ball(s.c,s.r+2e-35)
    for _ in range(6):s=s*s
    return s

def tanh(x):
    u=2*np.abs(x.c);raw=exp_negative(-np.minimum(32.,u));d=(1-raw)/(1+raw)
    return Ball(np.sign(x.c)*d.c,d.r+x.r+np.where(u>=32.,3e-14,0.)+4*EPS)

def smooth_step(value):
    def one(a):
        if a<=0:return 0.,0.
        if a>=1:return 1.,1.
        z=Ball(1)/Ball(a)-Ball(1)/(1.-Ball(a))
        if z.c-z.r>32.:return 0.,1.3e-14
        if z.c+z.r< -32.:return 1.-1.3e-14,1.
        y=.5*(1-tanh(z*.5))
        # tanh already includes the center/radius cutoff.
        return y.c-y.r-3e-16,y.c+y.r+3e-16
    lo,hi=value.hull()
    return Ball.endpoints(one(float(lo))[0],one(float(hi))[1])


class Point:
    def __init__(self,area,hpath,n=4096):
        self.scalar=Scalar(area/'meta.json',area/'jets.bin');self.b=Basis(n)
        self.h=json.loads(Path(hpath).read_text());self.knots=np.array(self.h['time'])
        self.H=np.frombuffer(base64.b64decode(self.h['HBinary64LE']),'<f8').reshape(-1,25)
        self.nm=self.h['normalization']
    def harmonic(self,t,raw=False):
        H=self.H;kn=self.knots;idx=max(0,min(len(kn)-2,np.searchsorted(kn,t,side='right')-1))
        def slope(i):
            if i<0 or i==len(kn)-1:
                a=np.zeros(25);a[0]=1;return Ball(a)
            return (Ball(H[i+1])-Ball(H[i]))/(Ball(kn[i+1])-Ball(kn[i]))
        h=Ball(H[idx])+(Ball(t)-Ball(kn[idx]))*slope(idx)
        s=Ball(.002,1e-18)
        for i in range(np.searchsorted(kn,t-.002000000000001),np.searchsorted(kn,t+.002000000000001,side='right')):
            x=Ball(t)-Ball(kn[i]);z=x/s;v=Ball(0.);power=z
            for k in range(9):
                v=v+power*((-1)**k*math.comb(8,k))/(2*k+1);power=power*z*z
            c=.5+(109395/65536)*v
            one=1-z*z;e=Ball(1.)
            for _ in range(9):e=e*one
            r=x*c+s*(109395/65536)*e/18
            trunc=Ball.endpoints(np.maximum(0,x.c-x.r),np.maximum(0,x.c+x.r))
            # Each exact compact convolution correction vanishes outside
            # [-sigma,sigma]; include zero if the floating branch can straddle.
            corr=r-trunc
            if abs(z.c)+z.r>=1:
                a,b=corr.hull();corr=Ball.endpoints(np.minimum(0,a),np.maximum(0,b))
            h=h+corr*(slope(i)-slope(i-1))
        ang=self.b.eval(h,self.b.physical)-self.nm['center']
        if raw:return tanh(ang)
        chi=smooth_step((Ball(t)-.25)*4)*smooth_step((Ball(kn[-1])-.25-t)*4)
        return tanh(ang)*chi*(-.5*Ball(self.nm['A'])/Ball(self.nm['reference']))
    def evaluate(self,t,metric):
        Z=self.scalar;b=self.b
        i=min(np.searchsorted(Z.times,t,side='right')-1,len(Z.times)-2)
        if i<0:raise ValueError('before initial cut')
        V,P0,h,coeff=Z.data(i);d=Ball(t)-Ball(Z.times[i]);s=d/h
        vv=V+d*P0;pp=P0;qq=Ball(np.zeros(97));sj=Ball(1.)
        for j,c in enumerate(coeff):
            vv=vv+d*d*sj*c/((j+1)*(j+2));pp=pp+d*sj*c/(j+1);qq=qq+sj*c;sj=sj*s
        L=Ball(6.)-Ball(5.05)
        if t<=5.05:x=Ball(0.)
        elif t>=6.:x=Ball(1.)
        else:x=(Ball(t)-5.05)/L
        for a,coef in ((Z.ca,(0,0,0,1,-3,3,-1)),(Z.cb,(0,0,0,-1,5,-9,7,-2))):
            k=Ball(0.);p=Ball(0.);v=Ball(0.);xn=Ball(1.)
            for j,c in enumerate(coef):
                k=k+c*xn;p=p+c*xn*x/(j+1);v=v+c*xn*x*x/((j+1)*(j+2));xn=xn*x
            p=p*L;v=v*L*L
            vv=vv+a*v+(a*p*(Ball(t)-6.) if t>6. else 0.)
            pp=pp+a*p
            if 5.05<t<6.:qq=qq+a*k
        v=b.eval(vv,b.v);p=b.eval(pp,b.v);a=b.eval(vv,b.dy)*b.J
        w,u,k=(Ball.endpoints(*metric[x]) for x in ('w','u','k'));ww=w*w
        X=(b.eval(qq,b.v)-u*p)/ww-1
        C=(b.eval(vv,b.dyy)*b.J*b.J+b.eval(vv,b.dy)*b.JJ+u*p)/ww-1
        M=(b.eval(pp,b.dy)*b.J-u*a)/ww;W=2*v-(p*p+a*a)/ww
        rt=W.sqrt();f=(W*rt).recip()
        vals=[C*f,-M*f,X*f,2*k*f,-rt.recip(),-2*f*(ww*(X+C)+2*k*v),-(p*C-a*M)*f,ww*rt*self.harmonic(t)/(v*v)]
        widths=[18,3,20,45,1.33,850,210,43]
        return [b.fft(row,708,widths[j],j==1) for j,row in enumerate(vals)]

if __name__=='__main__':
    import argparse,subprocess,tempfile
    from material_terminal_design import Stream,grid
    from material_terminal_full import quad_times
    pp=argparse.ArgumentParser();pp.add_argument('area',type=Path);pp.add_argument('--spacing',type=float,default=.0035)
    pp.add_argument('--outer',type=float,default=.024);pp.add_argument('--samples',type=int,default=81);pp.add_argument('--metric',type=Path)
    aa=pp.parse_args();parent=Path(__file__).parent
    old=Stream(aa.area);times=quad_times(*grid(old,aa.spacing,aa.outer))
    times=times[::max(1,len(times)//(aa.samples-2))]
    with tempfile.TemporaryDirectory() as folder:
        f=Path(folder)
        if aa.metric and aa.metric.exists():
            cached=json.loads(aa.metric.read_text())
            if cached['times']!=times.tolist():raise ValueError('changed sampled times')
            metric=cached['metric']
        else:
            (f/'times').write_text(json.dumps(times.tolist()))
            subprocess.run(['node',parent/'material_terminal_directed_metric.mjs',aa.area/'meta.json',f/'times',f/'metric'],check=True)
            metric=json.loads((f/'metric').read_text())
            if aa.metric:aa.metric.write_text(json.dumps(dict(times=times.tolist(),metric=metric)))
    pt=Point(aa.area,parent.parent/'2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json')
    tail=np.zeros(8);fees=np.zeros(8); low=np.zeros(8); comparison=np.zeros(8);at=np.zeros(8)
    for t,geo in zip(times,metric):
        rows=pt.evaluate(t,geo);prior,c,g=old.value(t)
        j=int(old.clock[np.searchsorted(old.clock[:,0],t,side='right')-1,2]);half=old.coeff[j,:,:,3]
        for k,x in enumerate(rows):
            rad=float(np.max(x.r));fees[k]=max(fees[k],rad)
            lower=float((np.sum(np.maximum(0.,abs(x.c[97:])-rad))*(1-(709+20)*EPS))-1e-25)
            upper=float((np.sum(abs(x.c[97:])+rad)*(1+(709+20)*EPS))+1e-25)
            if lower>low[k]:low[k]=lower;at[k]=t
            tail[k]=max(tail[k],upper)
            comparison[k]=max(comparison[k],float(np.max(np.abs(x.c[:97]-prior[k])-half[k]-rad)))
    print(json.dumps(dict(times=len(times),highestProjection=708,maximumMomentRadius=fees.tolist(),jointMaximumTailLower=low.tolist(),jointMaximumTailUpper=tail.tolist(),attainedLowerTimes=at.tolist(),oldIntervalsDisjoint=comparison.tolist())))

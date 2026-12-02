"""Two real Cartesian Cauchy continuations for the same composite fixed radial metric."""
import argparse
import numpy as np
from scipy.interpolate import CubicSpline
from monotone_closed import PARS,P,physical_spline,profile,waves,J,win,true_waist
from monotone_fixed import FixedChart,EXPECTED,digest,Q,HEIGHT,B
from monotone_metric_jets import metric_jet
from monotone_collar import derivative,world_du


class Metric:
    def __init__(self,base,n):
        self.base=base
        y=np.arange(n+1)/n
        coeff=np.array([metric_jet(base,t) for t in y])
        self.spline=CubicSpline(y,coeff)
        E,Ep,a,ap,app=coeff.T
        vel=ap/np.sqrt(E)
        print('metric axial speed max and y',vel.max(),y[vel.argmax()],'first/last >1',
              y[vel>1][[0,-1]].tolist() if np.any(vel>1) else [],flush=True)

    def __call__(self,y):
        E,Ep,a,ap,app=self.spline(y)
        sl=np.sqrt(E)
        ass=app/E-ap*Ep/(2*E*E)
        return sl,Ep/(2*sl),a,ap/sl,a*ass


def rotation(x,theta):
    co,si=np.cos(theta),np.sin(theta)
    return np.column_stack((co*x[:,0]-si*x[:,1],si*x[:,0]+co*x[:,1],x[:,2]))


def outer_cuff(base,v):
    n=4096
    sector=2*np.pi/3
    u=sector*np.arange(n)/n
    sp=base.sp
    coeff=sp(1)*np.array([Q]*3+[Q*Q]*3)
    rr,zz=base.rz(1)
    def curve(th):
        x=waves(coeff,th,0)+np.array([rr,0,zz])
        z=waves(coeff,th,1)
        return x,z+J(x),waves(coeff,th,2)+2*J(z)+J(J(x))
    speed=np.linalg.norm(curve(u)[1],axis=1)
    a=speed.mean()
    hats=np.fft.rfft(speed)/n
    freq=3*np.arange(len(hats))
    integ=hats.copy()
    integ[0]=0
    integ[1:]/=(1j*freq[1:])
    # The outer native waist is analytic. The discarded Fourier absolute tail is printed.
    use=100
    print('outer speed omitted coefficient sum',2*np.sum(abs(hats[use+1:])),flush=True)
    k=freq[1:use+1]
    q=v.copy()
    for _ in range(7):
        matrix=np.exp(1j*q[:,None]*k)
        val=q+(2*((matrix-1)@integ[1:use+1]).real)/a
        dv=1+(2*(matrix@hats[1:use+1]).real)/a
        q-=(val-v)/dv
    raw=curve(q)
    x,xu,xuu=[rotation(ar,q-v) for ar in raw]
    speed=np.linalg.norm(xu,axis=1)
    eu=xu/speed[:,None]
    es=np.zeros_like(eu)
    es[:,2]=-1
    normal=np.cross(es,eu)
    c=a*a*np.sum(normal*xuu,axis=1)/speed**2
    return x,es,eu,normal,c


class Shot:
    def __init__(self,metric,n,cut,side):
        self.metric=metric
        self.cut=cut
        self.n=n
        self.u=2*np.pi*np.arange(n)/(3*n)
        self.side=side
        z=np.zeros((n,14))
        if side=='inner':
            f,fp=win(self.u)
            z[:,0]=P*(1+B*fp)
            z[:,2:5]=true_waist(self.u,B)[0]
            z[:,4]=HEIGHT
            z[:,7]=1
            z[:,8:11]=np.c_[-np.sin(B*f),np.cos(B*f),np.zeros(n)]
            z[:,11:14]=np.c_[-np.cos(B*f),-np.sin(B*f),np.zeros(n)]
        else:
            x,es,eu,normal,c=outer_cuff(metric.base,self.u)
            z[:,0]=c
            for j,frag in enumerate((x,es,eu,normal)):
                z[:,2+3*j:5+3*j]=frag
        self.ini=z

    def derivative(self,x):
        hats=np.fft.rfft(x,axis=0)
        hats[self.cut+1:]=0
        k=3j*np.arange(len(hats))
        return np.fft.irfft(hats*k[:,None],n=self.n,axis=0)

    def rhs(self,y,z):
        sl,_,a,ass,Qg=self.metric(y)
        c,m=z[:,0],z[:,1]
        l=(m*m-Qg)/c
        d=self.derivative(np.column_stack((m,l)))
        es,eu,no=z[:,5:8],z[:,8:11],z[:,11:14]
        out=np.empty_like(z)
        out[:,0]=sl*(d[:,0]+ass*(c/a+a*l))
        out[:,1]=sl*(d[:,1]-ass*m/a)
        out[:,2:5]=sl*es
        out[:,5:8]=(sl*l)[:,None]*no
        out[:,8:11]=(sl*m/a)[:,None]*no
        out[:,11:14]=-(sl*l)[:,None]*es-(sl*m/a)[:,None]*eu
        return out

    def audit(self,y,z):
        sl,ep,a,aps,Qg=self.metric(y)
        C,M=z[:,0],z[:,1]
        L=(M*M-Qg)/C
        x,es,eu,no=[z[:,2+3*j:5+3*j] for j in range(4)]
        xu=world_du(x)
        xy=sl*es
        xyy=ep*es+(sl*sl*L)[:,None]*no
        xyu=sl*world_du(es)
        xuu=world_du(xu)
        dot=lambda a,b:np.sum(a*b,axis=1)
        E,F,G=dot(xy,xy),dot(xy,xu),dot(xu,xu)
        e,f,g=E/(sl*sl)-1,F/(sl*a),G/(a*a)-1
        gram=(abs(e+g)+np.hypot(e-g,2*f))/2
        det=E*G-F*F
        normal=np.cross(xy,xu)/np.sqrt(det)[:,None]
        l,m,c=map(lambda v:dot(normal,v),(xyy,xyu,xuu))
        tr=(G*l+E*c-2*F*m)/det
        cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(l*c-m*m)/det)))/2
        return [float(gram.max()),float(cur.max()),float(np.min(abs(C))),
                float(np.max(np.linalg.norm(xu-a*eu,axis=1))),float(C.min()),float(C.max()),float(-Qg/(a*a))]

    def run(self,start,end,rate):
        n=int(round(abs(end-start)*rate))
        h=(end-start)/n
        z=self.ini.copy()
        reports=[0,.125,.21,.32,.4,.45,.47,.48,.49,.495,.498,.5,.505,.51,.52,.54,.56,.6,.65,.7,.74,.76,.78,.8,.82,.84,.85,.875,.9,.925,.95,.975,1.,end]
        ids={int(round((t-start)/h)) for t in reports if min(start,end)<=t<=max(start,end)}
        worst=0
        for i in range(n+1):
            y=start+i*h
            if i in ids or i%8==0:
                data=self.audit(y,z)
                worst=max(worst,data[0])
                if i in ids or data[0]>.025 or data[1]>14 or data[2]<1e-5:
                    print('shot',self.side,self.n,self.cut,'y Gram absK minabsC Xuerr Cmin Cmax Kg',y,*data,flush=True)
                if data[0]>.025 or data[1]>14 or data[2]<1e-5 or not np.isfinite(data).all():
                    print('numeric stopping level',y,'sampled extrema Gram',worst,flush=True)
                    return
            if i<n:
                A=self.rhs(y,z)
                D=self.rhs(y+h/2,z+h*A/2)
                E=self.rhs(y+h/2,z+h*D/2)
                F=self.rhs(y+h,z+h*E)
                z+=h/6*(A+2*D+2*E+F)
        print('completed band',self.side,start,end,'peak sampled Gram',worst,flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--angular',type=int,default=128)
    p.add_argument('--cut',type=int,default=32)
    p.add_argument('--rate',type=int,default=4096)
    p.add_argument('--metric-rows',type=int,default=2048)
    a=p.parse_args()
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    metric=Metric(FixedChart(sp,768),a.metric_rows)
    Shot(metric,a.angular,a.cut,'inner').run(0,.53,a.rate)
    Shot(metric,a.angular,a.cut,'outer').run(1,.65,a.rate)


if __name__=='__main__':
    main()

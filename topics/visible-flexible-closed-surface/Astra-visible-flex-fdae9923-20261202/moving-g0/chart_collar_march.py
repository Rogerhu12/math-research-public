"""C3-Fourier collocation of the isometric Cauchy system on a periodic graph t(s,u)."""
import argparse
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.signal import resample
from accurate_shell import AccurateShell
from phase_kinematics import spin
from paired_shell import PairedShell
from reference_audit import rot,dot

class Modes:
    def __init__(self,n,K):
        self.n=n; freq=np.fft.fftfreq(n,1/n); self.k=freq; self.keep=(abs(freq)<=K)&(np.around(freq).astype(int)%3==0)
    def derivative(self,q,d=0):
        return np.fft.ifft(np.fft.fft(q,axis=0)*(self.keep*(1j*self.k)**d)[:,None],axis=0).real
    def U(self,q):return self.derivative(q,1)+rot(q)
    def UU(self,q):return self.derivative(q,2)+2*rot(self.derivative(q,1))+rot(rot(q))
    def point(self,v,u):
        w=np.exp(1j*self.k*u)*self.keep
        return ((w@np.fft.fft(v,axis=0))/self.n).real[None,:]
    def shift(self,v,new,frac):
        w=np.fft.ifft(np.fft.fft(v,axis=0)*(self.keep*np.exp(1j*self.k*frac*2*np.pi/new))[:,None],axis=0).real
        return resample(w,new,axis=0)

class Chart:
    def __init__(self,u,amp,mode,phase,start,full):
        self.q=np.cos(mode*(u-phase));self.d=-mode*np.sin(mode*(u-phase));self.dd=-mode**2*self.q
        self.a=amp;self.start=start;self.w=full-start
    def at(self,s):
        p=np.clip((s-self.start)/self.w,0,1);r=p**3*(10-15*p+6*p*p); d=30*p*p*(1-p)**2/self.w;dd=60*p*(1-p)*(1-2*p)/self.w**2
        return (s+self.a*r*self.q,1+self.a*d*self.q,self.a*r*self.d,self.a*dd*self.q,self.a*d*self.d,self.a*r*self.dd)

class Target:
    def __init__(self,f,u,a):
        self.p=PairedShell(f,u);self.chart=Chart(u,a.amplitude,a.wave,a.offset,a.start,a.full);self.u=u
    def jets(self,s):
        t,ts,tu,tss,tsu,tuu=[b[:,None] for b in self.chart.at(s)]
        x,tv,uv,tt,ut,uu=self.p.at(1-t[:,0]);tv=-tv;ut=-ut
        return x,tv*ts,uv+tv*tu,tt*ts**2+tv*tss,(ut+tt*tu)*ts+tv*tsu,uu+2*ut*tu+tt*tu**2+tv*tuu
    def data(self,s):
        x,v,w,a,b,c=self.jets(s)
        return dot(v,a),dot(w,a),dot(c,a)-dot(b,b),dot(v,v),dot(v,w),dot(w,w),x

def unitgram(v,w,D):
    E,F,G=D[3:6];p=(v-w*(F/G)[:,None])/np.sqrt(E-F**2/G)[:,None];q=w/np.sqrt(G)[:,None]
    a=dot(p,p)-1;b=dot(p,q);c=dot(q,q)-1
    return abs(a+c)/2+np.hypot((a-c)/2,b)

def second_form(v,w,a,b,c):
    cr=np.cross(v,w);area=np.linalg.norm(cr,axis=1);n=cr/area[:,None];L,M,N=[dot(o,n) for o in (a,b,c)]
    E,F,G=dot(v,v),dot(v,w),dot(w,w);H=(L*G-2*M*F+N*E)/(2*area**2);K=(L*N-M*M)/area**2;disc=np.sqrt(np.maximum(0,H**2-K))
    return area,L,M,N,H+disc,H-disc

def solve_accel(v,w,wu,vu,D):
    cr=np.cross(w,wu);det=dot(v,cr)
    acc=(D[0][:,None]*cr+D[1][:,None]*np.cross(wu,v)+(D[2]+dot(vu,vu))[:,None]*np.cross(v,w))/det[:,None]
    return acc,det

def run(a):
    f=AccurateShell(a.source,a.parent,768);n=a.rays;n2=2*n+3;u=2*np.pi*np.arange(n)/n;u2=(np.arange(n2)+.37)*2*np.pi/n2
    m=Modes(n,a.highest);m2=Modes(n2,a.highest);T=Target(f,u,a);T2=Target(f,u2,a)
    point_target=Target(f,np.array([a.point]),a) if a.point is not None else None
    scale=768*a.divisions;dt=1/scale;targets={round(z*scale) for z in a.depths};limit=max(targets); ref=f.ring(1.)
    # A common source at each RK stage for all phases, bounded in memory.
    @lru_cache(maxsize=1800)
    def data(i):return T.data(i/(2*scale))
    for phase in a.phases:
        h=phase*np.pi/3;q,*_=ref.shift(u,h);x=m.derivative(spin(f.physical(1.,q)[0],q-u-h));v=np.zeros_like(x);v[:,2]=.65
        def rhs(x,v,i,guard=True):
            w=m.U(x);wu=m.UU(x);vu=m.U(v);acc,det=solve_accel(v,w,wu,vu,data(i))
            if guard and (np.min(det)<=a.floor or np.max(abs(x))>3):raise ArithmeticError((np.min(det),np.max(det),float(u[np.argmin(det)])))
            return v,m.derivative(acc),det
        for it in range(limit+1):
            s=it/scale
            if it in targets or it==0:
                xx,vv=[m.shift(o,n2,.37) for o in (x,v)];ww=m2.U(xx);wu=m2.UU(xx);vu=m2.U(vv);D=T2.data(s)
                proj=m.shift(rhs(x,v,it*2,False)[1],n2,.37); area,L,M,N,hi,lo=second_form(vv,ww,proj,vu,wu)
                g=unitgram(vv,ww,D); ind=[int(np.argmin(abs(N))),int(np.argmax(np.maximum(abs(hi),abs(lo))))]
                qrows=[]
                for i in ind:qrows.append([float(z[i]) for z in (u2,area,L,M,N,hi,lo)])
                exact=T2.jets(s); se=second_form(*exact[1:]); co=(float(np.linalg.norm(xx-D[-1],axis=-1).max()) if phase==0 else None)
                print('state',repr((phase,s,float(g.max()),float(area.min()),float(abs(N).min()),float(np.maximum(abs(hi),abs(lo)).max()),float(np.maximum(abs(se[-2]),abs(se[-1])).max()),co,qrows)),flush=True)
                if point_target:
                    target=point_target.data(s);t,ts,tu,*_=point_target.chart.at(s); vv,ww,aa,bb,cc=[m.point(z,a.point) for z in (v,m.U(x),rhs(x,v,it*2,False)[1],m.U(v),m.UU(x))]
                    area,l,b,c,k1,k2=second_form(vv,ww,aa,bb,cc);l=l/ts**2;b=b/ts-tu*l;c=c-2*tu*b-tu**2*l
                    print('ray',repr(tuple(map(float,(phase,s,t[0],a.point,unitgram(vv,ww,target)[0],area[0]/ts[0],l[0],b[0],c[0],k1[0],k2[0])))),flush=True)
            if it==limit:break
            try:
                k1,p1,_=rhs(x,v,2*it);k2,p2,_=rhs(x+.5*dt*k1,v+.5*dt*p1,2*it+1)
                k3,p3,_=rhs(x+.5*dt*k2,v+.5*dt*p2,2*it+1);k4,p4,_=rhs(x+dt*k3,v+dt*p3,2*it+2)
            except ArithmeticError as e:
                print('stop',repr((phase,(it+1)/scale,e.args)),flush=True);break
            x+=dt*(k1+2*k2+2*k3+k4)/6;v+=dt*(p1+2*p2+2*p3+p4)/6

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--rays',type=int,default=120);p.add_argument('--highest',type=int,default=42);p.add_argument('--divisions',type=int,default=2)
    p.add_argument('--phases',nargs='+',type=float,default=[0,.25,.5,.75,1]);p.add_argument('--depths',nargs='+',type=float,default=[1/256,1/8,1/6,.19270833333333334,.20833333333333334,.21875,.2265625,.234375,.2421875,.25,.27,.29,.31,.3333333333333333]);p.add_argument('--point',type=float);p.add_argument('--start',type=float,default=.14);p.add_argument('--full',type=float,default=.215);p.add_argument('--amplitude',type=float,default=0);p.add_argument('--wave',type=int,default=3);p.add_argument('--offset',type=float,default=0);p.add_argument('--floor',type=float,default=.0001)
    a=p.parse_args();assert a.rays%6==0 and a.highest<a.rays/2 and a.wave%3==0 and abs(a.amplitude)*1.875<a.full-a.start
    run(a)

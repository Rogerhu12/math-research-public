"""General positive-sleeve double-circle weld, directly using both true ports of a variable macro waist.

The input vector is a design parameter, not an assertion of a closed immersion.
Signs agree with the public R389 dual-interface program. No radial cap profile
is fitted to the outer direction rows independently at different angles.
"""
from functools import lru_cache
import argparse,json
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from scipy.special import comb,expit
from numpy.polynomial import polynomial as pol
from r371_true_hard_shoulder import Hyperbolic,WideReference,R0,L,W,PC
from r1386_inverse_ports import InteriorNormalDisk,SleeveMetric,fit_to

BASE=np.array([.39,.37,.77,.45,.035,5,.26,.25,.11,-.03,0,0,0],float)

def unpack(v):
    if len(v)==13:v=np.r_[v,np.zeros(4),3.5]
    om,a,b,g1,g2,pow0,wide,K,k0,k1,*_=v
    return om,a,b,g1,g2,pow0,wide,K,[k0,k1,-.12,v[16]],v[10:13],list(v[13:16]),v[17]

class Ref(WideReference):
    def __init__(self,om,c):
        self.om=om;self.c=c;self.ri=R0+om*(1-np.cos(c*L))/c
        self.a=-om*np.sin(c*L)-PC;self.b=2*self.a-W*om*c*np.cos(c*L);self.v=0.
        re=self.ri-W*quad(lambda t:self.p(t)[0],0,1,epsabs=2e-14)[0]
        self.v=W*(1-PC**2)/re
        self.r=solve_ivp(lambda t,y:[-W*self.p(t)[0]],(0.,1.),[self.ri],method='DOP853',rtol=2e-13,atol=2e-15,max_step=.02,dense_output=True).sol
    def jets(self,s):
        if s<=L:return R0+self.om*(1-np.cos(self.c*s))/self.c,self.om*np.sin(self.c*s),self.om*self.c*np.cos(self.c*s)
        return super().jets(s)

class Front(Hyperbolic):
    def __init__(self,v,n):
        self.om,a,b,g1,g2,power,width,K,k,gctrl,gg,self.c=unpack(v)
        self.width=width;self.edge=L+width;self.rimK=K;self.tail=.012;self.kctrl=np.asarray(k);self.b=b
        self.rise=width;self.lead=L;self.ctrl=[]
        self.old=Ref(self.om,self.c);self.gctrl=gctrl
        self.n=n;self.q=q=2*np.pi*np.arange(n)/n;self.k=np.fft.fftfreq(n,1/n);self.mask=abs(self.k)<=n//3
        def imp(q):
            if q>=b:return 0.
            h=1.
            if q>a:
                u=(q-a)/(b-a);h=expit(1/u-1/(1-u))
            return h*np.cos(q)**power*np.exp(np.dot([g1,g2,*gg],np.cos(2*q*np.arange(1,6))))
        A=(1-self.om)*np.pi/(2*quad(imp,0.,b,points=[a],epsabs=2e-14)[0])
        self.speed=lambda q:self.om+A*imp(q)
        cut=np.arccos(abs(np.cos(q)));gp=np.array([self.speed(u) for u in cut])
        ph=q+self.d((gp-gp.mean())[:,None],-1)[:,0]
        eq=np.c_[-np.sin(ph),np.cos(ph),np.zeros(n)];es=np.tile([0.,0.,1.],(n,1))
        self.ini=np.column_stack([R0/gp,np.zeros(n),R0*self.d(eq,-1),es,eq,np.cross(es,eq)])
        ri,rs,_=self.old.jets(L)
        self.sol=solve_ivp(lambda s,y:[y[1],-self.designK(s)*y[0]],(L,self.edge),[ri,rs],method='DOP853',rtol=2e-13,atol=2e-15,max_step=width/45,dense_output=True).sol
    def designK(self,s):
        r,_,rss=self.old.jets(s);z=np.clip((s-L)/self.width,0,1);h=np.clip((s-self.edge+self.tail)/self.tail,0,1);h=h**3*(10+h*(-15+6*h))
        return -(1-h)*rss/r*np.exp(np.sin(np.pi*z)**2*self.kctrl@np.cos(np.pi*z*np.arange(len(self.kctrl))))+h*self.rimK
    def true_ports(self,ds):
        self.root=brentq(lambda s:self.jets(s)[2],getattr(self,'bend',self.edge)-self.tail,self.edge)
        span=self.edge-self.root
        # Fractions of the true *positive* window; these cuts survive small changes in K and width.
        self.so=self.edge-.40*span;self.si=self.edge-.16*span
        self.inner_continue=self.edge-.115*span;self.inner_transition=self.edge-.03*span
        Z=self.ini.copy();out=[];profiles=[];s0=0.;C=0.;G=0.;shRad=0.
        for stop in (self.so,self.si):
            ns=int(np.ceil((stop-s0)/ds));dt=(stop-s0)/ns
            for i in range(ns):
                s=s0+i*dt;a=self.field(s,Z);b=self.field(s+dt/2,Z+dt*a/2);c=self.field(s+dt/2,Z+dt*b/2);d=self.field(s+dt,Z+dt*c);Z+=dt*(a+2*b+2*c+d)/6
                if i%max(2,ns//28)==0 or i+1==ns:
                    rec=self.audit(s+dt,Z);C=max(C,rec['actualC']);G=max(G,rec['gram']);shRad=max(shRad,float(np.linalg.norm(Z[:,2:5],axis=1).max()))
            out.append(Z.copy());s0=stop
        return out,dict(shoulderC=C,shoulderG=G,shoulderRadius=shRad)

class FreeMetric(SleeveMetric):
    """p_t is a smooth positive Bernstein profile inside the same true positive sleeve."""
    def __init__(self,front):
        from r1386_inverse_ports import flat
        self.so,self.si=so,si=front.so,front.si;self.sout,self.sin=front.inner_continue,front.inner_transition;self.front=front
        self.R,self.p,self.K=map(float,front.jets(so));R,p,K=map(float,front.jets(si))
        self.tsol=solve_ivp(lambda s,t:-2*t/front.jets(s)[0],(so,self.sin),[1.],method='DOP853',rtol=3e-14,atol=1e-15,max_step=(self.sin-so)/10,dense_output=True).sol
        self.ta,self.tb,self.ti=map(self.t_at,[self.sin,self.sout,si]);self.ssol=solve_ivp(lambda t,y:[-front.jets(y[0])[0]/(2*t)],(1.,self.ta),[so],method='DOP853',rtol=3e-14,atol=1e-15,max_step=(1.-self.ta)/10,dense_output=True).sol
        m=6;e=K*R**2/4;a=2*(1-p)-2*e;b=2*e-(1-p);u=a/2+b*np.arange(m+1)/m
        v=np.log(u[:-2]/u[-2])+np.cos(np.pi*np.outer(np.arange(m-1)/4,np.arange(len(front.gctrl))))@front.gctrl
        x=np.exp(np.r_[v,0.]-max(0,max(v)));ctrl=np.r_[((m+1)*(1-p)/2-e)*x/x.sum(),e]
        self.power=np.zeros(m+1)
        for i,z in enumerate(ctrl):
            for j in range(i,m+1):self.power[j]+=2*z*comb(m,i)*comb(m-i,j-i)*(-1)**(j-i)/self.ti**(j+1)
        counts=np.arange(1,m+2);self.ia=self.power/counts;self.il=self.power/counts**2
        F,err=quad(lambda t:(1-self.w(t))*self.f(t),0,self.tb,points=[self.ta],epsabs=2e-15,epsrel=2e-13)
        S,err=quad(lambda t:self.w(t)*self.us(t),self.ta,self.tb,epsabs=2e-15,epsrel=2e-13)
        self.coeff=(1-front.jets(self.sout)[1]-S)/F
        if self.coeff<=0:raise ValueError('nonpositive normalization')
        r,p,k=front.jets(self.sout)
        self.blend=solve_ivp(lambda t,y:[-(1-self.w(t))*self.coeff*self.f(t)-self.w(t)*self.us(t),(y[0]-1)/(2*t)],(self.tb,self.ta),[p,np.log(r/np.sqrt(self.tb))],method='DOP853',rtol=3e-14,atol=2e-15,max_step=(self.tb-self.ta)/14,dense_output=True).sol
        pe,logle=self.blend(self.ta);self.logLp=logle+self.coeff*self.ta*pol.polyval(self.ta,self.il)/2
        self.join=float(pe-(1-self.coeff*self.ta*pol.polyval(self.ta,self.ia)));self.shape=[1]
        self.breaks=np.unique(np.r_[0.,.36,.77,self.ta,self.tb,self.ti,1.]).tolist()
    def f(self,t):return pol.polyval(t,self.power)
    def df(self,t):return pol.polyval(t,self.power[1:]*np.arange(1,len(self.power)))
    def prim(self,t):return [t*pol.polyval(t,self.ia),t*pol.polyval(t,self.il)]

def coss(z,j):
    A=2*np.fft.rfft(z).real/len(z);A[0]/=2;return A[:2*j+1:2]

def sins(z,j):return -2*np.fft.rfft(z).imag[2:2*j+1:2]/len(z)

def edgeFields(Y,K,q):
    R,V=Y[:,:2].T;n=1/R;m=-V/R;l=K*R+V*V/R;H=(l+n)/2;spin=np.exp(2j*q)*((l-n)/2-1j*m)
    return l,m,n,H-spin.real,H+spin.real,-spin.imag

def develop(d,takes,Q=17,total=34):
    angle=np.arange(Q)*np.pi/(2*(Q-1));X=np.zeros((Q,4,3));X[:,1,:2]=np.c_[np.cos(angle),np.sin(angle)];X[:,2,:2]=np.c_[-np.sin(angle),np.cos(angle)];X[:,3,2]=1.
    cloud=[X[:,0].copy()];ports={};C=0.
    for xa,xb in zip(np.sqrt(d.breaks[:-1]),np.sqrt(d.breaks[1:])):
        ns=max(3,int(np.ceil((xb-xa)*total)));dx=(xb-xa)/ns
        for j in range(ns):
            x=xa+(j+.5)*dx;l,m,n=d.fields(x,angle);dl=dx*d.g.at(x*x)[0]
            C=max(C,float(np.max(abs(l+n)/2+np.hypot((l-n)/2,m))))
            a=(l*dl)[:,None];b=(m*dl)[:,None];t=np.hypot(a,b)
            f=np.sinc(t/np.pi);c=.5*np.sinc(t/(2*np.pi))**2;h=np.where(t>1e-4,(1-f)/np.maximum(1e-25,t*t),1/6-t*t/120)
            T,E,N=X[:,1].copy(),X[:,2].copy(),X[:,3].copy();U=a*T+b*E
            X[:,0]+=dl*(T+a*c*N-a*h*U);X[:,1]=T+a*f*N-a*c*U;X[:,2]=E+b*f*N-b*c*U;X[:,3]=np.cos(t)*N-f*U
            cloud.append(X[:,0].copy())
        for p in takes:
            if abs(p-xb)<1e-12:ports[p]=X.copy()
    return ports,np.array(cloud),C


def full_audit(d,g,front,Y,W,qa):
    q=2*np.pi*np.arange(qa)/qa
    if front.n%qa:raise ValueError('angular audit must divide true shoulder grid')
    qq=np.arange(qa)*int(front.n//qa)
    A=np.sqrt(d.breaks);extra=np.concatenate([np.sqrt(a+(b-a)*np.linspace(0,1,max(8,d.local+2))) for a,b in zip(d.breaks,d.breaks[1:])])
    rad=np.unique(np.r_[np.linspace(0.,1.,33),A,extra])
    if len(rad)!=len(W):raise ValueError("disk audit radius mismatch")
    ff=np.fft.fftfreq(qa,1/qa)
    def dq(z,k=1):return np.fft.ifft(np.fft.fft(z,axis=0)*(1j*ff[:,None])**k,axis=0).real
    def norm(x):return np.linalg.norm(x,axis=-1)
    def jetU(r,m):return np.sqrt(r[1]**2+r[0]**2*m**2)
    o=np.array([1.,1.,-1.]);z=float(np.mean(Y[0][qq,4]+W[-1,:,0,2]))
    pts=W[:,:,0]*o+[0,0,z];support=z
    for t,X in enumerate(pts[1:],1):
        der=dq(X);N=np.cross(W[t,:,1]*o,der);N/=norm(N)[:,None]
        support=min(support,float(np.min(np.sum(N*X,axis=1))))
    rows=[]
    for s,needle,Z in zip((front.so,front.si),(1.,np.sqrt(g.ti)),Y):
        idx=np.argmin(abs(rad-needle));h=W[idx];y=Z[qq,2:].reshape(qa,4,3);r=front.jets(s)
        l,m,n,C,P,B=edgeFields(Z[qq],r[2],q);lc,mc,nc=d.fields(needle,q);f=qa
        C2=(lc+nc)/2+(np.exp(2j*q)*((lc-nc)/2-1j*mc)).real
        diff=C2-P;pc=coss(diff,qa//4);M=qa//4;VV=2*np.pi/qa*sum(np.r_[.5*jetU(r,m)[0],jetU(r,m)[1:M],.5*jetU(r,m)[M]])
        dx=dq(y[:,0]);horiz=dx[:,:2];hdir=horiz[:,0]+1j*horiz[:,1];wind=int(round(np.angle(np.roll(hdir,-1)/hdir).sum()/(2*np.pi)))
        yss=l[:,None]*y[:,3];css=(lc[:,None]*h[:,3])*o
        Y0=h[:,0]*o+[0,0,z];Ys=-h[:,1]*o;delta=Y0-y[:,0]
        rows.append(dict(s=float(s),capRadius=float(needle),K=float(r[2]),Vsample=float(VV),winding=wind,minHorizontalFraction=float(min(norm(horiz)/norm(dx))),
            position=float(max(norm(delta))),ss=float(max(norm(css-yss))),sq=float(max(norm(dq(Ys-y[:,1])))),qq=float(max(norm(dq(delta,2)))),
            fs=float(max(norm(Ys-y[:,1]))),fq=float(max(norm(dq(delta)))),capMinusShoulderMixed=float(max(abs(mc-m))),capMinusShoulderNormal=float(max(abs(nc-n))),
            perpendicularFullHighL1=float(sum(abs(pc[2:]))),perpendicularRetainedL1=float(sum(abs(pc[2:d.J+2])))))
    return dict(singlePole=z,centered2Rsample=float(2*np.max(norm(pts))),supportSample=support,capAzimuthSamples=qa,portFullJets=rows)

def cyclic_witness(front):
    q=front.q;N=len(q);h=np.floor(min(np.pi/2,np.pi-2*front.b-.025)*8192/np.pi)*np.pi/8192
    xo=front.ini[:,2:5]
    fil=np.exp(1j*h*np.fft.fftfreq(N,1/N));v=np.fft.ifft(np.fft.fft(xo,axis=0)*fil[:,None],axis=0).real
    gap=(np.linalg.norm(xo,axis=1)-np.linalg.norm(v,axis=1));return h,float(max(gap))

def evaluate(v,J,nr,nq,steps,old=None,stress=False):
    F=Front(v,nq);Y,sh=F.true_ports(.30/steps);g=FreeMetric(F)
    D=InteriorNormalDisk(g,J,nr,'m');q=F.q
    f0=edgeFields(Y[0],F.jets(F.so)[2],q);f1=edgeFields(Y[1],F.jets(F.si)[2],q)
    f=sins(f1[1],J)
    if old is None:fit_to(D,f)
    else:
        try:D.fit(f,old)
        except ArithmeticError:fit_to(D,f)
    r=D.boundary();ix=np.sqrt(g.ti);l,m,n=D.fields(ix,q)
    cc=np.asarray(r['C']);cp=np.asarray(r['l'])+np.asarray(r['n'])-cc
    perpendicular=cp-coss(f0[4],J+1);bc=np.asarray(r['B'])-sins(f0[5],J+1)
    nerr=coss(n-f1[2],J)
    d,cloud,C=develop(D,[ix,1]);M=len(cloud[0]);idx=np.arange(M)*(nq//(4*(M-1)));O=[1.,1.,-1.]
    z=float(np.mean(Y[0][idx,4]-d[1.][:,0,2]*O[2]));shapes=[];view=[]
    for state,key in [(Y[0],1.),(Y[1],ix)]:
        ref=state[idx,2:].reshape(M,4,3);raw=d[key]*O;raw[:,0,2]+=z;raw[:,1]*=-1
        dif=raw-ref;shapes.append(dif);view.append(np.max(np.linalg.norm(dif,axis=2),axis=0))
    rad=np.max(np.linalg.norm(cloud*O+[0,0,z],axis=2));D0=2*max(rad,sh['shoulderRadius'],abs(z));h,gap=cyclic_witness(F)
    optical=quad(lambda s:np.sqrt(max(0.,-F.jets(s)[2])/(F.om**2-F.jets(s)[1]**2)),0,F.root,points=[L,getattr(F,'bend',F.edge)-F.tail],epsabs=2e-8)[0]
    if not np.isfinite(optical):raise ValueError('rotational window reached singular slope')
    other=np.asarray(r['C'])-coss(f0[3],J+1)
    rows=np.r_[perpendicular[2:],.35*nerr,.24*bc,.2*other[:2],np.asarray(shapes)[0,:,0].ravel()*1.7/np.sqrt(M),np.asarray(shapes)[0,:,1:].ravel()*.30/np.sqrt(M),
     4*max(0.,.2*D0+.012-gap),2*max(0.,max(C,sh['shoulderC'])*D0-9.95)/D0,
     .9*max(0.,np.pi/2-F.b+.015-optical)]
    out=dict(**sh,capC=C,D0=D0,gap=gap,h=h,Cproduct=max(C,sh['shoulderC'])*D0,optical=optical,turnWindowHalf=np.pi/2-F.b,
             sOuter=F.so,sInner=F.si,KOuter=float(g.K),capXinner=ix,oneAxisPole=z,outerPose=view[0].tolist(),innerPose=view[1].tolist(),outerHighPerpendicularC=perpendicular[2:].tolist(),innerNormalCos=nerr.tolist(),outerMixedB=bc.tolist(),collocation=D.error)
    if stress:
        qa=min(nq,256);a,W0=D.check(nq=qa,ns=32);out['actualCap']=a;out['singlePoseAudit']=full_audit(D,g,F,Y,W0,qa)
    return rows,out,D.val.copy()

SCALE=np.array([.055,.08,.065,.45,.45,1.2,.035,.065,.22,.28,.38,.38,.38,.19,.15,.13,.22,.21])
LOW=np.array([.19,.12,.65,-2.5,-2.5,.2,.13,.012,-1.1,-1.1,-4,-4,-4,-1.1,-1.1,-1.1,-1.1,2.45])
HIGH=np.array([.68,.63,1.07,2.5,2.5,10,.55,1.8,1.1,1.1,4,4,4,1.1,1.1,1.1,1.1,4.15])

def optimize(a):
    v=np.array(json.loads(a.word)) if a.word else BASE.copy()
    if len(v)==13:v=np.r_[v,0.,0.,0.,0.,3.5]
    if a.start:
        if a.start.endswith('.json'):
            with open(a.start) as f:v=np.asarray(json.load(f)['v'],dtype=float)
        else:v=np.load(a.start)['v']
        if len(v)==13:v=np.r_[v,0.,0.,0.,0.,3.5]
    ev=lambda u,old=None,stress=False:evaluate(u,a.j,a.nr,a.nq,a.steps,old,stress)
    y,obs,state=ev(v,stress=a.audit);reg=.02
    for i in range(a.it+1):
        print(json.dumps(dict(iter=i,cost=float(y@y),v=v.tolist(),**obs)),flush=True)
        if a.out:np.savez(a.out,v=v,val=state,obs=json.dumps(obs))
        if i==a.it:break
        cols=[]
        for k,s in enumerate(SCALE):
            dv=np.zeros(18);dv[k]=s*.001
            yy,_,_=ev(v+dv,state);cols.append((yy-y)/.001)
        J=np.asarray(cols).T;H=J.T@J;G=J.T@y;ok=False
        for j in range(7):
            step=-np.linalg.solve(H+np.diag(.00003+reg*np.maximum(np.diag(H),.0006)),G);step/=max(1,np.max(abs(step)))
            for scale in [1,.50,.22,.08]:
                u=np.clip(v+scale*SCALE*step,LOW,HIGH)
                if u[1]>=u[2]-.15:continue
                try:yy,o,w=ev(u,state)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if yy@yy<y@y-1e-10 and o['gap']>.2*o['D0']+.004 and o['Cproduct']<10.12 and o['optical']>o['turnWindowHalf']+.001:
                    v,y,obs,state=u,yy,o,w;ok=True;reg=max(.0003,reg*.66);break
            if ok:break
            reg*=4
        if not ok:break
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--j',default=5,type=int);p.add_argument('--nr',default=7,type=int);p.add_argument('--nq',default=128,type=int);p.add_argument('--steps',default=155,type=int);p.add_argument('--word');p.add_argument('--start');p.add_argument('--audit',action='store_true');p.add_argument('--out');p.add_argument('--it',default=0,type=int);optimize(p.parse_args())


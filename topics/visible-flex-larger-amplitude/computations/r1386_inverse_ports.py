"""Positive polar disk with a verbatim short-A shoulder sleeve on two R372 circles.

s increases from waist to pole. The meridian distance from the pole is larger
on the outer circle s_o than on s_i.  The original positive shoulder metric
continues unchanged a positive distance beyond si.  The disk radial function
uses t=x^2, p=r_outward', u=-p_t=K lambda^2/2 and positive u throughout.
"""
import argparse,json
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import expit
from r1385_positive_multi import SpinDisk
from r1386_new_gate import NewFront
from functools import lru_cache

def flat(x):
    if x<=0:return 0.
    if x>=1:return 1.
    return expit(1/(1-x)-1/x)

class SleeveMetric:
    def __init__(self,front,so=.166,si=.169,width=.08,shape=()):
        self.so,self.si=so,si
        self.sout,self.sin=.1692,.1698
        if not .166<=so<si<=self.sout<self.sin<.17:raise ValueError("overlap outside positive analytic shoulder")
        self.front=front
        self.R,self.p,self.K=map(float,front.jets(so))
        self.tsol=solve_ivp(lambda s,t:-2*t/front.jets(s)[0],(so,self.sin),[1.],method="DOP853",rtol=3e-14,atol=1e-15,max_step=.0003,dense_output=True).sol
        self.ta,self.tb,self.ti=map(self.t_at,[self.sin,self.sout,si])
        self.ssol=solve_ivp(lambda t,s:[-front.jets(s[0])[0]/(2*t)],(1.,self.ta),[so],method="DOP853",rtol=3e-14,atol=1e-15,max_step=.0005,dense_output=True).sol
        self.width=width;self.shape=np.array(shape,float)
        if not width>0:raise ValueError("nonpositive core slope")
        C,err=quad(lambda t:(1-self.w(t))*self.f(t),0,self.tb,points=[self.ta],epsabs=2e-15,epsrel=2e-13)
        ou0,err=quad(lambda t:self.w(t)*self.us(t),self.ta,self.tb,epsabs=2e-15,epsrel=2e-13)
        self.coeff=(1-front.jets(self.sout)[1]-ou0)/C
        if self.coeff<=0:raise ValueError("nonpositive normalization")
        r,p,k=front.jets(self.sout)
        self.blend=solve_ivp(lambda t,y:[-(1-self.w(t))*self.coeff*self.f(t)-self.w(t)*self.us(t),(y[0]-1)/(2*t)],(self.tb,self.ta),[p,np.log(r/np.sqrt(self.tb))],method='DOP853',rtol=3e-14,atol=2e-15,max_step=(self.tb-self.ta)/12,dense_output=True).sol
        pe,logle=self.blend(self.ta)
        # q(t)=(p-1)/t remains regular at 0. Integrate the finite primitives
        # h=int(f), k=int(h/t) from the pole, normalizing lambda only at ta.
        self.prim=solve_ivp(lambda t,y:[self.f(t),y[0]/t if t else self.f(0)],(0.,self.ta),[0.,0.],method='DOP853',rtol=3e-14,atol=2e-15,max_step=.02,dense_output=True).sol
        end=self.prim(self.ta);self.logLp=logle+self.coeff*end[1]/2
        self.join=float(pe-(1-self.coeff*end[0]))
        self.breaks=np.unique(np.r_[0.,.3,.65,.85,self.ta,(self.ta+self.tb)/2,self.tb,self.ti,self.t_at((si+so)/2),1.]).tolist()
    def f(self,t):
        # positive affine baseline; bounded smooth free shapes vanish through first order at pole
        h=sum(a*t*t*np.cos(j*np.pi*t) for j,a in enumerate(self.shape))
        return (self.width+1-t)*np.exp(h)
    def df(self,t):
        v=np.arange(len(self.shape))*np.pi
        c=np.cos(v*t);h=t*t*(c@self.shape)
        hp=2*t*(c@self.shape)-t*t*((v*np.sin(v*t))@self.shape)
        return np.exp(h)*(-1+(self.width+1-t)*hp)
    def t_at(self,s):return float(self.tsol(s)[0])
    def w(self,t):return flat((t-self.ta)/(self.tb-self.ta))
    def us(self,t):
        r,p,K=self.front.jets(float(self.ssol(t)[0]))
        return K*r*r/(2*t)
    @lru_cache(100000)
    def atpoint(self,t):
        C=self.coeff
        if t<self.ta:
            f=self.f(t);ug=C*f
            hp,lp=self.prim(t);pm=-C*hp/t if t else -C*self.f(0)
            pp=1+t*pm;lam=np.exp(self.logLp-C*lp/2)
            # stable pole value from f'(0)=-1, which all tf^2 shape modes preserve.
            den=np.sqrt(-pm*(2+t*pm))
            num=(2*ug+2*pm)/t if t>1e-6 else (
                2*C*quad(lambda v:v*self.df(t*v),0,1)[0])
            b0=(num+pm*pm)/(2*lam*den)
            K=2*ug/lam**2;n=den/lam;l=K/n
        elif t<self.tb:
            pp,ll=self.blend(t);lam=np.exp(ll);ug=(1-self.w(t))*C*self.f(t)+self.w(t)*self.us(t)
            K=2*ug/lam**2;pm=(pp-1)/t;n=np.sqrt(1-pp*pp)/(np.sqrt(t)*lam);l=K/n;b0=(l-n)/(2*t)
        else:
            r,pp,K=self.front.jets(float(self.ssol(t)[0]))
            lam=r/np.sqrt(t);pm=(pp-1)/t;n=np.sqrt(1-pp*pp)/r;l=K/n;b0=(l-n)/(2*t)
        return lam,pp,pm,K,(n+l)/2,b0
    def at(self,t):
        t=np.asarray(t);v=np.array([self.atpoint(float(a)) for a in t.ravel()]).T
        return v.reshape((6,)+t.shape)

from scipy.sparse import issparse
from r1386_cap_attach import attach,fit_to,trace_data

class InteriorNormalDisk(SpinDisk):
    """Impose all retained nonconstant n or m coefficients on t=ti; the rim is t=1."""
    def __init__(self,g,J,nr,component="n"):
        if component not in ("n","m"):raise ValueError("unknown interior field")
        super().__init__(g,J,nr,g.breaks)
        col=np.flatnonzero(abs(self.t-g.ti)<8e-15)[-1]
        self.input_node=col
        x=np.sqrt(g.ti);M=self.L.tolil() if issparse(self.L) else self.L.copy()
        for i,k in enumerate(self.k[:J]):
            row=self.idx[i,-1];order=-k;M[row,:]=0.
            if component=="n":
                M[row,self.idx[2*J+1+order//2,col]]=2*x**order
                M[row,self.idx[J+order//2,col]]=-x**(order+2)
                M[row,self.idx[J-order//2,col]]=-x**abs(2-order)
            else:
                M[row,self.idx[J+order//2,col]]=x**(order+2)
                M[row,self.idx[J-order//2,col]]=-x**abs(2-order)
        self.L=M.tocsr() if issparse(M) else M;self.magL=abs(self.L)

def run(outer,inner,j,nr,angles,width,shape,orders,save=None,component="n"):
    oo=trace_data(outer);ii=trace_data(inner)
    # Rebuild the actual original shoulder g.  The two traces must lie on this exact input.
    with np.load(outer) as z:so=float(z['s']);ampl=float(z['amplitude'])
    with np.load(inner) as z:si=float(z['s']);ampl2=float(z['amplitude'])
    if ampl!=ampl2 or not np.array_equal(oo['q'],ii['q']):raise ValueError("ring words do not agree")
    front=NewFront(64,ampl)
    for s,tr in [(so,oo),(si,ii)]:
        if np.max(abs(np.array(front.jets(s))-[tr[k] for k in ('r','pout','K')]))>2e-12:raise ValueError("cut geometry mismatch")
    g=SleeveMetric(front,so,si,width,shape)
    q=ii['q']
    f=(2*np.fft.rfft(ii['n']).real/len(q))[2::2] if component=="n" else (-2*np.fft.rfft(ii['mout']).imag/len(q))[2::2]
    from scipy.signal import resample
    densem=resample(ii['mout'],4096)
    V=float(np.trapezoid(np.sqrt(float(ii['pout'])**2+(float(ii['r'])*densem[:1025])**2),dx=2*np.pi/4096))
    freq=np.fft.fftfreq(len(q),1/len(q))
    tang=np.fft.ifft(np.fft.fft(ii['rim'][:,0],axis=0)*(1j*freq[:,None]),axis=0).real
    hor=tang[:,0]+1j*tang[:,1]
    wind=float((np.unwrap(np.angle(np.r_[hor,hor[0]]))[-1]-np.angle(hor[0]))/(2*np.pi))
    horizontal=float(np.min(abs(hor)/np.linalg.norm(tang,axis=1)))
    targetPerp=np.fft.rfft(oo['ell']+oo['n']).real/len(q);targetPerp[1:]*=2
    targetPerp=targetPerp[::2]-oo['C']
    primary=None
    for jnow in list(orders)+[j]:
        d=InteriorNormalDisk(g,jnow,nr,component)
        if primary is None:fit_to(d,f)
        else:
            old=primary;yy=d.base.copy();delta=old.val-old.base
            yy[jnow-old.J:jnow+old.J+1]+=delta[:2*old.J+1]
            yy[2*jnow+1:2*jnow+2+old.J]+=delta[2*old.J+1:]
            try:d.fit(f[:jnow],yy)
            except ArithmeticError:fit_to(d,f)
        primary=d;li,mi,ni=d.fields(np.sqrt(g.ti),q)
        normerr=ni-ii['n'];mixederr=mi-ii['mout'];rim=d.boundary();low=np.asarray(rim['C'][:2])-oo['C'][:2]
        high=np.asarray(rim['C'][2:])-oo['f'][:jnow]
        perpendicular=np.asarray(rim['l'])+np.asarray(rim['n'])-np.asarray(rim['C'])
        nout=np.asarray(rim['n']);mout=np.asarray(rim['outwardMixed'])
        full,world=d.check(nq=max(angles,8*jnow+12),ns=31)
        pose=attach(oo,world,d)
        # Same axial placement for the independently developed inner circle.
        edge=np.sqrt(d.breaks)
        extra=np.concatenate([np.sqrt(a+(b-a)*np.linspace(0,1,max(8,nr+2))) for a,b in zip(d.breaks,d.breaks[1:])])
        radii=np.unique(np.r_[np.linspace(0,1,32),edge,extra]);which=np.argmin(abs(radii-np.sqrt(g.ti)))
        from scipy.signal import resample
        tr=resample(ii['rim'],world.shape[1],axis=0);ww=world[which]*[1,1,-1]
        gap=lambda a,b:float(np.max(np.linalg.norm(a-b,axis=1)))
        innerPose=[gap(tr[:,0],ww[:,0]+[0,0,pose['poleZ']])]+[gap(tr[:,k],ww[:,k]*(-1 if k==1 else 1)) for k in [1,2,3]]
        support=[];radius=0.
        for wi,W in enumerate(world):
            F=W[:,0]*[1,1,-1]+[0,0,pose['poleZ']]
            radius=max(radius,float(np.max(np.linalg.norm(F,axis=1))))
            if wi==0:
                support.append(float(F[0,2]));continue
            tangential=np.fft.ifft(np.fft.fft(F,axis=0)*(1j*np.fft.fftfreq(len(F),1/len(F))[:,None]),axis=0).real
            normal=np.cross(W[:,1]*[1,1,-1],tangential)
            normal/=np.linalg.norm(normal,axis=1)[:,None]
            support.append(float(np.min(np.sum(F*normal,axis=1))))
        total=dict(component=component,j=jnow,nr=nr,so=so,si=si,properOuterMinusInner=si-so,
           sampledR389FieldSectorVariation=V,sampledShoulderHorizontalWinding=wind,sampledShoulderHorizontalFraction=horizontal,
           sampledCapActualSupport=min(support),sampledCapPlusMirrorCenteredTwoR=2*radius,xi=np.sqrt(g.ti),cutoffOriginalMetricThrough=g.sout,amplitude=ampl,width=width,shape=list(shape),
           metricPJoin=g.join,rawDiscreteResidual=d.absoluteError,scaledDiscreteResidual=d.error,
           innerNonmeanNSup=float(np.max(abs(normerr-normerr.mean()))),innerMeanN=float(normerr.mean()),retainedInnerNonmean=float(np.max(abs(2*np.fft.rfft(normerr).real[2:2*jnow+1:2]/len(q)))),
           innerOmittedInputL1=float(np.sum(abs(f[jnow:]))),innerMixedSup=float(max(abs(mixederr))),
           retainedInnerMixed=float(np.max(abs(-2*np.fft.rfft(mixederr).imag[2:2*jnow+1:2]/len(q)))),
           outerHighC=high.tolist(),outerPerpendicularHighC=(perpendicular[2:]-targetPerp[2:jnow+2]).tolist(),outerPerpendicularOmittedHighCL1=float(np.sum(abs(targetPerp[jnow+2:]))),outerOmittedHighCL1=float(np.sum(abs(oo['f'][jnow:]))),outerLowC=low.tolist(),outerB=(np.array(rim['B'])-oo['B'][:jnow+1]).tolist(),
           outerN=nout.tolist(),outerMixed=mout.tolist(),wholeDisk=full,outerPose=pose,innerPosAndFramesSamePose=innerPose)
        print(json.dumps(total),flush=True)
        if save:np.savez(save+'-J'+str(jnow)+'.npz',x=d.val,t=d.t,radii=radii,world=world,report=json.dumps(total))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('outer');p.add_argument('inner');p.add_argument('--j',default=11,type=int);p.add_argument('--nr',default=11,type=int);p.add_argument('--orders',nargs='*',type=int,default=[]);p.add_argument('--angles',default=160,type=int);p.add_argument('--width',default=.08,type=float);p.add_argument('--shape',nargs='*',default=[],type=float);p.add_argument('--out')
    p.add_argument('--component',choices=['n','m'],default='n')
    a=p.parse_args();run(a.outer,a.inner,a.j,a.nr,a.angles,a.width,a.shape,a.orders,a.out,a.component)

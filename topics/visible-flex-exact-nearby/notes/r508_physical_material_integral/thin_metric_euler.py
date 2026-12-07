"""Directed Euler density for a compact radial metric control at the true north turn.
The only temporary input is the previously verified physical jet cache.
No new physical trial, field fit, or large coefficient payload is published.
"""
import argparse,json,math,hashlib
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix,EPS
from root_density_derivatives import derivs
from turn_wave_coefficient import q160,decimal_box
from turn_germ_input import gather
from turn_germ_series import metric_series

D=3
def B(a):return a if isinstance(a,Ball) else Ball(a)
def addall(seq):
    s=Ball(0.)
    for x in seq:s=s+x
    return s
class T:
    def __init__(self,a=0.):
        self.a=list(a)+[Ball(0.)]*max(0,D+1-len(a)) if isinstance(a,list) else [B(a)]+[Ball(0.)]*D
        self.a=self.a[:D+1]
    def __getitem__(self,i):return self.a[i] if i<=D else Ball(0.)
    def __add__(self,x):
        x=x if isinstance(x,T) else T(x)
        return T([a+b for a,b in zip(self.a,x.a)])
    __radd__=__add__
    def __neg__(self):return T([-a for a in self.a])
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        x=x if isinstance(x,T) else T(x)
        return T([addall(self[j]*x[n-j] for j in range(n+1)) for n in range(D+1)])
    __rmul__=__mul__
    def inv(self):
        out=[self[0].recip()]
        for n in range(1,D+1):out.append(-addall(self[j]*out[n-j] for j in range(1,n+1))*out[0])
        return T(out)
    def sqrt(self):
        out=[self[0].sqrt()]
        for n in range(1,D+1):out.append((self[n]-addall(out[j]*out[n-j] for j in range(1,n)))/(2*out[0]))
        return T(out)
    def __truediv__(self,x):return self*(x.inv() if isinstance(x,T) else B(x).recip())
    def __rtruediv__(self,x):return self.inv()*x
class V:
    """First metric variation: value + A gamma + B gamma_t."""
    def __init__(self,v=0.,a=0.,b=0.):
        self.v=v if isinstance(v,T) else T(v)
        self.a=a if isinstance(a,T) else T(a)
        self.b=b if isinstance(b,T) else T(b)
    def __add__(self,x):
        x=x if isinstance(x,V) else V(x)
        return V(self.v+x.v,self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return V(-self.v,-self.a,-self.b)
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        x=x if isinstance(x,V) else V(x)
        return V(self.v*x.v,self.a*x.v+self.v*x.a,self.b*x.v+self.v*x.b)
    __rmul__=__mul__
    def inv(self):
        r=self.v.inv();return V(r,-self.a*r*r,-self.b*r*r)
    def sqrt(self):
        r=self.v.sqrt();return V(r,self.a/(2*r),self.b/(2*r))
    def __truediv__(self,x):return self*(x.inv() if isinstance(x,V) else V(x).inv())
    def __rtruediv__(self,x):return self.inv()*x
def exp_small(x):
    if float(np.max(x.mag()))>=.2:raise ValueError('exponential argument beyond certified series')
    v=Ball(1.);term=Ball(1.)
    for j in range(1,34):
        term=term*x/j;v=v+term
    # e^.2 (.2)^34/34! is below 1e-60.
    return v+Ball(0.,1e-59)
def power_ball(x,n):
    y=Ball(1.)
    for _ in range(n):y=y*x
    return y
def pjet(seq,t,n=0):
    return T([addall(seq[j]*(math.factorial(j)//math.factorial(j-n-i))/math.factorial(i)*
                    power_ball(t,j-n-i)
                    for j in range(n+i,len(seq))) for i in range(D+1)])
def lower(x):return float(np.nextafter(np.min(x.hull()[0]),-np.inf))
def upper(x):return float(np.nextafter(np.max(x.hull()[1]),np.inf))
def magnitude(x):return float(np.nextafter(np.max(x.mag()),np.inf))

def euler(q,qt,a,b,c,d):
    x=q.sqrt().inv();x3=x*x*x;x5=x3*x*x;x7=x5*x*x
    U0=a.a*qt*qt*x5+b.a*qt*x3+c.a*x+d.a/x
    U1=a.b*qt*qt*x5+b.b*qt*x3+c.b*x+d.b/x
    U2=-2.5*a.v*qt*qt*x7-1.5*b.v*qt*x5-.5*c.v*x3+.5*d.v*x
    U3=2*a.v*qt*x5+b.v*x3
    return U0[0]-U1[1]+2*U2[2]-6*U3[3]

def self_check():
    t=Ball(.00001);kap=Ball(2.);Q=Ball(.9)
    q=T([kap*t,kap]);qt=T(kap)
    got=euler(q,qt,V(Q/32),V(),V(),V())*power_ball(t,5)*t.sqrt()
    exact=315*Q/(256*kap*kap.sqrt())
    lo,hi=got.hull();a,b=exact.hull()
    if np.any(hi<a) or np.any(lo>b):raise ValueError('Euler leading-coefficient check')
    return [lower(got),upper(got)]

def execute(directory,turns,means,spec,angles,cells,powers):
    meta=directory/'meta.json';jets=directory/'jets.bin'
    dig={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [meta,jets]}
    expected={'meta.json':'ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b',
              'jets.bin':'55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'}
    if dig!=expected:raise ValueError('different physical temporary jet cache')
    Z=Scalar(meta,jets);tr=turns['roots'][1];mean=means['result']['bounds'][1]
    root=q160([tr['lowerQ160'],tr['upperQ160']]);join=q160(turns['southJoinQ160'])
    uco,kco=metric_series(spec,tr,root,1,8,join)
    # In the exact northern open panel all metric germs are cubic in tau.
    for x in uco[4:]:
        if magnitude(x)>1e-35:raise ValueError('north metric is not the certified cubic germ')
    uco=uco[:4]
    qco=[-uco[j+1]*(j+1) for j in range(3)]
    qco[0]=Ball(0.)
    terms=[v*(-1)**j for j,v in enumerate(gather(Z,root,1))]
    idx=int(np.searchsorted(Z.times,root.c))-1
    if root.c-root.r-2**(1-min(powers))<=Z.times[idx]:raise ValueError('real scalar panel crossed')
    cs,sn=root_table(angles)
    rows=[]
    aa=np.arange(angles)
    for v in terms:
        row=[]
        for l,f in enumerate(derivs(v,3)):
            modes=np.arange(len(f.c));ii=modes[:,None]*aa%angles
            tab=sn if l%2 else cs
            mid=dot_matrix(f,Ball(tab.c[ii],tab.r[ii]))
            rad=(Ball(f.mag())*Ball(modes)).sum()*(3.141592653589794/angles)
            row.append(Ball(mid.c,(mid.r+rad.mag())*(1+EPS)))
        rows.append(row)
    w0=decimal_box(mean['physicalW']);out=[]
    psi=[1.,16.,416.,18000.,1300000.]
    pi=decimal_box([3.141592653589793,3.1415926535897936])
    mlo=(Ball(1.)/5)*exp_small(-Ball(1.)/6)/(power_ball(Ball(8.)/5,5)*(Ball(8.)/5).sqrt())
    mhi=(1-(power_ball(Ball(2.),4)*Ball(2.).sqrt()).recip())/4.5
    for power in powers:
        delta=Ball(2.**(-power));emin=np.inf;emax=-np.inf;kmin=np.inf
        peaks=np.zeros((3,3));minimumW=np.inf;minimumQ=np.inf
        for cell in range(cells):
            # These exact dyadic cells include both endpoints.
            t=Ball((1+(cell+.5)/cells)*delta.c,delta.c/(2*cells))
            u=pjet(uco,t);q=pjet(qco,t);qt=pjet(qco,t,1)
            wl=-addall(uco[j]*power_ball(t,j+1)/(j+1) for j in range(len(uco)))
            wv=w0*exp_small(wl);wj=[wv]
            for j in range(1,D+1):wj.append(-addall(u[k]*wj[j-1-k] for k in range(j))/j)
            w=T(wj);w2=w*w
            def field(n,l):
                return pjet([row[l] for row in rows],t,n)
            v=field(0,0)+T(Ball(0.,8.95940e-11));p=-field(1,0);va=field(0,1)
            wD=V(w,w,0);uD=V(u,0,-1);w2D=wD*wD
            W=2*V(v)-(V(p)*p+V(va)*va)/w2D
            S=(V(field(2,0))-uD*p)/w2D-1
            C=(V(field(0,2))+uD*p)/w2D-1
            M=(V(-field(1,1))-uD*va)/w2D
            det=S*C-M*M
            Q=-(wD*C)/W.sqrt()
            if min(lower(W.v[0]),lower(Q.v[0]))<=0:raise ValueError('true optical sign')
            g=-uD+2*V(p)*det/(W*C)
            wt=-2*(V(p)*M+V(va)*C)/W
            a=Q/32;b=-Q*g/8
            c=Q*g*g/8-3*wD*wD*wD*det/(2*W*W.sqrt())
            d=-wD/(2*W.sqrt())-wt*wt/(8*Q)
            ee=euler(q,qt,a,b,c,d)*power_ball(t,5)*t.sqrt()
            emin=min(emin,lower(ee));emax=max(emax,upper(ee))
            kap=q[0]/t;kmin=min(kmin,lower(kap))
            minimumW=min(minimumW,lower(W.v[0]));minimumQ=min(minimumQ,lower(Q.v[0]))
            # Exact physical Gauss source at fixed scalar, before its optional row normalization.
            F=det.v+q*W.v/w2
            A=W.v/w2
            Bc=-(p*(S.v-C.v)+2*va*M.v)/w2
            Cc=-4*F-2*(S.v+C.v)+4*q*v/w2
            for k,seq in enumerate([A,Bc,Cc]):
                for j in range(3):peaks[k,j]=max(peaks[k,j],magnitude(seq[j]*math.factorial(j)))
        gain=decimal_box([emin,emax])
        db=decimal_box([lower(Ball(emin)*mlo/(3*pi)),upper(Ball(emax)*mhi/(3*pi))])
        # Full physical phase differential: both true feet, the unchanged end label,
        # and the complete last-segment flux factor. Constants are those of R528.
        print('THIN_EULER_CORE '+json.dumps({'power':power,'scaled':[emin,emax],'directDb':[lower(db),upper(db)]}),flush=True)
        dl=delta.c;phase=Ball(4.)/Ball(.74)*exp_small(2*Ball(.023)*delta)*(
            Ball(.5*psi[2])/Ball(kmin).sqrt()*2*(Ball(2.).sqrt()-1)+
            78*delta*delta.sqrt()+109*delta*delta*delta.sqrt())
        gauss=[]
        for r in range(3):
            val=Ball(0.)
            for k in range(r+1):
                comb=math.comb(r,k);j=r-k
                val+=comb*(Ball(peaks[0,j])*psi[k+2]*power_ball(delta,r-k)+
                           Ball(peaks[1,j])*psi[k+1]*power_ball(delta,r+1-k)+
                           Ball(peaks[2,j])*psi[k]*power_ball(delta,r+2-k))
            val=val*power_ball(delta,2-r)*delta.sqrt()
            gauss.append(upper(val))
        row=dict(deltaPower=power,delta=dl,closedTimeCells=cells,closedAngularCells=angles,
                 scaledEulerDensity=[emin,emax],directDb=[lower(db),upper(db)],
                 scaledPhaseDerivativeAbs=upper(phase),physicalGaussSourceDerivatives=gauss,
                 gaussCoefficientDerivatives=peaks.tolist(),kappaLower=kmin,WLower=minimumW,Qlower=minimumQ)
        if emin<=0:raise ValueError('Euler sign not resolved: '+json.dumps(row))
        out.append(row)
        print('THIN_METRIC_ROW '+json.dumps(row),flush=True)
    return dict(status='whole real north-germ Euler and two-foot phase bounds at the actual physical lock',
                inputHashes=dig,parameterWindow={'constantAbs':8.95940e-11,'eta':'fixed R516 value'},
                control='gamma(t)=delta^(9/2) exp(4-1/((t/delta-1)*(2-t/delta))) on delta<t<2delta; zero elsewhere',
                psiDerivativeBounds=psi,moment11over2=[lower(mlo),upper(mhi)],
                leadingEulerSelfCheck=self_check(),rows=out)
if __name__=='__main__':
    z=argparse.ArgumentParser();z.add_argument('directory',type=Path);z.add_argument('turns',type=Path)
    z.add_argument('means',type=Path);z.add_argument('metric',type=Path);z.add_argument('output',type=Path)
    z.add_argument('--angles',type=int,default=1024);z.add_argument('--cells',type=int,default=64)
    z.add_argument('--powers',type=int,nargs='+',default=[18,20,22,24])
    a=z.parse_args()
    r=execute(a.directory,json.loads(a.turns.read_text()),json.loads(a.means.read_text()),
              json.loads(a.metric.read_text()),a.angles,a.cells,a.powers)
    a.output.write_text(json.dumps(r,indent=2)+'\n')
    print('THIN_METRIC_OUTPUT '+json.dumps({'file':str(a.output),'sha256':hashlib.sha256(a.output.read_bytes()).hexdigest()}))

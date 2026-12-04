"""Transfer the three actual squared-distance traces with bounded second derivatives on a fixed polar metric."""
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_replace_the_entire_receiving_core_by_one_free_smooth_polar_scalar_and_a_regular_rotational_disk as base

OriginalSamples=base.Samples
ORD=base.ORD
TAU=base.TAU

def archive_spectrum(F,count):
    angles=TAU*np.arange(count)/count
    scalar=base.scalar_rim(F.true(F.collar,angles),F.O)
    return base.old.fourier(scalar[:,0])

def matrix_samples(co,u):
    """Evaluate the same trigonometric polynomial including any unresolved aliases on an equally spaced grid."""
    n=len(u)
    if n>2 and np.max(np.abs(np.exp(1j*(u-u[0]-TAU*np.arange(n)/n))-1))<2e-12:
        k=np.arange(co.shape[-1])
        coeff=co*np.exp(1j*k*u[0])
        padded=np.pad(coeff,((0,0),(0,(-len(k))%n)))
        return (n*np.fft.ifft(padded.reshape(len(co),-1,n).sum(axis=1),axis=1)).real
    return (co@np.exp(1j*np.outer(np.arange(co.shape[-1]),u))).real

def decay(distance,width,order):
    # Four vanishing end derivatives give one C4 compactly supported multiplier.
    z=distance/width
    p=np.polynomial.Polynomial([1,0,0,0,0,-126,420,-540,315,-70])
    return np.where(z<1,p.deriv(order)(np.clip(z,0,1))/width**order,0.)

def propagator(t,k,a,order,row):
    """The exact Fourier multipliers for d0, d1, d2 in inward physical distance."""
    b=a*k[None,:];y=t*b
    if row==0:return np.ones_like(y) if order==0 else np.zeros_like(y)
    if row==1:
        if order==0:return t*np.sinc(y/np.pi)
        return [None,np.cos(y),-b*np.sin(y),-b*b*np.cos(y)][order]
    if order==0:return .5*t*t*np.sinc(y/(2*np.pi))**2
    if order==1:return t*np.sinc(y/np.pi)
    return np.cos(y) if order==2 else -b*np.sin(y)

class Extension:
    def __init__(self,F,c,spectrum,config):
        self.F=F;self.c=c.copy();self.spectrum=spectrum;self.config=config
        self.R=float(F.clock(c,[0])[0]);self.cut=config['keep_old_through'];self.a=config['angular_speed']
        self.k=np.arange(spectrum.shape[-1])
        self.wave=spectrum.copy()
        n=min(self.cut+1,F.spec.shape[1]);self.wave[:,:n]-=F.spec[:,:n]
        self.width=np.minimum(config['maximum_width'],np.maximum(config['minimum_width'],config['period_width']/(1+self.k)))
        self.modes=np.arange(0,config['highest_new_mode']+1,2)
        knots=np.r_[[config['radial_knots'][0]]*5,config['radial_knots'],[1.]*5]
        self.basis=BSpline(knots,np.eye(len(knots)-6)[:,4:-3],5,extrapolate=False)
        self.nc=self.basis.c.shape[-1]*len(self.modes)
        self.control=np.zeros(self.nc)
    def wavejet(self,x,u,orders):
        t=self.R*(1-x[:,None]);ret={};radials={}
        for i,j in orders:
            if i not in radials:
                radial=0.
                for row in range(3):
                    part=sum(comb(i,l)*decay(t,self.width[None,:],i-l)*propagator(t,self.k,self.a,l,row) for l in range(i+1))
                    radial=radial+part*self.wave[row]
                radials[i]=radial*(-self.R)**i
            ret[i,j]=matrix_samples(radials[i]*(1j*self.k)**j,u)
        return ret
    def rb(self,x,i):
        result=np.zeros((len(x),self.basis.c.shape[-1]));active=x>=self.config['radial_knots'][0]
        result[active]=self.basis(x[active],nu=i)
        return result
    def basis_rows(self,x,u,ix,iu,i,j):
        rr=self.rb(x,i)[ix]*(-1/self.R)**i
        aa=(self.modes**j)*np.cos(u[iu,None]*self.modes+j*np.pi/2)
        return (rr[:,:,None]*aa[:,None,:]).reshape(len(ix),self.nc)

class TransportSamples(OriginalSamples):
    def __init__(self,F,x,u,rims=None):
        super().__init__(F,x,u,rims)
        model=F.transport
        self.low=F.spec.copy();self.low[:,model.cut+1:]=0.
        self.residual=[]
        for j in range(3):
            rr=matrix_samples(model.spectrum*(1j*model.k)**j,u)
            self.residual.append(self.truth[:,j]-rr)
        self.rem=[v*0 for v in self.rem]
        self.cache={}
    def eval(self,c,orders=ORD):
        model=self.F.transport
        if not np.array_equal(c,model.c):raise ValueError('The retained radius and polar data must stay fixed')
        key=tuple(orders)
        if key not in self.cache:
            source=self.F.spec
            try:
                self.F.spec=self.low
                ret,R,P,Pr,Prr,K=super().eval(c,orders)
            finally:self.F.spec=source
            waves=model.wavejet(self.x,self.u,orders)
            for i,j in orders:
                ret[i,j]+=waves[i,j]
                for row,width in enumerate(model.config['residual_widths']):
                    card=base.old.card(1-self.x,np.array([width/R]),1,i,row)[:,0]*(-1)**i*R**row
                    ret[i,j]+=card[:,None]*self.residual[j][row]
            self.cache[key]=ret,R,P,Pr,Prr,K
        fixed,R,P,Pr,Prr,K=self.cache[key]
        V=model.control.reshape(model.basis.c.shape[-1],-1);ret={}
        for i,j in orders:
            angle=(model.modes[:,None]**j)*np.cos(model.modes[:,None]*self.u+j*np.pi/2)
            ret[i,j]=fixed[i,j]+(model.rb(self.x,i)@V)@angle
        return ret,R,P,Pr,Prr,K

def legacy_parts(G,c):
    F=G.F;spec=F.spec.copy();rem=[a.copy() for a in G.rem]
    def columns():
        D=G.raw(c)
        return np.stack([D['g'][2,0],D['g'][1,1],D['g'][0,2],1-D['L'], -D['M'],1-D['N']],axis=-1)
    base_total=columns();parts={}
    try:
        F.spec=np.zeros_like(spec);G.rem=[a*0 for a in rem]
        zero=columns();parts['free_and_pole']=zero
        for r in range(3):
            F.spec=np.zeros_like(spec);F.spec[r]=spec[r]
            G.rem=[a*0 for a in rem];parts['retained_trace_'+str(r)]=columns()-zero
            F.spec=np.zeros_like(spec)
            for j in range(3):G.rem[j][r]=rem[j][r]
            parts['native_remainder_'+str(r)]=columns()-zero
    finally:F.spec=spec;G.rem=rem
    parts['total']=base_total;parts['identity_max']=float(np.max(abs(base_total-sum(v for k,v in parts.items() if k!='total'))))
    return parts

def fields(G,c):
    D=G.physical(c);L,M,N=D['L'],D['M'],D['N'];small,large=D['small'],D['large']
    h0=G.F.opt['support_floor'];B=G.F.opt['B'];K=np.maximum(D['K'],0)
    # These two functions are convex in the complete scalar at the fixed positive metric.
    upper=np.maximum(h0,np.maximum(0,large)/B)**2-D['h2']
    radius=np.sqrt(((L-N)/2)**2+M*M+K*h0*h0)
    lower=radius-(L+N)/2
    return D,upper,lower,radius

def read(G,c):
    D,up,lo,_=fields(G,c)
    rep=base.normreport(D,G.F.opt,G.x,G.u)
    for name,q in [('upper_cone',up),('lower_cone',lo)]:
        a,b=np.unravel_index(np.argmax(q),q.shape)
        rep[name]=float(q[a,b]);rep[name+'_witness']=[float(G.x[a]),float(G.u[b])]
    return rep

def direction(gs,c,trust):
    A=[];b=[];model=gs[0].F.transport;h0=model.F.opt['support_floor'];B=model.F.opt['B']
    scales=trust*np.tile(1/(1+(model.modes/5)**2),model.basis.c.shape[-1])
    for G in gs:
        D,up,lo,radius=fields(G,c)
        for j,q in enumerate((up,lo)):
            ix,iu=base.old.targets(q,G.x,G.u,min(9,len(G.x)),min(12,len(G.u)));idx=(ix,iu)
            def basis(i,k):return model.basis_rows(G.x,G.u,ix,iu,i,k)
            p=np.where(G.x[ix,None]==0,1.,D['p'][ix]);v=D['v'][ix]
            b0=basis(0,0);bs=basis(1,0);bu=basis(0,1)
            l=-basis(0,2)/p**2-v*bs/p
            m=-basis(1,1)/p+v*bu/p**2;n=-basis(2,0)
            dif=(D['L'][idx]-D['N'][idx])/2;off=D['M'][idx]
            ddev=dif[:,None]*(l-n)/2+off[:,None]*m
            if j==0:
                dl=(l+n)/2+ddev/np.maximum(np.hypot(dif,off)[:,None],1e-14)
                dh=2*(b0-D['g'][1,0][idx][:,None]*bs-D['g'][0,1][idx][:,None]*bu/p**2)
                top=D['large'][idx][:,None]
                deriv=np.where(top>B*h0,2*top*dl/B**2,0)-dh
            else:deriv=ddev/np.maximum(radius[idx][:,None],1e-14)-(l+n)/2
            ep=np.zeros((len(ix),3));ep[:,j]=-1
            A.extend(np.column_stack((deriv*scales,ep)));b.extend(-q[idx])
    for sign in (1.,-1.):
        block=np.zeros((model.nc,model.nc+3));block[:,:model.nc]=sign*np.eye(model.nc);block[:,-1]=-1
        A.extend(block);b.extend(np.zeros(model.nc))
    result=linprog(np.r_[np.zeros(model.nc),1.,1.,.0002],A_ub=np.array(A),b_ub=b,
        bounds=[(-1.,1.)]*model.nc+[(0,None)]*3,method='highs',options={'time_limit':90})
    return (result.x[:model.nc]*scales if result.success else None),dict(rows=len(b),columns=model.nc+3,success=bool(result.success),message=str(result.message))

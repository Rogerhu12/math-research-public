"""Restart the original dealiased background fields and reconstruct their complete spatial position through s=.50."""
import numpy as np
from numpy.polynomial.polynomial import polyval,polyder
import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as original

# Endpoint derivative columns are (value, derivative in unit cell, second derivative in unit cell).
LEFT=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]],float)

def weights(t,h,order):
    values=[]
    for side in (0,1):
        z=t if side==0 else 1-t
        for j,poly in enumerate(LEFT):
            sign=1 if side==0 else (-1)**(order+j)
            values.append(sign*h**(j-order)*polyval(z,polyder(poly,order)))
    return np.stack(values,axis=1).reshape(len(t),2,3)

class RestartClock:
    def __init__(self,hyp):self.hyp=hyp
    def data(self,s):
        p,v,mu=self.hyp.p(s/self.hyp.L)
        return p,v,-mu,self.hyp.q

class Collar:
    def __init__(self,hyp,file,stations,max_step,cfl):
        self.L=hyp.L
        f=original.Evolution.__new__(original.Evolution)
        f.clock=RestartClock(hyp)
        with np.load(file) as z:
            f.theta=z['theta'];f.u=z['u'];f.rho=z['rho'];f.rhot=z['rho_theta']
            f.state=z['state'];f.body=z['frame'];self.source=z['native_six_physical_jets']
            assert abs(z['s'].item()-.30)<1e-12 and abs(z['metric'][0]-hyp.p0)<2e-13
        self.u=f.u;self.rho=f.rho;self.rhot=f.rhot;self.n=f.n=len(f.u)
        f.f=np.fft.rfftfreq(f.n,1/f.n);f.filter=(f.f<=f.n//3).astype(float)
        f.max_speed=0.;f.max_cfl=0.;f.steps=f.rejections=0
        self.history=np.linspace(0,hyp.xh,stations);self.raw=[];self.readings=[]
        for i,x in enumerate(self.history):
            if i:f.advance(float(self.history[i-1]*self.L),float(x*self.L),max_step,cfl)
            p,v,pp,q,cb,C,m,n,speed=f.physical_shapes(x*self.L,f.state)
            X,T,e,N=f.body
            self.raw.append(np.stack((X,self.L*T,self.L**2*n[:,None]*N)))
            ell=1/(p*C);k=np.max(abs((ell+n)/2)+np.hypot((ell-n)/2,m))
            dx=f.angular(X.T).T/f.rho[:,None]-p*e
            self.readings.append(dict(x=float(x),physical_s=float(.30+x*self.L),analytic_form_eigen=float(k),
                material_frame_discrepancy=float(np.linalg.norm(dx,axis=1).max()),C=[float(C.min()),float(C.max())]))
        self.raw=np.asarray(self.raw);self.state=f.state;self.frame=f.body;self.steps=f.steps
        self.cfl=f.max_cfl;self.stopped='entire constant negative shoulder reached'
        self.prepare()
    def prepare(self):
        # The original angular coordinate is the turning angle theta. The material u
        # map is stationary, so every radial primary has these same conversion factors.
        k=np.arange(self.n//2+1);first=1j*k;first[-1]=0
        self.jets=np.empty((len(self.raw),3,3,self.n,3))
        self.jets[:,:,0]=self.raw
        for i,S in enumerate(self.raw):
            f=np.fft.rfft(S,axis=1)
            v=np.fft.irfft(f*first[None,:,None],n=self.n,axis=1)
            a=np.fft.irfft(-f*(k*k)[None,:,None],n=self.n,axis=1)
            self.jets[i,:,1]=v/self.rho[None,:,None]
            self.jets[i,:,2]=a/self.rho[None,:,None]**2-v*(self.rhot/self.rho**3)[None,:,None]
        self.knots=np.r_[self.u,self.u[0]+2*np.pi]
    def evaluate(self,x,u):
        u=self.u[0]+(u-self.u[0])%(2*np.pi)
        j=np.clip(np.searchsorted(self.u,u,side='right')-1,0,self.n-1)
        hu=self.knots[j+1]-self.knots[j]
        uw=[weights((u-self.u[j])/hu,hu,b) for b in range(3)]
        stop=self.history[-1];radius=np.minimum(x,stop)
        i=np.clip(np.searchsorted(self.history,radius,'right')-1,0,len(self.history)-2)
        hx=self.history[i+1]-self.history[i];dx=x-radius
        rw=[weights((radius-self.history[i])/hx,hx,a) for a in range(3)]
        # Use the same terminal two-jet for every radial/angle mixed derivative outside the hard segment.
        rw=[rw[0]+dx[:,None,None]*rw[1]+.5*dx[:,None,None]**2*rw[2],rw[1]+dx[:,None,None]*rw[2],rw[2]]
        pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        out=np.zeros((6,len(x),3))
        for lr in (0,1):
            for ur in (0,1):
                values=self.jets[i+lr,:,:, (j+ur)%self.n,:]
                for row,(a,b) in enumerate(pairs):
                    out[row]+=np.einsum('ni,nj,nijk->nk',rw[a][:,lr],uw[b][:,ur],values,optimize=False)
        return out

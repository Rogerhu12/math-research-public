"""A compact whole-torus normal displacement picked from a true Gram stress."""
import numpy as np

class NormalWave:
    def __init__(self,x,h,G,covector,n,radius,wavenumber,phase_width=.082):
        self.x=np.array(x,float);self.h=float(h);self.G=np.array(G,float)
        self.xi=np.array(covector,float);self.n=np.array(n,float)
        self.n/=np.linalg.norm(self.n)
        self.radius=float(min(radius,.44/np.sqrt(np.diag(np.linalg.inv(G))).max()))
        self.k=float(wavenumber);self.phase_width=float(phase_width)
    def six(self,labels,hs):
        x=(np.asarray(labels)-self.x+.5)%1-.5
        gx=x@self.G
        ss=np.sum(gx*x,axis=1)/self.radius**2
        inside=ss<1
        u=1-np.minimum(ss,1.)
        chi=u**5;ds=2*gx/self.radius**2
        dchi=(-5*u**4)[:,None]*ds
        ddchi=(20*u**3)[:,None,None]*ds[:,:,None]*ds[:,None,:]-(10*u**4)[:,None,None]*self.G/self.radius**2
        arg=x@self.xi
        if self.k==0:wave=arg;w1=np.ones(len(x));w2=np.zeros(len(x))
        else:wave=np.sin(self.k*arg)/self.k;w1=np.cos(self.k*arg);w2=-self.k*np.sin(self.k*arg)
        value=chi*wave
        derivative=dchi*wave[:,None]+(chi*w1)[:,None]*self.xi
        hess=ddchi*wave[:,None,None]+w1[:,None,None]*(dchi[:,:,None]*self.xi[None,None,:]+
                self.xi[None,:,None]*dchi[:,None,:])+(chi*w2)[:,None,None]*np.outer(self.xi,self.xi)
        jet=np.column_stack([value,derivative,hess[:,0,0],hess[:,0,1],hess[:,1,1]])
        c=((np.asarray(hs)-self.h)/self.phase_width)**2
        gate=np.maximum(1-c,0.)**5
        return gate[:,None,None,None]*jet[None,:,:,None]*self.n,inside
    def data(self):
        return dict(material=self.x.tolist(),time=self.h,local_gram=self.G.tolist(),
            material_covector=self.xi.tolist(),world_normal=self.n.tolist(),physical_radius=self.radius,
            physical_wavenumber=self.k,phase_halfwidth=self.phase_width)

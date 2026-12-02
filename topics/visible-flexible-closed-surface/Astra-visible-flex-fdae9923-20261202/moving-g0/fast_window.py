"""Batched fixed-rule evaluation of the same compact-window curve integral."""
import numpy as np
from scipy.special import roots_legendre
from window_fixed_fit import WindowField
from reference_audit import Field

class FastWindowField(WindowField):
    def __init__(self,source):
        super().__init__(source)
        L=self.window.L;a=self.window.arc
        self.panels=a+(L-2*a)*np.array([0,.012,.035,.075,.15,.28,.5,.72,.85,.925,.965,.988,1.])
        self.nodes,self.weights=roots_legendre(20)
        self.center=(self.integral(np.array([L]))[0]/np.expm1(1j*L)).real
    def integral(self,ends):
        C=self.window;out=np.zeros_like(ends,dtype=complex)
        for l,r in zip(self.panels,self.panels[1:]):
            span=np.clip(ends-l,0,r-l);v=l+span[:,None]*(1+self.nodes)/2
            x=(v-C.L/2)/C.half_gap
            f=np.zeros_like(x);on=abs(x)<1
            f[on]=x[on]*np.exp(1-1/(1-x[on]*x[on]))
            integ=1j*C.p*np.exp(1j*v)*np.expm1(1j*C.b*f)
            out+=span*(integ@self.weights)/2
        return out
    def curve(self,u):
        C=self.window;k=np.floor(u/C.L);v=u-k*C.L
        return C.p*np.exp(1j*u)+np.exp(1j*k*C.L)*(self.center+self.integral(v))
    def window_delta(self,u):
        k=u.tobytes()
        if k in self.cache:return self.cache[k]
        C=self.window;v=np.mod(u,C.L);x=(v-C.L/2)/C.half_gap;on=abs(x)<1;q=x[on]
        f=np.zeros_like(u);d=f.copy();e=np.exp(1-1/(1-q*q));f[on]=q*e
        d[on]=e*(1-2*q*q/(1-q*q)**2)/C.half_gap
        N=np.exp(1j*(u+C.b*f));curve=(self.curve(u),1j*C.p*N,-C.p*(1+C.b*d)*N)
        old=Field.jets(self,np.array([0.]),u);ans=[]
        for z,j in zip(curve,(old[0],old[2],old[5])):
            b=z*np.exp(-1j*u)-(j[0,:,0]+1j*j[0,:,1]);ans.append(np.stack((b.real,b.imag,0*b.real),axis=-1))
        self.cache[k]=ans
        return ans

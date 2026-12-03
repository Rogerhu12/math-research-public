"""True rotational clock after uniform arclength reparameterization of every parallel."""
import numpy as np
def clock(S,V,SV,nt,nu,derivatives=None,gauge=0):
 n=nt*nu
 dot=lambda a,b:np.einsum('ij,ij->j',a,b)
 E=dot(S,S);F=dot(S,V);G=dot(V,V)
 w=np.sqrt(G);wt=dot(V,SV)/w
 def mean(v):
    shape=v.shape[1:];return np.repeat(v.reshape((nt,nu)+shape).mean(1),nu,axis=0)
 def prim(v):
    shape=v.shape[1:];arr=v.reshape((nt,nu)+shape);c=np.fft.rfft(arr,axis=1);k=np.arange(c.shape[1]);fac=np.zeros(k.shape,dtype=complex);fac[1:]=1/(1j*k[1:])
    if nu%2==0:fac[-1]=0
    c*=fac.reshape((1,len(fac))+(1,)*len(shape));return np.fft.irfft(c,n=nu,axis=1).reshape(v.shape)
 wbar=mean(w);q=mean(wt)/wbar;I=prim(w);h=(prim(wt)-q*I)/w
 e=E-2*h*F+h*h*G;eb=mean(e*w)/wbar;p=(F-h*G)/w
 ge=e/eb-1+gauge*(eb-1);gf=p/np.sqrt(eb)
 if derivatives is None:return ge,gf,eb,wbar
 dE,dF,dG,dVSV=derivatives
 dw=dG/(2*w[:,None]);dwt=(dVSV-wt[:,None]*dw)/w[:,None];dq=(mean(dwt)-q[:,None]*mean(dw))/wbar[:,None]
 dh=(prim(dwt)-q[:,None]*prim(dw)-dq*I[:,None]-h[:,None]*dw)/w[:,None]
 de=dE-2*h[:,None]*dF+(h*h)[:,None]*dG-2*(F-h*G)[:,None]*dh
 dp=(dF-h[:,None]*dG-G[:,None]*dh-p[:,None]*dw)/w[:,None];dem=(mean(de*w[:,None]+e[:,None]*dw)-eb[:,None]*mean(dw))/wbar[:,None]
 dge=de/eb[:,None]+(gauge-e/eb**2)[:,None]*dem
 dgf=dp/np.sqrt(eb[:,None])-(.5*gf/eb)[:,None]*dem
 return dge,dgf,eb,wbar

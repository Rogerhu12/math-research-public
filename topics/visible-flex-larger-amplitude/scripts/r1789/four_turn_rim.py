import numpy as np
from scipy.integrate import quad
from functools import lru_cache
TAU=2*np.pi
@lru_cache(None)
def constants(t,j):
    gamma=-np.arcsin(.7)+(np.pi/2+np.arcsin(.7))*t
    k=np.sin(gamma)*(-1)**j;h=np.cos(gamma);c=1/np.sqrt(1+k*k);s=k*c
    B=np.arccos(h/np.sqrt(2));eps=.0002;S=B+eps/2;u0=B-eps/2
    def chi(v):
        if v<=0:return 0.
        if v>=1:return 1.
        a=-1/v;b=-1/(1-v)
        if b-a>700:return 0.
        if a-b>700:return 1.
        return 1/(1+np.exp(b-a))
    def phi(v):return u0+eps*(v-quad(chi,0.,v,epsabs=2e-14,epsrel=2e-14)[0])
    Ic=quad(lambda v:np.cos(phi(v)),0.,1.,epsabs=2e-14,epsrel=2e-14)[0]
    Is=quad(lambda v:np.sin(phi(v)),0.,1.,epsabs=2e-14,epsrel=2e-14)[0]
    M=np.sin(u0)+eps*Ic
    b=6.54/2-S/c
    A=b+2*s*k*S+np.sqrt(2)*M*c*h
    Z=-s*h*S+np.sqrt(2)*M*s
    return k,h,c,s,B,S,u0,b,A,Z,M,Is,phi

def rim(t,n):
    q=np.arange(n)*TAU/n;X=q*(4*6.54)/TAU;Y=1.04;out=[]
    for xx in X:
        j=int(np.floor(xx/6.54));x=xx-j*6.54
        k,h,c,s,B,S,u0,b,A,Z,M,Is,ph=constants(float(t),j)
        a=j*np.pi/2;e=np.array([np.cos(a),np.sin(a),0.]);f=np.array([-np.sin(a),np.cos(a),0.]);z=np.array([0.,0.,1.])
        if x<=b+k*Y:
            F=x*e-A*f+Z*z+Y*(k*f+h*z);T=e;E=k*f+h*z;N=h*f-k*z;NN=np.zeros(3);MY=np.zeros(3)
        elif x>=6.54-b+k*Y:
            x-=6.54;e,f=f,-e;k=-k;Z=-Z
            F=x*e-A*f+Z*z+Y*(k*f+h*z);T=e;E=k*f+h*z;N=h*f-k*z;NN=np.zeros(3);MY=np.zeros(3)
        else:
            p=(e-f)/np.sqrt(2);qq=(e+f)/np.sqrt(2);R=np.sqrt(2)*s*qq+c*h*z;D=c*h*qq-np.sqrt(2)*s*z
            u=c*(x-6.54/2)-s*Y;v=s*(x-6.54/2)+c*Y
            au=abs(u)
            if au<=u0:
                angle=u;mm=np.sin(u);aa=np.cos(u)-np.cos(u0)+.0002*Is;curv=1.
            else:
                w=np.clip((au-u0)/.0002,0.,1.);angle=np.sign(u)*ph(w)
                mm=np.sign(u)*(np.sin(u0)+.0002*quad(lambda zz:np.cos(ph(zz)),0.,w,epsabs=3e-14,epsrel=3e-14)[0])
                aa=.0002*quad(lambda zz:np.sin(ph(zz)),w,1.,epsabs=3e-14,epsrel=3e-14)[0]
                if w<=0:curv=1.
                elif w>=1:curv=0.
                else:
                    a0=-1/w;b0=-1/(1-w)
                    curv=0. if a0-b0>700 else 1. if b0-a0>700 else 1/(1+np.exp(a0-b0))
            F=((b+A)/np.sqrt(2)+aa)*p+v*R+mm*D
            W=-np.sin(angle)*p+np.cos(angle)*D
            T=c*W+s*R;E=-s*W+c*R;N=-np.cos(angle)*p-np.sin(angle)*D
            NN=s*s*curv*N;MY=-c*s*curv*N
        out.append([F,E,T,NN,MY])
    return np.asarray(out).transpose(1,0,2)


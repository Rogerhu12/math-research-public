"""Floating observation on the physical scalar, using its analytic radial jets."""
import os,sys,json,math
import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
folder=Path(sys.argv[1])
from r508_material_scalar import Scalar
Z=Scalar(folder/'meta.json',folder/'jets.bin')
rows=np.array(json.load(open(folder/sys.argv[3])))
tau,w,u,k,k1,k2=rows.T
a0=.43; N=int(sys.argv[2]); thperiod=2*np.pi/3
theta=thperiod*np.arange(N)/N
x=3*theta
y=np.arctan2((1-a0*a0)*np.sin(x),(1+a0*a0)*np.cos(x)-2*a0)
n=np.arange(Z.jets.shape[1]); co=np.cos(n[:,None]*y); si=np.sin(n[:,None]*y)
J=3*(1+a0*a0+2*a0*np.cos(y))/(1-a0*a0)
JJ=-6*a0*np.sin(y)*J/(1-a0*a0)
JJJ=-6*a0*(np.cos(y)*J**2+np.sin(y)*JJ)/(1-a0*a0)
b1=-n[:,None]*si;b2=-(n*n)[:,None]*co;b3=(n**3)[:,None]*si
angular=np.stack((co,b1*J,b2*J**2+b1*JJ,b3*J**3+3*b2*J*JJ+b1*JJJ))
Ntime=len(tau)
speeds=np.zeros((Ntime,N)); dspeed=np.zeros_like(speeds); kin=np.zeros_like(speeds); SJ=np.zeros_like(speeds)
# v'' correction in the material clock, along with its two primitives.
width=6-5.05
bub=[np.r_[0,0,0,1,-3,3,-1],np.r_[0,0,0,-1,5,-9,7,-2]]
coef=np.stack((Z.ca.c,Z.cb.c))
def vfields(i,t):
    h=Z.times[i+1]-Z.times[i]; xx=(t-Z.times[i])/h
    if i!=vfields.last:
        vfields.powers=np.stack([q.c for q in Z.data(i)[3]]);vfields.last=i
    C=vfields.powers; j=np.arange(6)
    pow=xx**j;V=Z.v.c[i]+h*xx*Z.p.c[i]+(h*xx)**2*((pow/((j+1)*(j+2)))@C)
    P=Z.p.c[i]+h*xx*((pow/(j+1))@C);Q=pow@C
    Qp=(j[1:]*xx**(j[1:]-1))@C[1:]/h
    if t>5.05:
        s=min(1.,(t-5.05)/width)
        for c,d in zip(coef,bub):
            m=np.arange(len(d));f=np.sum(d*s**m)
            f1=np.sum(d[1:]*m[1:]*s**(m[1:]-1))/width
            integ=width*np.sum(d*s**(m+1)/(m+1))
            second=width**2*np.sum(d*s**(m+2)/((m+1)*(m+2)))
            V+=c*(second+max(t-6.,0.)*integ);P+=c*integ;Q+=c*f;Qp+=c*f1 if t<6 else 0
    return V,P,Q,Qp
vfields.last=-1
for it,t in enumerate(tau):
    i=np.searchsorted(Z.times,t,side='right')-1
    vhat,phat,qhat,qphat=vfields(i,t)
    v,a,aa,aaa= np.einsum('den,e->dn',angular,vhat,optimize=True)
    p,b,bb=np.einsum('den,e->dn',angular[:3],phat,optimize=True)
    q,qa=np.einsum('den,e->dn',angular[:2],qhat,optimize=True)
    qp=qphat@co
    W0=w[it]; U=u[it]; K=k[it]; K1=k1[it]; K2=k2[it]; iw=1/W0**2
    E=p*p+a*a;Et=2*(p*q+a*b);Ea=2*(p*b+a*aa)
    W=2*v-iw*E
    Wt=2*p-iw*(Et-2*U*E);Wa=2*a-iw*Ea
    Wtt=2*q-iw*(2*(q*q+p*qp+b*b+a*qa)-4*U*Et+(4*U*U+2*K)*E)
    Wta=2*b-iw*(2*(b*q+p*qa+aa*b+a*bb)-2*U*Ea)
    Waa=2*aa-iw*(2*(b*b+p*bb+aa*aa+a*aaa))
    C=iw*(aa+U*p)-1;M=iw*(b-U*a);A=iw*(q-U*p)-1
    Ct=iw*(bb-K*p+U*q)-2*U*(C+1)
    Ca=iw*(aaa+U*b); Mt=iw*(qa+K*a-U*b)-2*U*M;Ma=iw*(bb-U*aa)
    c=-M/C;ct=-(Mt+c*Ct)/C;ca=-(Ma+c*Ca)/C
    Q=-W0*C/np.sqrt(W);z=np.sqrt(max(0.,-K))
    Qla=Ca/C-.5*Wa/W;Qlt=U+Ct/C-.5*Wt/W
    speeds[it]=c-z/Q;dspeed[it]=ca+(z/Q)*Qla;SJ[it]=z/Q
    if it in (0,len(tau)-1):continue
    r=Q/z;rt=Qlt-.5*K1/K
    ba=-.5*Wa/W;bt=.25*K1/K-.5*U-.5*Wt/W
    baa=-.5*(Waa/W-(Wa/W)**2)
    bta=-.5*(Wta/W-Wa*Wt/W**2)
    btt=.25*(K2/K-(K1/K)**2)+.5*K-.5*(Wtt/W-(Wt/W)**2)
    bc=bt+c*ba
    pg=r*(bc**2+btt+2*c*bta+c*c*baa+(ct+c*ca)*ba+(rt+c*Qla+ca)*bc) -(baa+ba**2-Qla*ba)/r
    F=A*C-M*M-K*iw*W
    V=2*K*iw/W**1.5+3*F/W**2.5
    kin[it]=-pg+W0**3*W*V/z
# Fast periodic cubic interpolation. The equally spaced arguments are material theta.
def ip(arr,pos):
    step=thperiod/N; u=pos/step; i=np.floor(u).astype(int);r=u-i
    a=arr[(i-1)%N];b=arr[i%N];c=arr[(i+1)%N];d=arr[(i+2)%N]
    return b+.5*r*(c-a+r*(2*a-5*b+4*c-d+r*(3*(b-c)+d-a)))
def trace(vv,dv,clock):
    f=np.empty_like(vv);j=np.empty_like(vv);f[0]=theta;j[0]=1.
    for i in range(len(tau)-1):
        dt=clock[i+1]-clock[i]
        v=vv[i]; d=dv[i];k=vv[i+1];dk=dv[i+1];vm=.5*(v+k);dm=.5*(d+dk);x=f[i];y=j[i]
        a=ip(v,x);ap=ip(d,x)*y
        b=ip(vm,x+dt*a/2);bp=ip(dm,x+dt*a/2)*(y+dt*ap/2)
        c=ip(vm,x+dt*b/2);cp=ip(dm,x+dt*b/2)*(y+dt*bp/2)
        e=ip(k,x+dt*c);ep=ip(dk,x+dt*c)*(y+dt*cp)
        f[i+1]=x+dt*(a+2*b+2*c+e)/6;j[i+1]=y+dt*(ap+2*bp+2*cp+ep)/6
    return f,j
f,j=trace(speeds,dspeed,tau)
rf,rj=trace(speeds[::-1],dspeed[::-1],tau[::-1]);rf=rf[::-1];rj=rj[::-1]
hh=np.array(json.load(open(folder/'physical-label.json'))['phase']['physicalOutputLabel'])
harm=3*np.arange(1,len(hh)+1)
def H(x):return x+hh@np.sin(harm[:,None]*x)
def Hp(x):return 1+(hh*harm)@np.cos(harm[:,None]*x)
S=(1114-3*np.sqrt(3))/1693*np.pi/3
rev=(-np.arange(N))%N
hS=H(f[-1])+S
hSp=Hp(f[-1])*j[-1]
hS=theta+.5*((hS-theta)-(hS-theta)[rev])
hSp=.5*(hSp+hSp[rev])
print('endpoint',{'S':S,'theta_defect':float(np.max(np.abs(hS-H(f[-1])-S))),'minJac':float(np.min(j))},flush=True)
def inverse_field(x,val,slope=False):
    right=val[0] if slope else val[0]+thperiod
    if slope:
        curve=CubicSpline(np.r_[x,x[0]+thperiod],np.r_[val,right],bc_type='periodic')
    else:
        curve=CubicSpline(np.r_[x,x[0]+thperiod],np.r_[val-x,right-(x[0]+thperiod)],bc_type='periodic')
    xx=x[0]+np.mod(theta-x[0],thperiod)
    return curve(xx) if slope else theta+curve(xx)
st=np.empty_like(speeds);pot=np.empty_like(speeds);du=np.empty_like(speeds)
for i in range(1,len(tau)-1):
    if tau[i] < (tau[0]+tau[-1])*.5:
        P=inverse_field(f[i],hS);Jp=inverse_field(f[i],hSp/j[i],True)
    else:
        P=inverse_field(rf[i],H(theta)+S);Jp=inverse_field(rf[i],Hp(theta)/rj[i],True)
    # Both inverse labels have degree +1. Unwrap using displacement.
    mv=theta-(P-theta)[rev];s=.5*(P-mv);x=.5*(P+mv);Jphys=SJ[i]*Jp*Jp[rev]
    V=kin[i]/Jphys
    # Near north use the independently exact endpoint S to check accuracy floor.
    model=(5/36)*(np.pi/S)**2/np.sin(np.pi*s/S)**2
    st[i]=inverse_field(x,s,True);pot[i]=inverse_field(x,V-model,True);du[i]=inverse_field(x,V,True)
st[0]=0;st[-1]=S
np.savez(folder/('opt-normal-U-'+str(N)+'.npz'),st=st[::3].astype('float32'),pot=pot[::3].astype('float32'),tau=tau[::3])
for cut in [.01,.003,.001,.0003,.0001,.00003,.00001,.000003]:
    ss=np.unique(np.r_[np.geomspace(S*cut,S*.5,2000),S-np.geomspace(S*cut,S*.5,400)])
    us=np.array([np.interp(ss,st[1:-1,i],pot[1:-1,i]) for i in range(N)]).T
    norm=np.max(abs(us),axis=1);pk=np.argmax(norm)
    print('cut',cut,'L',np.trapezoid(norm,ss),'mass',np.trapezoid(np.mean(abs(us),axis=1),ss),'mean',np.trapezoid(np.mean(us,axis=1),ss),'peak',norm[pk],'peak_s',ss[pk]/S,'mono',np.min(np.diff(st[1:-1],axis=0)),flush=True)

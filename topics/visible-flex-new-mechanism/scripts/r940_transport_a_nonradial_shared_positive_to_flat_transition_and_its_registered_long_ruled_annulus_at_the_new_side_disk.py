"""One actual nonradial common metric followed by an explicitly registered flat annulus."""
import json
import math
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import CubicSpline

def spectral(a):
    n=a.shape[0]
    shape=(n,)+(1,)*(a.ndim-1)
    f=np.fft.fft(a,axis=0)
    waves=np.fft.fftfreq(n,1/n)
    waves[n//2]=0
    return np.fft.ifft((1j*waves).reshape(shape)*f,axis=0).real

def circ_interp(a,theta):
    u=np.linspace(0,2*np.pi,len(a)+1)
    return CubicSpline(u,np.concatenate((a,a[:1])),axis=0,bc_type="periodic")(theta%(2*np.pi))

def metric(t,u,delta,P0,A0,K0):
    h=.5*np.cos(u)+np.sin(2*u)/3
    dh=-.5*np.sin(u)+2*np.cos(2*u)/3
    H=t**3*(1-t)**3
    dH=3*t**2*(1-t)**2*(1-2*t)
    d2H=6*t*(1-t)*(1-5*t+5*t*t)
    P=P0+A0*delta*t-K0*P0*delta**2*(t*t/2-t**3/6)+.012*delta**2*H*h
    A=A0-K0*P0*delta*(t-t*t/2)+.012*delta*dH*h
    K=(K0*P0*(1-t)-.012*d2H*h)/P
    Pu=.012*delta**2*H*dh
    return P,A,K,Pu

def concat(F,T,E,N,m,k):
    return np.concatenate((F,T,E,N,m[:,None],k[:,None]),axis=-1)

def rhs(t,Z,u,delta,init):
    P,A,K,_=metric(t,u,delta,*init);m=Z[:,12];k=Z[:,13];n=(K+m*m)/k
    F,T,E,N=np.split(Z[:,:12],4,axis=1);h=A/P
    mt=spectral(n)/P-2*h*m
    kt=spectral(m)/P+h*(n-k)
    return delta*concat(T,n[:,None]*N,m[:,None]*N,-n[:,None]*T-m[:,None]*E,mt,kt)

def jets(Z,t,u,delta,init):
    P,A,K,Pu=metric(t,u,delta,*init);m=Z[:,12];k=Z[:,13];n=(K+m*m)/k
    F,T,E,N=np.split(Z[:,:12],4,axis=1)
    ep=lambda f:f[:,None]
    J=np.stack((F,T,ep(P)*E,ep(n)*N,ep(A)*E+ep(P*m)*N,
                ep(Pu)*E-ep(P*A)*T+ep(P*P*k)*N),axis=1)
    return J,N,np.stack((n,m,k),axis=-1)

def develop(Z,P,p,u,radial):
    F,T,E,N=np.split(Z[:,:12],4,axis=1)
    m,k=Z[:,12],Z[:,13];beta=m/k
    der=spectral(beta);A=p*(1+beta*beta)-der
    r0=P/p
    fields=[];curv=[]
    for x in radial:
        # At real target angle u, inverse of w -> w - arctan(l*beta/(r0+l))/p.
        # Forward map is strictly increasing whenever J=P+l*A>0.
        def shift(w):
            b=circ_interp(beta,w)
            l=(2*r0*x+x*x)/(r0+np.sqrt(r0*r0+(1+b*b)*(2*r0*x+x*x)))
            return np.arctan(l*b/(r0+l))/p
        left=u-math.pi/(2*p);right=u+math.pi/(2*p)
        for _ in range(48):
            w=(left+right)/2
            hi=(w-shift(w)>u)
            right=np.where(hi,w,right);left=np.where(hi,left,w)
        w=(left+right)/2
        b=circ_interp(beta,w);l=(2*r0*x+x*x)/(r0+np.sqrt(r0*r0+(1+b*b)*(2*r0*x+x*x)))
        vec=np.stack((F,T,E,N),axis=1)
        fi,ti,ei,ni=np.moveaxis(circ_interp(vec,w),1,0)
        yang=circ_interp(A,w);kk=circ_interp(k,w);ca=np.cos(p*(u-w));sa=np.sin(p*(u-w))
        # Material radial vector at target angle is rotated through p*(u-w).
        t=ca[:,None]*ti+sa[:,None]*ei
        e=-sa[:,None]*ti+ca[:,None]*ei
        ft=fi+l[:,None]*(ti-b[:,None]*ei);pp=P+p*x
        coeff=P*kk/(P+l*yang)
        aa=b*ca+sa;bb=ca-b*sa
        ii0=coeff*aa**2;ii1=coeff*aa*bb;ii2=coeff*bb**2
        f6=np.stack((ft,t,pp*e,ii0[:,None]*ni,p*e+pp*ii1[:,None]*ni,
                     -pp*p*t+pp**2*ii2[:,None]*ni),axis=1)
        fields.append(f6);curv.append(np.stack((ii0,ii1,ii2),axis=-1))
    return np.stack(fields),np.stack(curv),float(np.min(A))

def solve(file,phase,nang,steps,delta,radii):
    f=np.load(file)
    u=np.arange(nang)*2*np.pi/nang
    stride=512//nang
    ip=((np.arange(nang)*stride+round(phase*512/(2*np.pi)))%512).astype(int)
    src=f['six'][ip];T=src[:,1];P0=float(f['P']);A0=float(f['Ps']);E=src[:,2]/P0
    normal=f['normal'][ip];shape=f['shape'][ip]
    K0=float(np.mean(np.linalg.det(shape)))
    c=np.array([0.,1.8,-.2]);ca,sa=np.cos(phase),np.sin(phase)
    R=np.array([[ca,sa,0.],[-sa,ca,0.],[0.,0.,1.]])
    Z=concat((src[:,0]-c)@R.T+c,T@R.T,E@R.T,normal@R.T,shape[:,0,1],shape[:,1,1])
    init=(P0,A0,K0);h=1/steps
    J=[];Ss=[];Ns=[]
    for j in range(steps+1):
        t=j/steps
        if j%(steps//8)==0:
            jj,nn,ss=jets(Z,t,u,delta,init);J.append(jj);Ns.append(nn);Ss.append(ss)
        if j<steps:
            if np.min(Z[:,13])<.006 or np.max(np.abs(Z))>10:raise ArithmeticError("failed positive angular Cauchy fit")
            a=rhs(t,Z,u,delta,init);b=rhs(t+h/2,Z+h*a/2,u,delta,init)
            d=rhs(t+h/2,Z+h*b/2,u,delta,init);e=rhs(t+h,Z+h*d,u,delta,init)
            Z=Z+h*(a+2*b+2*d+e)/6
    J=np.stack(J);Ss=np.stack(Ss);Ns=np.stack(Ns)
    P,A,_,_=metric(1,u,delta,*init)
    D,DS,mindet=develop(Z,float(P[0]),float(A[0]),u,radii)
    gram=np.stack((np.sum(D[:,:,1]**2,axis=-1)-1,np.sum(D[:,:,1]*D[:,:,2],axis=-1),
        np.sum(D[:,:,2]**2,axis=-1)-(P[0]+A[0]*radii[:,None])**2),axis=-1)
    residual=max(np.max(abs(spectral(row[:,0])-row[:,2])) for row in J)
    output=dict(u=u,phase=phase,delta=delta,transition_v=np.linspace(0,delta,9),six=J,shape_nmk=Ss,
                outward=-Ns,flat_radial=radii,flat_six=D,flat_shape_nmk=DS)
    def peak(Y):
        n,m,k=Y.T
        return float(np.max(abs(n+k)/2+np.sqrt((n-k)**2/4+m*m)))
    diag=dict(transition_peak_curvature=peak(Ss.reshape(-1,3)),flat_peak_curvature=peak(DS.reshape(-1,3)),
              minimum_A=mindet,physical_flat_Gram=float(np.max(abs(gram))),
              angular_position_compatibility=float(residual),minimum_circumferential_curvature=float(Ss[:,:,2].min()),
              maximum_phase_metric_anisotropy=float(np.ptp(metric(.5,u,delta,*init)[0])))
    return output,diag

def main(inp,out,index):
    idx=int(index);delta=(5e-9,.012,.025)[idx]
    name=next(Path(inp).rglob("actual-positive-side-receiver-rim.npz"))
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    radii=np.array([0.,.004,.025,.08,.18,.30,.50,.75])
    rows=[]
    for j,phase in enumerate(np.linspace(0,np.pi/4,9)):
        try:
            coarse,cd=solve(name,phase,128,64,delta,radii)
            fine,fd=solve(name,phase,256,128,delta,radii)
            fd["independent_transition_six"]=float(np.max(abs(fine["six"][:,::2]-coarse["six"])))
            fd["independent_flat_six"]=float(np.max(abs(fine["flat_six"][:,::2]-coarse["flat_six"])))
            np.savez_compressed(out/f"real-nonradial-and-ruled-phase-{j}.npz",**fine)
            rows.append(dict(phase=j,**fd))
        except (ArithmeticError,FloatingPointError) as e:
            rows.append(dict(phase=j,error=str(e)))
    (out/"whole-nonradial-phases.json").write_text(json.dumps(rows,indent=2)+"\n")
    print("NONRADIAL_WHOLE_BAND",delta,json.dumps(rows),flush=True)
if __name__=="__main__":main(*sys.argv[1:])

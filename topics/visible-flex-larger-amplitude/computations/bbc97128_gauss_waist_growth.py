"""Continue the actual negatively curved waist Cauchy data past the design cutoff on two reference metrics."""
import argparse,json
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import PchipInterpolator
from bbc97128_crossed_cap_body import CurvedRaw,Target,current,REF,sha
from bbc97128_smooth_waist_metric import Smooth,meridian_speed_and_derivative

def intrinsic(target,stop):
    ts=np.linspace(0,stop,int(round(stop/.00025))+1);rows=[]
    for t in ts:
        r,rl,rll,a=target.radial(t);_,al=meridian_speed_and_derivative(target.raw,t,target.u)
        rows.append((r,rl/a,a,-(rll-rl*al/a)/(r*a*a)))
    return ts,np.array(rows)
def run(curve,tar,dt,N,stations):
    T,G=tar;L=curve.l;c=np.array(list(map(float,map(Q,curve.recipe['radius_coefficients']))));c[0]=curve.waist.r
    theta=np.linspace(0,2*np.pi,8193);k=np.arange(1,len(c));v=theta+(c[1:]/(2*k*c[0]))@np.sin(2*k[:,None]*theta)
    u=np.arange(N)*2*np.pi/N;th=PchipInterpolator(v,theta)(u);radius=c[0]+c[1:]@np.cos(2*k[:,None]*th)
    state=np.stack((u*0,1/radius));freq=np.arange(N//2+1);fac=1j*freq;fac[freq>N//3]=0
    def get(t):
        i=min(len(T)-2,max(0,int(t/T[1])));q=(t-T[i])/T[1];return G[i]*(1-q)+q*G[i+1]
    def derivative(z):return np.fft.irfft(np.fft.rfft(z)*fac,n=N)
    def f(t,z):
        m,n=z;r,rp,a,K=get(t);l=(K+m*m)/n
        return (L*a/r)*np.stack((derivative(l)-2*rp*m,derivative(m)+rp*(l-n)))
    marks=set(round(t/dt) for t in stations);out=[]
    for i in range(max(marks)):
        t=i*dt
        if state[1].min()<.15:break
        a=f(t,state);b=f(t+dt/2,state+dt*a/2);d=f(t+dt/2,state+dt*b/2);e=f(t+dt,state+dt*d)
        state+=dt*(a+2*b+2*d+e)/6
        if i+1 in marks:
            m,n=state;K=get(t+dt)[3];H=(n+(K+m*m)/n)/2;principal=abs(H)+np.sqrt(np.maximum(0,H*H-K));j=principal.argmax()
            out.append(dict(t=t+dt,peak=float(principal[j]),material_angle=float(u[j]),latitude_curvature_min=float(n.min()),K=float(K)))
    return out
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ref');p.add_argument('file');a=p.parse_args()
    if sha(a.ref)!=REF:raise ValueError('wrong reference')
    ref=CurvedRaw(a.ref);curve=current(a.file,ref);c=list(map(Q,curve.recipe['radius_coefficients']))
    Rlow=Q(429,500);D=2*max(sum(((-1 if j%2 else 1) if pole else 1)*x/(1-4*j*j) for j,x in enumerate([Rlow]+c[1:])) for pole in [0,1])
    print(json.dumps(dict(exact_waist_diameter_lower=str(D),decimal=float(D))),flush=True)
    for name,target,stations in [('original',Target(ref,512),[.108,.116,.120,.127,.128]),('smooth',Smooth(ref,512),[.108,.116,.120,.127,.128,.16,.18])]:
        data=intrinsic(target,max(stations)+.001)
        for n,dt in [(128,.0001),(256,.00005),(512,.000025)]:
            o=run(curve,data,dt,n,stations)
            for row in o:row['peak_times_exact_D_lower']=row['peak']*float(D)
            print(json.dumps(dict(target=name,angles=n,t_step=dt,stations=o)),flush=True)
if __name__=='__main__':main()

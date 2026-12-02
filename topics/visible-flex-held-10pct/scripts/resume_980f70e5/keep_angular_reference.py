"""Construct a numerical Fourier-Hermite reference for the normalized keep spatial Cauchy problem.

The independent signed-initial-data, complete residual and shrinking strip checks validate its actual dyadic words.
"""
import argparse, json
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from keep_codazzi_collar import read,sha

def main(args):
    raw=read(args.rim);geo=read(args.geometry)
    assert sha(args.rim)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3'
    assert sha(args.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    m=112;step=.00025;end=.258
    N=4096;R=float.fromhex(raw['R_hex']);W=float.fromhex(raw['W_hex']);E0=1+W**2
    o=np.array(raw['odd']);ev=np.array(raw['even']);t=np.arange(N)*2*np.pi/N
    hx=lambda k:np.array([float.fromhex(z) for z in raw[k]])
    xs,ys,zs=map(hx,('x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'))
    def gam(j):
        a=(o**j*xs)@np.cos(o[:,None]*t+j*np.pi/2)
        b=(o**j*ys)@np.sin(o[:,None]*t+j*np.pi/2)
        c=(ev**j*zs)@np.cos(ev[:,None]*t+j*np.pi/2)
        return np.stack((a,b,c),axis=1)
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    d,dd,ddd=map(gam,[1,2,3]);P=dot(d,d);h=np.cross(d,dd);H=dot(h,h);J=dot(h,ddd)
    mu=np.sqrt(P).mean();Q=E0*mu**2*H-P**3;Pp=2*dot(d,dd);Hp=2*dot(h,np.cross(d,ddd))
    n0=-np.sqrt(Q)/(np.sqrt(E0)*P**1.5);m0=np.sqrt(E0)*mu*((3*Pp/2-P*Hp/(2*H))/np.sqrt(Q)-J/H)
    ell=np.log(-n0);p0=m0/n0;c0=mu/np.sqrt(P)
    def pack(v,m):return np.fft.rfft(v)[np.arange(0,2*m+1,2)]/N
    N2=1024;inds=2*np.arange(m+1);minx=np.array([R,.285,.28,.27,.266,.26593266055575,.2652,.26,end]);radii=np.unique(minx[minx>=end])
    def fun(r,x):
        b,v=x.reshape(2,m+1)
        h=np.zeros(N2//2+1,dtype=complex);hh=h.copy()
        h[inds]=b;hh[inds]=v
        bv=np.fft.irfft(h,n=N2)*N2;vv=np.fft.irfft(hh,n=N2)*N2
        db=np.fft.irfft(h*(1j*np.arange(len(h))),n=N2)*N2;dv=np.fft.irfft(hh*(1j*np.arange(len(h))),n=N2)*N2
        u=r/R;W0=15*W/8*u*(1-2*u*u/3+u**4/5);wp0=15*W/(8*R)*(1-u*u)**2;w,wp=W0,wp0
        for typ,l,h,aa in windows:
            if l<r<h:
                z=(r-l)/(h-l);b0=64*z**3*(1-z)**3;bp=192*z*z*(1-z)**2*(1-2*z)/(h-l)
                if typ=='relative':b0,bp=-W0*b0,-wp0*b0-W0*bp
                w+=aa*b0;wp+=aa*bp
        E=1+w*w;q=r*w*wp/E;ell=(vv*vv+256*q*bv*bv)/E
        dbf=c0[::(N//N2)]*(vv*db-bv*dv)-bv*ell
        dvf=c0[::(N//N2)]*(vv*dv+256*q*bv*db)+(q-1)*vv-vv*ell
        dy=np.r_[np.fft.rfft(dbf)[inds].real,1j*np.fft.rfft(dvf)[inds].imag]/(r*N2)
        return dy
    windows=[(typ,float(Fraction(l)),float(Fraction(h)),float(Fraction(aa))) for typ,l,h,aa in geo['macro_affine']['windows']]
    y0=np.r_[pack(-1/(16*n0),m).real,1j*pack(p0,m).imag]
    re,ve=radii[::-1],y0; xx=[];yy=[];dy=[]
    for a,b in zip(re,re[1:]):
        arr=np.linspace(a,b,1+int(np.ceil((a-b)/step)))
        sol=solve_ivp(fun,[a,b],ve,t_eval=arr,rtol=2e-13,atol=2e-16,method='DOP853',max_step=step,first_step=min(.25*step,a-b))
        assert sol.success
        ys=sol.y.T;ds=np.array([fun(r,y) for r,y in zip(arr,ys,strict=True)])
        xx.extend(arr[:-1]);yy.extend(ys[:-1]);dy.extend(ds[:-1]);ve=ys[-1]
    xx.append(re[-1]);yy.append(ve);dy.append(fun(re[-1],ve));xx=np.array(xx);ys=np.array(yy);ds=np.array(dy)
    # Store independent signed real and imaginary Fourier amplitudes; all sine harmonics use the imaginary coefficient of exp(+ik psi).
    yy=np.stack([ys[:,:m+1].real,ys[:,m+1:].imag],axis=1);dy=np.stack([ds[:,:m+1].real,ds[:,m+1:].imag],axis=1)
    np.savez_compressed(args.out,r=xx,y=yy,dy=dy)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('rim','geometry','out'):p.add_argument('--'+key,type=Path,required=True)
    main(p.parse_args())

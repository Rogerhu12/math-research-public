"""Generate a higher Fourier reference on a moving complex contour for the original keep metric."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from keep_codazzi_collar import sha,read
from keep_wide_rim_domain import algebra

def main(a):
    raw=read(a.raw);wide=read(a.wide);geo=read(a.geometry);assert sha(a.raw)==wide['raw'] and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    mu=(Q(wide['mu_lower'])+Q(wide['mu_upper']))/2;E0,P,H,J,A,D=algebra(raw,mu);R,W=(float.fromhex(raw[k]) for k in ('R_hex','W_hex'))
    m=a.modes;N=2048 if m==224 else 4096;inds=2*np.arange(m+1);kt=np.fft.fftfreq(N)*N;mp=kt>=0;rt=.243;shift0=.063;shift1=.006;rate=(shift0-shift1)/(R-rt)
    def shift(r):return shift0+rate*(r-R)
    def value(z,s):
        ks=np.arange(-z.m,z.m+1);ww=np.zeros(N,complex)
        c=np.array([complex(float(Q(v,z.d)),float(Q(w,z.d))) for v,w in zip(z.r,z.i,strict=True)])
        # Assign by accumulation because the rational Laurent power can have degree > N/2.
        np.add.at(ww,ks%N,c*np.exp(ks*s));return np.fft.ifft(ww)*N
    p,h,j,aa,d=[value(z,shift0) for z in (P,H,J,A,D)];pp=p*np.sqrt(p);bh=np.sqrt(float(E0))*pp/(16*np.sqrt(d));vh=float(E0*mu)*pp/h*(j/np.sqrt(d)-aa/(2*d));cc=float(mu)/np.sqrt(p)
    b0=np.fft.fft(bh)[inds].real/N;v0=np.fft.fft(vh)[inds].imag/N;cinit=np.fft.fft(cc).real/N;crt=np.zeros(N);crt[mp]=cinit[mp];crt[~mp]=cinit[(-kt[~mp]).astype(int)%N];crt[N//2]=0
    windows=[(k,float(Q(l)),float(Q(h)),float(Q(v))) for k,l,h,v in geo['macro_affine']['windows']]
    def rhs(r,Y,weighted=True):
        s=shift(r);b,v=Y.reshape(2,-1);fb,fv=np.zeros((2,N),complex);fb[inds]=b;fv[inds]=1j*v;negative=np.exp(-2*s*inds[1:]);fb[-inds[1:]]=b[1:]*negative;fv[-inds[1:]]=-1j*v[1:]*negative
        b,v,ba,va=(N*np.fft.ifft(t) for t in (fb,fv,1j*kt*fb,1j*kt*fv));cf=N*np.fft.ifft(crt*np.exp(s*kt-shift0*abs(kt)))
        u=r/R;w0=15*W/8*u*(1-2*u*u/3+u**4/5);wp0=15*W/(8*R)*(1-u*u)**2;w,wp=w0,wp0
        for k,l,h,a0 in windows:
            if l<r<h:
                t=(r-l)/(h-l);g=t*(1-t);bb=64*g**3;bd=192*g*g*(1-2*t)/(h-l)
                if k=='relative':bb,bd=-w0*bb,-wp0*bb-w0*bd
                w+=a0*bb;wp+=a0*bd
        E=1+w*w;q=r*w*wp/E;ell=(v*v+256*q*b*b)/E
        out=np.stack((np.fft.fft(cf*(v*ba-b*va)-b*ell)[inds].real,np.fft.fft(cf*(v*va+256*q*b*ba)+(q-1)*v-v*ell)[inds].imag))/(r*N)
        if weighted:out+=rate*inds*Y.reshape(2,-1)
        return out.ravel()
    # Three collocation knots per quintic cell. All material macro ends are exact in the verifier.
    breakpoints=[Q(float(R)),Q('.285'),Q('.28'),Q('.27'),Q('.266'),Q('.265'),Q('.26'),Q('.255'),Q('.25')];rad=[breakpoints[0]]
    for h,l in zip(breakpoints,breakpoints[1:]):
        count=math.ceil((h-l)/Q('.00025'));rad.extend(h+(l-h)*j/(2*count) for j in range(1,2*count+1))
    rs=np.array(list(map(float,rad)));Y=np.r_[b0,v0];ys=[];ds=[]
    for hi,lo in zip(breakpoints,breakpoints[1:]):
        ix=[i for i,r in enumerate(rad) if lo<=r<=hi];rr=rs[ix];sol=solve_ivp(rhs,[rr[0],rr[-1]],Y,t_eval=rr,method='DOP853',rtol=2e-13,atol=1e-18,max_step=1.2e-4,first_step=1e-5);assert sol.success,(lo,sol.message)
        yy=sol.y.T;yy_der=np.array([rhs(r,y,False) for r,y in zip(rr,yy)]);scale=np.exp(-np.array([shift(r) for r in rr])[:,None]*inds)
        y0=yy.reshape(-1,2,m+1)*scale[:,None,:];d0=yy_der.reshape(-1,2,m+1)*scale[:,None,:];ys.extend(y0[:-1]);ds.extend(d0[:-1]);Y=yy[-1]
    ys.append(y0[-1]);ds.append(d0[-1]);np.savez_compressed(a.out,r=rs,y=np.array(ys),dy=np.array(ds),rational=np.array([str(r) for r in rad]))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','geometry','wide','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--modes',choices=(224,384),type=int,default=224);main(p.parse_args())

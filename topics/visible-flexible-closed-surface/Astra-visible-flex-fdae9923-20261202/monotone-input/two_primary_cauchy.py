"""Cauchy continuation of the two moving analytic waists on the one full two-dimensional g0."""
import argparse
import numpy as np
from two_primary_cuffs import Family,forms

def dot(a,b):return np.sum(a*b,axis=-1)
def J(x):return np.stack((-x[:,1],x[:,0],np.zeros(len(x))),axis=1)

def shoot(fam,frac,side,angles,cut,rate):
    u=2*np.pi*np.arange(angles)/(3*angles)
    k=np.fft.rfftfreq(angles,1/angles)*3
    use=k<=cut
    def filt(v):
        a=np.fft.rfft(v,axis=0);a[~use]=0
        return np.fft.irfft(a,n=angles,axis=0)
    def deriv(v,j):
        a=np.fft.rfft(v,axis=0);a[~use]=0
        return np.fft.irfft(a*(1j*k[:,None])**j,n=angles,axis=0)
    def u1(v):return deriv(v,1)+J(v)
    def u2(v):return deriv(v,2)+2*J(deriv(v,1))+J(J(v))
    w0=fam.windows(u,0.)
    h=np.pi*frac/3;th=np.pi*frac
    wh=fam.windows(u+h,th)
    y0=float(side);sg=1-2*side
    base0=fam.jets(y0,u,0.,w0)
    cuff=fam.jets(y0,u+h,th,wh)
    d=filt(cuff[0]-base0[0]);e=filt(cuff[1]-base0[1])
    y=y0;dt=sg/rate
    first=None
    def info(t,d,e,detail=False):
        base=fam.jets(t,u,0.,w0)
        x,a,b,aa,ab,bb=base
        dv1=u1(d);dv2=u2(d);de1=u1(e)
        v=a+e;w=b+dv1;wu=bb+dv2;vw=ab+de1
        cross=np.cross(v,w);delta=dot(cross,wu)
        if np.min(abs(delta))<1e-10 or np.max(abs(d))>1.:raise ArithmeticError('characteristic determinant or position range')
        f1=-dot(e,aa)
        f2=-dot(dv1,aa)
        f3=dot(de1,2*ab+de1)-dot(dv2,aa)
        cyy=(np.cross(w,wu)*f1[:,None]+np.cross(wu,v)*f2[:,None]+cross*f3[:,None])/delta[:,None]
        if not detail:return e,filt(cyy)
        jets=(x+d,v,w,aa+cyy,vw,wu)
        gg,cur,_=forms(jets);gref,_,_=forms(base)
        E,F,G=gref
        ge,gf,ggg=gg-gref
        den=E*G-F*F
        tr=(G*ge+E*ggg-2*F*gf)/den
        ev=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(ge*ggg-gf*gf)/den)))/2
        nn=cross/np.linalg.norm(cross,axis=1)[:,None]
        n=dot(nn,wu)
        return (float(ev.max()),float(cur.max()),float(abs(n).min()),float(np.linalg.norm(cross,axis=1).min()))
    samples=[]
    for j in range(rate//2+1):
        if j%max(1,rate//128)==0:
            try:obs=info(y,d,e,True)
            except ArithmeticError:break
            if first is None and obs[1]>7.50:first=(y,obs)
            samples.append((y,obs))
            if not np.all(np.isfinite(obs)) or obs[1]>16 or obs[0]>.015:break
        if j==rate//2:break
        try:
            d1,e1=info(y,d,e);d2,e2=info(y+dt/2,d+dt*d1/2,e+dt*e1/2)
            d3,e3=info(y+dt/2,d+dt*d2/2,e+dt*e2/2);d4,e4=info(y+dt,d+dt*d3,e+dt*e3)
        except ArithmeticError:break
        d+=dt*(d1+2*d2+2*d3+d4)/6;e+=dt*(e1+2*e2+2*e3+e4)/6;y=y0+dt*(j+1)
    if samples:
        prior=[v for v in samples if v[1][1]<=7.50 and v[1][0]<1e-6]
        print('Cauchy fixed 2D g0',frac,side,angles,cut,rate,'last',samples[-1],'first curvature7.5',first,
              'last gram1e-6 / curvature7.5',prior[-1] if prior else None,
              'every eighth',samples[::8],flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--angles',type=int,default=96);p.add_argument('--cut',type=int,default=48)
    p.add_argument('--rate',type=int,default=2048)
    p.add_argument('--phases',type=float,nargs='+',default=[.125,.5,1.])
    args=p.parse_args();fam=Family()
    for f in args.phases:
        for i in (0,1):shoot(fam,f,i,args.angles,args.cut,args.rate)

if __name__=='__main__':main()

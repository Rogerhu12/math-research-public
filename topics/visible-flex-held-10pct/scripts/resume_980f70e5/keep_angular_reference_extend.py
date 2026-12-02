"""Continue and certify only the Fourier-Hermite cells below the signed R219 reference."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from keep_codazzi_collar import read,sha
from keep_rim_laurent import weights
from keep_angular_reference_boxes import state,qm

def main(a):
    assert sha(a.ref)=='9d6c5714b75dbb1b2c6592757173fb3bd22be1cc8bb0f3152d7e232279c5f861'
    assert sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30' and sha(a.raw)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3'
    g=read(a.geometry);raw=read(a.raw);R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));windows=[(ty,Q(l),Q(h),Q(amp)) for ty,l,h,amp in g['macro_affine']['windows']];win=[(ty,float(l),float(h),float(v)) for ty,l,h,v in windows]
    with np.load(a.ref) as z:
        r0=float(z['r'][-1]);start=z['y'][-1];srcdy=z['dy'][-1]
    m=start.shape[-1]-1;N=1024;k=2*np.arange(m+1);nf=np.arange(N//2+1);assert m==112 and r0==.258
    def fun(r,y):
        ans=y.reshape(2,m+1);wb,wv=np.zeros((2,N//2+1),complex);wb[k]=ans[0];wv[k]=1j*ans[1]
        b,v,bp,vp=(N*np.fft.irfft(z,n=N) for z in (wb,wv,wb*(1j*nf),wv*(1j*nf)))
        u=r/float(R);w0=15*float(W)/8*u*(1-2*u*u/3+u**4/5);wp0=15*float(W)/(8*float(R))*(1-u*u)**2;w,wp=w0,wp0
        for ty,l,h,amp in win:
            if l<r<h:
                t=(r-l)/(h-l);g=t*(1-t);bl=64*g**3;bd=192*g*g*(1-2*t)/(h-l)
                if ty=='relative':bl,bd=-w0*bl,-wp0*bl-w0*bd
                w+=amp*bl;wp+=amp*bd
        E=1+w*w;q=r*w*wp/E;ell=(v*v+256*q*b*b)/E
        # c=1 only in this freely chosen numerical reference; the complete verifier restores the true multiplier.
        return np.r_[np.fft.rfft(v*bp-b*vp-b*ell)[k].real,np.fft.rfft(v*vp+256*q*b*bp+(q-1)*v-v*ell)[k].imag]/(N*r)
    rad=[Q(r0)]+[Q(2580-i,10000) for i in range(1,26)];rs=np.array(list(map(float,rad)));assert all(x>y for x,y in zip(rad,rad[1:]))
    sol=solve_ivp(fun,[rs[0],rs[-1]],start.ravel(),t_eval=rs,rtol=2e-13,atol=2e-16,method='DOP853',first_step=2e-5,max_step=1e-4);assert sol.success
    yy=sol.y.T.reshape(-1,2,m+1);ds=np.array([fun(r,u.ravel()).reshape(2,m+1) for r,u in zip(rs,yy)]);ds[0]=srcdy
    np.savez_compressed(a.out,r=rs,y=yy,dy=ds)
    w=weights(Q(1,100)/64,64*675)[::64];rows=[]
    for i,(hi,lo) in enumerate(zip(rad,rad[1:])):
        dr=lo-hi;r,E,q=qm(R,W,windows,lo,hi);E2=E*E
        b=state(yy[i,0],ds[i,0],yy[i+1,0],ds[i+1,0],dr,m,0);v=state(yy[i,1],ds[i,1],yy[i+1,1],ds[i+1,1],dr,m,1)
        pb,vp=b.da(),v.da();Ev2=E*(v*v)+256*q*(b*b);qe=E*q
        rb=E2*(r*(b.dx()*(1/dr))-v*pb+b*vp)+b*Ev2;rv=E2*(r*(v.dx()*(1/dr))-v*vp)-256*qe*b*pb+(E2-qe)*v+v*Ev2
        measures=[]
        for p in (b,v,rb,rv):
            def unit(x):return -((-(x*10**15).numerator)//(x*10**15).denominator)
            nn=p.norm(w);osc=nn-Q(p.mags()[p.m],1<<160)
            measures.append([unit(nn+p.err),unit(p.norm(w,1)+2*p.m*p.err),unit(p.norm(w,2)+(2*p.m)**2*p.err),unit(osc+p.err)])
        rows.append(measures)
    a.boxes.write_text(json.dumps(dict(source=sha(Path(__file__)),old_reference=sha(a.ref),new_reference=sha(a.out),raw=sha(a.raw),geometry=sha(a.geometry),radii=[str(r) for r in rad],strip='1/100',scale='1e-15',cells=rows),separators=(',',':'))+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','geometry','ref','out','boxes'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())

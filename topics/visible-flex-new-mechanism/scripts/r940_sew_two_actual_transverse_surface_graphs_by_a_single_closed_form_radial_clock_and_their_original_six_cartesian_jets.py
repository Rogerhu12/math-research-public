"""Close a two-sided C1 surface seam with a finite C2 formula and only true two-jets."""
import json,sys
from pathlib import Path
import numpy as np
from implicit import PhysicalGraph
from sewn_native import smooth
from ribbon import forms

def clock(s,d,width):
    q=s/d
    g=np.empty_like(s);gp=np.empty_like(s);gpp=np.empty_like(s)
    inside=q<1
    x=q[inside]
    r=np.sqrt(1-x+2*x*x/7)
    rp=(-1+4*x/7)/(2*r)
    rpp=(2/7-rp*rp)/r
    g[inside]=d*x**2.5*r
    gp[inside]=x**1.5*(2.5*r+x*rp)
    gpp[inside]=np.sqrt(x)*(3.75*r+5*x*rp+x*x*rpp)/d
    x=s[~inside]
    y=np.hypot(x-d/2,d/np.sqrt(28))
    g[~inside]=y
    gp[~inside]=(x-d/2)/y
    gpp[~inside]=d*d/(28*y**3)
    # The correction is constant beyond the tail; compute g-s without a near-equal subtraction.
    delta=g-s
    delta[~inside]=d*(2*d/7-x)/(y+x)
    t=2*s/width-1
    f=1-smooth(t);fp=-2*smooth(t,1)/width;fpp=-4*smooth(t,2)/width**2
    return s+f*delta,1+f*(gp-1)+fp*delta,f*gpp+2*fp*(gp-1)+fpp*delta

class RadialClockGraph(PhysicalGraph):
    def local(self,i,z,u):
        Y=np.empty((len(z),6,3))
        active=z<self.tail[i]
        if np.any(~active):
            Y[~active]=self.mapped(i,z[~active],u[~active])
        if np.any(active):
            s=z[active];angle=u[active]
            a,v,acc=clock(s,self.delta[i],self.tail[i])
            if np.any(a<0) or np.any(v<0):
                raise ArithmeticError(('folded radial splice',i,float(a.min()),float(v.min())))
            left=self.extend(i,s,angle)
            diff=self.mapped(i,a,angle)-self.extend(i,a,angle)
            Z=left.copy()
            Z[:,[0,2,5]]+=diff[:,[0,2,5]]
            Z[:,[1,4]]+=v[:,None,None]*diff[:,[1,4]]
            Z[:,3]+=v[:,None]**2*diff[:,3]+acc[:,None]*diff[:,1]
            at=s==0
            if at.any():Z[at]=left[at]
            Y[active]=Z
        return Y

def evaluate(w,i,d,width,nu,radial,out,tag):
    w.delta[i]=d;w.tail[i]=width
    phase=.723 if nu>200 else .238
    u=np.unique(np.r_[2*np.pi*(np.arange(nu)+phase)/nu,5.311091823053639,1.608612881353996,4.779566213949302])
    knots=np.unique(np.r_[0.,d,1.5*d,4*d,w.near[i],2*w.near[i],3*w.near[i],w.hr[i],.5*width,width,w.W[i]])
    nodes=np.polynomial.legendre.leggauss(radial)[0]
    x=np.unique(np.r_[knots,(knots[:-1,None]+np.diff(knots)[:,None]*(1+nodes)/2).ravel()])
    xx,aa=np.meshgrid(x,u,indexing='ij');xx=xx.ravel();aa=aa.ravel()
    Y=w.local(i,xx,aa);old=w.mapped(i,xx,aa)
    g,n,ar,k,_=forms(Y);ko=forms(old)[3];j=int(abs(k).argmax()//2)
    inner=xx<=d
    a,b,c=clock(xx[inner],d,width);q=xx[inner]/d
    val=dict(piece=i,thin=d,tail=width,angle=nu,order=radial,points=len(xx),
             curvature=float(abs(k).max()),original=float(abs(ko).max()),area=float(ar.min()),
             peak=[float(xx[j]),float(aa[j])],
             clock_identity_error=float(abs(b*b+a*c-q**3*(10-15*q+6*q*q)).max()),
             shift=float(np.linalg.norm(Y[:,0]-old[:,0],axis=1).max()),
             root=w.worst_residual,transverse=w.smallest_transverse,orientation=w.smallest_chart)
    np.savez_compressed(out/(tag+'.npz'),x=xx,u=aa,actual=Y,original=old)
    print('FINITE_RADIAL_CLOCK',json.dumps(val),flush=True)
    return val

def main(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    w=RadialClockGraph(json.loads(cfg.read_text()));orig=w.delta.copy();rows=[]
    for i,scale in enumerate([1/8192,1/128,1/128,1/128,1/128],1):
        for n,factor in enumerate([scale,scale/8,scale/64]):
            d=orig[i]*factor;W=.02*w.W[i]
            row=evaluate(w,i,d,W,113,3,out,f'new-clock-{i}-{n}-work');rows.append(row)
            if row['curvature']<2.00093:
                held=evaluate(w,i,d,W,241,5,out,f'new-clock-{i}-{n}-independent');rows.append(held)
                if held['curvature']<2.00098:break
        (out/'exact-finite-clock-receipts.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

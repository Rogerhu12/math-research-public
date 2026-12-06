"""Directed full-angle Bernstein certificate for both patches of one reflected, regular Cartesian two-sphere."""
import argparse,hashlib,importlib,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
fine=importlib.import_module('199e704e_normal_waist_refined_gram');k=fine.k;t=fine.t;w=fine.w;D=np.longdouble
def rationals(z):return np.vectorize(lambda x:Q(float(x)),otypes=[object])(z)
def jet(Z):return rationals(np.stack((Z.real,Z.imag),axis=-1))
def mul(A,B):
    a=len(A)-1;b=len(B)-1
    return np.stack([sum(A[j]*B[h-j]*Q(math.comb(a,j)*math.comb(b,h-j),math.comb(a+b,h)) for j in range(max(0,h-b),min(a,h)+1)) for h in range(1+a+b)])
def bern(q,degree):
    return np.array([sum(q[j]*Q(math.comb(i,j),math.comb(degree,j)) for j in range(min(len(q),i+1))) for i in range(degree+1)],dtype=object)
def shoulder_metric(data,smax,cap):
    pieces=w.polynomials(data)
    a,b,f=pieces[-1];rad=sum(f);d1=sum(j*x for j,x in enumerate(f))/(b-a);d2=sum(j*(j-1)*x for j,x in enumerate(f))/(b-a)**2
    ell,k0=cap;R=ell/(1+k0);p=(1-k0)/(1+k0);K=4*k0/ell**2;h=smax-b
    if h<=0:raise ValueError('shoulder interval')
    bounds=[[rad,d1,d2],[R,-p,-K*R]];P,_=k.controls(*bounds,h)
    # Exact degree-five Bernstein to power basis on the terminal interval.
    B=np.array([math.comb(5,i)*sum((-1)**(i-j)*math.comb(i,j)*P[j] for j in range(i+1)) for i in range(6)],dtype=object)
    return pieces+[(b,smax,B)]
def seam(dat):
    ell=Q(float(dat['disk_ell']));a=Q(float(dat['disk_a']));A=ell/(1+a);ratio=-2*a/(1+a)
    C=jet(dat['disk_jet'][-1]);return np.stack((C[0],-C[1]/A,(C[2]-ratio*C[1])/(A*A)))
def run(a):
    key=lambda v:hashlib.sha256(v.read_bytes()).hexdigest()
    if key(a.world)!=a.sha:raise ValueError('world identity')
    if key(a.waist) not in ('f2c686166ba4c3ec58beb3c3899a8f44429972bb5fd0ebdf3e3c4cca85618da1','b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e'):raise ValueError('frozen radial source')
    d=np.load(a.world,allow_pickle=False);wa=np.load(a.waist,allow_pickle=False);outer=a.patch=='disk';H=d['disk_jet' if outer else 'waist_center_jet'];edges=list(map(Q,d['disk_radial' if outer else 'meridional']));ell=Q(float(d['disk_ell']));kap=Q(float(d['disk_a']));freq=np.arange(H.shape[2]);rev,root=fine.roots(a.angles)
    if not (np.isfinite(H).all() and len(freq)<=513 and edges[0]==0 and edges==sorted(set(edges)) and H[:,:,[0,-1]].imag.max()==0 and H[:,:,[0,-1]].imag.min()==0):raise ValueError('invalid spectrum or radial axis')
    apex=d['disk_jet'][0];wa0=d['waist_center_jet'][0]
    if apex[0,1:].any() or apex[1,0].any() or apex[1,2:].any() or apex[2,1].any() or apex[2,3:].any() or wa0[0,:,0].any() or wa0[1,:,1:].any() or wa0[2,:,0].any():raise ValueError('Cartesian pole or waist parity')
    metric=[] if outer else shoulder_metric(wa,edges[-1],(ell,kap));term=seam(d);lim=D(str(a.eps))*(1-D(20)*(D(2*(len(freq)-1))/a.angles)**2)-D('1e-26');worst=0.;count=0;bad=[]
    def test(Y,Z,RR,SS):
        nonlocal count,worst
        n=max(2*len(Y)-2,2*len(Z)-2,len(RR)-1,len(SS)-1);E=k.elevate(k.prod(Y,Y),n)-k.elevate(np.asarray(RR,dtype=np.float64),n)[:,None];F=k.elevate(k.prod(Y,Z),n);G=k.elevate(k.prod(Z,Z),n)-k.elevate(np.asarray(SS,dtype=np.float64),n)[:,None]
        diag=float(np.max(abs((E+G)/2)+np.hypot((E-G)/2,F)));worst=max(worst,diag);count+=1
        return fine.psd(E,F,G,lim)
    for i in range(a.start,min(a.end,len(edges)-1)):
        lo,hi=edges[i:i+2];J=jet(H[i:i+2]);h=hi-lo
        if not outer and i==len(edges)-2:J[1]=term
        P,V=k.controls(*J,h);U=t.deriv(P,freq)
        if outer:
            c=bern(np.array([1+kap*lo**2,2*kap*lo*h,kap*h*h],dtype=object),2)/ell
            if lo==0:
                if U[0].any():raise ValueError('pole flat angular row')
                Z=np.stack([5*U[j+1]/((j+1)*h) for j in range(5)]);Y=V;rr=np.array([Q(1)])
            else:
                ax=np.array([Q(1),hi/lo]);Y=mul(V,ax);Z=U/lo;rr=mul(ax,ax)
            Y=fine.evaluate(mul(Y,c),rev,root);Z=fine.evaluate(mul(Z,c),rev,root)
            if not test(Y,Z,rr,rr):bad.append(i)
        else:
            for x,y,f in metric:
                l=max(x,lo);r=min(y,hi)
                if r<=l:continue
                pp=w.subpoly(f,(l-x)/(y-x),(r-l)/(y-x));m=min(bern(pp,len(pp)-1))
                if m<Q('.8'):raise ValueError('radius floor')
                Y=k.restrict(V,(l-lo)/h,(r-lo)/h);Z=k.restrict(U,(l-lo)/h,(r-lo)/h)/m;rr=bern(np.convolve(pp,pp),10)/(m*m)
                if not test(fine.evaluate(Y,rev,root),fine.evaluate(Z,rev,root),[Q(1)],rr):bad.append(i)
        if i%100==0:print(json.dumps(dict(index=i,unresolved=len(bad),peak=worst)),flush=True)
    print(json.dumps(dict(sha=a.sha,patch=a.patch,start=a.start,end=min(a.end,len(edges)-1),cells=count,unresolved=bad,peak=worst)),flush=True)
    if not count or bad:raise ArithmeticError('uncovered Gram rows')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('waist',type=Path);p.add_argument('world',type=Path);p.add_argument('sha');p.add_argument('patch',choices=('shoulder','disk'));p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=10000000);p.add_argument('--angles',type=int,default=4096);p.add_argument('--eps',type=float,default=1e-6);run(p.parse_args())

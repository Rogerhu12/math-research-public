"""Finite Taylor coefficients in the signed curvature chart at fixed physical z."""
import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix,EPS
from root_density_derivatives import derivs
from turn_wave_coefficient import q160,decimal_box
from turn_germ_input import gather,real,upper

D=6
FCT=[math.factorial(i) for i in range(30)]
def b(v):return v if isinstance(v,Ball) else Ball(v)
def root3(v):
    a,c=v.hull()
    def bound(h):
        n,d=Fraction.from_float(h).as_integer_ratio()
        l,r=0,2**70
        while r**3*d<n*2**210:r*=2
        while l+1<r:
            m=(r+l)//2
            if m**3*d<n*2**210:l=m
            else:r=m
        return l,r
    return decimal_box([bound(float(np.nextafter(a,-np.inf)))[0]/2**70,bound(float(np.nextafter(c,np.inf)))[1]/2**70])

class J:
    def __init__(self,a=0.):
        self.d={(0,0):b(a)}
    def __getitem__(self,q):return self.d.get(q,Ball(0.))
    def __add__(self,r):
        if not isinstance(r,J):r=J(r)
        z=J()
        z.d=self.d.copy()
        for k,v in r.d.items():z.d[k]=z.d[k]+v if k in z.d else v
        return z
    __radd__=__add__
    def __neg__(self):
        z=J();z.d={k:-v for k,v in self.d.items()};return z
    def __sub__(self,r):return self+(-r)
    def __rsub__(self,l):return -self+l
    def __mul__(self,r):
        z=J();z.d={}
        if not isinstance(r,J):
            z.d={k:v*r for k,v in self.d.items()};return z
        for (i,j),v in self.d.items():
            for (k,l),q in r.d.items():
                if i+j+k+l>D:continue
                key=(i+k,j+l)
                z.d[key]=z.d[key]+v*q if key in z.d else v*q
        return z
    __rmul__=__mul__
    def diff(self,t):
        z=J();z.d={}
        for (i,j),v in self.d.items():
            if t and i:z.d[i-1,j]=v*i
            if not t and j:z.d[i,j-1]=v*j
        return z
    def power(self,n,d,base=None):
        p0=self[0,0];z=J(base if base is not None else (p0.sqrt() if (n,d)==(1,2) else p0.recip()))
        nz=[(k,l,q) for (k,l),q in self.d.items() if k+l]
        inv=p0.recip()
        for total in range(1,D+1):
            for i in range(total+1):
                j=total-i;s=None
                for k,l,q in nz:
                    if k>i or l>j or (i-k,j-l) not in z.d:continue
                    coeff=(n+d)*(k+l)-d*total
                    if coeff:
                        a=q*z.d[i-k,j-l]*coeff;s=a if s is None else s+a
                if s is not None:z.d[i,j]=s*inv/(d*total)
        return z
    def __truediv__(self,r):
        return self*(r.power(-1,1) if isinstance(r,J) else b(r).recip())

def series(t):
    a=J();a.d={(i,0):q for i,q in enumerate(t) if i<=D};return a

def scalar_exp(a,n):
    # Only the real center of the south logistic exponent is used here.
    if upper(a[0])>.5:raise ValueError('exponential center')
    x=Ball(1.);term=Ball(1.)
    for k in range(1,28):term=term*a[0]/k;x=x+term
    x=x+Ball(0.,1e-34)
    p=[x]
    for k in range(1,n+1):p.append(sum(a[j]*p[k-j]*j for j in range(1,k+1))/k)
    return p

def metric_series(spec,turn,root,side,count,join):
    # Chart selection and holomorphic safety of these same germs are priced
    # by turn_germ_input.py. All coefficients below are in physical tau first.
    T=root-join
    def poly(j):
        i=j['seam']-1 if side else 0
        p,qq=([real(c) for c in z] for z in j['knots'][i:i+2])
        h=qq[0]-p[0];x=(T-p[0])/h;b1=p[2]*h
        c=3*(qq[1]-p[1])-2*b1-qq[2]*h
        e=-2*(qq[1]-p[1])+b1+qq[2]*h
        return [p[1]+x*(b1+x*(c+x*e)),(b1+x*(2*c+3*e*x))/h,(c+3*x*e)/(h*h),e/(h*h*h)]
    def reciproc(a):
        p=[a[0].recip()]
        for k in range(1,count+1):p.append(-sum(a[j]*p[k-j] for j in range(1,min(k,len(a)-1)+1))*p[0])
        return p
    p,h,l=[poly(j) for j in (spec,spec['amplitude']['plus'],spec['amplitude']['minus'])]
    if side:win=[Ball(1.)]+[Ball(0.)]*count
    else:
        H=Ball(1/16)-Ball(1/64);x0=(T-1/64)/H
        L=reciproc([x0,H.recip()]);R=reciproc([1-x0,-H.recip()])
        ex=scalar_exp([a-b for a,b in zip(L,R)],count);ex[0]=ex[0]+1
        win=reciproc(ex)
    eta=Ball(4.061398403453756e-6)
    out=[]
    for n in range(count+1):
        jt=(p[n] if n<4 else Ball(0.))+eta*16384*sum((h[j]-l[j])*win[n-j] for j in range(min(3,n)+1))
        out.append(jt)
    out[0]=q160(turn['uIntervalQ160']);out[1]=Ball(0.)
    eps=1-2*side
    saved=turn['kTaylor1Through6Q160']
    for j,kt in enumerate(saved,2):
        if j<len(out):out[j]=-q160(kt)/j
    kap=[out[j+2]*(j+2)*eps**(j+1) for j in range(count-1)]
    return [q*eps**j for j,q in enumerate(out)],kap

def compute(terms,turn,mean,spec,root,join,idx,cs,sn,N):
    eps=1-2*idx
    u,kap=metric_series(spec,turn,root,idx,D+3,join)
    w=[decimal_box(mean['physicalW'])]
    for j in range(1,D+1):w.append(eps*sum(u[k]*w[j-1-k] for k in range(j))/j)
    u,k,w=series(u),series(kap),series(w);w2=w*w
    t=series([Ball(0.),Ball(1.)]);q0=q160(mean['q0Integer'])*decimal_box((1-4e-8,1+4e-8))
    ks=k.power(1,2);Y0=ks[0,0]/q0;G0=root3(Y0*Y0)
    # Increased angular/radial reserve for the source Hessian.
    raw=[derivs(v*eps**j,D+3) for j,v in enumerate(terms)]
    maxorder=D-3
    result=[[np.inf,-np.inf] for _ in range(maxorder+1)]
    slope=0.
    for start in range(0,N,256):
        cells=np.arange(start,min(start+256,N));row=[]
        for j,a in enumerate(raw):
            aa=[]
            for l,v in enumerate(a):
                if l+j>D+3:break
                modes=np.arange(len(v.c));ids=modes[:,None]*cells%N
                tab=sn if l%2 else cs
                mid=dot_matrix(v,Ball(tab.c[ids],tab.r[ids]));rad=(Ball(v.mag())*Ball(modes)).sum()*(3.141592653589794/N)
                aa.append(Ball(mid.c,(mid.r+rad.mag())*(1+EPS)))
            row.append(aa)
        def jet(n,l):
            q=J();q.d={}
            for i in range(D+1):
                if i+n>=len(row):break
                for j in range(D-i+1):
                    if j+l>=len(row[i+n]):break
                    q.d[i,j]=row[i+n][l+j]*(FCT[i+n]//FCT[i])/FCT[j]
            return q
        v=jet(0,0)+J(Ball(0.,8.95940e-11));vt=jet(1,0)*eps;va=jet(0,1)
        W=2*v-(vt*vt+va*va)/w2;C=(jet(0,2)+u*vt)/w2-1
        M=(jet(1,1)*eps-u*va)/w2;ss=(jet(2,0)-u*vt)/w2-1
        K=-(t*k)/w2;F=ss*C-M*M-K*W
        F.d[0,0]=Ball(0.,1.8851e-9)
        a=(M/C)*eps;Q=-(w*C)/W.power(1,2);wave=ks/Q
        original=w2*(2*K*W+3*F)/(W*W*W.power(1,2))
        z=J();Y=J(Y0)
        for j in range(1,D+1):z.d[0,j]=Q[0,j-1]/(q0*j)
        def coeff(p,q,n,j):
            return sum(v*q.d[i2,j2+1]*(j2+1) for (i1,j1),v in p.d.items()
                       if (i2:=n-i1)>=0 and (j2:=j-j1)>=0 and (i2,j2+1) in q.d)
        for n in range(1,D+1):
            for j in range(D-n+1):
                z.d[n,j]=b(coeff(a,z,n-1,j)+coeff(wave,Y,n-3,j)*2/3)/n
            for j in range(D-n):
                Y.d[n,j]=b(2*coeff(a,Y,n-1,j)+3*coeff(wave,z,n,j))/(2*n+3)
        G=Y.power(2,3,G0);X=t*G
        # f^2 = (sqrt(kappa)/(w W))/sqrt(G), no frame development.
        f=(ks/(w*W*G.power(1,2))).power(1,2)
        xt,xa=X.diff(1),X.diff(0);zt,za=z.diff(1),z.diff(0)
        inv=(xt*za-xa*zt).power(-1,1)
        def DX(y):return (za*y.diff(1)-zt*y.diff(0))*inv
        def DZ(y):return (xt*y.diff(0)-xa*y.diff(1))*inv
        V=original*inv/(f*f)-DX(DX(f))/f+X*DZ(DZ(f))/f
        for n in range(maxorder+1):
            lo,hi=(V[0,0]/FCT[n]).hull()
            result[n][0]=min(result[n][0],float(np.nextafter(np.min(lo),-np.inf)))
            result[n][1]=max(result[n][1],float(np.nextafter(np.max(hi),np.inf)))
            if n==1:slope=max(slope,float(np.nextafter(np.max((DZ(V)[0,0]/3).mag()),np.inf)))
            if n<maxorder:V=DX(V)
    return dict(taylor=result,firstAngularDerivativeOfV1=slope)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('directory',type=Path);a.add_argument('turns',type=Path);a.add_argument('means',type=Path);a.add_argument('metric',type=Path);a.add_argument('--cells',type=int,default=8192);a.add_argument('--order',type=int,default=4)
    z=a.parse_args();D=z.order+3;Z=Scalar(z.directory/'meta.json',z.directory/'jets.bin')
    turns=json.loads(z.turns.read_text());means=json.loads(z.means.read_text())['result']['bounds'];spec=json.loads(z.metric.read_text())
    cs,sn=root_table(z.cells);out=[]
    for j,tr in enumerate(turns['roots']):
        rt=q160([tr['lowerQ160'],tr['upperQ160']])
        out.append(compute(gather(Z,rt,j),tr,means[j],spec,rt,q160(turns['southJoinQ160']),j,cs,sn,z.cells))
    print(json.dumps(dict(order=z.order,angularCells=z.cells,curvatureNormalTaylor=out),indent=2))

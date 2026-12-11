"""Directed physical XYZ enclosures of the fixed initial Hu cap at all material control vertices."""
from fractions import Fraction as Q
from pathlib import Path
from bisect import bisect
import math,json,sys
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
def a(q):
    t=Q(q);return A(t.numerator)/t.denominator
def err(z):return A(0,abs(z).upper())
def mid(z):return float(z.mid())
def p5(t):return t**3*(10+t*(-15+6*t))
def ip(t):return t**4*(a('2.5')+t*(-3+t))
def pp(t):return 30*t*t*(1-t)**2
AC=a('3.6').sqrt();N=17;T=Q('1.15');K0=a('1.4')
def series(x,R,V,n,lam):
    u=[R];v=[V]
    for i in range(n):
        up=2*AC*v[i]+(x*x-K0)*u[i]+(2*x*u[i-1] if i else 0)+(u[i-2] if i>=2 else 0)
        u.append(v[i]/(i+1));v.append(up/(i+1))
    q=[A(0)]
    if lam is not None:
        e=[lam*(-2*AC*x).exp()];vv=[]
        for j in range(n):
            if j:e.append(e[-1]*(-2*AC)/j)
            vv.append(sum(v[k]*v[j-k] for k in range(j+1)))
            q.append(sum(e[k]*vv[j-k] for k in range(j+1))/(j+1))
    return u,v,q
def advance(x,step,R,V,lam):
    h=a(step);x=a(x);box=x.union(x+h);K=1+2*AC+abs(box*box-K0)
    span=(abs(R).upper()+abs(V).upper())*((abs(h)*K).exp()-1)
    c=series(x,R,V,N-1,lam);d=series(box,R+err(span),V+err(span),N,lam)
    def evalrow(p,b):
        z=A(0)
        for w in reversed(p):z=z*h+w
        return z+err(b[-1]*h**N)
    return tuple(evalrow(c[i],d[i]) if i<2 or lam is not None else A(0) for i in range(3))

class Core:
    def __init__(self):
        lo=AC-(AC**2-K0+a(T)**2).sqrt();hi=AC-(AC**2-K0).sqrt()
        r=A(1);v=lo+(hi-lo)/4;x=T
        for j in range(368):
            h=-Q(1,160);r,v,_=advance(x,h,r,v,None);x+=h
        if x!=-T:raise ArithmeticError('core endpoints')
        lam=a('.25')*(-2*AC*a(T)).exp()/v;self.lam=lam
        self.x=[];self.rad=[];self.vel=[];self.height=[];hh=A(0)
        for j in range(65):
            self.x.append(x);self.rad.append(r);self.vel.append(v);self.height.append(hh)
            if j==64:break
            h=Q(1,160);xx=a(x).union(a(x+h));K=1+2*AC+abs(xx*xx-K0)
            span=(abs(r).upper()+abs(v).upper())*((a(h)*K).exp()-1)
            if not v-abs(span)>0:raise ArithmeticError('central radius lacks a positive derivative')
            if not lam*(-2*AC*xx).exp()*(v+abs(span))<8:raise ArithmeticError('central height Lipschitz bound')
            r,v,dh=advance(x,h,r,v,lam);hh+=dh;x+=h
        if x!=-Q(3,4):raise ArithmeticError('central cut')
        self.rm=[mid(w) for w in self.rad]
    def qc(self,i):
        x=a(self.x[i]);r=self.rad[i];v=self.vel[i];fac=self.lam*(-2*AC*x).exp();w=fac*v
        return w/(1+w*w).sqrt(),fac*(x*x-K0)*r/(v*(1+w*w)**a('1.5'))
    def integral(self,R):
        if R<self.rad[0]:return A(0)
        if R>self.rad[-1]:return self.height[-1]
        # Approximate inverse only chooses a point in the certified central interval.
        j=max(0,min(len(self.x)-2,bisect(self.rm,mid(R))-1));u=self.x[j];v=self.x[j+1]
        for _ in range(21):
            m=(u+v)/2;rr,_,_=advance(self.x[j],m-self.x[j],self.rad[j],self.vel[j],self.lam)
            if mid(rr)<mid(R):u=m
            else:v=m
        m=(u+v)/2;r,_,dh=advance(self.x[j],m-self.x[j],self.rad[j],self.vel[j],self.lam)
        # Extending the central primitive constantly past either end keeps the same Lipschitz bound.
        return self.height[j]+dh+err(8*(r-R))

class Piece:
    def __init__(self,i,width,q0,cc,sg,p):
        self.i=i;self.w=width;self.m=a('3.4');self.dd=a('.001');self.b=a(Q(1,2**192))/(1+a(Q(1,2**384))).sqrt()
        self.peak=a(p)-self.m*self.dd*(a('.5')-2*ip(a('.5')))
        self.early=self.b+self.m*self.dd/2
        self.end=q0+self.dd*(self.m+sg*cc)/2
        self.zend=sg*cc # left fifth branch ends with +c, outer inward direction ends with -c
        self.sg=sg
        self.c=cc
        self.n=8192;total=A(0);self.integrals=[total]
        for j in range(self.n):
            l=a(Q(j,self.n));h=a(Q(1,self.n));total+=self.rule(l,h)
            self.integrals.append(total)
    def curve(self,t):
        b,m,d,i=self.b,self.m,self.dd,self.i
        if i==0:return b+m*d*ip(t),m*d*p5(t),m*d*pp(t)
        if i==1:return self.early+m*self.w*t,m*self.w,A(0)
        if i==2:return self.peak+m*d*(t-2*ip(t)),m*d*(1-2*p5(t)),-2*m*d*pp(t)
        if i==3:return self.peak-m*self.w*t,-m*self.w,A(0)
        # For the inner outward segment the derivative ends at c; for the outer inward segment it ends at -c.
        cp=-self.sg*self.c
        return self.end+d*(-m*t+(m+cp)*ip(t)),d*(-m+(m+cp)*p5(t)),d*(m+cp)*pp(t)
    def rule(self,l,h):
        if h==0:return A(0)
        midpt=l+h/2;v=self.curve(midpt)[0];box=l.union(l+h);q,qp,qpp=self.curve(box)
        den=1-q*q
        if not den>0:raise ArithmeticError('strong slope denominator')
        second=abs(qpp)/(den*den.sqrt())+3*abs(q)*qp**2/(den**2*den.sqrt())
        return self.w*(h*v/(1-v*v).sqrt()+err(h**3*second/24))
    def part(self,t):
        if t<0:return A(0)
        if t>1:return self.integrals[-1]
        v=Q.from_float(max(0.,min(1.,mid(t))));j=min(self.n-1,int(v*self.n))
        return self.integrals[j]+self.rule(a(Q(j,self.n)),a(v-Q(j,self.n)))+err(8*self.w*(t-a(v)))

class Profile:
    def __init__(self):
        c=Core();self.core=c;self.p=[]
        for index,(ii,sg,p) in enumerate(((0,-1,'.94'),(-1,1,'.815'))):
            q,cc=c.qc(ii);m=a('3.4');d=a('.001');base=a(Q(1,2**192))/(1+a(Q(1,2**384))).sqrt()
            peak=a(p)-m*d*(a('.5')-2*ip(a('.5')));early=base+m*d/2;late=q+d*(m+sg*cc)/2
            sizes=[d,(peak-early)/m,d,(peak-late)/m,d]
            st=c.rad[ii]+sg*sum(sizes);self.p.append([])
            for j,w in enumerate(sizes):
                if not w>0:raise ArithmeticError('positive strong width')
                f=Piece(j,w,q,cc,sg,p);self.p[-1].append((st,w,f));st-=sg*w
        self.left=self.p[0][0][0];self.right=self.p[1][0][0]
        self.total=sum(f.integrals[-1] for side in self.p for _,_,f in side)+c.height[-1]
        self.h0=-self.total+err(a('1e-25'))
    def height(self,r):
        total=self.core.integral(r)
        for st,w,f in self.p[0]:total+=f.part((r-st)/w)
        for st,w,f in self.p[1]:total+=f.integrals[-1]-f.part((st-r)/w)
        return total-self.total+err(a('1e-25'))

def spline(z,C):
    if z<0 or z>1:return [A(0)]*len(C)
    t=Q.from_float(max(0.,min(1.,mid(z))))
    knot=[Q(0)]*6+[Q(i,20) for i in range(1,20)]+[Q(1)]*6
    j=24 if t==1 else bisect(knot,t)-1
    spans=[]
    for l in range(6):
        # Scalar de Boor with one nonzero control at j-5+l.
        d=[Q(int(k==l)) for k in range(6)]
        for m in range(1,6):
            for k in range(5,m-1,-1):
                u=(t-knot[j+k-5])/(knot[j+k+1-m]-knot[j+k-5]);d[k]=(1-u)*d[k-1]+u*d[k]
        spans.append(a(d[5]))
    return [sum(spans[k]*row[j-5+k] for k in range(6))+err(100*max(abs(x-y).upper() for x,y in zip(row,row[1:]))*(z-a(t))) for row in C]

def main(d0,d1,d2,out):
    record=next(Path(d0).rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    coef=np.load(record.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(record.read_text())['records'])))['coefficient']
    radial=json.loads(next(Path(d1).rglob('new-high-lobe-complete-mode-matches.json')).read_text())
    if max(abs(np.array(radial['profiles'])))>40:raise ArithmeticError('outer weak levels')
    if not a(Q(1,2**192))*a(40).exp()*a('1.06')<a('1e-25'):raise ArithmeticError('weak primitive')
    # The six saved inner weak levels are below 4 and their endpoint levels vanish.
    saved=np.load(next(Path(d2).rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz')))
    q=saved['material'];X=saved['xyz'];pr=Profile()
    lab=[(k,v,p) for k in range(9) for v in range(3) for p in range(1 if k==0 else 2)]
    if len(coef)!=19*len(lab)+6:raise ArithmeticError('actual chiral coefficient count')
    ctrl=[[A(0)]*3+[a(float(x)) for x in coef[19*i:19*i+19]]+[A(0)]*3 for i in range(len(lab))]
    rotations=[]
    for i,val in enumerate(coef[-6:-3]):
        j=(i+1)%3;k=(i+2)%3;M=[[A(int(h==l)) for l in range(3)] for h in range(3)]
        v=a(float(val));M[j][j]=M[k][k]=v.cos();M[k][j]=v.sin();M[j][k]=-v.sin();rotations.append(M)
    def apply(M,x):return [sum(p*b for p,b in zip(row,x)) for row in M]
    def rot(x):
        for M in rotations:x=apply(M,x)
        return x
    pos=[a(float(v)) for v in coef[-3:]];angular={};worst=A(0);radbudget=[];out=Path(out);out.mkdir(parents=True,exist_ok=True)
    for rval in np.unique(q[:,0]):
        ids=np.flatnonzero(q[:,0]==rval);r=a(float(rval)) if len(ids)!=160 or rval!=q[-1,0] else a('1.06')
        h=pr.height(r);z=(r-pr.left)/(pr.right-pr.left);amp=spline(z,ctrl)
        s=(r-pr.left)/(a('.69')-pr.left);m=Q.from_float(max(0.,min(1.,mid(s))))
        cut=A(1) if s<0 else A(0) if s>1 else 1-p5(a(m))+err(2*(s-a(m)))
        for k,i in enumerate(ids):
            if k not in angular:
                t=2*A.pi()*k/160
                angular[k]=(t.cos(),t.sin(),[(p*t).cos() for p in range(9)],[(p*t).sin() for p in range(9)])
            cx,sx,co,si=angular[k];base=[r*cx,r*sx,h];delta=[v for v in base];delta[2]-=pr.h0
            turn=rot(delta);temp=[a0+cut*(b0-d0+p0) for a0,d0,b0,p0 in zip(base,delta,turn,pos)]
            for val,(n,dir,mode) in zip(amp,lab):
                f=val*(si if mode else co)[n]
                if dir==0:temp[0]+=f*cx;temp[1]+=f*sx
                elif dir==1:temp[0]-=f*sx;temp[1]+=f*cx
                else:temp[2]+=f
            temp[2]=a('.315')-temp[2]
            diff=sum((v-a(float(w)))**2 for v,w in zip(temp,X[i]))
            if not diff<a('0.000002')**2:raise ArithmeticError(('initial spatial sample not enclosed',int(i),q[i],str(diff),[str(t) for t in temp],X[i]))
            if diff.upper()>worst:worst=diff.upper()
        radbudget.append([float(rval),str(h),str(worst.sqrt())])
    (out/'directed-original-hu-initial-world-positions-against-every-graph-vertex.json').write_text(json.dumps(dict(
          vertices=len(X),radii=len(radbudget),maximum_distance_upper=str(worst.sqrt()),height_bounds=radbudget),indent=2))
    print('ACTUAL HU INITIAL COORDINATES DIRECTED THROUGH THE TRUE PROFILE AND ALL CARTESIAN SPLINES',len(X),str(worst.sqrt()),flush=True)
if __name__=='__main__':main(*sys.argv[1:])

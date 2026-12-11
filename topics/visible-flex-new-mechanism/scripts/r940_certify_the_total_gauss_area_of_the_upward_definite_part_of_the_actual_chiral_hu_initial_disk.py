"""Directed upper bound for the oriented definite part of the actual initial Hu cap."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect
from importlib.util import spec_from_file_location,module_from_spec
import math,sys,json
import numpy as np
from flint import arb as A,ctx
ctx.prec=128

def fs(q):
    w=F(q);return A(w.numerator)/w.denominator

def up(x):return np.nextafter(x,np.inf)
def dn(x):return np.nextafter(x,-np.inf)
def ia(s):
    if not s.is_finite():raise ArithmeticError(('nonfinite scalar enclosure',str(s)))
    return dn(float(s.lower())),up(float(s.upper()))
def plus(x,y):return dn(x[0]+y[0]),up(x[1]+y[1])
def minus(x,y):return dn(x[0]-y[1]),up(x[1]-y[0])
def mult(x,y):
    a,b=x;c,d=y
    return dn(np.minimum(np.minimum(a*c,a*d),np.minimum(b*c,b*d))),up(np.maximum(np.maximum(a*c,a*d),np.maximum(b*c,b*d)))
def sq(x):
    a,b=x
    return np.maximum(0.,dn(np.where(a*b<=0.,0.,np.minimum(a*a,b*b)))),up(np.maximum(a*a,b*b))
def cross(a,b):return [minus(mult(a[(i+1)%3],b[(i+2)%3]),mult(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def dot(a,b):
    v=(0.,0.)
    for x,y in zip(a,b):v=plus(v,mult(x,y))
    return v
def mag2(a):
    v=(0.,0.)
    for x in a:v=plus(v,sq(x))
    return v

def weights(k,p,t):
    j=len(k)-p-2 if t==1 else bisect(k,t)-1
    d=[[F(int(h==i)) for i in range(p+1)] for h in range(p+1)]
    for m in range(1,p+1):
        for h in range(p,m-1,-1):
            z=(t-k[j-p+h])/(k[j+1-m+h]-k[j+h-p])
            d[h]=[(1-z)*a+z*b for a,b in zip(d[h-1],d[h])]
    return j-p,[fs(v) for v in d[p]]

class Surface:
    def __init__(self,exact,coef):
        self.iv=exact;self.p=exact.Profile();self.w=self.p.right-self.p.left
        self.knot=[F(0)]*6+[F(j,20) for j in range(1,20)]+[F(1)]*6
        self.lab=[(k,d,b) for k in range(9) for d in range(3) for b in range(1+(k!=0))]
        rows=[[A(0)]*3+[fs(float(x)) for x in coef[i*19:i*19+19]]+[A(0)]*3 for i in range(len(self.lab))]
        self.tables=[];kn=self.knot
        for p in range(5,-1,-1):
            self.tables.append((kn,p,rows))
            if p:
                rows=[[p*(b-a)/fs(kn[i+p+1]-kn[i+1]) for i,(a,b) in enumerate(zip(row,row[1:]))] for row in rows]
                kn=kn[1:-1]
        self.peak5=[max(abs(v).upper() for v in row) for row in self.tables[5][2]]
        self.rot=[[A(int(i==j)) for j in range(3)] for i in range(3)]
        for i,u in enumerate(coef[-6:-3]):
            j,k=(i+1)%3,(i+2)%3;v=fs(float(u));cs,sn=v.cos(),v.sin();s=self.rot
            s[j],s[k]=[cs*x-sn*y for x,y in zip(s[j],s[k])],[sn*x+cs*y for x,y in zip(s[j],s[k])]
        self.rot=[[v-int(i==j) for j,v in enumerate(row)] for i,row in enumerate(self.rot)]
        self.trans=[fs(float(x)) for x in coef[-3:]]
    def spline(self,R):
        z=(R-self.p.left)/self.w
        # All bands lie inside the common support. Clamp the midpoint, not the interval.
        m=F.from_float(float(np.clip(float(z.mid()),0.,1.)));h=z-fs(m);center=[]
        for kn,p,rr in self.tables[:5]:
            j,v=weights(kn,p,m)
            center.append([sum(x*y for x,y in zip(v,row[j:])) for row in rr])
        d=len(self.lab);out=[];distance=abs(h).upper()
        for order in range(3):
            nr,degree,coef=self.tables[order+1]
            low,high=ia(z);inds=[j for j in range(len(coef[0])) if float(nr[j])<=high+1e-14 and float(nr[j+degree+1])>=low-1e-14]
            if not inds:raise ArithmeticError(('spline outside support',str(z),low,high))
            out.append([])
            for i in range(d):
                size=max(abs(coef[i][j]).upper() for j in inds);err=distance*size
                v=(center[order][i]+A(0,err.upper()))/self.w**order
                if not v.is_finite():raise ArithmeticError(('spline row',i,order,str(z),str(m),str(self.w),str(center[order][i]),str(size),str(distance)))
                out[-1].append(v)
        return out
    def bands(self,maxwidth):
        p=self.p
        for side,parts in enumerate(p.p):
            for st,w,f in parts:
                n=max(1,math.ceil(float(w.upper())/maxwidth))
                for i in range(n):
                    t=fs(F(i,n)).union(fs(F(i+1,n)));r=st+(-1 if side else 1)*w*t
                    q,qt,_=f.curve(t);d=1-q*q
                    if not d>0:raise ArithmeticError('strong denominator failed')
                    h=p.height(r);w1=q/d.sqrt();w2=(1 if not side else -1)*qt/(w*d*d.sqrt())
                    yield r,w/n,h,w1,w2
        co=p.core
        for j,x in enumerate(co.x[:-1]):
            n=max(1,math.ceil(float((co.rad[j+1]-co.rad[j]).upper())/maxwidth))
            total=co.x[j+1]-x;R=co.rad[j];V=co.vel[j]
            for i in range(n):
                l=x+total*F(i,n);step=total/n
                R1,V1,_=self.iv.advance(x,total*F(i+1,n),co.rad[j],co.vel[j],co.lam)
                X=fs(l).union(fs(l+step));r=R.union(R1)
                K=1+2*self.iv.AC+abs(X*X-self.iv.K0)
                span=(abs(R)+abs(V))*((K*fs(step)).exp()-1);vv=V+A(0,span.upper())
                if not vv>0:raise ArithmeticError('central speed positivity')
                fac=co.lam*(-2*self.iv.AC*X).exp()
                yield r,R1-R,p.height(r),fac*vv,fac*(X*X-self.iv.K0)*r/vv
                R,V=R1,V1
    def modes(self,r,h,hr,hrr):
        sp=self.spline(r);dt=fs('.69')-self.p.left;t=(r-self.p.left)/dt
        # The quintic and both ordinary derivatives have the right endpoint values for the constant extensions.
        u=A(max(0.,min(1.,float(t.mid()))))
        l=max(0.,ia(t)[0]);q=min(1.,ia(t)[1])
        if q<l:u=A(0) if t<0 else A(1)
        else:u=fs(l).union(fs(q))
        cut=[1-self.iv.p5(u),-30*u*u*(1-u)**2/dt,-60*u*(1-u)*(1-2*u)/dt**2]
        out=[];hrj=[h-self.p.h0,hr,hrr];rr=[r,A(1),A(0)]
        for t in range(3):
            a=[[[A(0) for k in range(10)] for b in range(2)] for d in range(3)]
            def add(d,b,k,v):
                if k<0:k=-k;v=-v if b else v
                if b and k==0:return
                a[d][b][k]+=v
            add(0,0,1,rr[t]);add(1,1,1,rr[t]);add(2,0,0,[h,hr,hrr][t])
            for i in range(3):
                add(i,0,0,cut[t]*self.trans[i])
                for j in range(t+1):
                    z=math.comb(t,j)*cut[t-j]
                    add(i,0,1,z*self.rot[i][0]*rr[j]);add(i,1,1,z*self.rot[i][1]*rr[j]);add(i,0,0,z*self.rot[i][2]*hrj[j])
            for val,(k,d,b) in zip(sp[t],self.lab):
                if d==2:add(2,b,k,val);continue
                # Products with cos(u) and sin(u); negative frequencies use their actual parity.
                for f,axis in ((0,0 if d==0 else 1),(1,1 if d==0 else 0)):
                    z=val/2*(-1 if d==1 and f==1 else 1)
                    if f==0:add(axis,b,k+1,z);add(axis,b,k-1,z)
                    elif b==0:add(axis,1,k+1,z);add(axis,1,1-k,z)
                    else:add(axis,0,k-1,z);add(axis,0,k+1,-z)
            for b in range(2):
                for k in range(10):a[2][b][k]=-a[2][b][k]
            if t==0:a[2][0][0]+=fs('.315')
            if not all(v.is_finite() for rr in a for cc in rr for v in cc):raise ArithmeticError(('Cartesian angular coefficients',str(r),str(h),str(hr),str(hrr),str(self.p.h0),list(map(str,cut)),[[str(v) for v in row] for row in self.rot]))
            out.append(a)
        return out

def angular(n):
    result={}
    for k in range(10):
        for b in range(2):
            if k==0 and b:continue
            a=np.empty((2,n))
            for i in range(n):
                t=A.pi()*fs(F(2*i,n)).union(fs(F(2*(i+1),n)))
                v=(k*t).sin() if b else (k*t).cos();a[:,i]=ia(v)
            result[k,b]=(a[0],a[1])
    return result

def evaluate(C,ang,dr,du):
    out=[]
    for d in range(3):
        v=(0.,0.)
        for b in range(2):
            for k in range(10):
                if not k and (b or du):continue
                phase=(du+(3 if b else 0))%4
                # sin(ku)=cos(ku-pi/2); after du derivatives cosine phases are +du*pi/2.
                sign=-1 if phase in (1,2) else 1
                fun=ang[k,phase%2];coef=ia(sign*k**du*C[dr][d][b][k])
                if coef==(0.,0.):continue
                v=plus(v,mult(coef,fun))
        out.append(v)
    return out

def bound(surface,h,n):
    ang=angular(n);du=ia(2*A.pi()/n)[1];total=0.;cnt=0;min_j=np.inf;max_xy=0.
    for rr,dr,z,zr,zrr in surface.bands(h):
        C=surface.modes(rr,z,zr,zrr)
        X,R,T,RR,RT,TT=[evaluate(C,ang,p,q) for p,q in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        N=cross(R,T);d2=mag2(N)[0]
        if np.min(d2)<=0:
            bad=int(np.argmin(d2))
            def tip(Q):return [[float(v[0][bad]),float(v[1][bad])] for v in Q]
            print('UNRESOLVED ACTUAL JACOBIAN AT RADIAL CELL',cnt//n,'r',str(rr),'height',str(z),'derivatives',str(zr),str(zrr),'angle',bad,'XY',tip(X),'first',tip(R),tip(T),'cross',tip(N),flush=True)
            raise ArithmeticError('subdivide an immersion cell')
        l,m,p=dot(N,RR),dot(N,RT),dot(N,TT)
        num=minus(mult(l,p),sq(m))[1];den=dn(d2*dn(np.sqrt(d2)))
        density=np.where((l[1]>0)&(p[1]>0),up(np.maximum(0.,num)/den),0.)
        weight=up(ia(dr)[1]*du);row=up(np.sum(density)/(1-n*np.finfo(float).eps))
        total=up(total+up(weight*row));cnt+=n;min_j=min(min_j,d2.min());max_xy=max(max_xy,float(np.max(plus(sq(X[0]),sq(X[1]))[1])))
    return dict(positive_definite_gauss_area_upper=total,cells=cnt,minimum_squared_jacobian=min_j,
                squared_horizontal_radius_on_nonradial_part_upper=max_xy)

def main(iv,folder,output):
    spec=spec_from_file_location('exact_profile',iv);lib=module_from_spec(spec);spec.loader.exec_module(lib)
    path=next(Path(folder).rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    nc=len(json.loads(path.read_text())['records'])
    coef=np.load(path.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%nc))['coefficient']
    S=Surface(lib,coef);output=Path(output);output.mkdir(parents=True,exist_ok=True);rows=[]
    for h,n in ((.0012,307),(.00048,661),(.00019,1201)):
        try:row=bound(S,h,n)
        except ArithmeticError as exc:
            rows.append(dict(radial=h,angles=n,failure=str(exc)));print('REFINING A DIRECTED NONREGULAR CELL',h,n,exc,flush=True);continue
        rows.append(row);(output/'oriented-gauss-area-of-the-full-actual-chiral-initial-hu-cap.json').write_text(json.dumps(rows,separators=(',',':')))
        print('DIRECTED UPWARD DEFINITE GAUSS AREA',h,n,row,flush=True)
        if row['positive_definite_gauss_area_upper']<.15:raise ArithmeticError('directed result is inconsistent with the three attained finite estimates')
        if row['positive_definite_gauss_area_upper']<.25:break
    if not any('positive_definite_gauss_area_upper' in q for q in rows):raise ArithmeticError('no complete enclosure')

if __name__=='__main__':main(*sys.argv[1:])

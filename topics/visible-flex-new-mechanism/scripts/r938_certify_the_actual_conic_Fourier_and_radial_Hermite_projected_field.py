"""Directed coverage of the actual finite R895 cone under a height-dependent radial projection."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,hull,interval,wave
from r851_native_paid_book import aid


def vec(*x):return np.array(x,dtype=object)


def dot(x,y):return sum((a*b for a,b in zip(x,y,strict=True)),interval(0))


def sqnorm(x):return sum((a.sq() for a in x),interval(0))


def cross(x,y):
    return vec(x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])


def scalar(a,v):
    return vec(*[a*z for z in v])


def enclosing_controls(c,lo,hi):
    # Exact affine reparameterization works outside the parent cell as well.
    def blossom(points,args):
        for s in args:points=[scalar(1-s,a)+scalar(s,b) for a,b in zip(points,points[1:])]
        return points[0]
    n=len(c)-1
    if lo==0 and hi==1:q=c
    else:q=[blossom(c,[lo]*(n-j)+[hi]*j) for j in range(n+1)]
    return vec(*[hull(min(u[j].lo for u in q),max(u[j].hi for u in q)) for j in range(3)])


class Cone:
    def __init__(self,record):
        re=np.asarray(record['real'])[0];im=np.asarray(record['imag'])[0]
        r=np.asarray(record['radial'])
        if re.ndim!=4 or re.shape!=im.shape or re.shape[:2]!=(3,len(r)) or re.shape[-1]!=3:
            raise ValueError('wrong Fourier and radial grid axes')
        if not (np.isfinite(re).all() and np.isfinite(im).all() and np.all(np.diff(r)>0)):
            raise ValueError('different or nonfinite cone coordinates')
        self.q=np.vectorize(lambda x:Q.from_float(float(x)),otypes=[object])
        self.re,self.im=self.q(re),self.q(im)
        self.rho=list(self.q(r));self.steps=list(self.q(np.diff(r)))
        if any(self.rho[i+1]-self.rho[i]!=h for i,h in enumerate(self.steps)):
            raise ArithmeticError('the radial Hermite denominator does not equal the dyadic knot difference')
        self.identity=dict(real=aid(re),imag=aid(im),radial=aid(r))
        self.n=len(r)-1

    @lru_cache(maxsize=16384)
    def four(self,kind,r,der,a,b,delta=False):
        re,im=self.re[kind,r],self.im[kind,r]
        if delta:re,im=self.re[kind,r+1]-re,self.im[kind,r+1]-im
        z=[interval(0 if der else q) for q in re[0]]
        for k in range(1,len(re)):
            c,s=wave(a,b,k)
            if der:c,s=-s,c
            n=2*k**der
            for j in range(3):
                z[j]+=c*(n*re[k,j])-s*(n*im[k,j])
        return vec(*z)

    @lru_cache(maxsize=4096)
    def ring(self,r,a,b):
        P,U,B=[self.four(j,r,0,a,b) for j in range(3)]
        Pp,Up,Bp=[self.four(j,r,1,a,b) for j in range(3)]
        speed=sqnorm(U).sqrt()
        V=scalar(interval(1)/speed,U)
        Vp=scalar(interval(1)/speed,Up-scalar(dot(V,Up),V))
        t=dot(V,B);A=B-scalar(t,V);Ap=Bp-scalar(dot(Vp,B)+dot(V,Bp),V)-scalar(t,Vp)
        return [[P,V,A],[Pp,Vp,Ap]]

    @lru_cache(maxsize=4096)
    def controls(self,r,a,b):
        left,right=self.ring(r,a,b),self.ring(r+1,a,b)
        h=self.steps[r];nets=[];dnet=None
        for deriv,(L,R) in enumerate(zip(left,right,strict=True)):
            P,V,A=L;Q1,U,B=R
            nets.append([P,P+scalar(h/5,V),P+scalar(2*h/5,V)+scalar(h*h/20,A),
                         Q1-scalar(2*h/5,U)+scalar(h*h/20,B),Q1-scalar(h/5,U),Q1])
            if not deriv:
                dP=self.four(0,r,0,a,b,True)
                dnet=[V,V+scalar(h/4,A),scalar(5/h,dP)-scalar(2,V+U)+scalar(h/4,B-A),U-scalar(h/4,B),U]
        return nets[0],dnet,nets[1]

    def bounds(self,r,a,b,lo,hi,extension):
        P,T,C=[enclosing_controls(x,lo,hi) for x in self.controls(r,a,b)]
        W=cross(T,C);k=Q(8,5);ht=-P[2]
        det=W[2]+k*dot(P[:2],W[:2]);angle=P[0]*C[1]-P[1]*C[0]
        out=dict(low_height=ht-Q(15,100),high_height=Q(345,1000)-ht,
                 radial_determinant=det,angular_determinant=angle)
        if extension:
            u=k*(ht-Q(14,100))
            # exp(u)>=1+u on the real line. Positive squaring is used only
            # after the sign of 1+u has itself been certified.
            out['exponential_linear_minorant']=1+u
            out['squared_radius_gap']=sqnorm(P[:2])*(1+u).sq()-Q(127,100)**2
        if r==0 and lo<=0<=hi:
            co,si=wave(a,b,1);out['winding_half_plane']=co*P[0]+si*P[1]
        return out


def certify(record,width,job):
    cone=Cone(record);n=int(job['azimuth_cells']);rad=int(job['radial_subdivisions'])
    budget=int(job['max_boxes']);depth=int(job['max_splits'])
    counts=dict(visited=0,passed=0,undecided=0,unvisited=0);detail=[];mins={}
    # For model X(t) using boundary knot a and denominator fl(b-a), the
    # ideal parameter at the physical right knot is the following exact ratio.
    # Include 1 as well, so the rounded interval owns both endpoint germs.
    queue=[]
    for r in range(cone.n):
        last=max(Q(1),(cone.rho[r+1]-cone.rho[r])/cone.steps[r])
        spans=[(last*Q(i,rad),last*Q(i+1,rad),False) for i in range(rad)]
        if not r:spans.append((-Q(width)/cone.steps[0],Q(0),True))
        for i in range(n):
            for lo,hi,ex in spans:queue.append((r,Q(i,n),Q(i+1,n),lo,hi,ex,0))
    while queue and counts['visited']<budget:
        r,a,b,lo,hi,ex,level=queue.pop();counts['visited']+=1
        try:
            B=cone.bounds(r,a,b,lo,hi,ex)
            good=all(x.lo>0 for x in B.values())
        except ArithmeticError as err:
            good=False;B={};message=str(err)
        if good:
            counts['passed']+=1
            for key,x in B.items():mins[key]=min(x.lo,mins.get(key,x.lo))
        elif level==depth:
            counts['undecided']+=1
            if len(detail)<32:
                detail.append(dict(r=r,angle=list(map(str,(a,b))),radial=list(map(str,(lo,hi))),extension=ex,
                    intervals={k:list(map(str,(v.lo,v.hi))) for k,v in B.items()},arithmetic=None if B else message))
        else:
            # The troublesome Fourier angle uncertainty is independent of the
            # radial subinterval. Alternate refinement after the two first angle cuts.
            if level%3!=2:
                m=(a+b)/2;queue.extend([(r,a,m,lo,hi,ex,level+1),(r,m,b,lo,hi,ex,level+1)])
            else:
                m=(lo+hi)/2;queue.extend([(r,a,b,lo,m,ex,level+1),(r,a,b,m,hi,ex,level+1)])
    counts['unvisited']=len(queue)
    return dict(identity=cone.identity,continuation=str(width),counts=counts,remaining_examples=detail,
        positive_bounds={k:str(v) for k,v in mins.items()},complete_finite_projection=not(counts['undecided'] or counts['unvisited']),
        physical_normal_balls_certified=False,continuous_whole_qualification=False)

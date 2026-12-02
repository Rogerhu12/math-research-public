"""Separate the two endpoint compact images by locating their analytic cylindrical pieces."""
import argparse
import hashlib
from fractions import Fraction as F
from math import factorial
from bisect import bisect_right
import numpy as np
from mpmath import iv
from two_primary_cuffs import Family,PAR
from two_primary_bounds import I,pack,dyad,meridian,ab
from finite_window_tube_interval import dot,cross

class ExactSpline:
    def __init__(self,t,c):
        self.t=[F(float(x)) for x in t]
        self.data=[]
        k=5
        knots=self.t;co=[[a if isinstance(a,F) else F(float(a)) for a in row] for row in c]
        for l in range(3):
            self.data.append((knots,co,k))
            if l<2:
                co=[[(b-a)*k/(knots[i+k+1]-knots[i+1]) for a,b in zip(x,y)] for i,(x,y) in enumerate(zip(co,co[1:]))]
                knots=knots[1:-1];k-=1
    def eval(self,y,d):
        t,c,k=self.data[d];i=min(len(c)-1,bisect_right(t,y)-1)
        cp=[list(row) for row in c[i-k:i+1]]
        for j in range(1,k+1):
            for h in range(k,j-1,-1):
                a=(y-t[i-k+h])/(t[i+h+1-j]-t[i-k+h])
                cp[h]=[(1-a)*x+a*z for x,z in zip(cp[h-1],cp[h])]
        return cp[-1]

def ik(x):
    return iv.mpf(x.numerator)/x.denominator

def point_tangent(y,parameters):
    v=ik(y);pi=iv.pi;B,B2,d,k=parameters
    left=y<=F(1,2)
    arg=2*pi*v if left else pi*(2*v-1)
    s,c=iv.sin(arg),iv.cos(arg)
    phi=pi*v**2*(3-2*v);dp=6*pi*v*(1-v);dd=6*pi*(1-2*v)
    fac=iv.mpf(1);log=iv.mpf(0)
    if left:
        fac=iv.exp(s*s*(B+B2*c*c));log=4*pi*s*c*(B+B2*c*c-B2*s*s)
    else:
        phi+=s**3*(d+k*c+c*c)
        dp+=2*pi*s*s*(3*c*(d+k*c+c*c)-s*s*(k+2*c))
        dd+=(2*pi)**2*(d*(6*s*c*c-3*s**3)+k*(6*s*c**3-10*s**3*c)+6*s*c**4-17*s**3*c*c+2*s**5)
    hyp=iv.sqrt(dp*dp+iv.mpf(1)/4)
    ell=(iv.mpf(3)/5+hyp/10)*fac;ep=dp*dd*fac/(10*hyp)+ell*log
    sp,cp=iv.sin(phi),iv.cos(phi)
    return [pack([v])[0] for v in (ell*sp,ell*cp,ep*sp+ell*dp*cp,ep*cp-ell*dp*sp)]

def tight_radii(ph,n,parameters):
    R=dyad(F(17,100));pref=[R]
    h=dyad(F(1,n));sq=dyad(F(1,4*n*n))
    for i in range(n):
        derivative=point_tangent(F(2*i+1,2*n),parameters)[0]
        slope=ph[4][i,0]
        center=(float(slope.a)+float(slope.b))*.5
        err=ab(slope-I(center))*sq
        R=R+h*derivative+I(-err.b,err.b)
        pref.append(R)
    return pref

def cuff_disk(R,amp,sg,n):
    # R is already a directed radius interval, possibly containing an integral.
    rr=iv.mpf([float(R.a.min()),float(R.b.max())])
    amp=[ik(a) for a in amp]
    lam=[(m-ik(F(1,m)))*v/rr for v,m in zip(amp,(3,12))]
    total=iv.mpf(0);ops=2*iv.pi/(3*n)
    for k in range(n):
        v=ops*iv.mpf([k,k+1]);f=sum(l*iv.sin(m*v) for l,m in zip(lam,(3,12)))
        err=-f**3/6+f**5/120-f**7/5040
        rem=abs(f)**9/factorial(9);B=sg*(err+iv.mpf([-1,1])*rem)
        A=-2*iv.sin(f/2)**2
        re=-iv.sin(v)*A-iv.cos(v)*B;im=iv.cos(v)*A-iv.sin(v)*B
        total+=rr*(-re/2+iv.sqrt(3)*im/6)*ops
    return pack([total])[0]

def cutoff(y,w,side):
    q=(y if not side else 1-y)/w
    if q>=1:return (F(0),)*3
    p=(1-q)**3*(1+3*q+6*q*q)
    p1=-(1 if not side else -1)*30*q*q*(1-q)**2/w
    p2=-60*q*(1-q)*(1-2*q)/(w*w)
    return p,p1,p2

def angular_combinations(table,modes,axis=0):
    desc=[(0,j,0) for j in range(3)]+[(3*m,j,p) for m in range(1,modes+1) for j in range(3) for p in (0,1)]
    def rot(v):return [-v[1],v[0],F(0)]
    out=[]
    for cc in table:
        x=[[F(0)]*3 for _ in range(3)]
        for v,(m,j,p) in zip(cc,desc):
            v=F(float(v))*(-1)**(axis*(m//3));x[0][j]+=(not p)*v
            x[1][j]+=p*m*v;x[2][j]-=(not p)*m*m*v
        j0,j1,jj=rot(x[0]),rot(x[1]),rot(rot(x[0]))
        out.append(x[0]+[a+b for a,b in zip(x[1],j0)]+[a+2*b+c for a,b,c in zip(x[2],j1,jj)])
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--start',required=True)
    p.add_argument('--radial',type=int,default=8192);p.add_argument('--cuff',type=int,default=2048)
    a=p.parse_args();f=Family();sp=f.sp;data=np.load(a.start)
    rawhash=hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest();fin=data['coeff']
    sha=hashlib.sha256(fin.astype('<f8').tobytes()).hexdigest()
    p0=ExactSpline(sp.t,sp.c);span=int(data['spans']);modes=int(data['modes'])
    kk=np.r_[np.zeros(6),np.arange(1,span)/span,np.ones(6)]
    c1=np.pad(fin[-1],((3,3),(0,0)))
    # Exact float->rational angular combination may yield non-binary rationals.
    # All sums are dyadic, so retain Fraction inputs in ExactSpline.
    pc=ExactSpline(kk,angular_combinations(c1,modes))
    knots=sorted(set(p0.t+pc.t+[F(7,20),F(7,10)]))
    ph=meridian(a.radial)
    parameters=[ik(F(float(x))) for x in PAR]
    prefix=tight_radii(ph,a.radial,parameters)
    radii=[prefix[0],prefix[-1]]
    for t in (0,1):
        pending=list(zip(knots,knots[1:]));all_found=[]
        for axis in (0,1):
            sg=1-2*t;terms=[]
            signs=(sg*(-1)**axis,sg)
            pc=ExactSpline(kk,angular_combinations(c1,modes,axis))
            for ci,R in zip((0,-1),radii):
                A=[F(float(a)) for a in sp.c[ci,[0,3]]];B=[F(float(a)) for a in sp.c[ci,[1,4]]]
                pos=cuff_disk(R,[A[0]*(-1)**axis,A[1]],sg,a.cuff)
                # Derivative discrepancy is purely azimuthal on the material reflection axis.
                du=dyad(-sum(ss*(aa+m*bb) for ss,aa,bb,m in zip(signs,A,B,(3,12))))
                # True R*(1+f') uses R*lambda_m=(m-1/m)A exactly.
                duu=dyad(sum(ss*(2*aa+2*m*bb) for ss,aa,bb,m in zip(signs,A,B,(3,12))))
                terms.append((pos,du,duu))
            found=[];failed=[]
            for start,end in pending:
                margins=[]
                for q in (F(1,2),F(1,4),F(3,4),F(1,8),F(7,8)):
                    y=start+(end-start)*q;i=min(a.radial-1,int(y*a.radial))
                    rr=prefix[i]+dyad(y-F(i,a.radial))*ph[2][i,0]
                    dr,dz,drr,dzz=point_tangent(y,parameters)
                    c=[p0.eval(y,j) for j in range(3)]
                    def radial(k):return signs[0]*c[k][0]+signs[1]*c[k][3]
                    def height(k):return signs[0]*c[k][2]+signs[1]*c[k][5]
                    def theta(k):return signs[0]*(c[k][0]+3*c[k][1])+signs[1]*(c[k][3]+12*c[k][4])
                    zero=I(0.)
                    xy=[dr+dyad(radial(1)),zero,dz+dyad(height(1))]
                    xu=[zero,rr+dyad(theta(0)),zero]
                    xyy=[drr+dyad(radial(2)),zero,dzz+dyad(height(2))]
                    xyu=[zero,dr+dyad(theta(1)),zero]
                    xuu=[-rr-dyad(sum(ss*((m*m+1)*c[0][j]+2*m*c[0][j+1]) for ss,m,j in zip(signs,(3,12),(0,3)))),zero,
                          dyad(-signs[0]*9*c[0][2]-signs[1]*144*c[0][5])]
                    for side,(width,(pos,du,duu)) in enumerate(zip((F(7,20),F(3,10)),terms)):
                        h,h1,h2=map(dyad,cutoff(y,width,side))
                        xy[0]=xy[0]+h1*pos;xu[1]=xu[1]+h*du;xyy[0]=xyy[0]+h2*pos
                        xyu[1]=xyu[1]+h1*du;xuu[0]=xuu[0]+h*duu
                    if t:
                        jets=[pc.eval(y,j) for j in (0,1,2)]
                        for target,d,j in ((xy,1,0),(xu,0,3),(xyy,2,0),(xyu,1,3),(xuu,0,6)):
                            for k in range(3):target[k]=target[k]+dyad(jets[d][j+k])
                    cr=cross(xy,xu);det=dot(cr,xyy)*dot(cr,xuu)-dot(cr,xyu).sq()
                    margin=max(float(det.a.min()),-float(det.b.max()))
                    if margin>0:margins.append(margin);break
                if not margins:failed.append((start,end))
                else:found.append(max(margins))
            all_found+=found
            print('physical endpoint nondevelopability',t,axis,rawhash,sha,'analytic cells',len(knots)-1,
                  'cumulative nonzero witnesses',len(all_found),'minimum signed separation',min(all_found),'unresolved',[(float(a),float(b)) for a,b in failed],flush=True)
            pending=failed
            if not pending:break
        assert not pending
if __name__=='__main__':main()

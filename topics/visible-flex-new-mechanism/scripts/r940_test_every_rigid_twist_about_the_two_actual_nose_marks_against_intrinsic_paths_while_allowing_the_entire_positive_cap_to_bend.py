"""Necessary bounds for all nonrigid positive caps on the stored two-point terminal configuration."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles as original


def I(v):
    v=F(v);return arb(v.numerator)/v.denominator


def norm(v):
    # A difference of the same true point has components straddling zero. Its norm is real.
    # Independent interval multiplication can give a negative lower bound for its square.
    q=sum(abs(x).upper()**2 for x in v)
    lo_sq=sum(max(arb(0),abs(x).lower())**2 for x in v)
    if not q.is_finite() or q<0:raise ArithmeticError(('nonfinite norm square',v))
    return max(arb(0),lo_sq.lower()).sqrt().union(q.upper().sqrt())
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def mul(t,a):return [t*x for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def hi(x):return math.nextafter(float(x.upper()),math.inf)
def lo(x):return math.nextafter(float(x.lower()),-math.inf)
def middle(a):return np.array([float(x.mid()) for x in a])


class Body:
    def __init__(self):
        self.n=n=52*12;pi=arb.pi();self.eta=I(F.from_float(.024))
        self.A,self.B,self.G,self.L=original.turn(pi/2,n,12)
        A,B,_,self.Lf=original.turn(pi/2-(arb(1)/128).atan(),n,12)
        q=arb(1)/128;co=1/(1+q*q).sqrt();self.flare=[co*(x-q*y) for x,y in zip(A,B)]
        dy=co*(q*A[-1]+B[-1]);self.rn=I(F.from_float(1.025));self.ro=I(F.from_float(1.035))
        self.rf=I(F.from_float(1.019));self.R=I(F.from_float(2.085));self.a=self.rn*self.B[-1]
        self.r1=self.a+self.rf*self.flare[-1];self.r0=self.r1*(arb(1)/4).exp()
        # The already defined critical collar has 0 <= -f' <= 1/128 on its whole radial length.
        self.ht=arb(0).union((self.r0-self.r1)/128);self.zf=self.ht+self.rf*dy
        self.lv=I(F.from_float(1.225));self.lh=I(F.from_float(.7));self.X=self.R*self.B[-1]
        self.H=self.zf+self.lv+self.R*self.A[-1];self.yaw=I(F.from_float(2.38));self.drop=I(F.from_float(.96))
    def point(self,i,j,N):
        a=2*arb.pi()*j/N;r=self.a-self.rn*self.B[i]
        return [self.X+self.lh+self.rn*self.A[i],r*a.sin(),self.H-r*a.cos()]
    def normal(self,i,j,N):
        a=2*arb.pi()*j/N;g=self.G[i]
        return [g.sin(),g.cos()*a.sin(),-g.cos()*a.cos()]
    def rotate(self,x):
        c=self.yaw.cos();s=self.yaw.sin()
        return [c*x[0]+s*x[1],-s*x[0]+c*x[1],x[2]]
    def target(self,p):
        y=self.rotate(p);y[2]-=self.drop;return y
    def source(self,j,N):
        a=2*arb.pi()*j/N
        return [self.r0*a.cos(),self.r0*a.sin(),arb(0)]


def cap_bounds(path):
    p=next(path.rglob('cap-pose-complete-rational-meridian-9669-10000.json'))
    rows=json.loads(p.read_text())
    # Values are binary64 numbers independently rounded toward +infinity by the preceding Arb verifier.
    return {F(row[0]):(I(F.from_float(row[3])),I(F.from_float(row[4]))) for row in rows}|{F(1):(arb(0),arb(0))}


def graph(o,N,shells):
    pi=arb.pi();du=2*pi/N;d=[];ra=[];hb=[];which={}
    newrad=lambda p:ra.append(p)
    newrad(o.r0)
    def attach(L,p,kind):
        d.append(L);ra.append(p);hb.append(kind)
    for j in range(1,13):
        p=o.r0-(o.r0-o.r1)*j/12
        attach((o.r0-o.r1)*(1+arb(1)/128**2).sqrt()/12,p,None)
    for i in range(12,o.n+1,12):attach(o.rf*o.Lf*12/o.n,o.r1-o.rf*o.flare[i],None)
    for j in range(6):attach(o.lv/6,o.a,None)
    e=F.from_float(.024)
    def rate(t):
        z=min(F(1),min(t,1-t)/e);return I(z*z*(3-2*z))/o.R
    for end in range(12,o.n+1,12):
        a=F(end-12,o.n);b=F(end,o.n)
        k=rate(a).union(rate(b))
        if a<=e<=b or a<=1-e<=b:k=k.union(1/o.R)
        attach(o.R*o.L*12/o.n,o.a,k)
    for j in range(4):attach(o.lh/4,o.a,None)
    which[0]=len(ra)-1
    for i in range(12,o.n+1,12):
        attach(o.rn*o.L*12/o.n,o.a-o.rn*o.B[i],None);which[i]=len(ra)-1
    weights={};units=2**22
    def upper_units(v):
        n=math.ceil(hi(v)*units)
        if not I(F(n,units))>=v.upper():raise ArithmeticError('edge rounding')
        return n
    def add(a,b,c):
        if a==b:return
        key=(min(a,b),max(a,b));weights[key]=min(weights.get(key,2**60),c)
    for i,p in enumerate(ra):
        w=upper_units(max(arb(0),p.upper())*du)
        for j in range(N):add(i*N+j,i*N+(j+1)%N,w)
    # All angular nodes at the collapsed pole are one physical position. Connect by zero.
    for j in range(1,N):add((len(ra)-1)*N,(len(ra)-1)*N+j,0)
    jumps=[-4,-2,-1,0,1,2,4]
    ang={(j,k):((I(j).union(I(j+k)))*du).cos() for j in range(N) for k in jumps}
    for i,(length,cap) in enumerate(zip(d,hb)):
        p=max(ra[i].upper(),ra[i+1].upper())
        fixed={j:upper_units((length*length+(abs(j)*du*p)**2).sqrt()) for j in jumps} if cap is None else None
        for j in range(N):
            for k in jumps:
                if cap is None:w=fixed[k]
                else:
                    h=(1-o.a*cap*ang[j,k]).upper()
                    w=upper_units(((length*h)**2+(abs(k)*du*p)**2).sqrt())
                add(i*N+j,(i+1)*N+(j+k)%N,w)
    cols=list(weights);v=list(weights.values());i,j=np.array(cols).T
    T=coo_matrix((np.r_[v,v],(np.r_[i,j],np.r_[j,i])),shape=(len(ra)*N,len(ra)*N)).tocsr()
    U,pred=dijkstra(T,indices=shells,return_predecessors=True)
    U=U.astype('int64')
    for row,source in enumerate(shells):
        if U[row,source]!=0:raise ArithmeticError('invalid source')
        jj=np.flatnonzero(pred[row]>=0);ii=pred[row,jj]
        w=np.array([weights[(min(x,y),max(x,y))] for x,y in zip(ii,jj)],dtype='int64')
        if not np.array_equal(U[row,ii]+w,U[row,jj]):raise ArithmeticError('invalid integer predecessor path')
    return U,which,units,pred


def main(root,out):
    out.mkdir(exist_ok=True,parents=True);ctx.prec=144;o=Body();N=72;rad=I(F('0.9669'))
    cache=np.load(next(root.rglob('actual-true-path-integer-predecessors-and-upper-weights.npz')))
    src=cache['source'];U=cache['U'];units=int(cache['units'])
    nbase=U.shape[1]//N-1-o.n//12
    if nbase!=12+o.n//12+6+o.n//12+4 or units!=2**22 or len(src)!=36:raise ValueError('wrong path fields')
    levels={i:nbase+i//12 for i in range(0,o.n+1,12)};E=cap_bounds(root)
    im=[34*12,45*12];P=[o.point(im[0],72,144),o.point(im[1],123,144)]
    T=[o.target(p) for p in P];dir=minus(T[1],T[0]);d=norm(minus(P[1],P[0]));axis=mul(1/norm(dir),dir)
    e1=E[F(34,52)][1];e2=E[F(45,52)][1];slope=(e1+e2)/d;vad=2*min(arb(1),(slope/2).upper()).asin()
    # Select a worst row numerically, then prove that row on its entire beta interval by outward arithmetic.
    gc=[];kn=sorted(levels)[::2];bear=list(range(0,N,2))
    for i in kn:
        for j in bear:
            p=o.point(i,j,N);J=o.rotate(o.normal(i,j,N));c=minus(o.target(p),T[0])
            z=mul(dot(axis,c),axis);v=minus(c,z);y=cross(axis,v)
            k=mul(dot(axis,J),axis);n=minus(J,k);m=cross(axis,n)
            angle,ep=E[F(i,o.n)]
            e=(ep+min(e1+slope*norm(minus(p,P[0])),e2+slope*norm(minus(p,P[1])))).upper()
            gc.append((i,j,plus(T[0],z),v,y,k,n,m,e,(vad+angle).upper()))
    A=np.array([middle(p[2]) for p in gc]);B=np.array([middle(p[3]) for p in gc]);C=np.array([middle(p[4]) for p in gc])
    G=np.array([middle(p[5]) for p in gc]);H=np.array([middle(p[6]) for p in gc]);I0=np.array([middle(p[7]) for p in gc])
    P0=[o.source(int(j),N) for j in src];S=np.array([middle(v) for v in P0])
    err=np.array([float(p[8].mid()) for p in gc]);angle=np.array([float(p[9].mid()) for p in gc])
    upper=U[:,[levels[i]*N+j for i,j,*rest in gc]]/units;rr=float(rad.mid())
    if not I(F(int(U[:,[levels[i]*N+j for i,j,*rest in gc]].min()),units))>arb.pi()*rad:raise ArithmeticError('complete endpoint turn losses need two long enough halves')
    for name,val in [('pose positions',A),('cos XYZ',B),('sin XYZ',C),('axes',G),('cos normals',H),('sin normals',I0),('point errors',err),('angles',angle),('path uppers',upper)]:
        if not np.isfinite(val).all():raise ArithmeticError((name,np.argwhere(~np.isfinite(val))[:12].tolist()))
    def score(a):
        c=np.cos(a);s=np.sin(a);V=A+c*B+s*C;N0=G+c*H+s*I0
        dif=V[None,:,:]-S[:,None,:];d=np.linalg.norm(dif,axis=2);w=dif/np.maximum(d[:,:,None],1e-20)
        z=np.arcsin(np.minimum(1.,abs(w[:,:,2])));v=np.arcsin(np.minimum(1.,abs(np.sum(w*N0,axis=2))))
        v=np.maximum(0.,v-angle);return d-err+rr*(z-np.sin(z)+v-np.sin(v))-upper
    def absolute_lower(q):
        if not (q.lower()>0 or q.upper()<0):return arb(0)
        return min(arb(1),abs(q).lower())
    def verified(c,s,row,k):
        i,j,A,B,C,G,H,Jsin,err,ang=gc[k]
        delta=minus(plus(A,plus(mul(c,B),mul(s,C))),P0[row]);N0=plus(G,plus(mul(c,H),mul(s,Jsin)))
        # Freeze a unit-or-shorter direction chosen from the midpoint and certify its norm.
        vv=middle(delta);vv/=max(np.linalg.norm(vv),1.e-60);w=[I(F.from_float(float(z))) for z in vv]
        length=norm(w)
        if length.upper()>1:w=mul(1/length.upper(),w)
        z=absolute_lower(w[2]).asin();v=max(arb(0),(absolute_lower(dot(w,N0)).asin()-ang).lower())
        return (dot(w,delta)-err+rad*(z-z.sin()+v-v.sin())-I(F(int(U[row,levels[i]*N+j]),units))).lower()
    n=256;ans=[];passed=[];best=(-1e20,None);safe=(1e20,None)
    for i in range(n):
        a=2*np.pi*(i+.5)/n;f=score(a)
        if not np.isfinite(f).all():raise ArithmeticError(('invalid finite selector',i))
        val=f.max()
        if val>best[0]:best=(val,a)
        if val<safe[0]:safe=(val,a)
        g=2*arb.pi()*I(F(i,n)).union(I(F(i+1,n)));ci=g.cos();si=g.sin()
        order=np.argpartition(f.ravel(),-4)[-4:];found=None
        for z in order[np.argsort(f.ravel()[order])[::-1]]:
            j,k=np.unravel_index(z,f.shape);v=verified(ci,si,int(j),int(k))
            if v>0:found=dict(source=int(src[j]),nose=[gc[k][0],gc[k][1]],strict_gap=lo(v));break
        if found is None:passed.append(i)
        ans.append(found)
    row=dict(angles=n,excluded=n-len(passed),remaining=passed,nose_sites=len(gc),base_sources=len(src),units=units,
             larger_raw_value=list(best),smallest_raw_value=list(safe),normal_uncertainty=hi(vad),
             endpoint_slack=[hi(e1),hi(e2)],two_mark_distance_lower=lo(d),witnesses=ans)
    (out/'all-cap-twists-with-two-free-nose-marks-and-initial-material-paths.json').write_text(json.dumps(row,indent=1)+'\n')
    print('FULL_TRUE_CAP_WINDOW',json.dumps({k:v for k,v in row.items() if k not in ['witnesses','remaining']}),flush=True)
    print('REMAINING_TWIST_INTERVALS',json.dumps(passed),flush=True)


if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))

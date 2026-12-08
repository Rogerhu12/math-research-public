"""Directed endpoint geometry of the actual corrected torus, with exact dyadic
coefficient data, all initial image points, and true Bishop material frames."""
import bisect,json,math,pathlib
from fractions import Fraction
from flint import arb,ctx
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import r940_cover_all_remote_normal_chords_of_the_regular_unwinding_axis_in_time_and_both_material_parameters as proof
import r940_continue_the_eleventh_regular_torus_with_two_moving_normal_ball_rows_and_interior_time_extrema as mov
prev=mov.prev
A=arb;pi=A.pi();ball=A('0 +/- 1');Q=10**10;CART=10**6
def bx(l,h,q=1):return (A(int(l)+int(h))+A(int(h)-int(l))*ball)/(2*q)
def r(x):
    a,b=float(x).as_integer_ratio();return A(a)/b
def length(x):return sum(t*t for t in x).sqrt()
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def normalized(x):
    n=length(x);assert n>0
    return [t/n for t in x]
def show(x):return proof.endpoints(x,Q)
def transform(x,rev,k,vec):
    x=list(x)
    if rev:
        x=[x[1],x[0],x[2]]
        if vec:x=[-a for a in x]
    for _ in range(k):x=[-x[1],x[0],-x[2]]
    return x
def section(prefix,low,high):
    l=prefix[:,0];u=prefix[:,1]
    lo=max(0,bisect.bisect_left(u,low)-1)
    hi=min(len(l)-1,bisect.bisect_right(l,high))
    if not 0<=lo<hi<=len(l)-1:raise ArithmeticError((low,high,lo,hi))
    return lo,hi

class Boundary:
    def __init__(self,h,n):
        self.h=h;self.n=n
        tr,ar,self.iturn=proof.initial(n)
        self.arc=np.vstack((np.zeros((1,2),dtype=np.int64),ar.cumsum(0)))
        self.L=bx(*self.arc[-1],proof.DX)*8
        xl,xu,tl,tu,_,__,___=proof.bounds(h,n,n)
        self.xl,self.xu,self.tl,self.tu=xl,xu,tl,tu
        step=pi/(4*n);ct=[];da=[];a=3*(1-h)/10;c=4*(A(3)/10).sqrt()*(1-h);b=-99*h/200
        for z in tr:
            sn,cn,s2,c2,s3,c3,s6,c6=z
            wx=-sn-3*a*s3;wy=cn-3*a*c3;wz=c*c2+b*c6
            dx=-cn-9*a*c3;dy=-sn+9*a*s3
            n2=wx**2+wy**2
            al=-wz*(wx*dy-wy*dx)/(n2*(n2+wz**2).sqrt())
            da.append(proof.endpoints(al*step,Q))
            ct.append(proof.endpoints(proof.wave(z,h)[1],proof.Q))
        da=np.asarray(da,dtype=np.int64)
        p=np.vstack((np.zeros((1,2),dtype=np.int64),da.cumsum(0)))
        self.frame_origin=pi/2-bx(*p[-1],Q)
        self.al=p[:-1,0]+np.minimum(0,da[:,0])
        self.au=p[:-1,1]+np.maximum(0,da[:,1])
        self.oturn=np.vstack((np.zeros((1,2),dtype=np.int64),np.cumsum(ct,axis=0)))
        self.centers=[self.point(A(i)/10,pi*j/2) for i,j in enumerate((0,2,1,3,2,0,2,1,3,2))]
    def point(self,sfrac,angle):
        sl,su=proof.endpoints(sfrac,Q);boxes=[]
        for o in range(8*sl//Q,8*su//Q+1):
            k=(o%8)//2;rev=o%2==1
            v=max(0,8*sl-o*Q);w=min(Q,8*su-o*Q)
            if rev:v,w=Q-w,Q-v
            i,j=section(self.arc,v*int(self.arc[-1,0])//Q,-(-w*int(self.arc[-1,1])//Q))
            lo=int(self.iturn[i,0])*int(self.oturn[-1,0])//int(self.iturn[-1,1])
            hi=-(-int(self.iturn[j,1])*int(self.oturn[-1,1])//int(self.iturn[-1,0]))
            ia,ib=section(self.oturn,lo,hi)
            xyz=transform([bx(l,h,proof.POS) for l,h in zip(self.xl[i:j].min(0),self.xu[i:j].max(0))],rev,k,False)
            T=transform([bx(l,h,proof.Q) for l,h in zip(self.tl[i:j].min(0),self.tu[i:j].max(0))],rev,k,True)
            af=self.frame_origin+(-1)**k*bx(self.al[ia:ib].min(),self.au[ia:ib].max(),Q)
            e=normalized([-T[1],T[0],A(0)]);f=cross(T,e)
            cs=(af+angle).cos();sn=(af+angle).sin()
            boxes.append([x+cs*y+sn*z for x,y,z in zip(xyz,e,f)])
        return [bx(min(t[0] for t in vals),max(t[1] for t in vals),Q)
                for vals in ([proof.endpoints(q[i],Q) for q in boxes] for i in range(3))]
    def linear(self,x,c):
        p=[q/4 for q in x]+[(-sum((a-b)**2 for a,b in zip(x,y))/(2*(A(21)/10)**2)).exp() for y in self.centers]
        return [x[j]+sum(p[i]*c[i*3+j] for i in range(13)) for j in range(3)]
    def marked(self,f,angle,c):
        ss=A(f.numerator)/f.denominator;u=A(angle)
        B=[(2*pi*m*ss+n*u).sin() if phase else (2*pi*m*ss+n*u).cos() for m,n,phase in prev.MODES]
        n=len(B)
        a=ss+sum(x*y for x,y in zip(B,c[39:39+n]))/self.L
        b=u+sum(x*y for x,y in zip(B,c[39+n:]))
        return self.linear(self.point(a,b),c)
def true_coeff(v,model,end):
    d=model.block
    return [(r(v[i])+(r(v[d+i]) if end else 0))*r(model.sc[i]) for i in range(d)]
def full_initial_diameter(model,c,n=400,m=96):
    # Cover the true radius-one circle at every initial t. Nearest t costs
    # (1+max kappa)*|Gamma'| pi/n in Hausdorff distance, with arbitrary frame.
    # Diameter of all integer representatives is tested in every integer cone.
    S=A(20)/7;a=A(3)/10;pts=[];err=0
    co=[(2*pi*j/m).cos() for j in range(m)];si=[(2*pi*j/m).sin() for j in range(m)]
    for i in range(n):
        t=2*pi*i/n;sn=t.sin();cs=t.cos();t3=3*t
        P=[S*(cs+a*t3.cos()),S*(sn-a*t3.sin()),2*S*a.sqrt()*(2*t).sin()]
        T=normalized([-sn-3*a*t3.sin(),cs-3*a*t3.cos(),4*a.sqrt()*(2*t).cos()])
        axis=min(range(3),key=lambda j:abs(float(T[j].mid())))
        e=normalized(cross(T,[A(int(i==axis)) for i in range(3)]));f=cross(T,e)
        for v,w in zip(co,si):
            y=model.linear([x+v*b+w*d for x,b,d in zip(P,e,f)],c)
            box=[proof.endpoints(q,CART) for q in y];pt=[(l+h)//2 for l,h in box];pts.append(pt)
            err=max(err,math.isqrt(sum(max(p-l,h-p)**2 for p,(l,h) in zip(pt,box)))+1)
    pts=np.asarray(pts,dtype=np.int64);M=12;bound=Fraction()
    for k in range(3):
        dirs=[]
        for i in range(-M,M+1):
            for j in range(-M,M+1):
                d=[i,j];d.insert(k,M);dirs.append(d)
        for partial in np.array_split(np.asarray(dirs,dtype=np.int64),12):
            span=np.ptp(pts@partial.T,axis=0)
            for dist,d in zip(span,partial):
                bound=max(bound,Fraction(int(dist)**2,int(d@d)))
    # Unit direction covered by normalized cube-net direction with
    # sin(angle)<=sqrt(2)/(2M); cube-net ratio is strictly positive.
    center_diam=(A(bound.numerator)/bound.denominator/(1-A(1)/(2*M*M))).sqrt()/CART
    lip=1+length(c[:9])+(-A(1)/2).exp()/(A(21)/10)*sum(length(c[3*i:3*i+3]) for i in range(3,13))
    spread=lip*((1+A(1)/2)*A(25)/3*pi/n+pi/m)+A(err)/CART
    return center_diam+2*spread,dict(directional_center_upper=show(center_diam),cover_error=show(spread),
                    ambient_lip_upper=show(lip),rounding_error_units=int(err),net=M,ns=n,nu=m)
def main():
    book=np.load(next(pathlib.Path('.').rglob('actual-torus-after-interior-time-and-normal-contact-exchange.npz')))
    v=book['final'];P=pa.bsh.prep(384,12288);ns,nu=256,80
    oo=[pa.RegularOracle(P,h,-.495*h,6) for h in [0,.7]]
    mo=mov.PeriodicMovie(oo,ns,nu,P[3]);cc=[true_coeff(v,mo,False),true_coeff(v,mo,True)]
    c=mo.alpha(v,1)[:39].reshape(13,3);X=mo.M[1][0];phi,_=pa.physbasis(X,mo.anchors[1]);Y=X+phi@c
    verts=ConvexHull(Y).vertices;dd=squareform(pdist(Y[verts]));i,j=verts[np.unravel_index(np.argmax(dd),dd.shape)[0]],verts[np.unravel_index(np.argmax(dd),dd.shape)[1]]
    cuts=[(Fraction(int(x)//nu,ns),Fraction(int(x)%nu,nu)) for x in (i,j)]
    records=[]
    for n in (8192,32768):
        oo=[Boundary(A(0),n),Boundary(A(7)/10,n)]
        marks=[[o.marked(Fraction(a,8),0,c) for a in (1,5)] for o,c in zip(oo,cc)]
        chords=[length([a-b for a,b in zip(*m)]) for m in marks]
        D,detail=full_initial_diameter(oo[0],cc[0],n=320 if n==8192 else 576,m=72 if n==8192 else 112)
        terminal=[oo[1].linear(oo[1].point(A(s.numerator)/s.denominator,2*pi*u.numerator/u.denominator),cc[1]) for s,u in cuts]
        end=length([a-b for a,b in zip(*terminal)])
        # D is a certified upper for the actual initial diameter, so only its
        # upper endpoint may be subtracted to make a valid lower bound.
        du=A(show(D)[1])/Q
        macro=abs(chords[1]-chords[0])/2;de=(end-du)/2
        passed=bool(macro>3*du/10 and de>0)
        rec=dict(first_octant_cells=n,marked_chords=[show(z) for z in chords],macro=show(macro),
                 diameter_initial_upper=show(D)[1],terminal_chord=show(end),image_lower=show(de)[0],
                 threshold_margin=show(macro-3*du/10)[0],marks=[[[show(a) for a in pt] for pt in pair] for pair in marks],
                 terminal_material=[[[f.numerator,f.denominator] for f in su] for su in cuts],
                 diameter_cover=detail,passed=passed)
        records.append(rec);print('DIRECTED',json.dumps(rec,separators=(',',':')),flush=True)
        if passed:break
    with open('directed-two-macroscopic-displacements-on-the-actual-displaced-torus.json','w') as f:
        json.dump(dict(integer_unit=Q,source='actual-torus-after-interior-time-and-normal-contact-exchange.npz',records=records),f)
    if not records[-1]['passed']:print('UNRESOLVED at the declared maximum independent cover')
pa=mov.pa
if __name__=='__main__':main()

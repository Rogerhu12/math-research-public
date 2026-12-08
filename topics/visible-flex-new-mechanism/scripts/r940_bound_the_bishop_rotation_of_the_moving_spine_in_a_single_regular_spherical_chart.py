"""A single north-pole gauge on the true fundamental octant. All integrals,
clock inversion and frame evaluations stay outward-rounded on a full time slab.
The code only tightens enclosures of the original registered analytic motion."""
import bisect
import numpy as np
from flint import arb
import r940_enclose_the_actual_endpoint_bishop_frames_and_both_macroscopic_displacements_of_the_new_displaced_torus as mark
proof=mark.proof;A=arb;pi=A.pi();angle_q=10**11

def normalized_clock(steps,scale):
    seq=[[0,0]]
    for l,h in steps:seq.append([seq[-1][0]+int(l),seq[-1][1]+int(h)])
    out=[]
    for lo,hi in seq:
        right_lo=seq[-1][0]-lo;right_hi=seq[-1][1]-hi
        out.append([lo*scale//(lo+right_hi),-(-hi*scale//(hi+right_lo))])
    assert out[0]==[0,0] and out[-1]==[scale,scale]
    return np.asarray(out,dtype=np.int64)


def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add3(a,b):return [x+y for x,y in zip(a,b)]
def sqnorm(w):return sum(x**2 for x in w)

def wavejets(z,h):
    s,c,s2,c2,s3,c3,s6,c6=z
    a=3*(1-h)/10;b=-99*h/200;g=4*(A(3)/10).sqrt()*(1-h)
    w=[-s-3*a*s3,c-3*a*c3,g*c2+b*c6]
    v=[-c-9*a*c3,-s+9*a*s3,-2*g*s2-6*b*s6]
    a2=[s+27*a*s3,-c+27*a*c3,-4*g*c2-36*b*c6]
    a3=[c+81*a*c3,s-81*a*s3,8*g*s2+216*b*s6]
    wh=[9*s3/10,9*c3/10,-4*(A(3)/10).sqrt()*c2-99*c6/200]
    vh=[27*c3/10,-27*s3/10,8*(A(3)/10).sqrt()*s2+297*s6/100]
    return w,v,a2,a3,wh,vh

def sharp_speed(z,zm,h,dt):
    w,v,a,j,wh,vh=wavejets(z,h)
    u=mark.cross(w,v);n=sqnorm(u).sqrt();g=sqnorm(w);rate=n/g
    if not (n>0 and g>0):raise ArithmeticError('unresolved spherical velocity')
    ut=mark.cross(w,a);utt=add3(mark.cross(v,a),mark.cross(w,j))
    nt=dot(u,ut)/n;ntt=(sqnorm(ut)+dot(u,utt)-nt**2)/n
    gt=2*dot(w,v);gtt=2*(sqnorm(v)+dot(w,a))
    wt=(nt-rate*gt)/g;wtt=(ntt-2*wt*gt-rate*gtt)/g
    # Integral average over an exact angular cell is the midpoint value
    # plus (dt^2/24) times a convex average of the second angular derivative.
    rm=proof.wave(zm,h)[1]
    az=proof.endpoints(rm+(dt**2/24)*wtt,proof.Q)
    zz=proof.endpoints(rate,proof.Q)
    best=[max(zz[0],az[0]),min(zz[1],az[1])]
    assert best[0]<=best[1]
    # Derivative of fixed-endpoint cumulative integrals in the actual phase.
    uh=add3(mark.cross(wh,v),mark.cross(w,vh))
    wr=(dot(u,uh)/n-2*rate*dot(w,wh))/g
    return best,proof.endpoints(wr,proof.Q)


def cross_z(x,y):return x[0]*y[1]-x[1]*y[0]

def connection_rates(z,zm,h,dt):
    w,v,a,j,wh,vh=wavejets(z,h)
    q=sqnorm(w).sqrt();d=q*(q+w[2])
    if not d>0:raise ArithmeticError('unresolved north-chart denominator')
    j0=cross_z(w,v);j1=cross_z(w,a);j2=cross_z(v,a)+cross_z(w,j)
    fd=j0/d;qt=dot(w,v)/q;qtt=(sqnorm(v)+dot(w,a)-qt**2)/q
    dt1=2*q*qt+qt*w[2]+q*v[2]
    dt2=2*qt**2+2*q*qtt+qtt*w[2]+2*qt*v[2]+q*a[2]
    fd1=(j1-fd*dt1)/d;fd2=(j2-2*fd1*dt1-fd*dt2)/d
    wm,vm,*_=wavejets(zm,h);qm=sqnorm(wm).sqrt()
    fm=cross_z(wm,vm)/(qm*(qm+wm[2]))
    full=proof.endpoints(dt*(fm+(dt**2/24)*fd2),angle_q)
    raw=proof.endpoints(dt*fd,angle_q)
    final=[max(full[0],raw[0]),min(full[1],raw[1])]
    qh=dot(w,wh)/q;d1=2*q*qh+qh*w[2]+q*wh[2]
    dh=(cross_z(wh,v)+cross_z(w,vh)-fd*d1)/d
    return final,raw,proof.endpoints(dt*dh,angle_q)

def tight_sums(integrals,mid,derivative,delta,reverse):
    cum=lambda a:np.vstack((np.zeros((1,2),dtype=np.int64),np.asarray(a,dtype=np.int64).cumsum(0)))
    table=[cum(q[::-1])[::-1] if reverse else cum(q) for q in (integrals,mid,derivative)]
    out=[]
    for direct,center,rate in zip(*table):
        z=mark.bx(*center,angle_q)+delta*mark.bx(*rate,angle_q)
        lo,hi=proof.endpoints(z,angle_q)
        out.append([max(direct[0],lo),min(direct[1],hi)])
    return np.asarray(out,dtype=np.int64)

from functools import lru_cache
@lru_cache(None)
def midtrigs(n):
    dt=pi/(4*n)
    return [proof.trig((2*j+1)*dt/2) for j in range(n)]
@lru_cache(None)
def midpoint_rates(n):
    dt=pi/(4*n);z=proof.initial(n)[0];zm=midtrigs(n)
    return np.asarray([sharp_speed(a,b,A(0),dt)[0] for a,b in zip(z,zm)],dtype=np.int64)

def centered_normalized(whole,mid,deriv,h):
    q=angle_q
    cum=lambda a:np.vstack((np.zeros((1,2),dtype=np.int64),np.asarray(a,dtype=np.int64).cumsum(0)))
    natural=normalized_clock(whole,q);center=normalized_clock(mid,q)
    wit=cum(whole);wd=cum(deriv);delta=h-h.mid()
    lo=[];hi=[]
    for i,(a,d) in enumerate(zip(wit,wd)):
        # Subtraction of prefix *integer sums*, not interval subtraction,
        # gives the direct enclosure from the disjoint remaining cells.
        A0=mark.bx(*a,proof.Q);B0=mark.bx(*(wit[-1]-a),proof.Q)
        DA=mark.bx(*d,proof.Q);DB=mark.bx(*(wd[-1]-d),proof.Q)
        slope=(DA*B0-A0*DB)/(A0+B0)**2
        e=mark.bx(*center[i],q)+delta*slope
        l,u=proof.endpoints(e,q)
        lo.append(max(l,natural[i,0]));hi.append(min(u,natural[i,1]))
    assert all(a<=b for a,b in zip(lo,hi))
    # Monotonicity strengthens independently evaluated neighboring cutoffs.
    lo=np.maximum.accumulate(lo);hi=np.minimum.accumulate(hi[::-1])[::-1]
    return np.column_stack((lo,hi))
class North:
    def __init__(self,h,n):
        self.h=h;self.n=n;tr,arc,raw0=proof.initial(n)
        dt=pi/(4*n);rates=[];mrates=[];deriv=[];tang=[];connection=[];rawconn=[];connmid=[];connder=[]
        mid=midtrigs(n);hmid=h.mid()
        for j,z in enumerate(tr):
            _,__,T=proof.wave(z,h)
            rate,dh=sharp_speed(z,mid[j],h,dt);rates.append(rate);deriv.append(dh)
            mrates.append(sharp_speed(z,mid[j],hmid,dt)[0])
            tang.append([proof.endpoints(q,proof.Q) for q in T])
            full,raw,dc=connection_rates(z,mid[j],h,dt)
            connection.append(full);rawconn.append(raw);connmid.append(connection_rates(z,mid[j],hmid,dt)[0]);connder.append(dc)
        rates=np.asarray(rates,dtype=np.int64)
        if rates.min()<=0:raise ArithmeticError('unresolved lower bound for spherical speed')
        # alpha(pi/4)=-pi/4. Suffix sums alone avoid subtracting two prefix enclosures.
        rawc=np.asarray(rawconn,dtype=np.int64)
        self.tail=tight_sums(connection,connmid,connder,h-hmid,True)
        self.pref=tight_sums(connection,connmid,connder,h-hmid,False)
        self.plo=self.pref[:-1,0]+np.minimum(rawc[:,0],0)
        self.phi=self.pref[:-1,1]+np.maximum(rawc[:,1],0)
        irates=midpoint_rates(n);self.i0=normalized_clock(irates,angle_q)
        self.ih=centered_normalized(rates,mrates,deriv,h)
        raw0=np.vstack((np.zeros((1,2),dtype=np.int64),irates.cumsum(0)))
        self.l=self.ih[:,0].tolist();self.u=self.ih[:,1].tolist()
        self.rates=rates;self.raw0=raw0;self.arcseg=arc
        self.rawh=np.vstack((np.zeros((1,2),dtype=np.int64),rates.cumsum(axis=0)))
        self.tang=np.asarray(tang,dtype=np.int64)
        self.a0=-pi/4-mark.bx(*self.tail[0],angle_q)
        # Every interior point within a cell needs the range from both boundaries
        # plus any interior overshoot when the connection changes sign.
        self.alo=self.tail[1:,0]+np.minimum(rawc[:,0],0)
        self.ahi=self.tail[1:,1]+np.maximum(rawc[:,1],0)
    def bracket(self,i,j):
        lo=int(self.i0[i,0]);hi=int(self.i0[j,1])
        k=max(0,bisect.bisect_left(self.u,lo)-1)
        m=min(self.n,bisect.bisect_right(self.l,hi))
        if k>=m:raise ArithmeticError('empty normalized clock bracket')
        return k,m
    def frame(self,i,j,u,octant):
        k,m=self.bracket(i,j)
        tl=self.tang[k:m,:,0].min(0);th=self.tang[k:m,:,1].max(0)
        T=[mark.bx(a,b,proof.Q) for a,b in zip(tl,th)]
        tx,ty,tz=T
        d=1+tz
        if not d>0:raise ArithmeticError('unresolved spherical denominator')
        E=(1-tx**2/d,-tx*ty/d,-tx);F=(-tx*ty/d,1-ty**2/d,-ty)
        phase=-pi/4-mark.bx(self.alo[k:m].min(),self.ahi[k:m].max(),angle_q)
        quarter=octant//2;rev=octant%2
        theta=phase+u if quarter%2==0 else pi/4-u+mark.bx(*self.tail[0],angle_q)+mark.bx(self.plo[k:m].min(),self.phi[k:m].max(),angle_q)
        radial=[theta.cos()*a+theta.sin()*b for a,b in zip(E,F)]
        return mark.transform(radial,rev,quarter,False)

class NorthBoundary(mark.Boundary):
    def __init__(self,h,n):
        self.h=h;self.n=n;self.north=North(h,n)
        q=self.north
        ar=q.arcseg
        self.arc=np.vstack((np.zeros((1,2),dtype=np.int64),ar.cumsum(axis=0)))
        self.L=8*mark.bx(*self.arc[-1],proof.DX)
        self.iturn=q.raw0;self.oturn=q.rawh
        self.time_range=q.bracket
        tl=[];tu=[]
        for i in range(n):
            a,b=q.bracket(i,i+1)
            tl.append(np.maximum(-proof.Q,q.tang[a:b,:,0].min(0)))
            tu.append(np.minimum(proof.Q,q.tang[a:b,:,1].max(0)))
        self.tl=np.asarray(tl);self.tu=np.asarray(tu)
        # dl,du bound each signed displacement integral at the original arc clock.
        dl=np.minimum(ar[:,0,None]*self.tl,ar[:,1,None]*self.tl)//proof.Q
        du=-(-np.maximum(ar[:,0,None]*self.tu,ar[:,1,None]*self.tu)//proof.Q)
        zero=np.zeros((1,3),dtype=np.int64)
        pl=np.vstack((zero,dl.cumsum(0)));pu=np.vstack((zero,du.cumsum(0)))
        yl=pl[:-1].copy();yu=pu[:-1].copy()
        yl[:,0]=pl[-1,1]-(pu[-1,0]-pu[:-1,0])
        yu[:,0]=pu[-1,1]-(pl[-1,0]-pl[:-1,0])
        yl+=np.minimum(0,dl);yu+=np.maximum(0,du)
        self.xl=yl//(proof.DX//proof.POS);self.xu=-(-yu//(proof.DX//proof.POS))
        self.centers=[self.point(A(i)/10,pi*j/2) for i,j in enumerate((0,2,1,3,2,0,2,1,3,2))]
    def point(self,sfrac,angle):
        Q=mark.Q;sl,su=proof.endpoints(sfrac,Q);boxes=[]
        for o in range(8*sl//Q,8*su//Q+1):
            rev=o%2;quarter=(o%8)//2
            l=max(0,8*sl-o*Q);u=min(Q,8*su-o*Q)
            if rev:l,u=Q-u,Q-l
            lo=l*int(self.arc[-1,0])//Q;hi=-(-u*int(self.arc[-1,1])//Q)
            i,j=mark.section(self.arc,lo,hi)
            xyz=mark.transform([mark.bx(l,h,proof.POS) for l,h in zip(self.xl[i:j].min(0),self.xu[i:j].max(0))],rev,quarter,False)
            n=self.north.frame(i,j,angle,o%8)
            boxes.append([x+y for x,y in zip(xyz,n)])
        return [mark.bx(min(x[0] for x in a),max(x[1] for x in a),Q)
                for a in ([proof.endpoints(q[i],Q) for q in boxes] for i in range(3))]

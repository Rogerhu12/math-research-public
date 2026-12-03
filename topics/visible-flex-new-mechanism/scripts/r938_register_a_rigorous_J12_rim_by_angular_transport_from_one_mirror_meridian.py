"""Verified integration along a J12 mirror and one terminal latitude.

Return the true material six-jet within componentwise intervals. The
finite-field comparison allowances come from the caller's full space-time
proof. No earlier sampled moving frames are used as initial spatial data.
"""
import math
from fractions import Fraction as Q

import numpy as np
from flint import arb,arb_mat,arb_series,acb
import r938_outward_space_time_residuals_for_a_frozen_regular_mass_pair as field

ap=field.dom.ap
ZERO=arb(0);ONE=arb(1)
def ab(x):return abs(x).upper()
def rng(a,b):return arb(a).union(arb(b))
def enc(x):return field.dom.base.encoded_upper(x)
def up(x):return field.scalar_up(x)
def low(x):return field.scalar_low(x)
def R(x):return Q.from_float(float(x))
def sym(x):return rng(-x,x)
def matrix(a):return arb_mat(a)
def eye(n):return matrix([[int(i==j) for j in range(n)] for i in range(n)])
def zeros(n):return arb_mat(n,n)


def waist():
    a={j:12-abs(j) for j in range(-11,12)}
    return {k:(Q(9,25) if k==0 else Q())+Q(16*(-1 if k%2 else 1),25*1156)*
        sum(v*a.get(k-j,0) for j,v in a.items()) for k in range(-22,23)}


def inlet(d,source):
    j=d['field_time_jet'];m=d['mode'];w=waist()
    if (not np.array_equal(m,np.arange(0,385,2)) or not np.array_equal(d['metric_controls'],[1,0,0,0,1/64])
       or np.any(j[:,:,0].imag) or np.any(j[:,:,1].real) or np.any(j[:,:,1,0]) or np.any(j[0,1:])
       or np.any(j[0,0,1]) or j[0,0,0,0]!=1 or not np.all(np.isfinite(j))):
        raise ValueError('Changed J12 mass normalization, parity or regular inlet jets')
    diff=2*sum(abs(R(v.real)-w.get(k,Q(0))) for k,v in enumerate(j[0,0,0]) if k)
    reported=source['initial']
    if diff!=Q(reported['exact_initial_V_bound']) or 2*diff!=Q(reported['exact_initial_U_bound']):
        raise ValueError('Initial physical density did not recover from rational coefficients')
    return [ap(2*diff),ap(diff),ZERO],sum(c/(1+2*k) for k,c in w.items())


def formulas(t,degree):
    p=1+t**4/64;v=t**3/16;pp=3*t*t/16
    return p,v,pp,[v*pp,v/p**3,1/p**2,pp*p]


def cells(d,degree):
    ts=list(map(R,d['t']))
    for j,(a,b) in enumerate(zip(ts[:-1],ts[1:],strict=True)):
        mid=(a+b)/2;half=ap((b-a)/2);box=rng(ap(a),ap(b))
        H=lambda x:arb_series([x,half],prec=degree+3)
        p,v,pp,exact=formulas(H(ap(mid)),degree)
        _,_,_,rem=formulas(H(box),degree)
        pb=1+box**4/64;vb=box**3/16;ppb=3*box**2/16
        q=box*arb(3).sqrt()/(4*pb.sqrt())
        if a==0:
            exact[3]=3*H(ap(mid))*p/16
            rem[3]=3*H(box)*(1+H(box)**4/64)/16
            # The odd equation is divided by physical t in this first cell.
            mix=4/(arb(3).sqrt()*pb*pb.sqrt())
        else:mix=1/(pb*pb*q)
        scalar=[([field.aball(f[k]) for k in range(degree+1)],up(abs(e[degree+1]))) for f,e in zip(exact,rem,strict=True)]
        # D=1/t+3v/(2p)>=0; positive singular damping is dropped.
        yield (j,a,b,a,b,scalar,pb,vb,ppb,q,mix,0.)


def curve_anchor_time(d,axis_x):
    centre=arb(0);x=ap(axis_x);z=ap(Q(1,100));j=d['field_time_jet'];ts=list(map(R,d['t']))
    # theta' is a polynomial: p'' times the finite Hermite C(t,0).
    # theta, sin(theta), cos(theta) use local Taylor series on z∈[0,1].
    for i,(a,b) in enumerate(zip(ts[:-1],ts[1:],strict=True)):
        h=ap(b-a);R0=[]
        for side in (i,i+1):
            for der in range(3):
                half=j[side,der,0].real
                R0.append(R(half[0])+2*sum((R(c) for c in half[1:]),Q(0)))
        # Native quintic coefficients in z=(t-a)/h.
        hq=b-a;l,v1,v2,y,w1,w2=R0
        d1=hq*v1;d2=hq*hq*v2/2
        f=y-l-d1-d2;g=hq*w1-d1-2*d2;w=hq*hq*w2-2*d2
        co=[l,d1,d2,10*f-4*g+w/2,-15*f+7*g-w,6*f-3*g+w/2]
        force=[Q()]*8
        for k,c in enumerate(co):
            for n,bn in enumerate((a*a,2*a*hq,hq*hq)):force[k+n]+=3*c*bn*hq/16
        th=[centre,*[ap(c/(n+1)) for n,c in enumerate(force)]]
        def series(base):
            u=arb_series([base,ONE],prec=9);f=arb_series([th[-1]],prec=9)
            for c in th[-2::-1]:f=f*u+c
            return f
        local=series(ZERO);cover=series(rng(ZERO,ONE))
        for k,(front,allv) in enumerate(((local.sin(),cover.sin()),(local.cos(),cover.cos()))):
            integ=sum((front[n]/(n+1) for n in range(7)),ZERO)+sym(ab(allv[7])/8)
            if k==0:x+=h*integ
            else:z+=h*integ
        centre=sum(th,ZERO)
    if not all(v.is_finite() for v in (x,z,centre)):raise ArithmeticError('Nonfinite independent mirror anchor')
    c,s=centre.cos(),centre.sin()
    return matrix([[0,s,-c,x],[1,0,0,0],[0,c,s,z],[0,0,0,1]])


def constants(row,y,p,v,pp,q,angle,position,J0,J1):
    U,V,d=y
    c=arb('0.36').min(arb(row['min_C'])).lower()
    if not(c>0 and V<arb('0.36') and J0>0):raise ArithmeticError('True/finite r,s positivity or regularity unresolved')
    M=arb(row['M']);C1=arb(row['max_C']);G=arb(row['grad_sup'])
    du=(arb.pi()/4*(d.exp()*U/(2*J0)+d.expm1())).upper();dx=(J1*du/c).upper()
    # These are upper Euclidean norms. The two material factors both
    # vanish at the waist. Squaring a centred enclosure can return a
    # slightly negative lower endpoint and an undefined interval sqrt.
    # Take directed absolute upper endpoints before squaring.
    pq=ab(p*q);vv=ab(v)
    err=(V+G*dx).upper();B0=(((pq*ab(M))**2+1+(vv*ab(C1))**2).sqrt()/J0).upper()
    db=(d.exp()*V*(pq*pq+vv*vv).sqrt()/J0+d.expm1()*B0).upper()
    dA=(d.exp()*V/J0+C1*d.expm1()/J0).upper()
    k=(angle+arb.pi()*db/2).upper()
    frame=(k+B0*dx).upper()
    X=(position+p*arb.pi()/2*(dA+k)+p*du).upper()
    return dict(U=U,V=V,logmass=d,du=du,dx=dx,frame=frame,X=X,shape_l=(err/(p*c*c)).upper(),
                shape_m=(q*err/c).upper(),shape_n=(2*pp*err).upper(),B0=B0,c=c,
                C1=C1,M=M,G=G,J0=J0,J1=J1,radial_angle=angle,radial_displacement=position)


def skew(beta,speed):
    a,b,c=beta
    return matrix([[0,-c,b,speed],[c,0,-a,0],[-b,a,0,0],[0,0,0,0]])


class Latitude:
    def __init__(self,field_at_end,t,order):
        self.co=field_at_end;self.degree=order;self.J=arb(float(self.co[0,0].real))
        self.p=ap(1+t**4/64);self.v=ap(t**3/16);self.pp=ap(3*t*t/16);self.q=(self.pp/self.p).sqrt()
        self.hat=[[acb(arb(float(v.real)),arb(float(v.imag))) for v in f] for f in self.co]
        self.mag=[[sum(((1 if k==0 else 2)*ab(z)*(2*k)**n for k,z in enumerate(f)),ZERO)/math.factorial(n)
                    for n in range(order+1)] for f in self.hat]
    def point(self,x,h,degree):
        # Return the power series of C,Y around this exact angle, in the
        # normalized variable whose physical increment is h.
        a=(2*x).cos();b=(2*x).sin();base=acb(a,b);phase=acb(1)
        cq=[ZERO for _ in range(degree+1)];yq=[ZERO for _ in range(degree+1)]
        label=x
        for k,(c,y) in enumerate(zip(*self.hat,strict=True)):
            v=c*phase;w=y*phase
            if k:
                label+=(v.imag/(k*self.J))
                v*=2;w*=2
            for n in range(degree+1):
                cq[n]+=v.real;yq[n]+=w.real
                if n<degree:
                    mul=acb(0,2*k*h/(n+1));v*=mul;w*=mul
            phase*=base
        return cq,yq,label
    def row(self,c,y,j):
        J=self.J;p=self.p;v=self.v
        return skew((y/(p*J),(-1/J if j==0 else ZERO),-v*c/J),p*c/J)
    def step(self,x,h):
        k=self.degree;c,y,_=self.point(x,h,k-1)
        A=[self.row(c[i],y[i],i)*h for i in range(k)]
        z=[eye(4)]
        for n in range(k):
            z.append(sum((z[i]*A[n-i] for i in range(n+1)),zeros(4))*(ONE/(n+1)))
        # Starting at the identity, the exact affine transition has row norm
        # <=sqrt(3)+p*sup C/J*h. Its homogeneous bottom row is constant.
        # The recurrence encloses derivatives divided by factorial everywhere.
        ma=[]
        for n in range(k+1):
            cmax=self.mag[0][n];ymax=self.mag[1][n]
            ma.append(ab(h)**(n+1)/self.J*((self.p+abs(self.v))*cmax+ymax/self.p+int(n==0)))
        T=[ONE]
        for n in range(k+1):T.append(sum((T[i]*ma[n-i] for i in range(n+1)),ZERO)/(n+1))
        radius=(arb(3).sqrt()+self.p*self.mag[0][0]*ab(h)/self.J).max(ONE)
        rem=ab(radius*T[-1])
        mid=sum(z,zeros(4))
        for i in range(3):
            for j in range(4):mid[i,j]+=sym(rem)
        return mid
    def proposal(self,targets):
        x=targets.copy();lo=np.zeros_like(x);hi=np.full_like(x,np.pi/2);c=self.co[0]
        freq=2*np.arange(1,len(c))
        for _ in range(55):
            M=np.exp(1j*np.outer(x,freq))
            u=x+2*(M@(c[1:]/(1j*freq*self.co[0,0].real))).real
            D=1+2*(M@(c[1:]/self.co[0,0].real)).real
            err=u-targets;live=abs(err)>2e-15
            if not live.any():break
            lo=np.where(live&(err<0),x,lo);hi=np.where(live&(err>0),x,hi)
            tmp=x-err/D;x=np.where(live,np.where((tmp>lo)&(tmp<hi),tmp,(lo+hi)/2),x)
        return x


def enclosed_rim(d,G,anchor,budget,steps,period_labels,order):
    if period_labels!=512 or steps<period_labels//4 or order<4:raise ValueError('Wrong real terminal sampling')
    hcount=period_labels//4;trueu=[arb.pi()*j/(2*hcount) for j in range(hcount+1)]
    proposed=G.proposal(np.arange(hcount+1)*np.pi/(2*hcount))
    targets=list(map(float,proposed));targets[0]=0.;targets[-1]=math.pi/2
    mesh=sorted(set([float(t) for t in np.arange(steps+1)*(np.pi/(2*steps))]+targets))
    if mesh[-1]!=targets[-1] or any(left>=right for left,right in zip(targets,targets[1:])):raise ArithmeticError('Nonmonotone proposed inverse')
    ids={t:i for i,t in enumerate(targets)};state=anchor;prior=ZERO
    lo=[];hi=[];samples=[];maxextra=0.
    Cmin=budget['c'];p=G.p;v=G.v;q=G.q
    for ix,t in enumerate(mesh):
        x=arb.pi()/2 if ix==len(mesh)-1 else arb(t)
        if ix:
            state=state*G.step(prior,x-prior)
        prior=x
        if t not in ids:continue
        iu=ids[t];c,y,label=G.point(x,ONE,0);c=c[0];y=y[0]
        if not c>0:raise ArithmeticError('True terminal nominal density not enclosed')
        # Match the nearest proposed mass angle to the *exact* original label
        # by the global inverse derivative bound. This extra radius is added
        # even if proposal Newton happened to round to exact zero.
        uerr=ab(label-trueu[iu]);xerr=uerr*G.J/Cmin
        f=budget['frame']+budget['B0']*xerr
        ex=budget['X']+p*uerr
        extra=budget['G']*xerr
        el=budget['shape_l']+extra/(p*Cmin**2)
        em=budget['shape_m']+q*extra/Cmin
        en=budget['shape_n']+2*G.pp*extra
        l=1/(p*c);m=y/(p*p*c);n=G.pp*((y/(p*p*q))**2/c-c)
        eu=[state[k,0] for k in range(3)];T=[state[k,1] for k in range(3)]
        N=[state[k,2] for k in range(3)];X=[state[k,3] for k in range(3)]
        vec=[X,T,[p*w for w in eu],[n*w for w in N],
             [v*e+p*m*w for e,w in zip(eu,N)],[p*p*l*w-p*v*g for w,g in zip(N,T)],eu,N]
        err=[ex,f,p*f,en+ab(n)*f,p*em+(ab(v)+p*ab(m))*f,p*p*el+(p*ab(v)+p*p*ab(l))*f,f,f]
        inf=[[low(val-sym(e)) for val in row] for row,e in zip(vec,err,strict=True)]
        sup=[[up(val+sym(e)) for val in row] for row,e in zip(vec,err,strict=True)]
        if not np.isfinite(inf+sup).all():raise ArithmeticError('Nonfinite true geometric interval')
        lo.append(inf);hi.append(sup);samples.append([low(l-el),up(l+el),low(m-em),up(m+em),low(n-en),up(n+en)])
        if not np.isfinite(samples[-1]).all():raise ArithmeticError('Nonfinite true second form')
        maxextra=max(maxextra,up(uerr))
    if len(lo)!=hcount+1:raise ArithmeticError('Incomplete exact quarter marking')
    return np.array(lo),np.array(hi),np.array(samples),maxextra

"""Directed existence of two simultaneous physical Hu matches at each of the two real ports."""
import json
import math
import sys
from pathlib import Path
from fractions import Fraction as F

from flint import arb as A, arb_series as S, ctx

ctx.prec=256
ORDER=19
ctx.cap=ORDER+3


def rat(p,q=1):return A(p)/q
def dec(x):return A(str(x))
def err(x):return A(0,A(x).abs_upper())
def mag(x):return A(x.abs_upper())
def bound(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def mat(a,b,c,d):return [[a,b],[c,d]]
def mm(M,v):return [M[i][0]*v[0]+M[i][1]*v[1] for i in range(2)]
def sm(t):return t**3*(10+t*(-15+6*t))
def it(t):return t**4*(rat(5,2)+t*(t-3))


a=rat(18,5).sqrt();T=rat(23,20);A0=rat(7,5);b0=rat(1,2**192)
HSTEP=rat(1,4096)
width=4*HSTEP+2*HSTEP**13/(1-rat(1,2**13))
rL=A("0.5381191973159000 +/- 1.1e-16")
lam=A("0.036456131922913275 +/- 6e-18")
vL=rat(1,4)/(lam*(2*a*T).exp())
vlo=a-(a*a-A0+T*T).sqrt();vhi=a-(a*a-A0).sqrt()
vR=vlo+(vhi-vlo)/4
cut=[rat(4,100)*width.exp(),rat(106,100)*(-width).exp()]


def endpoint(side,m):
    x,rr,v=[(-T,rL,vL),(T,A(1),vR)][side]
    w=lam*(-2*a*x).exp()*v;q=w/(1+w*w).sqrt()
    c=lam*(-2*a*x).exp()*(x*x-A0)*rr/(v*(1+w*w)*(1+w*w).sqrt())
    p=rr/v*(a-math.isqrt(m)*x+(1/x if m==9 else 0))
    return q,c,p


def geometry():
    q,c,_=endpoint(0,4);m=rat(34,10);p=rat(94,100);d=rat(1,1000)
    b=b0/(1+b0*b0).sqrt();pk=p-m*d*(rat(1,2)-2*it(rat(1,2)))
    e=b+m*d/2;late=q+d*(m-c)/2
    sizes=[d,(pk-e)/m,d,(pk-late)/m,d]
    starts=[];v=rL-sum(sizes)
    for size in sizes:starts.append(v);v+=size
    qr,cr,_=endpoint(1,4);dr=rat(17,1000)
    def shape(side,i,t):
        if side:
            return b+(qr-b)*t*t*(3-2*t)+dr*cr*t*t*(1-t),6*(qr-b)*t*(1-t)+dr*cr*t*(2-3*t)
        if i==0:return b+m*d*it(t),m*d*sm(t)
        if i==1:return e+m*sizes[i]*t,m*sizes[i]
        if i==2:return pk+m*d*(t-2*it(t)),m*d*(1-2*sm(t))
        if i==3:return pk-m*sizes[i]*t,-m*sizes[i]
        return late+d*(-m*t+(c+m)*it(t)),d*(-m+(c+m)*sm(t))
    return [(starts,sizes),([1+dr],[-dr])],shape


def coefficients(T0,dt,side,i,rr,sz,shape):
    z=S([T0,dt],prec=ORDER+2);q,dq=shape(side,i,z)
    return sz*dt/(rr+sz*z),dt*dq/(q*(1-q*q))


def taylor(v,m,ar,br,n):
    f=[v[0]];p=[v[1]]
    for k in range(n):
        f.append(sum(ar[i]*p[k-i] for i in range(k+1))/(k+1))
        p.append(sum(m*br[i]*f[k-i]+(ar[i]-br[i])*p[k-i] for i in range(k+1))/(k+1))
    return f,p


def propagate(side,gs,shape):
    start,size=gs[side];modes=(4,9)
    state={m:[A(1),endpoint(side,m)[2]] for m in modes}
    cells=0
    # The three upper strong segments were already rigorously completed; their projective intervals are sufficient.
    if side==0:
        state={4:[A('0.4200419401290277 +/- 9.7e-14'),A(1)],
               9:[A('0.1048831554622107 +/- 5.6e-14'),A(1)]}
    for i in reversed(range(2 if side==0 else len(start))):
        if i==0 or (side==0 and i==1):
            # All coordinates and step widths in this list are exact dyadics.
            power=(64 if side==0 else 109) if i==0 else 16
            edges=[F(0),F(1,2**power)]
            for k in reversed(range(1,power+1)):
                lo=F(1,2**k);step=lo/32
                edges.extend(lo+j*step for j in range(1,33))
        else:
            edges=[F(j,192) for j in range(193)]
        for x1,x0 in reversed(list(zip(edges[:-1],edges[1:]))):
            xx=rat(x0.numerator,x0.denominator);yy=rat(x1.numerator,x1.denominator)
            dt=yy-xx
            ar,br=coefficients(xx,dt,side,i,start[i],size[i],shape)
            aw,bw=coefficients(xx.union(yy),dt,side,i,start[i],size[i],shape)
            for m in modes:
                v=state[m];K=mag(aw[0])+(m+1)*mag(bw[0]);span=max(mag(j) for j in v)*(K.exp()-1)
                tube=[j+err(span) for j in v]
                f,p=taylor(v,m,ar,br,ORDER)
                fb,pb=taylor(tube,m,aw,bw,ORDER+1)
                state[m]=[sum(f)+err(fb[-1]),sum(p)+err(pb[-1])]
            cells+=1
        print('DIRECTED STRONG SECTION',side,i,cells,[bound(s[0]/s[1]) for s in state.values()],flush=True)
        if not all(v[0].is_finite() and v[1].is_finite() for v in state.values()):raise ArithmeticError(('nonfinite enclosure',side,i))
    ratios={m:v[0]/v[1] for m,v in state.items()}
    if not all(mag(x).upper()<dec('.001') for x in ratios.values()):raise ArithmeticError('strong line slope unresolved')
    return ratios,cells


def tail(m,sign):
    lam=m*(m-1);k=rat(lam,2).union(A(2*lam))
    for n in reversed(range(4)):
        h=HSTEP/2**n;t=(sign*h).expm1();tn=(sign*h/2).expm1()
        z=rat(1,2**16)*(-rat(2*n+1,10)).exp()*tn*k
        a=h**5;j=1-(m-1)*t+a*(1+m*t);e=err(20*h**4)
        M=mat((1+m*t)**2-lam*t*t/a+e,t*j/a+e,-lam*t*j+e,(1-(m-1)*t)**2-lam*a*t*t+e)
        den=M[1][1]-M[0][1]*z
        if den.contains(0):raise ArithmeticError('pole in the natural tail cone')
        limits=[]
        for endpoint_value in (k.lower(),k.upper()):
            zz=rat(1,2**16)*(-rat(2*n+1,10)).exp()*tn*endpoint_value
            limits.append((M[0][0]*zz-M[1][0])/(t*(M[1][1]-M[0][1]*zz)))
        k=limits[0].union(limits[1])
    return [A(1),(sign*HSTEP).expm1()*k]


def smooth_matrix(m,dl,h):
    lam=m*(m-1)
    M=96
    u=v=du=dv=A(0)
    for i in range(M):
        s=sm(rat(i,M)).union(sm(rat(i+1,M)))
        z=(s*dl).exp();iz=(-s*dl).exp()
        u+=iz/M;v+=z/M;du-=s*iz/M;dv+=s*z/M
    fac=mag(dl).exp()
    K=m+lam*fac+fac
    e=err(mag(h)**2*K*K*(mag(h)*K).exp())
    Q=mat(1+h*m+e,h*u+e,-lam*h*v+e,1+h*(1-m)+e)
    D=mat(e,h*du+e,-lam*h*dv+e,e)
    v=(-dl).exp()
    for j in (0,1):
        D[1][j]=v*(D[1][j]-Q[1][j]);Q[1][j]*=v
    return Q,D


def shoot(m,side,values,cols,target,length):
    v=tail(m,-1 if side==0 else 1);vs=[[A(0),A(0)] for _ in cols];lev=[A(0),*values,A(0)]
    h=rat(1 if side==0 else -1,2**42)
    for i in range(len(lev)):
        t=(length/len(lev)-(h if i<len(lev)-1 else 0)).expm1()
        Q=mat(1+m*t,t,-m*(m-1)*t,1-(m-1)*t)
        v=mm(Q,v);vs=[mm(Q,w) for w in vs]
        if i+1<len(lev):
            Q,D=smooth_matrix(m,lev[i+1]-lev[i],h);d=mm(D,v)
            v=mm(Q,v)
            vs=[[a+((i==c)-(i-1==c))*b for a,b in zip(mm(Q,w),d)] for c,w in zip(cols,vs)]
    def res(w):return w[0]-target*(w[1]+m*w[0])
    return res(v),[res(w) for w in vs]


def existence(side,targets,gs,source):
    C=list(map(dec,source['profiles']));cols=source['controlled_columns'];end=gs[side][0][0]
    length=(end/cut[side]).log()
    f=[];J=[]
    for m in (4,9):
        a,row=shoot(m,side,C,cols,targets[m],length)
        f.append(a);J.append(row)
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    R=mat(J[1][1].mid()/det.mid(),-J[0][1].mid()/det.mid(),-J[1][0].mid()/det.mid(),J[0][0].mid()/det.mid())
    close=mm(R,f)
    for radius in ['1e-8','1e-7','1e-6','1e-5','1e-4','1e-3']:
        width=dec(radius);B=C.copy()
        for j in cols:B[j]+=err(width)
        JB=[shoot(m,side,B,cols,targets[m],length)[1] for m in (4,9)]
        rows=[[A(int(i==j))-sum(R[i][k]*JB[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]
        lip=max(sum(mag(v) for v in r) for r in rows)
        bounderr=max(mag(o) for o in close)+width*lip
        if bounderr.upper()<width.lower():
            return dict(radius=radius,root_displacement_bound=bound(bounderr),
                        contraction_bound=bound(lip),columns=cols,target={str(m):bound(t) for m,t in targets.items()},
                        center=[str(x) for x in source['profiles']],true_cut=[bound(tail(m,-1 if side==0 else 1)[1]+m) for m in (4,9)])
    raise ArithmeticError(('two-column box not certified',side,bound(det),list(map(bound,close))))


def main(art,out):
    gs,shape=geometry()
    failures=[]
    for side in (1,0):
        src=json.loads(next(art.rglob('physical-mode-pair-%d.json'%side)).read_text())
        if side==0:
            # Rounded outwards from the already completed strong transfer with 2562 cells.
            targets={4:A('-2.346559743119e-16 +/- 1.9e-27'),
                     9:A('-2.346559743119e-16 +/- 2.9e-27')};cells=2562
        else:targets,cells=propagate(side,gs,shape)
        print('EXACT PHYSICAL LINE INPUTS',side,[bound(v) for v in targets.values()],
              [bound(tail(m,-1 if side==0 else 1)[1]+m) for m in (4,9)],flush=True)
        try:result=existence(side,targets,gs,src)
        except ArithmeticError as ex:
            failures.append(str(ex));print('BOX NEEDS TIGHTENING',side,ex,flush=True);continue
        result['directed_ode_cells']=cells
        (out/('strict-flat-matched-port-%d.json'%side)).write_text(json.dumps(result,indent=2))
        print('PROVEN SIMULTANEOUS FLAT-PORT MATCH',side,json.dumps(result),flush=True)
    if failures:raise ArithmeticError(failures)


if __name__=='__main__':
    art,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True,parents=True);main(art,out)

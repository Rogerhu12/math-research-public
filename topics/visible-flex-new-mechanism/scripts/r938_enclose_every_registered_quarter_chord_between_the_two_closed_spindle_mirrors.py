"""Check the entire fixed radius against the two frozen physical mirrors by rational interval integration."""
import json
from fractions import Fraction as F
from math import comb, factorial, isqrt
import numpy as np


def fraction(x):
    return F.from_float(float(x))


def product(a,b):
    n,m=len(a)-1,len(b)-1
    return [sum(comb(n,i)*comb(m,j-i)*a[i]*b[j-i] for i in range(max(0,j-m),min(n,j)+1))/comb(n+m,j) for j in range(n+m+1)]


def integral(q,initial,h):
    r=[initial]
    for c in q:r.append(r[-1]+h*c/len(q))
    return r


def split(q):
    lo=[q[0]];hi=[q[-1]]
    while len(q)>1:
        q=[(x+y)/2 for x,y in zip(q[:-1],q[1:],strict=True)];lo.append(q[0]);hi.append(q[-1])
    return lo,hi[::-1]


def parts(q,depth):
    if depth==0:return [q]
    a,b=split(q);return parts(a,depth-1)+parts(b,depth-1)


def square_root(q):
    d=1<<72;a=isqrt((q.numerator*d*d)//q.denominator)
    return F(a,d),F(a+1,d)


def sincos(x):
    scale=1<<65;y=F(round(x*scale),scale);err=abs(x-y)
    if abs(y)>5:raise ArithmeticError('Angular Taylor bound out of range')
    A=sum((-1)**j*y**(2*j+1)/factorial(2*j+1) for j in range(16))
    B=sum((-1)**j*y**(2*j)/factorial(2*j) for j in range(16))
    a=F(round(A*scale),scale);b=F(round(B*scale),scale)
    err+=max(abs(A-a)+abs(y)**32/factorial(32),abs(B-b)+abs(y)**31/factorial(31))
    return a,b,F(-((-err.numerator*scale)//err.denominator),scale)


def quarter_bounds(archive,depth):
    R=json.loads(str(archive['rational_radius_definition']));D=json.loads(str(archive['data']))
    L=fraction(archive['L']);knots=[L*fraction(x) for x in archive['spans']]
    m=len(knots);b=np.asarray(archive['coefficients'])[m:3*m].reshape(2,m)
    w=list(map(fraction,archive['weights_w']));a=list(map(F,R['a']))
    c=[list(map(fraction,sgn)) for sgn in archive['long_short_carriers']]
    left=D['ports'][0];gamma=[[fraction(t) for t in r['position']] for r in left]
    theta=[fraction(r['angle']) for r in left];error=[F(0),F(0)];p,v=F(R['p0']),F(R['v0'])
    min_pi=F(103993,33102);max_pi=F(104348,33215);rows=[]
    def dist_bound():
        xx=(gamma[0][0],gamma[1][0],gamma[0][1]-gamma[1][1])
        er=(error[0],error[1],sum(error))
        lo=square_root(sum(max(0,abs(x)-e)**2 for x,e in zip(xx,er,strict=True)))[0]
        hi=square_root(sum((abs(x)+e)**2 for x,e in zip(xx,er,strict=True)))[1]
        return lo,hi
    for j,H in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        W=w[j:j+2];C=[q[j:j+2] for q in c];h=H/(1<<depth)
        acc=product(product(W,C[0]),product(C[1],a[j:j+2]));V=integral(acc,v,H);P=integral(V,p,H)
        T=[];K=[];p,v=P[-1],V[-1]
        for i in (0,1):
            f=product(product(W,C[i]),[fraction(z) for z in b[i,j:j+2]])
            A=integral(f,theta[i],H);theta[i]=A[-1];T.append(parts(A,depth));K.append(parts(f,depth))
        for k,pc in enumerate(parts(P,depth)):
            d0,d1=dist_bound()
            # Exact displacement derivative has norm at most two. This lower gap bound
            # therefore covers every interior point, even if its maximum is off a node.
            lower=min_pi*min(pc)/2-d1-2*h
            upper=max_pi*pc[0]/2-d0
            rows.append((lower,upper,knots[j]+k*h,j,k))
            for i in (0,1):
                f=K[i][k];A=T[i][k];S,C,er=sincos(split(A)[0][-1])
                n=len(f)-1;rate=max(n*abs(y-x)/h for x,y in zip(f[:-1],f[1:],strict=True))
                error[i]+=h*er+h**3*(rate+max(map(abs,f))**2)/24
                gamma[i][0]+=h*S;gamma[i][1]+=h*C
    if p!=F(R['p1']) or v!=F(R['v1']):raise ArithmeticError('Frozen radial endpoint moments changed')
    d0,d1=dist_bound();rows.append((min_pi*p/2-d1,max_pi*p/2-d0,L,m-1,0))
    A=min(rows,key=lambda r:r[0]);B=min(rows,key=lambda r:r[1])
    return dict(all_quarter_chords_strictly_shorter=A[0]>0,one_quarter_chord_strictly_too_long=B[1]<0,
        minimum_gap_lower=str(A[0]),minimum_gap_lower_float=float(A[0]),lower_span=[A[3],A[4],float(A[2])],
        minimum_point_gap_upper=str(B[1]),minimum_point_gap_upper_float=float(B[1]),upper_span=[B[3],B[4],float(B[2])],
        physical_coordinate_errors=[float(e) for e in error],enclosed_cells=len(rows)-1,
        endpoint_distance_interval=[float(d0),float(d1)],terminal_mirrors=[[float(x) for x in g] for g in gamma],
        turn_angles=[float(x) for x in theta],object='The two continuous mathematical meridians defined by the paid binary coefficients and exact rational radius.')

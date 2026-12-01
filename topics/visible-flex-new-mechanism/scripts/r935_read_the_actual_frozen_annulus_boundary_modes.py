"""Rim coefficients of the recorded frozen field, with exact endpoint Bernstein differences and periodic aliases."""
from fractions import Fraction as Q
from math import factorial
import numpy as np


def f(x): return Q.from_float(float(x))
def cadd(x,y):return (x[0]+y[0],x[1]+y[1])
def cmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def con(x):return (x[0],-x[1])
def trig(x,odd):
    s=sum((-1)**i*x**(2*i+odd)/factorial(2*i+odd) for i in range(25))
    return s,abs(x)**(50+odd)/factorial(50+odd)


def edge_read(P,q,inner):
    """Angles in the defining cubature are exact 2πj/m. A second report checks raw binary seam data."""
    body=P.cfg;a,b=map(f,body['radii']);gap=b-a;e=f(body['open_fraction']);w=1-2*e
    knots=P.table.poly.x;side=0 if inner else -1;edge=knots[side];cell=0 if inner else -1
    y=f(edge);h=f(knots[1])-f(knots[0]) if inner else f(knots[-1])-f(knots[-2])
    rr=a+gap*y;n=body['material_angles'];m=body['modes'];npole=body['radial_polynomials']
    z=P.table.poly.c[:,cell];degree=len(z)-1;ix=0 if inner else degree-3;x=z[ix:ix+4]
    fac=Q(degree*(degree-1)*(degree-2))/h**3
    raw=[]
    for k in range(x.shape[1]):
        pair=[]
        for j in range(3):
            data=x[:,k,j]
            pair.append(tuple(fac*(f(t[3])-3*f(t[2])+3*f(t[1])-f(t[0])) for t in (data.real,data.imag)))
        raw.append(pair)
    th=f(q[0]);ts=f(P.template[0]);ang=th if inner else Q(0)
    ca,ce=trig(ang,0);sa,se=trig(ang,1)
    ct,ect=trig(th,0);st,est=trig(th,1);cs,ecs=trig(ts,0);ss,ess=trig(ts,1)
    # Positive Fourier coefficients of the third increasing-y derivative. Rigid translations have mode zero.
    factor=-Q(60)/w**3;d3=factor*rr/2
    for j,mean in enumerate((ct-cs,Q(0),ss-st)):
        raw[1][j]=cadd(raw[1][j],(d3*mean,0))
    for j in range(3):
        raw[0][j]=cadd(raw[0][j],(factor*(f(q[j+1])-f(P.template[j+1])),0))
    for order in range(npole):
        s=Q(384)*((-1)**order if inner else -1)/w**3
        for k in range(m+1):
            for j in range(3):
                base=4+3*(order*(2*m+1)+(2*k-1 if k else 0))+j
                vc=f(q[base])-f(P.template[base])
                vs=f(q[base+3])-f(P.template[base+3]) if k else Q(0)
                raw[k][j]=cadd(raw[k][j],(s*vc/(2 if k else 1),-s*vs/2))
    # n = (cos(a)cos p, sin p, -sin(a)cos p), t=n_p; the full finite cubature aliases are kept.
    n1=[(ca/2,0),(0,-Q(1,2)),(-sa/2,0)]
    A=B=Q(0);abs_v=abs_vp=Q(0)
    for k0,z3 in enumerate(raw):
        for k in ([k0,-k0] if k0 else [0]):
            for l in (1,-1):
                if (k+l)%n:continue
                for nn,zz in zip(n1,z3):
                    u=nn if l>0 else con(nn);v=zz if k>=0 else con(zz)
                    val=cmul(u,v)[0];A+=val;B-=k*l*val
                    abs_v+=abs(v[0])+abs(v[1]);abs_vp+=abs(k)*(abs(v[0])+abs(v[1]))
    # All interpolant mode coefficients are exact dyadics. Allow both projected sine/cosine remainders and their products.
    err_seed=abs(d3)*(ect+ecs+est+ess)
    ea=(ce+se)*abs_v+8*err_seed*(1+ce+se)
    eb=(ce+se)*abs_vp+8*err_seed*(1+ce+se)
    def enclosure(z,err):
        return dict(lower=str(z-err),upper=str(z+err),decimal=float(z),error_upper=float(err),strictly_positive=z-err>0,strictly_negative=z+err<0)
    corrected=max(Q(0),A)
    # Finite FFT/Hermite may fail the exact matching of the analytically prescribed open jet.
    ps=2*np.pi*np.arange(n)/n
    zP=P.table.poly(edge);zd=P.table.poly(edge,1);zdd=P.table.poly(edge,2)
    phase=np.exp(1j*ps[:,None]*np.arange(len(zP)));phase[:,1:]*=2
    point=(phase@zP).real;dpoint=(phase@zd).real
    seed_angle=float(ts) if inner else 0.
    nr=np.stack((np.cos(seed_angle)*np.cos(ps),np.sin(ps),-np.sin(seed_angle)*np.cos(ps)),axis=1)
    ideal=float(rr)*nr
    if inner:ideal[:,2]+=float(P.template[3])
    return dict(side='inner' if inner else 'outer',coordinates='increasing original y',
                angular_samples=n,maximum_table_frequency=len(raw)-1,A=enclosure(A,ea),B=enclosure(B,eb),
                B_minus_max_A_zero=enclosure(B-corrected,ea+eb),edge=float(edge),
                raw_table_boundary_difference=[float(np.max(abs(point-ideal))),float(np.max(abs(dpoint-float(gap)*nr))),
                                              float(np.max(abs((phase@zdd).real)))],
                interpretation='Directed A and B use actual stored binary Hermite coefficients, opposing analytic flat jets, exact equispaced angles and transcendental pose sines. The seam discrepancies are separate finite diagnostics. A matched analytic material or a continuous metric obstruction requires its own endpoint identity.')

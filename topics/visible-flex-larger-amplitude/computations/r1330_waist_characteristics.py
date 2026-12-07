"""R1304 second waist on the repaired R1330 radial metric: full characteristic cones."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from r1330_radial_codazzi_budget import add, minus, mul, poly, profile_data, ratio, read_station, scalar

ZERO=scalar(0)
ONE=scalar(1)
C=F("2.55")
W=F(".004")
CUTS=list(map(F,("0",".005",".009",".039",".045")))
WIDTH=F(".036")  # H grows on [.039,.075].


def scale(c,x):
    return mul(scalar(c),x)


def total(*terms):
    out=ZERO
    for x in terms:out=add(out,x)
    return out


def power(x,d):
    if d==0:return ONE
    if x[0]>=0:return (x[0]**d,x[1]**d)
    return mul(x,power(x,d-1))


def core(v,j,r0):
    a,b,c,d=add(r0,power(v,4)),scale(4,power(v,3)),scale(12,power(v,2)),scale(24,v)
    if j==0:return a,b,c,d
    t=minus(v,scalar(CUTS[1]))
    if j==1:
        t=max(F(0),t[0]),min(W,t[1])
        P,Pv,Pvv,Pvvv=scale(1/(3*W),power(t,3)),scale(1/W,power(t,2)),scale(2/W,t),scalar(2/W)
    else:
        z=minus(t,scalar(W/2))
        P,Pv,Pvv,Pvvv=add(power(z,2),scalar(W*W/12)),scale(2,z),scalar(2),ZERO
    return [add(u,scale(C,p)) for u,p in zip((a,b,c,d),(P,Pv,Pvv,Pvvv))]


def blended(v,T,R):
    x=scale(1/WIDTH,minus(v,scalar(CUTS[3])))
    x=max(F(0),x[0]),min(F(1),x[1])
    u=minus(ONE,x)
    def gate(t):return t**3*(10-15*t+6*t*t)
    H=gate(x[0]),gate(x[1])
    H1=scale(30/WIDTH,mul(power(x,2),power(u,2)))
    H2=scale(60/WIDTH**2,mul(mul(x,u),minus(ONE,scale(2,x))))
    H3=scale(60/WIDTH**3,total(ONE,scale(-6,x),scale(6,power(x,2))))
    D=[minus(b,a) for a,b in zip(T,R)]
    return (total(T[0],mul(H,D[0])),
            total(T[1],mul(H,D[1]),mul(H1,D[0])),
            total(T[2],mul(H,D[2]),scale(2,mul(H1,D[1])),mul(H2,D[0])),
            total(T[3],mul(H,D[3]),scale(3,mul(H1,D[2])),scale(3,mul(H2,D[1])),mul(H3,D[0])))


def scan(spans,r0,last):
    eta,bmax,amax,rmax=F(0),F(0),F(0),F(0)
    bend=[];count=0
    for l,r,w,Rc,Ac in spans:
        for j in range(last):
            a,b=max(l[0],CUTS[j]),min(r[1],CUTS[j+1])
            if a>=b:continue
            n=512 if j==3 else 64
            for i in range(n):
                v=a+(b-a)*i/n,a+(b-a)*(i+1)/n
                z=ratio(minus(v,l),w)
                z=max(F(0),z[0]),min(F(1),z[1])
                if z[0]>z[1]:continue
                A,Av,Avv=[ratio(poly(Ac,z,i),power(w,i)) for i in range(3)]
                jet=core(v,j,r0)
                if j==3:
                    O=[ratio(poly(Rc,z,i),power(w,i)) for i in range(4)]
                    jet=blended(v,jet,O)
                R,Rv,Rvv,Rvvv=jet
                assert R[0]>0 and A[0]>0 and Rv[0]>=0
                N=minus(mul(Rvv,A),mul(Rv,Av))
                Nv=minus(mul(Rvvv,A),mul(Rv,Avv))
                B=ratio(N,mul(R,power(A,3)))
                D=add(ratio(Rv,R),scale(3,ratio(Av,A)))
                if j==0:
                    # B=4*v^2*(3*A-v*Av)/(R*A^3). Prove B increases down to zero.
                    X=minus(scale(3,A),mul(v,Av))
                    Xv=minus(scale(2,Av),mul(v,Avv))
                    assert X[0]>0 and add(scale(2,X),mul(v,minus(Xv,mul(X,D))))[0]>0
                else:
                    assert N[0]>0
                    eta+=(v[1]-v[0])*max(F(0),minus(D,ratio(Nv,N))[1])/4
                bmax=max(bmax,B[1]);amax=max(amax,A[1]);rmax=max(rmax,R[1]);count+=1
                if v[0]<=CUTS[last]<=v[1]:bend.append(B[0])
    assert bend
    return eta,bmax,amax,rmax,min(bend),count


def envelope(spans,r0,last):
    eta,B,A,r,bend,count=scan(spans,r0,last)
    d0=r0[0]/(F(1,2)+F(32768,12870));M0=2*r0[1]
    h=(r-r0[0])/r0[0]  # upper bound on log(r/r0).
    J=eta+h
    den=1-2*J*(1+B*M0**2)
    assert den>0 and 2*J<1
    M2=M0**2/den
    M=F("1.8") if last==3 else F("2.15")
    assert M2<M*M
    d=d0-eta*M
    assert d>0
    Kupper=max(1/d,B*M)
    print("endpoint",str(CUTS[last]),"boxes",count,"-K upper",float(B),"int eta upper",float(eta),
          "int h upper",float(h),"M^2 upper",float(M2),"d lower",float(d),"curvature upper",float(Kupper))
    if last==3:
        assert Kupper<F("3.58")
    else:
        k=F("2.2");assert B<k*k
        theta=CUTS[last]*A*k*M/r0[0]
        assert theta<F(".446")
        init=r0[0]/(F(1,2)+F(32768,12870)*theta**16)
        cone=init-eta*M
        assert cone>0 and bend*cone>F("7.72")
        print("aperture upper",float(theta),"v=.045 -K lower",float(bend),"cone U,V lower",float(cone),
              "absolute meridian curvature lower",float(bend*cone))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("material",type=Path)
    spans=profile_data(p.parse_args().material)
    r0,_=read_station(spans,F(0))
    envelope(spans,r0,3);envelope(spans,r0,4)
    print("strict rational checks: whole core C<3.58; prescribed short-axis transfer forces C>7.72")


if __name__=="__main__":
    main()

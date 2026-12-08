"""Enclose a full-rank SE(3) endpoint differential using genuine physical-spine bumps."""
import itertools
import json
from fractions import Fraction
import numpy as np
from scipy.linalg import qr
from flint import arb,ctx,arb_mat
ctx.prec=120


def q(x):
    f=Fraction(x)
    return arb(f.numerator)/f.denominator


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def column(a,b):
    t=(q((a+b)/2)+arb(0,q((b-a)/2)))*2*arb.pi()
    ct=t.cos();st=t.sin();c=(2*t).cos();sn=(2*t).sin();x=1+c
    b=q('4/5');d=q('3/20');h=q('9/50');rho=q('44/25')
    r=4+x+d*x*x; p=1+2*d*x; A=24*d-5-17*d*x
    z1=2*b*((1+h)*c+h*(2*c*c-1));z2=-4*b*(1+h+4*h*c)
    br=r*z2+4*z1*p;bt=z1*A+2*(1-c)*p*z2;bz=8*(1-c)*p*p-r*A
    rr=-4*c*p+8*d*(1-c*c)
    top=(1-c)*br*(14*p+48*d*c)+bt*(3*rr-r)+bz*(2*c*z2+32*b*h*(1-c*c))
    bottom=(1-c)*br*br+(1+c)*(bt*bt+bz*bz)
    tau=top/bottom
    toworld=lambda x,y,z:[x*ct-y*st,x*st+y*ct,z]
    X=toworld(r,0*t,b*sn*(1+h*x))
    V=toworld(-2*sn*p,r,z1); speed=dot(V,V).sqrt();T=[v/speed for v in V]
    B=toworld(2*st*br,2*ct*bt,2*ct*bz);norm=dot(B,B).sqrt();N=[c/norm for c in B]
    E=cross(N,T);l=1/rho-rho*tau*tau
    W=[l*t-2*tau*e for t,e in zip(T,E)]
    arm=[q('33/5')-X[0],-X[1],-X[2]]
    return W+cross(W,arm),tau


def main():
    labels=[Fraction(j,48) for j in range(48) if j not in (11,12,13,35,36,37)]
    S=np.array([[float(v.mid()) for v in column(t,t)[0]] for t in labels]).T
    _,_,pivot=qr(S,pivoting=True);chosen=[labels[i] for i in pivot[:6]]
    attempts=[]
    for width in (Fraction(1,16384),Fraction(1,65536),Fraction(1,262144)):
        cols=[column(t-width,t+width)[0] for t in chosen]
        A=arb_mat([[col[i] for col in cols] for i in range(6)])
        det=A.det()
        attempts.append(dict(width=str(width),det=str(det)))
        if det>0 or det<0:break
    # Strict sign of torsion on the whole true spine. The coefficients above
    # are desingularized analytic polynomials in cos(2t).
    boxes=[(Fraction(j,512),Fraction(j+1,512),0) for j in range(512)]
    bad=[];lo=0.;hi=-1.;count=0
    while boxes:
        a,b,k=boxes.pop();_,v=column(a,b)
        if v<q('-1/50') and v>q('-1/2'):
            count+=1;lo=min(lo,float(v.lower()));hi=max(hi,float(v.upper()))
        elif k<14:
            m=(a+b)/2; boxes.extend([(a,m,k+1),(m,b,k+1)])
        else:bad.append([str(a),str(b)])
    ret=dict(windows=[str(t) for t in chosen],attempts=attempts,full_rank=bool(det>0 or det<0),
             torsion_leaves=count,torsion_outstanding=bad,torsion=[lo,hi])
    print('RESULT '+json.dumps(ret))
    with open('six-true-moving-spine-control-windows.json','w') as f:json.dump(ret,f)


if __name__=='__main__':main()

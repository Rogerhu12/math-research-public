"""Exact noncharacteristic circle data from the saved space curve and one smooth two-sided correction."""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json,math
import numpy as np
from flint import arb,acb,ctx
ctx.prec=192
KG=Fraction(-301283393,10**10)
WIDTH=.06
def rat(t):
    t=Fraction(t);return arb(t.numerator)/t.denominator

def rm(z):
    s=z.lower()
    x=math.nextafter(float(s),-math.inf)
    if not rat(x)<=z:raise ArithmeticError("invalid lower export")
    return x

def dm(z):
    return -rm(-z)

def mul(a,b):
    return np.stack([sum(a[j]*b[i-j] for j in range(i+1)) for i in range(min(len(a),len(b)))])
def prod(a,b):return mul(a,b).sum(axis=-1,keepdims=True)
def cross(a,b):
    return np.stack([sum(np.cross(a[j],b[i-j]) for j in range(i+1)) for i in range(min(len(a),len(b)))])
def inv(b):
    q=[1/b[0]]
    for i in range(1,len(b)):q.append(-sum(b[j]*q[i-j] for j in range(1,i+1))/b[0])
    return np.array(q)
def sqrt(b):
    q=[np.sqrt(b[0])]
    for i in range(1,len(b)):q.append((b[i]-sum(q[j]*q[i-j] for j in range(1,i)))/(2*q[0]))
    return np.array(q)
def der(a):return np.stack([i*a[i] for i in range(1,len(a))])
def raw(C,u,i,n):
    u=np.asarray(u);freq=np.arange(len(C));out=[]
    for a in np.array_split(u,max(1,(len(u)+255)//256)):
        E=np.exp(1j*np.outer(a,freq))
        coeff=np.column_stack([(1j*freq[:,None])**j*C[:,i]/factorial(j) for j in range(n+1)])
        out.append((E@coeff).real.reshape(len(a),n+1,3).transpose(1,0,2))
    return np.concatenate(out,axis=1)
def data(C,u):
    P=raw(C,u,0,5);E=raw(C,u,1,2);A=raw(C,u,2,2)
    B=der(P);D=der(B);speed=sqrt(prod(B,B));T=mul(B,inv(speed))
    # T_l=(gamma_uu-T(T dot gamma_uu))/speed^2.
    v=D-mul(T,prod(T,D));cv=mul(v,inv(prod(B,B)));k=sqrt(prod(cv,cv))
    principal=mul(cv,inv(k));binormal=cross(T,principal)
    co=float(KG)*inv(k);op=-mul(co,co);op[0]+=1
    sgn=np.sign(np.einsum("ij,ij->i",E[0],binormal[0]))
    if sgn.min()!=sgn.max() or not sgn[0]:raise ValueError("inward conormal branch changes")
    si=sgn[0]*sqrt(op);e=mul(principal,co)+mul(binormal,si)
    N=cross(e,T);k_n=prod(N,cv)
    torsion=mul(prod(der(e),N),inv(speed))
    normal=np.cross(E[0],B[0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    g=np.stack((E[0],B[0]),axis=1);gg=g@g.swapaxes(-1,-2)
    b0=np.einsum("ij,ij->i",normal,A[0]);b1=np.einsum("ij,ij->i",normal,E[1]);b2=np.einsum("ij,ij->i",normal,D[0])
    old_gauss=(b0*b2-b1*b1)/np.linalg.det(gg)
    return e,N,k_n,torsion,speed,E,A,old_gauss
class Edge:
    def __init__(self,C,K):
        self.C=C;self.K=Fraction(K)
    def correction(self,u):
        e,N,kn,tv,speed,E,A,oldK=data(self.C,u);p=mul(tv,tv);p[0]+=float(self.K)
        acc=mul(N,mul(p,inv(kn)))
        # Return true angular jets of differences against the old rim, before dividing by factorial.
        de=e[:3]-E;da=acc[:3]-A
        de[2]*=2;da[2]*=2
        return de,da
    def call(self,t,u):
        t=np.asarray(t);u=np.asarray(u);W=np.zeros((len(t),6,3));m=abs(t)<WIDTH
        if not np.any(m):return W
        uu,iv=np.unique(u[m],return_inverse=True);U,V=self.correction(uu);U=U[:,iv];V=V[:,iv];y=t[m,None]
        z=y/WIDTH;fact=1-z*z
        g=fact**4;gp=-8*z*fact**3/WIDTH;gpp=(-8*fact**3+48*z*z*fact**2)/WIDTH**2
        p=[y*g,g+y*gp,2*gp+y*gpp];q=[.5*y*y*g,y*g+.5*y*y*gp,g+2*y*gp+.5*y*y*gpp]
        for i,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):W[m,i]=p[a]*U[b]+q[a]*V[b]
        return W

def certify(C,limit=8192):
    # Triangle inequalities for the Fourier tails of each differentiated real coordinate.
    coeff=[];caps=[]
    for i,n in ((0,1),(0,2),(1,0)):
        row=[[] for _ in range(3)];ds=[arb(0) for _ in range(3)]
        for k in range(len(C)):
            for q in range(3):
                z=acb(rat(float(C[k,i,q].real)),rat(float(C[k,i,q].imag)))*(acb(0,k)**n if n else 1)
                row[q].append(z);ds[q]+=k*abs(z)
        coeff.append(row);caps.append(ds)
    # Exact interval endpoints over a full turn, no quarter-symmetry assumption.
    from functools import lru_cache
    dot=lambda a,b:sum((x*y for x,y in zip(a,b)),arb(0))
    cro=lambda a,b:[a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3)]
    lower=[math.inf]*3;upper=[0.,0.];signed=None;visited=0;count=0
    todo=[(j,128) for j in range(128)]
    while todo:
        j,n=todo.pop();visited+=1;mid=arb.pi()*(2*j+1)/n;h=arb.pi()/n
        a=acb(0,mid).exp();xx=[acb(1)]
        for _ in range(1,len(C)):xx.append(xx[-1]*a)
        out=[]
        for L,B in zip(coeff,caps):
            out.append([sum((c*x for c,x in zip(row,xx)),acb(0)).real+arb(0,dm(h*b)) for row,b in zip(L,B)])
        xu,xuu,old=out;v=dot(xu,xu);b=cro(xu,xuu);b2=dot(b,b);orient=dot(old,b)
        ok=v>0 and b2-rat(KG)**2*v**3>0 and (orient>0 or orient<0)
        if not ok:
            if n>=limit:raise ArithmeticError(("open corrected orbit input rectangle",j,n))
            todo.extend(((2*j,2*n),(2*j+1,2*n)));continue
        sign=1 if orient>0 else -1
        if signed is None:signed=sign
        if sign!=signed:raise ArithmeticError("inconsistent continuous inward normal branch")
        k=(b2/v**3).sqrt();kn=(b2/v**3-rat(KG)**2)
        if not kn>0:
            if n>=limit:raise ArithmeticError(("open normal curvature",j,n))
            todo.extend(((2*j,2*n),(2*j+1,2*n)));continue
        lower=[min(lower[i],rm(vv)) for i,vv in enumerate((v.sqrt(),k,kn.sqrt()))]
        upper=[max(upper[i],dm(vv)) for i,vv in enumerate((v.sqrt(),k))]
        count+=1
    return dict(full_circle_boxes_visited=visited,positive_leaves=count,speed_lower=lower[0],speed_upper=upper[0],
        curvature_lower=lower[1],curvature_upper=upper[1],new_absolute_normal_curvature_lower=lower[2],inward_root=signed)

def main():
    [f]=list(Path("canonical").rglob("*.npz"))
    with np.load(f) as z:C=z["hard"].copy()
    u=2*np.pi*np.arange(4096)/4096;e,N,kn,tv,speed,E,A,g=data(C,u)
    K=Fraction(int(np.rint(np.median(g)*1e12)),10**12);edge=Edge(C,K)
    de,da=edge.correction(u);proof=certify(C)
    report=dict(source=48304160070,kg_rational=str(KG),gauss_rational=str(K),correction_width=WIDTH,
        true_arclength_definition="phi(u)=2*pi*integral_0^u |gamma_u| / integral_0^(2*pi) |gamma_u|",
        circle_radius_trapezoid_work=float(np.mean(speed[0])),old_gauss_grid=[float(min(g)),float(max(g))],
        largest_sampled_change_meridional_jets=[np.max(abs(v),axis=(1,2)).tolist() for v in (de,da)],directed=proof)
    Path("actual-complete-intrinsically-rotational-corrected-rim.json").write_text(json.dumps(report,separators=(",",":")))
    print("TRUE FULL CIRCLE CORRECTED JET",json.dumps(report,separators=(",",":")),flush=True)
if __name__=="__main__":main()

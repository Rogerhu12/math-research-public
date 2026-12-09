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

def certify(C,limit=32768):
    from flint import fmpz_poly
    n=len(C)-1;packed=[]
    for ds,du in ((0,1),(0,2),(1,0)):
        vec=[]
        for j in range(3):
            row=[(Fraction(0),Fraction(0)) for _ in range(2*n+1)]
            for k,z in enumerate(C[:,ds,j]):
                x,y=Fraction(float(z.real)),Fraction(float(z.imag))
                for _ in range(du):x,y=-k*y,k*x
                if k:row[n+k]=(x/2,y/2);row[n-k]=(x/2,-y/2)
                else:row[n]=(x,Fraction(0))
            vec.append(row)
        packed.append(vec)
    den=max(v.denominator for vvv in packed for row in vvv for pair in row for v in pair)
    P=[[(fmpz_poly([int(x*den) for x,y in row]),fmpz_poly([int(y*den) for x,y in row])) for row in vvv] for vvv in packed]
    def mul(p,q):return p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0]
    def sub(p,q):return p[0]-q[0],p[1]-q[1]
    def dot(p,q):
        r=[mul(a,b) for a,b in zip(p,q)];return sum(z[0] for z in r),sum(z[1] for z in r)
    def cross(p,q):return [sub(mul(p[(k+1)%3],q[(k+2)%3]),mul(p[(k+2)%3],q[(k+1)%3])) for k in range(3)]
    v,a,e=P;cr=cross(v,a);G=dot(v,v);Q=dot(cr,cr);O=dot(cr,e)
    g3=mul(G,mul(G,G));shift=fmpz_poly([0]*(2*n)+[den**2]);sq=KG**2
    T=sub(tuple(v*shift*sq.denominator for v in Q),tuple(v*sq.numerator for v in g3))
    for m in (8192,32768):
        bits=m.bit_length()-1;revs=[int(f"{i:0{bits}b}"[::-1],2) for i in range(m)]
        roots=[acb(0,2*arb.pi()*j/m).exp() for j in range(m//2)];h=arb.pi()/m
        def series(poly,d,scale):
            off=d*n;coeff=[acb(rat(Fraction(int(poly[0][off]),scale)))]
            for k in range(1,off+1):
                x=int(poly[0][off+k]);y=int(poly[1][off+k]);assert x==int(poly[0][off-k]) and y==-int(poly[1][off-k])
                coeff.append(acb(rat(Fraction(2*x,scale)),rat(Fraction(2*y,scale))))
            third=sum((k**3*abs(z) for k,z in enumerate(coeff)),arb(0))
            vals=[]
            for j in range(3):
                out=[acb(0)]*m
                for k,c in enumerate(coeff):out[revs[k]]=c*(acb(0,k)**j if j else 1)
                l=2
                while l<=m:
                    half=l//2;step=m//l
                    for i in range(0,m,l):
                        for k in range(half):
                            x=out[i+k];y=roots[k*step]*out[i+k+half];out[i+k]=x+y;out[i+k+half]=x-y
                    l*=2
                vals.append([z.real for z in out])
            return [x+arb(0,dm(h*abs(y)+h**2*abs(z)/2+h**3*third/6)) for x,y,z in zip(*vals)]
        ge=series(G,2,den**2);test=series(T,6,den**6*sq.denominator);ori=series(O,3,den**3)
        lower=[math.inf]*3;upper=[0.,0.];sign=None;unresolved=0
        for g,t,o in zip(ge,test,ori):
            if not g>0 or not t>0 or not(o>0 or o<0):unresolved+=1;continue
            s=1 if o>0 else -1
            if sign is None:sign=s
            if s!=sign:raise ArithmeticError("true old conormal branch changes")
            kn=(t/g**3).sqrt();kk=(rat(KG)**2+t/g**3).sqrt();sp=g.sqrt()
            lower=[min(i,rm(v)) for i,v in zip(lower,(sp,kk,kn))]
            upper=[max(i,dm(v)) for i,v in zip(upper,(sp,kk))]
        if not unresolved:return dict(full_circle_boxes_visited=m,positive_leaves=m,speed_lower=lower[0],speed_upper=upper[0],
          curvature_lower=lower[1],curvature_upper=upper[1],new_absolute_normal_curvature_lower=lower[2],inward_root=sign,
          method="exact integer Laurent products of the speed squared, signed triple and curvature gap; directed radix 2 FFT and cubic Taylor tails")
        print("ACTUAL EXACT SCALAR RIM RECTANGLES",m,unresolved,flush=True)
    raise ArithmeticError(("new correlated scalar rim test has remaining cells",unresolved))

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

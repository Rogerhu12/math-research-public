"""Allocate the single unknown field energy over the actual meridian elements."""
import json,sys
from pathlib import Path
import numpy as np
from material_terminal_explicit_trial import geometry,combined_taylor
from material_terminal_joint_source import common_weights,SIGMA,RESERVE
from material_terminal_physical_remainder import cut_dual
from material_terminal_refined_source import one,sha

Y=1.267373e-12
Y0=1.268105e-12

# Rows encode magnitude, first supremum, first L2 coefficients for local
# energy and sqrt(width), then half-second coefficients in the same basis.
def add(*terms):return tuple(map(sum,zip(*terms)))

def mul(x,y):
    a,b,c,d,e,f=x;A,B,C,D,E,F=y
    take=b*(C*Y/3.47+D)<=B*(c*Y/3.47+d)
    return (a*A,b*A+a*B,c*A+a*C,d*A+a*D,
            a*E+e*A+np.where(take,b*C,B*c),a*F+f*A+np.where(take,b*D,B*d))

def product(*terms):
    x=(1.,0.,0.,0.,0.,0.)
    for t in terms:x=mul(x,t)
    return x

def fun(x,v,f,g):
    _,b,c,d,e,h=x
    return v,f*b,f*c,f*d,f*e+g*b*c,f*h+g*b*d

def rows(nodes,lo,hi,W,outer,eta):
    U=1.003;iw=1/lo
    p,a,C,M=[np.where(outer,l,r) for l,r in zip((.795,.016,3.863,.074),(1.515,.516,7.53,1.145))]
    g=(1.235*eta)*(nodes[1:]>=4.647299)
    du=(24.2*eta)*((nodes[1:]>=4.647299)&(nodes[:-1]<=6.757001))
    ht=np.min([1.065*(9.644*Y0*iw/np.sqrt(2.**-k)+hi*.000030*2.**-k/2)
               for k in range(4,18)],axis=0)+1.901e-12*iw
    ha=81*Y*iw
    def slope(base,s):return base,s+g*base,iw,g*base,g*iw,g*g*base/2
    def second(base,k,conn):
        field=(138+U)*iw**2
        term=du*k*iw
        sup=np.minimum(.000034,(138*(ha if conn else ht)+U*(ht if conn else ha))*iw)
        return (base,sup+term+2*g*(base+conn),field,term+2*g*(base+conn),
                du*iw**2+2*g*field,2*g*term+2*g*g*(base+conn))
    A=slope(a,ha);P=slope(p,ht)
    C=second(C,p,1);M=second(M,a,0)
    w=(hi,hi*g,0.,hi*g,0.,hi*g*g/2)
    u=(U,du,0.,du,0.,0.)
    v=(10.1,4.6*Y,2.,0.,0.,0.)
    S=add(v,mul(A,A));T=add(S,mul(P,P))
    r=np.sqrt(W)*(1-2e-11);sq=fun(T,3.2,1/(2*r),1/(8*r**3))
    ir=fun(T,1/r,1/(2*r*W),3/(8*r*W**2))
    inv=lambda t:fun(t,1/W,1/W**2,1/W**3)
    I=inv(S);J=inv(v)
    rad=add(product(w,P,C,I,ir),product(u,sq,I))
    ang=add(product(w,P,M,I,ir),product(w,A,sq,I,J))
    val=add(product(w,w,sq,J,J),product(w,J,add(mul(P,rad),mul(A,ang))))
    return [np.column_stack([s[k] for s in (rad,ang,val)])*(1+2e-9)+1e-140 for k in (4,5)]

def allocated(A,B,E):
    # Per cell ||r_i||^2 <= a_i e_i^2 +2 b_i e_i+c_i, sum e_i^2<=E^2.
    a=np.sum(A*A,axis=1);b=np.sum(A*B,axis=1);c=np.sum(B*B)
    am=np.max(a)*(1+1e-10)
    values=[(np.sqrt(am)*E+np.sqrt(c))**2]
    for k in range(-12,20):
        L=(1+2.**k)*am
        values.append(L*E**2+c+np.sum(b*b/(L-a*(1+2e-12))))
    return float(np.sqrt(min(values))*(1+1e-8)+1e-140)

def run(root,notes):
    src=one(root,"known-taylor-local.npz")
    assert sha(src)=="314523224c6b86f698f433886bdd6fc6130f7946cf6e1d6f502d4d19b886cd41"
    with np.load(src) as a:n=a["nodes"]
    h=np.diff(n);w=common_weights(root,n)
    md=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    lo,hi,W,outer,_=geometry(n,md)
    fee=cut_dual(w,h,np.array([1.314400e-17,9.551039e-18]))
    known=combined_taylor(n,lo,hi,W,outer,None,None,None,1.,0.)
    kc=np.sqrt(np.sum(known**2/w))*(1+1e-8)+2e-23/np.sqrt(RESERVE)
    data=[]
    for k in range(16):
        loeta=k/16;hieta=(k+1)/16
        E=Y*np.sqrt(1-loeta**2)*(1+1e-10)
        A,B=rows(n,lo,hi,W,outer,Y*hieta/16)
        B*=np.sqrt(h)[:,None]*(1+1e-11)
        weak=allocated(A,B,E)+2.270e-17
        retained=allocated(A/np.sqrt(w),B/np.sqrt(w),E)+fee
        z=np.column_stack([np.ones(len(h)),1062*h/11,h/11])/np.sqrt(.0998)
        complementary=allocated((A*z).sum(axis=1)[:,None],(B*z).sum(axis=1)[:,None],E)
        norm=np.hypot(retained+kc,np.sqrt(306)*(complementary+3.037795e-18))/np.sqrt(SIGMA)
        total=norm+3.550179e-8+1.346e-13+Y+(1.995410e-17+2.516927e-18+1.230041e-17)*1e15/469571
        data.append([weak,retained,complementary,total])
    print(json.dumps(dict(state="actual matched R596, single disjoint field budget",
        knownRetained=kc,cutRetained=fee,energy=Y,meridianEnvelope=np.max(data,axis=0).tolist(),slices=data)),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]),Path(sys.argv[2]))

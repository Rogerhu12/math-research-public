"""Exact integer center frames for comparison with the true matched period."""
from fractions import Fraction as F
import numpy as np

S=1<<80
PI=(3141592653589793238462643383279502884197*S)//10**39
def cut(a,b):
    return a//b if a>=0 else -((-a)//b)
def mul(a,b):
    return cut(a*b,S)
def integer(x):
    return cut(x.numerator*S,x.denominator)

def cosine(x):
    value=term=S
    argument=-mul(x,x)
    for j in range(1,17):
        term=cut(mul(term,argument),2*j*(2*j-1))
        value+=term
    return value

def frame_samples(B,keep=0):
    count=65536
    rho=integer(F(".358080077628"))
    p=integer(F("1.0000284840576"))
    c0,eta=integer(F(".0015")),integer(F(".1"))
    step=cut(2*PI,3*count)
    rstep=mul(step,rho)
    Fm=[S,0,0,0,S,0,0,0,S]
    pos=[0,0,0];mean=[0,0,0];all_frames=[];all_positions=[]
    for j in range(count):
        if keep and j%(count//keep)==0:
            all_frames.append(Fm.copy());all_positions.append(pos.copy())
        x=cut(PI*(2*j+1),count)
        if x>PI:x-=2*PI
        y=cut(PI,2)-x
        if y>PI:y-=2*PI
        c=mul(c0,S+mul(eta,cosine(x)))
        q=cut(mul(rho,c)*S,p);q=mul(q,q)
        Z=mul(step,mul(p,S+cut(q,2)-cut(mul(q,q),8)+cut(mul(mul(q,q),q),16)))
        X=mul(step,mul(rho,mul(B,cosine(y))))
        old_t=(Fm[0],Fm[3],Fm[6])
        for i in (0,3,6):
            a,b,c=Fm[i:i+3]
            for k in (1,2,3,4):
                a,b,c=cut(mul(Z,b),k),cut(-mul(Z,a)+mul(X,c),k),cut(-mul(X,b),k)
                Fm[i]+=a;Fm[i+1]+=b;Fm[i+2]+=c
        for i in range(3):
            next_p=pos[i]+cut(mul(rstep,old_t[i]+Fm[3*i]),2)
            mean[i]+=pos[i]+next_p
            pos[i]=next_p
    trace=F(Fm[0]+Fm[4]+Fm[8],S)
    if not keep:
        return trace
    def real(array):
        return np.asarray(array,dtype=float)/float(S)
    return (trace,real(all_frames).reshape(-1,3,3),real(all_positions),
            real(Fm).reshape(3,3),real(pos),real(mean)/(2*count))

def guarded_samples(keep):
    low=frame_samples(integer(F(".08452545")))
    high=frame_samples(integer(F(".08452745")))
    print("high-resolution nominal Frenet period signs",low,high,float(low),float(high),flush=True)
    assert low<F("-2.46e-9") and high>F("2.43e-9")
    return frame_samples(integer(F(".08452645")),keep)

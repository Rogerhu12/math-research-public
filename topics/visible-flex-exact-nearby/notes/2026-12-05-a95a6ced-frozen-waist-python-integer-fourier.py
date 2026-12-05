"""Outward fixed-point Fourier bounds for the R392/R395 frozen waist.

Every Fourier amplitude printed is the sum of absolute cosine coefficients
with the indicated physical-frequency weight. The angle in this program is
the raw preimage r under psi; k has physical frequency 2*k, period pi.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Fr

BITS=156
S=1<<BITS
EPS=Fr(11,500)
Q=Fr(3,20)
PSI=list(map(Fr,['.025787485927693726','-.01396476898176856','-.009436620122505223',
                 '-.004508596104744795','-.0004251855697270804',
                 '.002526516656604447','.0006175430231490779']))


def up(a,b):
    return -((-a)//b)


def atan_bounds(n):
    s=Fr(0); k=0
    while True:
        term=Fr((-1)**k,(2*k+1)*n**(2*k+1))
        if abs(term)*S<Fr(1,100):
            return min(s,s+term),max(s,s+term)
        s+=term; k+=1


def pi_bounds():
    p,q=atan_bounds(5); r,s=atan_bounds(239)
    return 16*p-4*s,16*q-4*r


def decimal_cover(w,digits=14):
    scale=10**digits
    k=up(w.numerator*scale,w.denominator)
    return f'{k//scale}.{k%scale:0{digits}d}'


def to_fixed(x):
    return x.numerator*S//x.denominator


def cubert_floor(n):
    lo=0; hi=1<<((n.bit_length()+2)//3)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**3<=n: lo=m
        else: hi=m
    return lo


def triangle_B():
    # 3 * integral (3-3*y^3+y^6)^(-2/3) dy. Factor off 2.
    # A_j is the integral of (-1+3*y^3-y^6)^j, with exact integral.
    poly=[1]; coeff=Fr(1); partial=Fr(0)
    for j in range(BITS+12):
        partial+=coeff*sum((Fr(v,3*i+1) for i,v in enumerate(poly)),Fr())/(2**j)
        out=[0]*(len(poly)+2)
        for i,v in enumerate(poly):
            out[i]-=v;out[i+1]+=3*v;out[i+2]-=v
        poly=out; coeff*=Fr(3*j+2,3*j+3)
    tail=Fr(2,2**(BITS+12))
    crt=cubert_floor(4*S**3)
    return 3*(partial-tail)*S/(crt+1),3*(partial+tail)*S/crt


def exp_neg(exponent):
    """Bound exp(-r), r rational and nonnegative, by dyadics of denominator S."""
    if exponent>=BITS:
        # e^(-BITS) <= 2^(-BITS).
        return 0,1
    highbits=3*BITS
    hscale=1<<highbits; n=1<<BITS
    x=exponent/(n)
    base=1-x; lb=base.numerator*hscale//base.denominator
    rec=1/(1+x); ub=up(rec.numerator*hscale,rec.denominator)
    # (1-x)^n <= exp(-n*x) <= (1+x)^(-n).
    for _ in range(BITS):
        lb=lb*lb//hscale; ub=up(ub*ub,hscale)
    return lb>>(2*BITS),up(ub,1<<(2*BITS))


def bump_enclosure(i,count,pilo,pihi):
    lowangle=pilo*i/(count*EPS); highangle=pihi*i/(count*EPS)
    if lowangle>=1: return 0,0
    lower=0 if highangle>=1 else exp_neg(1/(1-highangle**2))[0]
    upper=exp_neg(1/(1-lowangle**2))[1]
    return lower,upper


def fixed_real_fft(data):
    """Nearest-dyadic radix-two FFT of real inputs, returned unnormalized."""
    n=len(data); log=n.bit_length()-1; assert n==1<<log
    r=data.copy(); y=[0]*n; j=0
    for i in range(1,n):
        h=n>>1
        while j&h: j^=h; h>>=1
        j^=h
        if i<j:r[i],r[j]=r[j],r[i]
    cs=-S; sn=0; m=2
    while m<=n:
        if m==4: cs=0; sn=S
        elif m>4:
            cs=math.isqrt((S+cs)*S//2)
            sn=sn*S//(2*cs)
        wr=S; wi=0
        for j in range(m//2):
            for i in range(j,n,m):
                k=i+m//2
                tr=(wr*r[k]-wi*y[k]+S//2)//S
                ti=(wr*y[k]+wi*r[k]+S//2)//S
                r[k]=r[i]-tr; y[k]=y[i]-ti
                r[i]+=tr;y[i]+=ti
            wr,wi=(wr*cs+wi*sn+S//2)//S,(wi*cs-wr*sn+S//2)//S
        m*=2
    return r


def row_bounds(count):
    assert count>=1<<16
    U=count//4
    lo,hi=pi_bounds(); data=[0]*count; width=0
    for i in range(count//2+1):
        if lo*i>=count*EPS:break
        a,b=bump_enclosure(i,count,lo,hi)
        width=max(width,b-a)
        data[i]=data[-i%count]=(a+b)//2
    transform=fixed_real_fft(data)
    # In complex modulus a stage twiddle is within 10*N/S of its exact
    # value. Unit-circle multiplication of an exact partial transform costs
    # <= 10*N/S times the stage input's modulus, <= the block length.
    # Divide the stage error by the block length before adding consecutive
    # stage errors. The product of (1+10*N/S)^log N is below 2.
    rounding=2*count*(width+2+12*count*(count.bit_length()-1))
    assert (1+Fr(10*count,S))**(count.bit_length()-1)<2
    # Exact periodic alias on the quarter grid. normalized raw integrals
    # have |I_k| <= 2*sqrt(2)*eps/pi exp(-sqrt(2*eps*|k|)).
    # For |k|<=N/4, |k+jN|>=3|j|N/4; the nonzero sum <=
    # 2*exp(-b)*(1+2*(b+1)/b^2), b=sqrt(3*eps*N/2).
    # 2*sqrt(2)*eps/pi<eps and the bracket is <2.
    b=math.isqrt((3*EPS*count/2).numerator//(3*EPS*count/2).denominator)
    assert b>=4
    expbound=exp_neg(Fr(b))[1]
    alias=up(4*EPS.numerator*count*expbound,EPS.denominator)
    rad=rounding+alias
    denlo=transform[0]-rad; denhi=transform[0]+rad
    assert denlo>0
    blo,bhi=triangle_B()
    # Keep recurrence for the binomial coefficient in fixed point: both
    # endpoints are outward, no thousands-of-digits rational products.
    clo=chi=S; rows=[]
    for k in range(1,U+1,3):
        j=(k-1)//3
        h0,h1=transform[k]-rad,transform[k]+rad
        vl=Fr(max(0,abs(transform[k])-rad)*clo,denhi*k*S)/bhi
        vh=Fr((abs(transform[k])+rad)*chi,denlo*k*S)/blo
        sign=(-1)**j
        if h1<0:sign=-sign
        iff=h0<=0<=h1
        if iff: alo,ahi=-vh,vh
        elif sign>0:alo,ahi=vl,vh
        else:alo,ahi=-vh,-vl
        rows.append((k,to_fixed(alo),to_fixed(ahi)+1))
        clo=clo*(3*j+2)//(3*j+3)
        chi=up(chi*(3*j+2),3*j+3)
    return rows,b,rad,denlo,U


def main():
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument('--log-size',type=int,default=18)
    parser.add_argument('--limits',nargs='+',type=int,default=[1024,2048,4096,8192,16384])
    args=parser.parse_args(); count=1<<args.log_size
    rows,b,rad,denlo,U=row_bounds(count)
    first={k:(Fr(a,S),Fr(d,S)) for k,a,d in rows if k<=7}
    ml=mh=Fr(0)
    for k,e in enumerate(PSI,1):
        a,d=first.get(k,(0,0))
        v,w=2*k*e*a,2*k*e*d
        ml+=min(v,w);mh+=max(v,w)
    lam=Q/(1-mh)
    for cutoff in args.limits:
        assert cutoff<U
        # Exact f-zero cosine amplitudes have Wiener total 2. The multiplier
        # denominator integral is >= 2/5: on |t|<=1/2 it is >=exp(-4/3)
        # and on 1/2<=|t|<=3/4 >=exp(-16/7). For a simpler unconditional
        # lower bound just use exp(-4/3)>1/4 on the unit-length middle.
        # Thus normalized kernel multiplier <= 12 exp(-sqrt(eps*2*k)).
        n0=2*(U+1)
        br=math.isqrt((EPS*n0).numerator//(EPS*n0).denominator)
        ex=Fr(exp_neg(Fr(br))[1],S)
        out=[]
        for order in range(4):
            # n^j exp(-sqrt(eps*n)) decreases when sqrt(eps*n)>=2*j.
            assert br>=2*order
            finite=sum(2*max(abs(a),abs(d))*(2*k)**order for k,a,d in rows if k>cutoff)
            remainder=24*Fr(n0**order)*ex
            out.append(decimal_cover(lam*(Fr(finite,S)+remainder),20))
        print(json.dumps(dict(cutoff=cutoff,raw_frequency_limit=2*cutoff,
                  rho_raw_Wiener_tails_order_0_through_3=out)))
    digest=hashlib.sha256()
    for row in rows:digest.update((','.join(map(str,row))+'\n').encode())
    print(json.dumps(dict(log_grid=args.log_size,bits=BITS,alias_sqrt_lower=b,
          fixed_FFT_radius_relative=decimal_cover(Fr(rad,denlo),38),
          normalized_mean_lower=str(float(ml)),normalized_mean_upper=str(float(mh)),
          coefficient_interval_sha256=digest.hexdigest())))


if __name__=='__main__':
    main()

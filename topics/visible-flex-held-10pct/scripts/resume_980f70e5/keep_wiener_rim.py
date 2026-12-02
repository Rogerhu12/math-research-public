"""Outward Laurent/interval/alias bounds for every Fourier coefficient needed by the exact keep Cauchy collar."""
import argparse,math
from fractions import Fraction as Q
from pathlib import Path
from keep_rim_laurent import L,dot,cross,weights
from keep_codazzi_collar import sha,read,en,root
from radial_exact_periodic_collar import I,CAP,Z,ONE,TWO

def upper_exp_decay(x):
    assert x>=0
    # Positive Taylor sum below exp(x), outward rational reciprocal.
    n=240
    t=s=Q(1)
    for j in range(1,n+1):t*=x/j;s+=t
    return Q(-((-s.denominator*CAP)//s.numerator),CAP)

def grid(N):
    c=Z
    for _ in range(N.bit_length()-3):c=((ONE+c)/TWO).sqrt()
    s=(ONE-c*c).sqrt();u,v=ONE,Z;C=[];S=[]
    for _ in range(N):
        C.append(u);S.append(v);u,v=u*c-v*s,v*c+u*s
    assert u.l<=CAP<=u.r and v.l<=0<=v.r
    return C,S

def evaluate(z,C,S):
    """Real Laurent evaluation on exact roots of unity with integer directed endpoints."""
    assert z.i[z.m]==0;w=[]
    for k in range(1,z.m+1):
        ar=int(z.r[z.m+k]);ai=int(z.i[z.m+k]);assert int(z.r[z.m-k])==ar and int(z.i[z.m-k])==-ai
        if ar:w.append((k,2*ar,C))
        if ai:w.append((k,-2*ai,S))
    rows=[];N=len(C)
    for j in range(N):
        l=u=int(z.r[z.m])*CAP
        for k,c,tab in w:
            g=tab[k*j%N];d,e=c*g.l,c*g.r;l+=min(d,e);u+=max(d,e)
        rows.append(I(l//z.d,-((-u)//z.d)))
    return rows

def loghalf(u):
    a=(u-ONE)/(u+ONE);al=max(abs(a.l),abs(a.r))
    assert al<CAP//2
    v=a;s=a;b=a*a
    for j in range(1,64):v=v*b;s=s+v/I.exact(2*j+1)
    # |sum_{j>=64} a^(2j+1)/(2j+1)| <= (1/2)^129*4/(3*129)<2^-128.
    return I(s.l-1,s.r+1)

def main(a):
    raw=read(a.rim);dom=read(a.domain);assert sha(a.rim)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3'
    assert sha(a.domain)=='71955e018a20256d7251b69a7e8bc0aea9114badf81794e2557c28c465737dd2'
    xy=tuple(raw[k] for k in ('x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'))
    hx=lambda z:Q(float.fromhex(z))
    R,W=map(hx,(raw['R_hex'],raw['W_hex']));E=1+W*W
    zero=[Q(0)]*177
    def terms(k,v):
        z=zero.copy()
        for j,b in zip(k,v,strict=True):z[j]=hx(b)
        return z
    C=[L.trig(terms(raw['odd'],xy[0]),zero),L.trig(zero,terms(raw['odd'],xy[1])),L.trig(terms([0]+raw['even'],[raw['z_mean_hex']]+xy[2]),zero)]
    d=[x.deriv() for x in C];dd=[x.deriv() for x in d];ddd=[x.deriv() for x in dd]
    P=dot(d,d);h=cross(d,dd);H=dot(h,h);J=dot(h,ddd);A=3*P.deriv()*H-P*H.deriv()
    pl=Q('.29499963')**2;mul=Q('.2949997287');muh=Q('.2950002828');gap=Q('.0019940556')
    assert dom['source_speed_range'][0]>float(root(pl))+1e-11 and dom['scaled_curvature_condition'][0]>float(gap)+1e-12
    assert dom['mean_speed_range'][0]>float(mul)+1e-12 and dom['mean_speed_range'][1]<float(muh)-1e-12
    shi=Q(3,40);s0=Q(7,200);N=2048;K=640;assert N>2*K
    m2=(mul*mul+muh*muh)/2;dm2=(muh*muh-mul*mul)/2;Qc=E*m2*H-P*P*P
    w=weights(shi,max(z.m for z in (P,H,J,A,Qc)));dw=[v-1 for v in w]
    pmin=pl-P.norm(dw);hmin=(1+gap)*pl**3/(E*muh*muh)-H.norm(dw)
    qmin=gap*pl**3-Qc.norm(dw)-E*dm2*H.norm(dw)
    assert min(pmin,hmin,qmin)>0
    Pu=P.norm(w);qu=Qc.norm(w)+E*dm2*H.norm(w);hu=H.norm(w)
    nlo=root(qmin)/(root(E,True)*Pu*root(Pu,True));nhi=root(qu,True)/(root(E)*pmin*root(pmin))
    mupl=root(E,True)*muh*(A.norm(w)/(2*hmin*root(qmin))+J.norm(w)/hmin)
    # |Im log(-16n)| <= pi and 1/4<|16n|<4, since the chosen P,Q branches are in right halfplanes.
    assert 16*nlo>Q(1,4) and 16*nhi<4
    bound=Q(64);assert mupl/nlo<bound and 2+4<bound
    cos,sin=grid(N);pv=evaluate(P,cos,sin);hv=evaluate(H,cos,sin);av=evaluate(A,cos,sin);jv=evaluate(J,cos,sin)
    speed=[u.sqrt() for u in pv];mean=sum(speed,Z)/I.exact(N)
    dns=upper_exp_decay(shi*N);alias=2*root(Pu,True)*dns/(1-dns);eps=I.exact(alias)
    true_mu=I(mean.l-eps.r,mean.r+eps.r);assert true_mu.r-true_mu.l<10**7
    ei=I.exact(E);e=ei.sqrt();mu2=true_mu*true_mu;F=[];V=[]
    for p,Hv,a0,j in zip(pv,hv,av,jv,strict=True):
        q=ei*mu2*Hv-p*p*p;sr=q.sqrt();pp=p*p.sqrt()
        F.append(loghalf(I.exact(256)*q/(ei*p*p*p)))
        V.append(ei*true_mu*pp/Hv*(j/sr-a0/(TWO*q)))
    # Real f even and pi-periodic; v odd and pi-periodic, directly from the three raw Cartesian parities.
    # Each one-sided DFT includes the entire real sample uncertainty.
    def dft(rows,k,tab):
        l=u=0
        for j,v in enumerate(rows):
            t=tab[(j*k)%N];edges=(v.l*t.l,v.l*t.r,v.r*t.l,v.r*t.r);l+=min(edges);u+=max(edges)
        return max(abs(Q(l,N*CAP**2)),abs(Q(u,N*CAP**2)))
    # weights() at this small s would overestimate exp(640*s) by a factor 1.50.
    # Subdivide each exponent before rational outward rounding.
    ww=weights(s0/64,64*K)[::64]
    delta=shi-s0;last=upper_exp_decay(delta*(K+1));g=1/(1-upper_exp_decay(delta))
    tail=2*bound*last*g;tail1=2*bound*last*((K+1)*g+(g-1)*g)
    dalias=2*bound*upper_exp_decay((N-K)*shi)/(1-dns)
    def norms(rows,tab):
        z=dz=Q(0)
        for k in range(0,K+1,2):
            c=(dft(rows,k,tab)+dalias)*(1 if k==0 else 2)*ww[k]
            z+=c;dz+=k*c
        return z+tail,dz+tail1
    f,df=norms(F,cos);v,dv=norms(V,sin)
    # c=mu/sqrt(P); estimate this full raw-coordinate Wiener multiplier by a binomial norm series.
    Pmean=Q(int(P.r[P.m]),P.d);fluct=(P-Pmean).norm(w)
    c0=muh/root(Pmean-fluct);assert c0<Q('1.00001')
    output=dict(source=sha(Path(__file__)),rim=sha(a.rim),domain=sha(a.domain),metric=dom['metric'],collar=sha(a.collar),
            s0=str(s0),larger_strip=str(shi),trapezoid=N,highest_retained_raw_frequency=K,large_strip_bound=str(bound),
            P_real_lower=en(pmin),H_real_lower=en(hmin),Q_real_lower=en(qmin),precise_mu_lower=en(Q(true_mu.l,CAP)),precise_mu_upper=en(Q(true_mu.r,CAP)),
            omitted_Wiener_tail=en(tail),omitted_derivative_tail=en(tail1),per_coefficient_alias_abs=en(dalias),
            f_Wiener=en(f),df_Wiener=en(df),v_Wiener=en(v),dv_Wiener=en(dv),c_Wiener=en(c0))
    assert sha(a.collar)=='196f47ce36c4c91b097d6c8459471c0e047a9b2be061d200b6fcde759b6d0b39'
    a.out.write_text(__import__('json').dumps(output,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('rim','domain','collar','out'):p.add_argument('--'+key,type=Path,required=True)
    main(p.parse_args())

"""Bind the full analytic keep boundary to the signed first Hermite row by rigorous DFT and tail bounds."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from keep_rim_laurent import L,dot,cross,weights
from keep_codazzi_collar import sha,read,en,root
from keep_wiener_rim import grid,evaluate,upper_exp_decay
from radial_exact_periodic_collar import I,CAP,Z,TWO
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
    shi=Q(3,40);s0=Q(11,200);N=2048;K=912;assert N>2*K
    m2=(mul*mul+muh*muh)/2;dm2=(muh*muh-mul*mul)/2;Qc=E*m2*H-P*P*P
    w=weights(shi,max(z.m for z in (P,H,J,A,Qc)));dw=[v-1 for v in w]
    pmin=pl-P.norm(dw);hmin=(1+gap)*pl**3/(E*muh*muh)-H.norm(dw)
    qmin=gap*pl**3-Qc.norm(dw)-E*dm2*H.norm(dw)
    assert min(pmin,hmin,qmin)>0
    Pu=P.norm(w);qu=Qc.norm(w)+E*dm2*H.norm(w);hu=H.norm(w)
    nlo=root(qmin)/(root(E,True)*Pu*root(Pu,True));nhi=root(qu,True)/(root(E)*pmin*root(pmin))
    mupl=root(E,True)*muh*(A.norm(w)/(2*hmin*root(qmin))+J.norm(w)/hmin)
    # The larger-strip analytic bounds cover all omitted Fourier modes.
    assert 16*nlo>Q(1,4) and 16*nhi<4
    bound=Q(64);assert mupl/nlo<bound and 2+4<bound
    cos,sin=grid(N);pv=evaluate(P,cos,sin);hv=evaluate(H,cos,sin);av=evaluate(A,cos,sin);jv=evaluate(J,cos,sin)
    speed=[u.sqrt() for u in pv];mean=sum(speed,Z)/I.exact(N)
    dns=upper_exp_decay(shi*N);alias=2*root(Pu,True)*dns/(1-dns);eps=I.exact(alias)
    true_mu=I(mean.l-eps.r,mean.r+eps.r);assert true_mu.r-true_mu.l<10**7
    ei=I.exact(E);e=ei.sqrt();mu2=true_mu*true_mu;F=[];V=[]
    for p,Hv,a0,j in zip(pv,hv,av,jv,strict=True):
        q=ei*mu2*Hv-p*p*p;sr=q.sqrt();pp=p*p.sqrt()
        F.append(e*pp/(I.exact(16)*sr))
        V.append(ei*true_mu*pp/Hv*(j/sr-a0/(TWO*q)))
    # b is even, v is odd, and each is pi-periodic by the raw Cartesian parities.
    # Each one-sided DFT includes the entire real sample uncertainty.
    def dft(rows,k,tab,sign,reference):
        l=u=0
        for j,v in enumerate(rows):
            t=tab[(j*k)%N];edges=(v.l*t.l,v.l*t.r,v.r*t.l,v.r*t.r);l+=min(edges);u+=max(edges)
        l,u=Q(l,N*CAP**2),Q(u,N*CAP**2)
        if sign<0:l,u=-u,-l
        return max(abs(l-reference),abs(u-reference))
    ww=weights(s0/64,64*K)[::64];delta=shi-s0;last=upper_exp_decay(delta*(K+1));g=1/(1-upper_exp_decay(delta))
    import numpy as np
    with np.load(a.reference) as src:
        ref=src['y'][0];assert Q(src['r'][0])==R and not ref[1,0]
    def signed(rows,tab,sign,mm,cb):
        tail=2*cb*last*g;dalias=2*cb*upper_exp_decay((N-K)*shi)/(1-dns);z=Q(0)
        for k in range(0,K+1,2):
            w=Q(ref[mm,k//2]) if k//2<ref.shape[1] else Q(0)
            z+=(dft(rows,k,tab,sign,w)+dalias)*(1 if k==0 else 2)*ww[k]
        return {a:en(b) for a,b in [('retained_error',z),('all_omitted_raw_tail',tail),('full_error',z+tail)]}
    assert 1/(16*nlo)<4
    out=dict(source=sha(Path(__file__)),raw=sha(a.rim),reference=sha(a.reference),s0=str(s0),outer_strip=str(shi),sample_count=N,last_frequency=K,b_error=signed(F,cos,1,0,Q(4)),v_error=signed(V,sin,-1,1,bound));a.out.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();[p.add_argument('--'+q,type=Path,required=True) for q in ('rim','domain','reference','out')];main(p.parse_args())

"""Price the true shifted-angle finite and complementary rows of the new four signed terminal columns."""
import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path

import flint
import numpy as np


def sha(x):
    return hashlib.sha256(x).hexdigest()


def canonical(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()


def A(x):
    r=F(x)
    return flint.arb(r.numerator)/r.denominator


def up(x):
    k=int((x*(1<<90)).upper().ceil().unique_fmpz())
    return F(k,1<<90)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--work',type=Path,required=True);args=p.parse_args();work=args.work
    flint.ctx.prec=192
    n=2048
    p=Path(__file__).with_name('astra-fa7bea82-waist-four-natural-terminal.bin.gz')
    z=p.read_bytes();raw=gzip.decompress(z)
    assert (len(z),sha(z))==(12097,'43e890aefdccd51d251878ccb4d6434c898a48c096200e271819ead8f4dffd2e')
    assert (len(raw),sha(raw))==(12320,'ced1996cb9331044a56f1a81402e39f90f7a6a1720ce4b0ed1cada95f2d6ea14')
    st=np.frombuffer(raw,'<f8').reshape(385,4)
    host='source/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-final-phase-root-sliver-and-transport-contract-native.json.gz'
    hb=(work/host).read_bytes();assert sha(hb)=='1910bdc2ee84cd23a7a92d94689d8cd90a3a5c25cf56caa3cc585159a9c5af43'
    hs=list(map(F,json.loads(gzip.decompress(hb))['exact_H_sine_coefficients']))[:4]
    psi=[];der=[]
    for i in range(n):
        x=flint.arb.pi()*i/(2*n)
        psi.append(x+sum(A(s)*(4*j*x).sin() for j,s in enumerate(hs,1)))
        der.append(1+sum(4*j*A(s)*(4*j*x).cos() for j,s in enumerate(hs,1)))
    tau=A('1/32')
    d=sum(4*j*A(abs(s))*(4*j*tau).exp() for j,s in enumerate(hs,1))
    h=sum(A(abs(s))*(4*j*tau).exp() for j,s in enumerate(hs,1));assert d<A('.03')
    rt=flint.arb(2).sqrt()
    y=[];cols=[];sc=[]
    for k in range(4):
        s=(1+A(4*(97+k))**2)**(A(2)/3);sc.append(s)
        a=[-A(float(z))*s/(4*j) for j,z in enumerate(st[:192,k],1)]
        coeff=[flint.acb(0)]*n
        for j,aj in enumerate(a,1):coeff[j]=coeff[-j]=flint.acb(aj/rt)
        y.append([val.real for val in flint.acb.dft(coeff)]);cols.append(a)
    # The full squared norm of U_Phi^-1 f is the real-axis integral of f^2/Phi'.
    # The following weighted sums bound both infinite alias rays of each integrand.
    L1=[rt*sum(abs(x)*(4*j*tau).exp() for j,x in enumerate(a,1)) for a in cols]
    multiplier=2/(4*n*tau).exp()/(1-(-4*n*tau).exp())
    ddisp=A('.000000246')*(4*96)/A('.983').sqrt()
    total2=[];moments=[[] for _ in cols];merr=[[] for _ in cols]
    for k in range(4):
        a=cols[k];f=y[k];norm=sum(u**2 for u in a).sqrt()
        num=sum(t*t/z for t,z in zip(f,der))/n
        diff=norm**2*A('.0000111')/A('.983')**2
        total2.append(num+L1[k]**2/(1-d)*multiplier+diff)
    for j in range(1,97):
        phase=[rt*(4*j*t).cos() for t in psi]
        for k,f in enumerate(y):
            s=sum(a*b for a,b in zip(f,phase))/n
            err=L1[k]*rt*(4*j*(tau+h)).exp()*multiplier
            mid=float(s.mid());merr[k].append(abs(s-A(mid))+err)
            moments[k].append(mid)
    results=[]
    binfile=np.array(moments,dtype='<f8').T.copy().tobytes()
    (work/'four-natural/centered-low.bin').write_bytes(binfile)
    for k,a in enumerate(cols):
        norm=sum(x*x for x in a).sqrt()
        low0=sum(A(vv)**2 for vv in moments[k]).sqrt()
        err=sum(x*x for x in merr[k]).sqrt()+ddisp*norm
        assert low0>err
        high=(total2[k]-(low0-err)**2).sqrt()
        assert high.is_finite()
        raw96=sum(x*x for x in a[:96]).sqrt();rawhi=sum(x*x for x in a[96:]).sqrt()
        mean=abs(A(float(st[192,k])))*sc[k]*A('.681')
        vals={'raw':norm,'raw_low':raw96,'raw_high':rawhi,'centered_low_error':err,
              'centered_high':high,'b_high':A('.73524954')*high,'each_mean':mean}
        results.append({j:str(up(x)) for j,x in vals.items()})
        print(k+97,*[str(vals[j]) for j in ('raw_low','raw_high','b_high','centered_low_error','each_mean')],flush=True)
    out=canonical({'source':sha(Path(__file__).read_bytes()),'trial':sha(z),'chart':sha(hb),'low_bin':sha(binfile),'per_column':results})
    (work/'four-natural/chart.json').write_bytes(out);print(len(out),sha(out),flush=True)


if __name__=='__main__':
    main()

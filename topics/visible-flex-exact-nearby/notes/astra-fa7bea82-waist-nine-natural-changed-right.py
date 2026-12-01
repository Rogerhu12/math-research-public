"""Receive the genuine changed input on nine natural labels and the full complement."""
import argparse,gzip,hashlib,json
from fractions import Fraction as F
from pathlib import Path
from flint import acb,arb,ctx


def sha(data):return hashlib.sha256(data).hexdigest()
def A(x):
    a=F(x);return arb(a.numerator)/a.denominator
def output(a):return str(F(int((a*(1<<98)).upper().ceil().unique_fmpz()),1<<98))
def main():
    p=argparse.ArgumentParser()
    for key in ('work','odd','gamma','short-beta'):p.add_argument('--'+key,type=Path,required=True)
    args=p.parse_args();ctx.prec=208
    chart=(args.work/'four-natural/full-negative.json').read_bytes()
    assert sha(chart)=='09363f250bfb8a511137d70dbc3aad216ed00e70d02e4f62bdaeb09c45923ba0'
    front=json.loads(chart)['individual']
    raw=gzip.decompress(args.odd.read_bytes())
    assert len(raw)==434464 and sha(raw)=='a83613423f78828b55e83252ea7b66cc36c8e0d93ef5f08f369c60016742eaa7'
    odd={int(j):A(F(v[1])) for j,v in json.loads(raw).items()};assert set(odd)==set(range(97,8192))
    stage=args.gamma.read_bytes()
    assert len(stage)==4421 and sha(stage)=='c51b07ca3bd78422f4655070f18e1d760aca9953423999fce94737a04ebc567e'
    q=json.loads(gzip.decompress(stage))['payload']['b1'];lo=q['first_Fourier_index']
    assert lo==-384 and len(q['coefficients'])==769 and q['noncircular_full_support'] and q['physical_angle_frequency_multiplier']==4
    coeff=[abs(acb(arb(z[0]),arb(z[1]))).upper() for z in q['coefficients']]
    def at(i):return coeff[i-lo] if lo<=i<=384 else A(0)
    proof=args.short_beta.read_bytes()
    assert sha(proof)=='6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a'
    zero=arb(0);Y=abs(zero.airy_ai(derivative=1))+A('.000919389')*abs(zero.airy_bi(derivative=1))
    ef=A('.571')*A('7.83');of=A('.571')*A('9.446614')
    even={}
    for j in range(101,481):
        n=A(4*j)
        r=sum((at(l-j)+at(-l-j))**2/(1+16*l*l) for l in range(1,97)).sqrt()
        even[j]=(1+n*n)**(A(2)/3)*n**(-A(1)/6)*Y*r*ef
    # The even row vanishes for j>480 by its exact support. The independent initial mean is zero.
    ot=(sum(odd[j]**2 for j in range(106,8192))+A('6.74e-17')**2).sqrt()
    et=sum(even[j]**2 for j in range(106,481)).sqrt()
    c=A('10.611')*A('1.00819')
    window=c*A('.078700858')
    distant=c*(A('1.419623')**2*A('.000625460'))**(A(1)/3)
    results={};added={}
    for tag,key in [('high','full_signed_left_high'),('raw','full_signed_raw'),('mean','full_signed_mean')]:
        def charge(o,e):
            if tag=='high':return o+e
            mixed=A(5).sqrt()*o/of+e/ef
            return mixed*(A('7.83')/A('.73524916') if tag=='raw' else A('8.120197'))
        b=[A(col[key]) for col in front]
        costs=[charge(odd[j],even[j]) for j in range(101,106)]
        added[tag]=list(map(output,costs));b+=costs
        qs=[x*(4*j)/(1+A(16*j*j))**(A(2)/3) for j,x in zip(range(97,106),b,strict=True)]
        f=window*sum(v*v for v in qs).sqrt();rem=distant*charge(ot,et)
        results[tag]=dict(front=output(f),tail=output(rem),whole=output(f+rem))
    results['normalized_low']=output(A('.876')*A(results['raw']['whole']))
    complete={'source':sha(Path(__file__).read_bytes()),'r266':sha(chart),'original_odd':sha(raw),'gamma':sha(stage),'short_beta':sha(proof),'natural_five':added,'odd_106':output(ot),'even_106':output(et),'outputs':results}
    out=(json.dumps(complete,sort_keys=True,separators=(',',':'))+'\n').encode()
    (args.work/'four-natural/nine-changed-right.json').write_bytes(out)
    print(len(out),sha(out),flush=True)
    for k,v in results.items():
        print(k,{t:float(F(z)) for t,z in v.items()} if isinstance(v,dict) else float(F(v)),flush=True)
    print('tail natural',float(ot),float(et),flush=True)
if __name__=='__main__':main()

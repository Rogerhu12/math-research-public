"""Original normalized target lift. The two saved members determine all coefficients."""
import argparse
import gzip
import hashlib
import importlib.util
import json
import subprocess
from fractions import Fraction as F
from pathlib import Path

import flint
import numpy as np


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def A(x):
    q = F(x)
    return flint.arb(q.numerator) / q.denominator


def require(ok, text):
    if not ok:
        raise ValueError(text)


def angular(t, repo):
    pub = t/'notes/2026-11-26-reflected-waist-rows-inputs.json'
    body = pub.read_bytes()
    require(hashlib.sha256(body).hexdigest() == 'be8da3e31973d9c3725a4dcb4834287a1add06121e3853ea4308b08b656fac05', 'complete original RW manifest')
    maps = {}
    for q in json.loads(body)['historical_inputs']:
        if q['role'] in ('K_native','H_native'):
            raw = subprocess.check_output(['git','-C',str(repo),'show',q['commit']+':'+q['path']])
            require(len(raw) == q['bytes'] and hashlib.sha256(raw).hexdigest() == q['sha256'], 'whole original H/K')
            maps[q['role']] = json.loads(gzip.decompress(raw))
    H,K = maps['H_native'],maps['K_native']
    hs,hc = [[F(v) for v in H['exact_H_'+k+'_coefficients']] for k in ('sine','cosine')]
    ks,kc = [[F(v) for v in K['exact_postcomposition_'+k+'_coefficients']] for k in ('sine','cosine')]
    require(len(hs)==len(hc)==24 and len(ks)==len(kc)==48,'all original harmonics')
    e0 = F('.000000221003')
    k0 = sum(abs(s)+abs(c) for s,c in zip(ks,kc))
    k1 = sum(4*j*(abs(s)+abs(c)) for j,(s,c) in enumerate(zip(ks,kc),1))
    h1 = sum(4*j*(abs(s)+abs(c)) for j,(s,c) in enumerate(zip(hs,hc),1))
    e = e0+sum(abs(x) for x in hs[4:])+k0
    ed = A(e0*128)/A(1).exp()+A(sum(4*j*abs(x) for j,x in enumerate(hs[4:],5))+k1*(1+h1))
    require(e<F('.000000246') and ed<A('.0000111') and h1<F('.017'),'full selected chart and odd trial errors')
    def displacement(m):
        return (A('.0000111') + A('1.017')*A('.000000246')*(4*m))/A('.983').sqrt()
    def far(m,n,tau):
        s,d=A(0),A(0)
        for j,coef in enumerate(hs[:4],1):
            q=A(abs(coef))*(A(4*j)*A(tau)).exp()
            s+=q
            d+=4*j*q
        return (1+d)*(4*m*s-A(4*(n+1-m))*A(tau)).exp()+displacement(m)
    # Real orthonormal cosines in phi, translation of the genuine centre in target.
    L=1024
    phi=[flint.arb.pi()*i/(2*L) for i in range(L)]
    forward=[x+sum(A(z)*(4*j*x).sin() for j,z in enumerate(hs[:4],1)) for x in phi]
    density=[1+sum(4*j*A(z)*(4*j*x).cos() for j,z in enumerate(hs[:4],1)) for x in phi]
    raw=np.zeros((120,96))
    for j in range(1,97):
        coeff=flint.acb.dft([d*(4*j*x).cos() for d,x in zip(density,forward)])
        for k in range(1,121):
            val=coeff[k].real*(F(2,L).numerator)/F(2,L).denominator
            y=float(val.mid())
            require(abs(val-A(y))<A('1e-15'),'whole directed DFT real coefficient')
            raw[k-1,j-1]=y
    # An alias has absolute index >=904, hence displacement from +/-j >=808.
    # For cos(F), the one real normalized entry includes the factor 2.
    alias=2*(far(96,903,'.3')-displacement(96))
    # Direct evaluation avoids the subtraction cancellation at 256-bit precision.
    s=sum(A(abs(z))*(A(4*j)*A('.3')).exp() for j,z in enumerate(hs[:4],1))
    d=sum(4*j*A(abs(z))*(A(4*j)*A('.3')).exp() for j,z in enumerate(hs[:4],1))
    require(2*(1+d)*(4*96*s-A(4*808)*A('.3')).exp()<A('1e-30'),'all DFT aliases')
    return raw,far,displacement


def multiplier(m,J):
    a=flint.arb
    omega=(a(5831714953207175)+a(5).sqrt())/21212218271020390
    tails=[sum((F(1,16*j*j) for j in range(k+1,m+1)),F(0)) for k in range(m+1)]
    W=A(12044)/a(2).sqrt()
    best=a(0)
    for h in range(max(1,J-m+1),4097):
        v=W* A(tails[min(m,max(0,J-h))]).sqrt()/((4*h)**3*abs((a.pi()*h*omega).sin()))
        best=best.max(v)
    tail=W*136*A(tails[0]).sqrt()/(64*4097**2)
    return best.max(tail)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    args=p.parse_args()
    t=args.repo/'topics/visible-flex-exact-nearby'
    ar=module(t/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py','ar')
    up=module(t/'notes/astra-fa7bea82-waist-signed-lift.py','lift').up
    flint.ctx.prec=256
    raw,far,shift=angular(t,args.repo)
    nums={}
    def certify(name,value,upper):
        require(value < A(upper), name+' upper '+upper+' got '+str(value))
        nums[name]=upper
        return A(upper)
    tail90=certify('w_64_to_above90',multiplier(64,90),'.003497')
    tail90=certify('w_96_to_above90',(tail90**2+(A('1.335')/(4*65))**2).sqrt(),'.006214')
    wb=certify('w_96_to_above106',multiplier(96,106),'.003647')
    def headtail(n,m,t1,t2,w):
        return far(96,n,t1)+A('1.335')/4*far(m,n,t2)+A('1.017').sqrt()*w
    t112=certify('unscaled_chart_B_above112',headtail(112,104,'.39','.29',multiplier(96,104)),'.0111')
    t120=certify('unscaled_chart_B_above120',headtail(120,106,'.42','.36',wb),'.00386')
    full=certify('unscaled_chart_B',A('1.017').sqrt()*(1+A('1.335')/4),'1.346')
    buf=(args.work/'anchors/negative_state_192/3073.bin').read_bytes()
    require(ar.sha(buf)=='95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac','original signed W and high rows')
    arr=np.frombuffer(buf,dtype='<f8').reshape(385,128)
    R=ar.Rat.from_array
    W=R([[-F(float(v))/(4*j) for v in row] for j,row in enumerate(arr[:192],1)])
    Id=ar.identity(1,128)
    M=R(raw)
    # Exact left solve residual. Every use of its dyadic coefficients includes ef.
    def left(U):
        T=R(np.linalg.solve(W[:128,:].numeric().T,U.numeric().T).T)
        r=up((U-T@W[:128,:]).frob2())/F('.000016724476')
        return T,r
    def op(name,X,err,num):
        upper=F(num)-err
        require(upper>0,'positive Gram comparison')
        if X.a.shape[0]<X.a.shape[1]: X=X.T
        ar.upper(X,upper)
        nums[name]=num
        return A(num)
    O,ro=left(W[128:,:]); a=op('raw_high_through112',O[:,:112],ro,'.00000157'); b=op('raw_high_through120',O[:,:120],ro,'.01954')
    Y,ry=left(Id[96:,:]); x,rx=left(Id[:96,:]); Mnorm=F('1.02')
    by=op('stable_from_raw120',Y[:,:120],ry,'59500'); bx=op('root_from_raw120',x[:,:120],rx,'7330')
    # The numerical DFT error including every alias is <2e-13 in operator norm.
    for m,c in [(90,'3.80'),(96,'2090')]:
        op('stable_chart_head'+str(m),Y[:,:120]@M[:,:m],ry*Mnorm+F(59500)*F('2e-13'),c)
    mean,rm=left(R(arr[192:193])); bm=op('independent_even_mean',mean[:,:120],rm,'6.90e-11')
    m=certify('normalized_trial_mismatch',A('.990')/A('.73524916')*(t120+a*full+b*t112),'.00551')
    costx=certify('root_input_per_normalized_target',bx*full/A('.73524916'),'13420')
    costly=(A(2090)+by*shift(96)+(A('3.80')+by*shift(90))*A('1.335')/4+by*A('1.017').sqrt()*tail90)/A('.73524916')
    costy=certify('stable_input_per_normalized_target',costly,'3370')
    certify('each_trial_char_mean',bm*full/A('.73524916')*A('.681'),'8.61e-11')
    r=certify('normalized_paid_original_corrections',A('.990')*((A('.000014379746')+A('.0000006516045'))*costx+(A('.000004795364')+A('.00000001734248'))*costy),'.216')
    certify('complete_partial_normalized_mismatch',m+r,'.222')
    result={'source':ar.sha(Path(__file__).read_bytes()),'terminal':ar.sha(buf),'directed_upper':nums}
    rawout=ar.canonical(result)
    (args.work/'normalized-lift.json').write_bytes(rawout)
    print(len(rawout),ar.sha(rawout), nums, flush=True)


if __name__=='__main__':
    main()

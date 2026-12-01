"""Certify the signed Gram on the original low chart for the complete new grid charges."""
import argparse,gzip,hashlib,importlib.util,json
from fractions import Fraction as F
from pathlib import Path
import flint
import numpy as np
def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True);p.add_argument('--batch',choices=('next4','25'),required=True);args=p.parse_args()
    work=args.work;top=args.repo/'topics/visible-flex-exact-nearby';notes=Path(__file__).parent
    ar=load(top/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py','joined_matrix')
    assert sha((top/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py').read_bytes())=='fa0a487e31480b4687c19a3d4af965d05e2a7c43dc0bfc8818f1e62a08ddf3a8'
    up=load(notes/'astra-fa7bea82-waist-signed-lift.py','joined_root').up
    def A(z):
        f=F(z);return flint.arb(f.numerator)/f.denominator
    flint.ctx.prec=192
    receipts={'next4':(21846,'b64e1fc4e83750680e85ba2b710ef5db5afc93231403beecf7f31f5bc905a34e'),'25':(22601,'3d216dc7de814ecf1361c211a95013d58b0aa6ef28bd466f46a1cad34401b1fa')}
    rb=(work/('grid-'+args.batch+'-prices.json')).read_bytes();assert (len(rb),sha(rb))==receipts[args.batch]
    prices=json.loads(rb);d=prices['denominator']
    raw=(work/'waist-terminal192.bin').read_bytes();assert len(raw)==394240 and sha(raw)=='95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac'
    st=np.frombuffer(raw,dtype='<f8').reshape(385,128)
    R=ar.Rat.from_array
    W=R([[-F(float(v))/(4*j) for v in row] for j,row in enumerate(st[:128],1)])
    E=ar.identity(1,128)[:,:120]
    Q=R(np.linalg.solve(W.numeric(),E.numeric()))
    T=Q-R(-np.linalg.solve(W.numeric(),(E-W@Q).numeric()))
    delta=up((E-W@T).frob2())/F('.000016724476')
    assert delta<F('1e-18')
    hp=work/'source/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-final-phase-root-sliver-and-transport-contract-native.json.gz'
    hb=hp.read_bytes();assert sha(hb)=='1910bdc2ee84cd23a7a92d94689d8cd90a3a5c25cf56caa3cc585159a9c5af43'
    hs=list(map(F,json.loads(gzip.decompress(hb))['exact_H_sine_coefficients']));L=2048
    phi=[flint.arb.pi()*k/(2*L) for k in range(L)]
    psi=[q+sum(A(s)*(4*j*q).sin() for j,s in enumerate(hs[:4],1)) for q in phi]
    deriv=[1+sum(4*j*A(s)*(4*j*q).cos() for j,s in enumerate(hs[:4],1)) for q in phi]
    tau=A('.3');a0=sum(A(abs(s))*(4*j*tau).exp() for j,s in enumerate(hs[:4],1));a1=sum(4*j*A(abs(s))*(4*j*tau).exp() for j,s in enumerate(hs[:4],1))
    assert 2*(1+a1)*(4*96*a0-4*(L-120-96)*tau).exp()<A('1e-30')
    mid=np.zeros((120,96))
    for j in range(1,97):
        y=flint.acb.dft([v*(4*j*x).cos() for v,x in zip(deriv,psi)])
        for k in range(1,121):
            q=y[k].real*2/L;t=float(q.mid());assert abs(q-A(t))<A('1e-15')
            mid[k-1,j-1]=t
    M=R(mid);B=T@M
    def chart(n):return (A('.0000111')+A('1.017')*A('.000000246')*(4*n))/A('.983').sqrt()
    costs={}
    for name in ('raw','each_mean','negative_raw','negative_mean'):
        v=ar.Rat(np.array(prices['channels'][name],dtype=object).reshape(1,128),d)
        def coeff(m):
            gram=m@m.T
            value=v@ar.Rat(abs(gram.a),gram.d)@v.T
            return up(F(int(value.a[0,0]),value.d))
        nrm=up(v.frob2())
        eps=nrm*(F('1.02')*delta+60000*F('2e-13'))
        T0=A(coeff(T)+nrm*delta)
        e=A('1.335')/4
        cost=(A(coeff(B)+eps)+e*A(coeff(B[:,:90])+eps)+T0*(chart(96)+e*chart(90)+A('1.017').sqrt()*A('.006214')))/A('.73524916')
        # Independent complete two-group cost can also be used on this very same raw input.
        c,_v=prices['channels'][name],d
        groups=[]
        for i,k in ((0,96),(96,128)):groups.append(up(F(sum(x*x for x in c[i:k]),d*d)))
        cost=cost.min(A(13420*groups[0]+3370*groups[1]))
        denom=1<<100
        upint=int((cost*denom).upper().ceil().unique_fmpz())
        assert cost<A(F(upint,denom))
        print(name,cost,flush=True);costs[name]=str(F(upint,denom))
    out=canon({'source':sha(Path(__file__).read_bytes()),'prices':sha(rb),'terminal':sha(raw),'original_H':sha(hb),'dyadic_chart':sha(mid.tobytes()),'new_common_input_costs':costs})
    (work/('grid-'+args.batch+'-lift.json')).write_bytes(out);print(len(out),sha(out),flush=True)
if __name__=='__main__':main()

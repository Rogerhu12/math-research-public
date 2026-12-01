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
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True);args=p.parse_args()
    work=args.work;top=args.repo/'topics/visible-flex-exact-nearby';notes=top/"notes";parameters=Path(__file__).parent
    ar=load(top/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py','joined_matrix')
    assert sha((top/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py').read_bytes())=='fa0a487e31480b4687c19a3d4af965d05e2a7c43dc0bfc8818f1e62a08ddf3a8'
    up=load(notes/'astra-fa7bea82-waist-signed-lift.py','joined_root').up
    def A(z):
        f=F(z);return flint.arb(f.numerator)/f.denominator
    flint.ctx.prec=192
    pay={'next12':(22398,'d5fe0af1321a955b42a2b3fc4802179055925878525ecf547a9cc474f82ea886'),
         '37':(22812,'6a404b557781fa4f1bf506578447c28fa75021f4a7088b13ae7260a8237447e4')}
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
    legs=(notes/'astra-fa7bea82-waist-four-grid-directions.json').read_bytes()
    assert len(legs)==1594 and sha(legs)=='adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357'
    seed=json.loads(legs)
    Q=ar.Rat(np.array(seed['Q'],dtype=object),seed['denominator'])
    assert Q.a.shape==(128,4)
    def inverse_gram(q):
        m=q.T@q;n=m.a.shape[0]
        aug=[[F(int(m.a[i,j]),m.d) for j in range(n)]+[F(k==i) for k in range(n)] for i in range(n)]
        for i in range(n):
            h=aug[i][i];assert h>0
            aug[i]=[a/h for a in aug[i]]
            for j in range(n):
                if j!=i:
                    x=aug[j][i];aug[j]=[a-x*b for a,b in zip(aug[j],aug[i],strict=True)]
        return R([row[n:] for row in aug])@q.T
    qp=inverse_gram(Q)
    P=Q@qp
    extra=(parameters/'astra-fa7bea82-waist-four-additional-directions.json').read_bytes()
    assert (len(extra),sha(extra))==(1703,"3165da5e9e3ff55a0ce6f4cf5ced331d242bc5f5d269b739bec5b595a2de98d8")
    a=json.loads(extra);A4=ar.Rat(np.array(a['Q'],dtype=object),a['denominator'])
    assert A4.a.shape==(128,4) and not np.any(Q.a[96:]) and not np.any(A4.a[96:])
    X=A4-P@A4;xp=inverse_gram(X);J=X@xp;K=ar.identity(1,128)-P-J
    assert (Q.T@X).frob2()==0 and (xp@X-ar.identity(1,4)).frob2()==0
    assert (P-P.T).frob2()==(J-J.T).frob2()==(K-K.T).frob2()==0
    assert (K@Q).frob2()==(K@X).frob2()==(K@K-K).frob2()==0
    ar.lower(X,F('.9999'));ar.upper(X,F('1.0001'))
    transform=qp@A4
    assert up(transform.frob2())<F('1e-6')
    def price(v,A0,A1,er):
        def coeff(m):
            gram=m@m.T;value=v@ar.Rat(abs(gram.a),gram.d)@v.T
            return up(F(int(value.a[0,0]),value.d))
        nrm=up(v.frob2());eps=nrm*er*(F('1.02')*delta+60000*F('2e-13'))
        t0=A(coeff(A0)+nrm*er*delta);e=A('1.335')/4
        return (A(coeff(A1)+eps)+e*A(coeff(A1[:,:90])+eps)+t0*(chart(96)+e*chart(90)+A('1.017').sqrt()*A('.006214')))/A('.73524916')
    def store(x):
        k=int((x*(1<<95)).upper().ceil().unique_fmpz())
        assert x<A(F(k,1<<95));return str(F(k,1<<95))
    data=(work/'grid-37-prices.json').read_bytes();assert (len(data),sha(data))==pay['37']
    row=json.loads(data);den=row['denominator']
    def outward(x):
        return str(F(int((x*(1<<95)).upper().ceil().unique_fmpz()),1<<95))
    T8,B8=K@T,K@B
    outputs={}
    for k in ('raw','each_mean','negative_raw','negative_mean','weak'):
        weights=ar.Rat(np.array(row['channels'][k],dtype=object).reshape(1,128),den)
        z=price(weights,T8,B8,F(1));outputs[k]=outward(z);print(k,z,flush=True)
    T4,B4=xp@T,xp@B;coeff=[]
    for i in range(4):
        v=ar.identity(1,4)[i:i+1,:]
        z=price(v,T4,B4,F('1.00011'));coeff.append(outward(z));print('new coefficient',i,z,flush=True)
    result=canon({'source':sha(Path(__file__).read_bytes()),'original':sha(legs),'additional':sha(extra),
                  'prices':sha(data),'dyadic_chart':sha(mid.tobytes()),'outputs':outputs,'new_coefficient_bounds':coeff,
                  'mix':str(up(transform.frob2()))})
    (work/'grid-eight-directions.json').write_bytes(result);print(len(result),sha(result),flush=True)
if __name__=='__main__':main()

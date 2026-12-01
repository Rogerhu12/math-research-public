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
    rawG=gzip.decompress((work/'original-37-radial-gram.json.gz').read_bytes())
    assert (len(rawG),sha(rawG))==(1191519,'1d4743e6eb060fdda851e051349cd71837c10062cb4b31c1839c80fe4bbfb380')
    doc=json.loads(rawG);assert doc['cells']==105213 and doc['denominator']==1<<80
    den=doc['denominator'];G={k:np.array(doc[k],dtype=object) for k in ('J2','O2')}
    d=ar.Rat(np.array(doc['D'],dtype=object).reshape(1,128),den)
    extra=(parameters/'astra-fa7bea82-waist-four-additional-directions.json').read_bytes();assert sha(extra)=='3165da5e9e3ff55a0ce6f4cf5ced331d242bc5f5d269b739bec5b595a2de98d8'
    y=json.loads(extra);assert y['denominator']==Q.d
    union=ar.Rat(np.column_stack((Q.a,np.array(y['Q'],dtype=object))),Q.d)
    ident=ar.identity(1,128);K0=ident;K4=ident-Q@inverse_gram(Q);K8=ident-union@inverse_gram(union)
    weights=(parameters/'astra-fa7bea82-waist-radial-positive-weights.bin.gz').read_bytes();wr=gzip.decompress(weights)
    assert (len(weights),sha(weights))==(2658,'1ab06a6190de11e5933702019d4f8a4da541801c0221a00762f6caeb4f92249d')
    assert (len(wr),sha(wr))==(4608,'9eeef20f6bf2e6b846f79342417a87a0fdee819d0b9c8a48e82c4428f23b3a90')
    params=np.frombuffer(wr,dtype='<u2').reshape(3,2,3,128)
    old=(work/'grid-37-signed.json').read_bytes();eight=(work/'grid-eight-directions.json').read_bytes()
    assert sha(old)=='f210484c28fc1b3402ff222f357fe529c4bbfa3a35f361b438bef9662219ad92' and sha(eight)=='ed65b83519e43433f7b28cbf2255019f4189ebb0029ca0babd00c6506f2309cc'
    neg=[json.loads(old)['outputs'][n] for n in ('whole','complement')]+[json.loads(eight)['outputs']]
    def truncate(M,bits):
        z=1<<bits
        return ar.Rat((M.a*z)//M.d,z),F(128,z)
    def diag_norm(matrix,values,labels,quant):
        vec=np.array([(16+(int(q)&15))<<(int(q)//16) for q in labels],dtype=object)
        assert len(vec)==128 and all(q>0 for q in vec)
        numer=values@vec
        scale=[up(F(int(z),den**2*int(q))) for z,q in zip(numer,vec,strict=True)]
        DD=R(scale);Y=ar.Rat(DD.a[:,None]*matrix.a,DD.d*matrix.d)
        small,err=truncate(Y,65)
        guess=np.linalg.svd(small.numeric(),compute_uv=False)[0]
        # Numerical output proposes a looser outward positive candidate; only the exact congruence qualifies it.
        ub=F(float(guess*1.000002+1e-14))
        ar.upper(small,ub)
        return ub+err+max(scale)*quant
    def direct(matrix,quant):
        h=matrix@matrix.T;v=d@ar.Rat(abs(h.a),h.d)@d.T
        return up(F(int(v.a[0,0]),v.d))+up(d.frob2())*quant
    def combined(legs,eu):
        t,b,c=map(A,legs);v=A(eu);e=A('1.335')/4
        eps=v*(A('1.02')*A(delta)+60000*A('2e-13'))
        return (b+eps+e*(c+eps)+(t+v*A(delta))*(chart(96)+e*chart(90)+A('1.017').sqrt()*A('.006214')))/A('.73524916')
    def outward(x):return str(F(int((x*(1<<95)).upper().ceil().unique_fmpz()),1<<95))
    costs={}
    for i,(name,K) in enumerate((('whole',K0),('four',K4),('eight',K8))):
        assert (K-K.T).frob2()==0 and (K@K-K).frob2()==0
        t,b0=truncate(K@T,40),truncate(K@B,40);mat=[t,b0,(b0[0][:,:90],b0[1])]
        out={}
        for j,tag in enumerate(('J2','O2')):
            gg=G[tag];assert gg.shape==(128,128) and np.array_equal(gg,gg.T) and np.all(gg>=0)
            # Spectral bound of the nonnegative Gram on the Euclidean unit sphere.
            eu=up(F(int(max(sum(v) for v in gg)),den**2))
            legs=[diag_norm(m,gg,q,r) for (m,r),q in zip(mat,params[i,j],strict=True)]
            out[tag]=combined(legs,eu)
        out['D']=combined([direct(m,r) for m,r in mat],up(d.frob2()))
        weak=(A('3.877496')*out['J2']+out['D']).min(A('19.464492')*out['O2'])
        out.update(weak=weak,raw=A(neg[i]['negative_raw'])+A('7.83')*weak/A('.73524916'),each_mean=A(neg[i]['negative_mean'])+A('8.120197')*weak)
        costs[name]={k:outward(z) for k,z in out.items()};print(name,{k:float(F(v)) for k,v in costs[name].items()},flush=True)
    result=canon({'source':sha(Path(__file__).read_bytes()),'radial':sha(rawG),'weights':sha(wr),'dyadic_chart':sha(mid.tobytes()),'costs':costs})
    (work/'grid-radial-signed.json').write_bytes(result);print(len(result),sha(result),flush=True)
if __name__=='__main__':main()

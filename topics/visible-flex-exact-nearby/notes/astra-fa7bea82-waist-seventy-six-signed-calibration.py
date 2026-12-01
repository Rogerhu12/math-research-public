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
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True);p.add_argument('--radial-sha',required=True);p.add_argument('--weights',type=Path,required=True);p.add_argument('--weights-sha',required=True);args=p.parse_args()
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
    import math
    def cat(mats):
        d=math.lcm(*(a.d for a in mats))
        return ar.Rat(np.vstack([a.a*(d//a.d) for a in mats]),d)
    gb=gzip.decompress((work/'original-76-modified321-radial.json.gz').read_bytes())
    assert sha(gb)==args.radial_sha
    obj=json.loads(gb);den=obj['denominator'];assert den==1<<80 and obj['original_cells']==sum(obj['covered']['positive_state_192']) and obj['changed']==41085 and obj['covered']['negative_state_192'][0]==166912
    gs=[{k:np.array(obj[g][k],dtype=object) for k in ('J2','O2','D')} for g in ('unmodified','modified')]
    for g,n in zip(gs,(128,132),strict=True):
        assert g['D'].shape==(n,) and all(np.all(v>=0) for v in g.values())
        for k in ('J2','O2'):assert g[k].shape==(n,n) and np.array_equal(g[k],g[k].T)
    d=ar.Rat(np.concatenate([r['D'] for r in gs]).reshape(1,260),den)
    extra=(parameters/'astra-fa7bea82-waist-four-additional-directions.json').read_bytes()
    assert sha(extra)=='3165da5e9e3ff55a0ce6f4cf5ced331d242bc5f5d269b739bec5b595a2de98d8'
    ex=json.loads(extra);A4=ar.Rat(np.array(ex['Q'],dtype=object),ex['denominator'])
    qp=inverse_gram(Q);ident=ar.identity(1,128);P=Q@qp;X=A4-P@A4
    union=ar.Rat(np.column_stack([Q.a,A4.a]),Q.d);K8=ident-union@inverse_gram(union);K4=ident-P
    S0=ar.Rat(K8.a*P.d+P.a*K8.d,K8.d*P.d)
    assert (qp@S0-qp).frob2()==0 and (K4@S0-K8).frob2()==0 and (S0@X).frob2()==0
    for k in (S0,K4,K8):assert (k@k-k).frob2()==0 and (k-k.T).frob2()==0
    packed=args.weights.read_bytes();wr=gzip.decompress(packed)
    assert sha(packed)==args.weights_sha
    assert len(wr)==6240
    pars=np.frombuffer(wr,dtype='<u2').reshape(2,2,3,260)
    base=(work/'grid-37-prices.json').read_bytes();assert sha(base)=='6a404b557781fa4f1bf506578447c28fa75021f4a7088b13ae7260a8237447e4'
    nrows=json.loads(base)
    def truncate(x,bits):
        d=1<<bits;return ar.Rat((x.a*d)//x.d,d),F(max(x.a.shape),d)
    def direct(m,v,r):
        h=m@m.T;z=v@ar.Rat(abs(h.a),h.d)@v.T
        return up(F(int(z.a[0,0]),z.d))+up(v.frob2())*r
    def diag_norm(m,mat,labels,quant):
        scales=[]
        for g,q0 in zip(mat,(labels[:128],labels[128:]),strict=True):
            q=np.array([(16+(int(v)&15))<<(int(v)//16) for v in q0],dtype=object)
            assert all(x>0 for x in q)
            scales.extend(up(F(int(n),den**2*int(p))) for n,p in zip(g@q,q,strict=True))
        sd=R(scales);y,r=truncate(ar.Rat(sd.a[:,None]*m.a,sd.d*m.d),65)
        ub=F(float(np.linalg.svd(y.numeric(),compute_uv=False)[0]*1.000002+1e-14));ar.upper(y,ub)
        return ub+r+max(scales)*quant
    def combined(vals,eu):
        t,b,c=map(A,vals);v=A(eu);e=A('1.335')/4
        eps=v*(A('1.02')*A(delta)+60000*A('2e-13'))
        return (b+eps+e*(c+eps)+(t+v*A(delta))*(chart(96)+e*chart(90)+A('1.017').sqrt()*A('.006214')))/A('.73524916')
    def outward(x):return str(F(int((x*(1<<95)).upper().ceil().unique_fmpz()),1<<95))
    c=F('1.335');s=F('1.180704');tbound=F('.006395');assert s*s-s*c/4>1
    assert A(s)*(chart(96)+A('2e-13'))+A('1.017').sqrt()*A('.006214')<A(tbound)
    assert A('1.017').sqrt()*A(s)<A('1.192')
    prior=(work/'modified-grid-radial-signed.json').read_bytes()
    assert (len(prior),sha(prior))==(1458,'910840b15df941403a259fa42ead8e46580394a191b025d49efde51646559007')
    old=json.loads(prior)['costs'];costs={}
    for i,(name,keep,strip) in enumerate((('whole',ident,K4),('new_four_complement',S0,K8))):
        packed=cat([keep,strip,qp]);t,b=packed@T,packed@B
        mat=[truncate(ar.Rat(t.a*tbound.numerator,t.d*tbound.denominator),40),truncate(ar.Rat(b.a*s.numerator,b.d*s.denominator),40)]
        out={};debug={}
        for j,k in enumerate(('J2','O2')):
            g=[v[k] for v in gs];n=[F(int(max(sum(rr) for rr in v)),den**2) for v in g]
            eu=up(n[0]+F('1.00002')**2*n[1])
            z=[diag_norm(m,g,pa,r) for (m,r),pa in zip(mat,pars[i,j,:2],strict=True)]
            debug[k]=list(map(str,z))
            out[k]=(A(sum(z))+A(eu)*A(delta)*A('1.192'))/A('.73524916')
        prev=old[name]
        negative={}
        for channel in ('raw','mean','high97'):
            oldn=obj['negative_old'][channel];newn=obj['negative_added'][channel];combined=[x+y for x,y in zip(oldn,newn,strict=True)]
            def charge(n):
                raw=ar.Rat(np.array([n],dtype=object),1<<112);eu=up(raw.frob2())
                vals=[direct(ar.Rat(y.a[:128],y.d),raw,r) for y,r in mat]
                return (A(sum(vals))+A(eu)*A(delta)*A('1.192'))/A('.73524916')
            full=charge(combined);added=charge(newn)
            if channel in ('raw','mean'):full=full.min(A(prev['negative_'+channel])+added)
            negative[channel]={'all':full,'added':added}
        
        sizes=[up(F(sum(int(x)**2 for x in g['D']),den**2)) for g in gs]
        eu=sizes[0]+F('1.00002')*sizes[1]
        ds=[direct(m,d,r) for m,r in mat]
        out['D']=(A(sum(ds))+A(eu)*A(delta)*A('1.192'))/A('.73524916')
        weak=(A('3.877496')*out['J2']+out['D']).min(A('19.464492')*out['O2'])
        out.update(weak=weak,raw=negative['raw']['all']+A('7.83')*weak/A('.73524916'),each_mean=negative['mean']['all']+A('8.120197')*weak)
        for channel in negative:
            for key in ('all','added'):out['negative_'+channel+'_'+key]=negative[channel][key]
        costs[name]={k:outward(z) for k,z in out.items()};costs[name]['weighted_finite']=debug
        print(name,{k:float(F(v)) for k,v in costs[name].items() if k!='weighted_finite'},flush=True)
    data=canon({'source':sha(Path(__file__).read_bytes()),'radial':sha(gb),'prior':sha(prior),'weights':sha(wr),'true_target_normalizer':str(s),'density_remainder':str(tbound),'costs':costs})
    (work/'calibrated-76-modified321-grid.json').write_bytes(data);print(len(data),sha(data),flush=True)
if __name__=='__main__':main()

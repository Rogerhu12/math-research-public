"""Certify a changed 99-row physical lift on the entire covered source and the true ordinary low target."""
import argparse, gzip, hashlib, importlib.util, json, math
from fractions import Fraction as F
from pathlib import Path
import flint
import numpy as np

def sha(b):
    return hashlib.sha256(b).hexdigest()

def load(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser()
    for name in ('repo','work'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();w=a.work;top=a.repo/'topics/visible-flex-exact-nearby';nt=top/'notes'
    ap=top/'scripts/fourfold_codazzi_waist_receipt_arithmetic.py'
    assert sha(ap.read_bytes())=='fa0a487e31480b4687c19a3d4af965d05e2a7c43dc0bfc8818f1e62a08ddf3a8'
    ar=load(ap,'matrix');R=ar.Rat.from_array;I=ar.identity
    up=load(nt/'astra-fa7bea82-waist-signed-lift.py','signed').up
    flint.ctx.prec=192
    def A(x):
        x=F(x);return flint.arb(x.numerator)/x.denominator
    def upper_fraction(x,bits=75):
        return F(int((x*(1<<bits)).upper().ceil().unique_fmpz()),1<<bits)
    def times(v,a):
        a=F(a);return ar.Rat(v.a*a.numerator,v.d*a.denominator)
    def plus(x,y):
        return x-times(y,-1)
    def roundmat(x,bits=55):
        q=1<<bits;return ar.Rat((x.a*q)//x.d,q)
    def matnorm(m):
        lifted=roundmat(m,64);de=up((m-lifted).frob2())
        ub=F(float(np.linalg.svd(lifted.numeric(),compute_uv=False)[0]*1.000001+1e-14));ar.upper(lifted,ub)
        return ub+de
    def block(mats):
        d=math.lcm(*(m.d for m in mats))
        return ar.Rat(np.vstack([m.a*(d//m.d) for m in mats]),d)
    def get(path,digest):
        b=path.read_bytes();assert sha(b)==digest;return b
    raw=get(w/'waist-terminal192.bin','95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac')
    st=np.frombuffer(raw,'<f8').reshape(385,128)
    W=R([[-F(float(v))/(4*j) for v in row] for j,row in enumerate(st[:192],1)])
    Wl=W[:99,:];scale=np.array([1]*96+[9]*32,dtype=object)
    G=ar.Rat(Wl.T.a*scale[:,None],Wl.d);H=Wl@G
    Z=G@R(np.linalg.inv(H.numeric()))
    residual=I(1,99)-Wl@Z
    Z=plus(Z,Z@residual);residual=I(1,99)-Wl@Z
    Z=plus(Z,Z@residual);residual=I(1,99)-Wl@Z
    q=up(residual.frob2());assert q<F('1e-17')
    Y=roundmat(Z,56)
    delta=up((Y-Z).frob2())+up(Z.frob2())*q/(1-q)
    assert delta<F('1e-12')
    T=ar.Rat(np.column_stack([Y.a,np.zeros((128,21),dtype=object)]),Y.d)
    print('inverse defect',float(delta),flush=True)
    hp=w/'source/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-final-phase-root-sliver-and-transport-contract-native.json.gz'
    hs=list(map(F,json.loads(gzip.decompress(get(hp,'1910bdc2ee84cd23a7a92d94689d8cd90a3a5c25cf56caa3cc585159a9c5af43')))['exact_H_sine_coefficients']))[:4]
    n=2048;phi=[flint.arb.pi()*k/(2*n) for k in range(n)]
    psi=[x+sum(A(s)*(4*j*x).sin() for j,s in enumerate(hs,1)) for x in phi]
    der=[1+sum(4*j*A(s)*(4*j*x).cos() for j,s in enumerate(hs,1)) for x in phi]
    t=A('.3');aa=sum(A(abs(s))*(4*j*t).exp() for j,s in enumerate(hs,1));ad=sum(4*j*A(abs(s))*(4*j*t).exp() for j,s in enumerate(hs,1))
    assert 2*(1+ad)*(384*aa-4*(n-192-96)*t).exp()<A('1e-30')
    M=np.zeros((120,96));N=np.zeros((192,96))
    for j in range(96):
        cs=[(4*(j+1)*x).cos() for x in psi]
        for mat,terms in ((M,[x*y for x,y in zip(cs,der,strict=True)]),(N,cs)):
            fs=flint.acb.dft(terms)
            for k in range(len(mat)):
                z=2*fs[k+1].real/n;v=float(z.mid());assert abs(z-A(v))<A('1e-15');mat[k,j]=v
    M=R(M);N=R(N.T);h=F('1.180704');tau=F('.006395');b=F('.73524916')
    Y=T@M;K=T[:96,:];J=K@M;Kr=matnorm(K)+delta
    err=F('1.02')*delta+Kr*F('2e-13')
    ar.lower(J,F('8.50')+err)
    trial=R(np.linalg.solve(J.numeric(),K.numeric()))
    dn=matnorm(trial)+(up((K-J@trial).frob2())+delta+err*matnorm(trial))/F('8.50')
    assert dn<F('1.144')
    drift=dn*(F('.00011')+F('1.009')*F('1.335')/4)
    assert drift<F('.386')
    out={'chart_inverse':F('.73524954')/((1-drift)*F('8.50')),'T_error':delta}
    rho=(flint.arb(5831714953207175)+flint.arb(5).sqrt())/21212218271020390
    cq=1<<80;cs=[]
    for ell in range(1,96):
        sn=(flint.arb.pi()*ell*rho).sin()
        d=2*(A('.05')/A('1.335')**2+A('.70')*(4*ell*sn/A('2.374'))**2+A('.25')*((4*ell)**3*sn/A(12044))**2)
        cs.append(int((cq/d).upper().ceil().unique_fmpz()))
    di=R([F(1,4*j) for j in range(1,97)])
    def weighted(m):
        v=roundmat(m,58);de=up((m-v).frob2());g=v.T@v
        acc=np.zeros((96,96),dtype=object)
        for j,c in enumerate(cs,1):
            s=np.zeros((96,96),dtype=object);a=g.a
            s[:-j,:-j]+=a[j:,j:];s[j:,j:]+=a[:-j,:-j]
            s[:-j,j:]-=a[j:,:-j];s[j:,:-j]-=a[:-j,j:]
            acc+=c*s
        k=ar.Rat(di.a[:,None]*acc*di.a[None,:],di.d**2*g.d*cq)
        eps=(F('.001'),F('.002'),F('.004'),F('.005'),F('.008'),F('.01'),F('.02'),F('.04'),F('.08'),F('.16'),F('.30'))
        gf,kf=g.numeric(),k.numeric()
        upper,eta=min((np.linalg.eigvalsh(float(1+e)*gf+float(1+1/e)*kf)[-1]**.5,e) for e in eps)
        ub=F(float(upper*1.000002+1e-14));L=plus(times(g,1+eta),times(k,1+1/eta))
        ar.positive(I(ub**2,96)-L)
        return ub+de*h
    def loadgroup():
        seed=json.loads(get(nt/'astra-fa7bea82-waist-four-grid-directions.json','adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357'))
        Q=ar.Rat(np.asarray(seed['Q'],dtype=object),seed['denominator']);G=Q.T@Q
        H=flint.fmpq_mat([[flint.fmpq(int(x),G.d) for x in row] for row in G.a]).inv()
        qi=R([[F(str(H[i,j])) for j in range(4)] for i in range(4)])@Q.T
        return block([I(1,128),I(1,128)-Q@qi,qi])
    S=loadgroup()
    def group(x):
        return (weighted(x@Y)+tau*matnorm(x@T)+matnorm(x)*delta*F('1.192'))/b
    out.update(root_even=group(I(1,128)[:96,:]),stable=group(I(1,128)[96:,:]))
    assert out['root_even']<13420 and out['stable']<3370
    gf=gzip.decompress((w/'original-76-modified321-radial.json.gz').read_bytes())
    assert sha(gf)=='b37b8202d0b8001704922feb20be627823797f02e1d8c01ec7a87dd570a64ff2'
    tab=json.loads(gf);den=tab['denominator'];mats=[tab[k] for k in ('unmodified','modified')]
    wbytes=get(Path(__file__).with_name('astra-fa7bea82-waist-seventy-six-radial-weights.bin.gz'),'dddabf7e4ddc82a81b77f4c0e846b19e5a6b107ea8accf6aa9196728e24ec835')
    wt=np.frombuffer(gzip.decompress(wbytes),'<u2').reshape(2,2,3,260)
    def scales(which,par):
        ss=[]
        for g,p in zip(mats,(par[:128],par[128:]),strict=True):
            weights=np.array([(16+(int(x)&15))<<(int(x)//16) for x in p],dtype=object)
            gr=np.array(g[which],dtype=object)
            ss.extend(up(F(int(n),den**2*int(p))) for n,p in zip(gr@weights,weights,strict=True))
        sd=R(ss);return ar.Rat(sd.a[:,None]*S.a,sd.d*S.d),max(ss)*F('1.415')
    for i,key in enumerate(('J2','O2')):
        a,ua=scales(key,wt[0,i,1]);d,ud=scales(key,wt[0,i,0])
        out[key]=(weighted(a@Y)+tau*matnorm(d@T)+max(ua,ud)*delta*F('1.192'))/b
    def direct(m,g):
        v=m@m.T;val=g@ar.Rat(abs(v.a),v.d)@g.T;return up(F(int(val.a[0,0]),val.d))
    def receive(g,op):
        return (h*direct(op@Y,g)+tau*direct(op@T,g)+up(g.frob2())*F('1.415')*delta*F('1.192'))/b
    d=ar.Rat(np.array([mats[0]['D']+mats[1]['D']],dtype=object),den)
    out['tent']=receive(d,S)
    assert matnorm(S)<F('1.415')
    for name in ('raw','mean','high97'):
        g=ar.Rat(np.array([[x+y for x,y in zip(tab['negative_old'][name],tab['negative_added'][name],strict=True)]],dtype=object),1<<112)
        out['neg_'+name]=receive(g,I(1,128))
    F0=W@T-I(1,192)[:,:120];dx=matnorm(W)*delta
    central=h*matnorm(F0@M)+tau*matnorm(F0)+dx*F('1.192')
    pcentral=h*matnorm(N@F0@M)+tau*matnorm(N@F0)+F('1.01')*dx*F('1.192')
    s983=upper_fraction(1/A('.983').sqrt())
    er=F(384)*F('.000000246')*s983+F('2e-13')
    etot=s983*(central+F('.00386'))
    elow=pcentral+er*central+s983*F('.00386')
    out.update(nom_low=h*(elow+F('1.335')/388*etot),nom_high=F('.006214')+etot)
    mrow=R(st[192:193]);out['nom_mean']=F('.681')*group(mrow)
    weak=min(F('3.877496')*out['J2']+out['tent'],F('19.464492')*out['O2'])
    r=out['neg_raw']+F('7.83')*weak/b;mc=out['neg_mean']+F('8.120197')*weak
    rest=F('.217939545')+F('.000508817')+F('.007917189')+F('.002240256')
    head=out['nom_low']+F('.876')*(r+rest)
    high=out['nom_high']+F('.73524954')*s983*(rest+r)
    mean=F('.176806')+out['nom_mean']+mc
    assert head<1
    out.update(weak=weak,raw=r,each_mean=mc,head=head,inverse=1/(1-head),high=high,mean=mean,
               high_after=high/(1-head),mean_after=mean/(1-head))
    def ceil(v):return str(F(-((-v*(1<<80))//1),1<<80))
    data=(json.dumps({'source':sha(Path(__file__).read_bytes()),'radial':sha(gf),
        'costs':{k:ceil(v) for k,v in out.items()}},sort_keys=True,separators=(',',':'))+'\n').encode()
    (w/'rebalanced-lift-76.json').write_bytes(data)
    print({k:float(v) for k,v in out.items()},len(data),sha(data),flush=True)
if __name__=='__main__':main()

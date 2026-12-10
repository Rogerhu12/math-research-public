"""Verify full angular responses of the original selected inverse radii.
The first two shape controls are selected from actual endpoint derivatives.
Use the archived search artifact once. No original search is run here."""
import json,io,os,pathlib,hashlib,zipfile,math
import numpy as np
from flint import arb,ctx
word=int(os.environ['SHAPE_BALL'])
receipts=[[16399747001,8227,"99bd9dd0a953bb38953fe0218ed460b95c1884655eac42d63e4a424a66da73c6"],[16399498931,8592,"3591ffef21f26f27de9ab56556fac12b1ce964e402f9184b9c22ca2cacc8eeb5"],[16399397266,8848,"5352d6ba900788e9a02d25638cd79a316d6a9c5340dd77c8b57e546795b15721"],[16399189215,9387,"5ae7f1e2fea5a97ad41bbb4997af5e0a530e695c5509d2443db301e02478fde0"],[16400241235,9343,"7141ef12dbbb0894dc46eb615c58c8eb2e404f7d4c3bcc111a79389064f761c0"],[16400611078,9768,"f34823d68e441254ec16798e790aa8ff7b1d60917d6acb05b99b9cb1058e5a90"]]
seed=[1,1,0,0,1,4][word]
aid,sz,sha=receipts[word]
raw=pathlib.Path('prior.zip').read_bytes()
assert len(raw)==sz and hashlib.sha256(raw).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    name,=[a for a in z.namelist() if a.split('/')[-1]=='selected.npz']
    v=np.load(io.BytesIO(z.read(name)))['u%d_9'%seed].copy()
N=len(v)-2
def endpoint(w):
    k=np.r_[w[2:],-w[1]**2]
    j=np.array([2.,4.]);l=(j/N)**2
    h=1.+0*j;d=0.*j
    for a,b in zip(k,k[1:]):
        c=[h,d]
        for i in range(41):
            z=a*c[i]
            if i>=2:z+=3*(b-a)*c[i-2]
            if i>=3:z-=2*(b-a)*c[i-3]
            c.append(-l*z/((i+1)*(i+2)))
        h=sum(c);d=sum(i*a for i,a in enumerate(c))
    return N*d+j*w[1]*h
def jac(v):
    return np.array([endpoint(v+1e-20j*col).imag*1e20 for col in np.eye(len(v))]).T
J=jac(v)
_,a,b=max((abs(np.linalg.det(J[:,[a,b]])),a,b) for a in range(2,N+2) for b in range(a+1,N+2))
for it in range(6):
    v[[a,b]]-=np.linalg.solve(jac(v)[:,[a,b]],endpoint(v))
scale=10**13
cen=[round(float(z)*scale) for z in v]
print('CENTER',word,N,a,b,cen,flush=True)
ctx.prec=160
zero=arb(0);one=arb(1)
def ball(r):return arb(0,r)
def dot(v):return sum(v,zero)
eps=one/(10**9)
L=arb(cen[0])/scale
B=arb(cen[1])/scale
def knots(full):
    return [arb(cen[i])/scale+(ball(eps) if full and i in (a,b) else zero) for i in range(2,N+2)]+[-B*B]
def shift(i):return (one if i+2==a else zero,one if i+2==b else zero)
def expand(j,full=True):
    k=knots(full);r=arb(j*j)/(N*N)
    h=[one,zero,zero];d=[zero]*3
    cubics=[];series=[]
    for ii,(A,C) in enumerate(zip(k,k[1:])):
        V=[A,zero,3*(C-A),-2*(C-A)]
        U=[[t,zero,3*(s-t),-2*(s-t)] for t,s in zip(shift(ii),shift(ii+1))]
        cubics.append(V)
        c=[[x,y] for x,y in zip(h,d)]
        for m in range(139):
            for l in range(3):
                val=dot(V[i]*c[l][m-i] for i in (0,2,3) if m>=i)
                if l:val+=dot(U[l-1][i]*c[0][m-i] for i in (0,2,3) if m>=i)
                c[l].append(-r*val/((m+1)*(m+2)))
        # All scaled Taylor coefficients on the disk of radius 2.
        M=10**19
        assert all(abs(z)*(2**i)<M for col in c for i,z in enumerate(col))
        assert all(4*r*dot((abs(V[i])+abs(u[i]))*(2**i) for i in range(4))<140*141 for u in U)
        e=arb(M)/(2**140)
        h=[dot(col)+ball(e) for col in c]
        d=[dot(i*y for i,y in enumerate(col))+ball(142*e) for col in c]
        series.append(c[0])
    return [N*y+j*B*x for x,y in zip(h,d)],series,cubics
def certify():
    y=[expand(j,False)[0][0] for j in [2,4]]
    Z=[expand(j)[0] for j in [2,4]]
    aa,bb=Z[0][1:];cc,dd=Z[1][1:]
    det=aa*dd-bb*cc
    assert abs(det)>one/10**7
    H=[[dd/det,-bb/det],[-cc/det,aa/det]]
    for i in range(2):
        assert abs(dot(H[i][k]*y[k] for k in range(2)))<eps/8
        assert dot(abs((i==l)*one-dot(H[i][k]*Z[k][l+1] for k in range(2))) for l in range(2))<one/8
    out=[]
    for j in [6,8]:
        z=expand(j)[0][0]
        out.append(str(z))
    return str(det),out
def poly(F,x):
    y=zero
    for a in reversed(F):y=y*x+a
    return y
def evalhd(c,x):
    h=c[-1];d=zero
    for a in reversed(c[:-1]):d=d*x+h;h=h*x+a
    e=arb(10**19)/(2**140)
    return h+ball(e),N*(d+ball(142*e))
def cover(steps):
    values={j:expand(j) for j in (1,2,4)}
    rad=ball(one/(2*steps));z=zero
    upper=[0]*6
    def count(r,z,ch,km,p,y):
        X=[4*(r*r+z*z),abs(ch),abs(p[0]),abs(p[1]),abs(y[0]),abs(y[1])]
        for i,w in enumerate(X+[abs(km)]):
            if i==6:i=1
            q=int(math.ceil(float(w.upper())*10000))+1
            assert w<arb(q)/10000
            upper[i]=max(upper[i],q)
    for ii in range(N):
        for l in range(steps):
            t=arb(2*l+1)/(2*steps)+rad
            (g,gp),(h,hp),(w,wp)=[evalhd(values[j][1][ii],t) for j in (1,2,4)]
            q=poly(values[1][2][ii],t)
            assert g>one/4 and h>0
            V=(1+(gp/L)**2).sqrt()
            ch=g/V;dl=L/(N*steps*g*g)
            count(1/g,z+dl,ch,-q*ch**3/L**2, [V*V*h,V*V*w],
                  [V*g*hp/(2*L),V*g*wp/(4*L)])
            z+=dl
    (g,d),(h,_),(u,_)=[evalhd(values[j][1][-1],one) for j in (1,2,4)]
    plus=g+d/B;minus=g-d/B
    assert plus>one/8 and B>0 and L>0
    for l in range(steps):
        w=arb(2*l+1)/(2*steps)+rad
        G=(plus+minus*w*w)/2
        T=(plus-minus*w*w)/2
        V=(w*w+(B*T/L)**2).sqrt()
        ch=G/V;Z=z+L*(1-w*w)/(2*B*g*G)
        count(w/G,Z,ch,B**2*ch**3/L**2,[h*V*V,u*V*V*w*w],
             [-B*G*V*h/L,-B*G*V*u*w*w/L])
    return upper
rec=dict(w=word,seed=seed,N=N,knots=[a,b])
try:
    det,nonzero=certify()
    rec.update(det=det,nonzero=nonzero,root=True)
    print('VERIFIED_ROOT',word,det,nonzero)
    for n in (128,512,1536):
        u=cover(n)
        passed=u[0]*u[1]**2 < 100*10000**3
        print('COVER',word,n,u,passed)
        rec[str(n)]=[u,passed]
        if passed and n>=512:break
except AssertionError as err:
    import traceback
    rec['guard']=traceback.format_exc()
print('BALL',json.dumps(rec))
raw=json.dumps(dict(center=cen,record=rec)).encode()
pathlib.Path('proof.json').write_bytes(raw)
print('DIGEST','proof.json',len(raw),hashlib.sha256(raw).hexdigest())

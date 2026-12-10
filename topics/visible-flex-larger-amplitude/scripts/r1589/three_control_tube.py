"""A coupled, directed three-control enclosure including the physical pole.
Evaluate the third component on a regular extension off both shooting zeros.
The simultaneous root therefore has the actual global second compatibility."""
import numpy as np,os,pathlib,io,hashlib,zipfile,json,math
from flint import arb,ctx
word=int(os.environ['THREE_BALLS'])
receipts=[[16402512833,26831,"db97f728d1cfd6ef3f8d115ece940d7f3b84aa4443190cd731422ae917454611"],[16403048896,27185,"b7c6efd69ce75f0c55da410ee19bda9add06e790bd08ae8d58c4603bd4973eb9"],[16402612770,27421,"904b0bf5436bf72d794aa17a6eb266ece848e51db4dd790a633f06d366af229f"],[16402687553,28436,"777acb5081c00b65927ef8f5fa0b3d171a1f2ba2f3242a7e59e8e88617bac20f"],[16403353430,28409,"d486b1832ca273feae66c51c41be9a0b33b039c6425f2485083031e4de246bbe"],[16401578556,29223,"263ca38931783504aade4c411a1f78252f04dd64990e04b816ddde92ee74fc39"]]
aid,sz,sha=receipts[word]
raw=pathlib.Path('newton.zip').read_bytes()
assert len(raw)==sz and hashlib.sha256(raw).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    nm,=[n for n in z.namelist() if n.split('/')[-1]=='zero.npz']
    source=np.load(io.BytesIO(z.read(nm)))
seed=[2,1,2,3,2,1][word]
iw=source['ix%d'%seed].tolist()
scale=10**14
cen=[round(float(t)*scale) for t in source['v%d'%seed]]
N=len(cen)-2
print('CENTER',word,seed,N,iw,cen,flush=True)
ctx.prec=160
zero=arb(0);one=arb(1)
def ball(r):return arb(0,r)
def dot(v):return sum(v,zero)
eps=one/(10**9)
L=arb(cen[0])/scale
B=arb(cen[1])/scale
def knots(full):
    return [arb(cen[i])/scale+(ball(eps) if full and i in iw else zero) for i in range(2,N+2)]+[-B*B]
def shift(i):return [one if i+2==v else zero for v in iw]
def expand(j,full=True):
    k=knots(full);r=arb(j*j)/(N*N)
    h=[one,zero,zero,zero];d=[zero]*4
    cubics=[];series=[]
    for ii,(A,C) in enumerate(zip(k,k[1:])):
        V=[A,zero,3*(C-A),-2*(C-A)]
        U=[[t,zero,3*(s-t),-2*(s-t)] for t,s in zip(shift(ii),shift(ii+1))]
        cubics.append([V]+U)
        c=[[x,y] for x,y in zip(h,d)]
        for m in range(139):
            for l in range(4):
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
        series.append(c)
    return [N*y+j*B*x for x,y in zip(h,d)],series,cubics
def evalhd(c,x):
    h=c[-1];d=zero
    for a in reversed(c[:-1]):d=d*x+h;h=h*x+a
    e=arb(10**19)/(2**140)
    return h+ball(e),N*(d+ball(142*e))
# Pair of a finite power series and a supremum tail on the unit interval.
def norm(v):return dot(abs(y) for y in v)
def times(x,y):
    p,e=x;q,f=y
    c=[zero]*(len(p)+len(q)-1)
    for i,s in enumerate(p):
        for l,t in enumerate(q):
            c[i+l]=c[i+l]+s*t
    return c,norm(p)*f+norm(q)*e+e*f
def sub(x,y,l=1):
    p,e=x;q,f=y
    assert len(p)==len(q)
    return [s-t/l for s,t in zip(p,q)],e+f/l
def field(c):
    e=arb(10**19)/(2**140)
    return (c,e),([N*i*y for i,y in enumerate(c) if i],142*N*e)
def product(P,Q):
    result=[times(P[0],Q[0])]
    for a,b in zip(P[1:],Q[1:]):
        c,r=times(a,Q[0]);d,s=times(P[0],b)
        result.append(([u+v for u,v in zip(c,d)],r+s))
    return result
def fields(cols):
    return list(zip(*[field(col) for col in cols]))
def U(cols):
    return list(zip(*[evalhd(col,one) for col in cols]))
def mul(x,y):
    return [x[0]*y[0]]+[a*y[0]+b*x[0] for a,b in zip(x[1:],y[1:])]
def fun(full):
    rows=[expand(j,full) for j in (1,2,4)]
    total=[zero]*4
    for i in range(N):
        (g,d),(h,m),(k,_)=[fields(t[1][i]) for t in rows]
        q=[(col,zero) for col in rows[0][2][i]]
        A=product(d,h);C=product(g,m)
        W=[sub(x,y,4) for x,y in zip(A,C)]
        D=[sub(y,x) for x,y in zip(A,C)]
        for j,(prod,err) in enumerate(product(product(q,k),product(W,D))):
            total[j]-=8*(dot(x/(s+1) for s,x in enumerate(prod))+ball(err.upper()))/N
    (g,d),(h,_),(k,_)=[U(t[1][-1]) for t in rows]
    P=[v+y/B for v,y in zip(g,d)];M=[v-y/B for v,y in zip(g,d)]
    D=[(15*x-y)/10 for x,y in zip(mul(P,P),mul(M,M))]
    outer=mul(mul(h,h),mul(k,D))
    return [rows[1][0],rows[2][0],[a-B**3*b for a,b in zip(total,outer)]]
def certify():
    y=[r[0] for r in fun(False)]
    Z=[r[1:] for r in fun(True)]
    def adj(i,j):
        u,v=(j+1)%3,(j+2)%3
        a,b=(i+1)%3,(i+2)%3
        return Z[u][a]*Z[v][b]-Z[u][b]*Z[v][a]
    det=dot(Z[0][i]*adj(i,0) for i in range(3))
    print('JACOBIAN',str(det),flush=True)
    assert abs(det)>one/10**9
    H=[[adj(i,j)/det for j in range(3)] for i in range(3)]
    for i in range(3):
        assert abs(dot(H[i][k]*y[k] for k in range(3)))<eps/4
        assert dot(abs((i==l)*one-dot(H[i][k]*Z[k][l] for k in range(3))) for l in range(3))<one/2
    out=[]
    for j in [6,8]:
        z=expand(j)[0][0]
        assert abs(z)>one/10**6
        out.append(str(z))
    return str(det),out
def poly(F,x):
    y=zero
    for a in reversed(F):y=y*x+a
    return y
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
            (g,gp),(h,hp),(w,wp)=[evalhd(values[j][1][ii][0],t) for j in (1,2,4)]
            q=poly(values[1][2][ii][0],t)
            assert g>one/4 and h>0
            V=(1+(gp/L)**2).sqrt()
            ch=g/V;dl=L/(N*steps*g*g)
            count(1/g,z+dl,ch,-q*ch**3/L**2, [V*V*h,V*V*w],
                  [V*g*hp/(2*L),V*g*wp/(4*L)])
            z+=dl
    (g,d),(h,_),(u,_)=[evalhd(values[j][1][-1][0],one) for j in (1,2,4)]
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
rec=dict(w=word,seed=seed,N=N,knots=iw)
try:
    det,nonzero=certify()
    rec.update(det=det,nonzero=nonzero,root=True)
    print('VERIFIED_ROOT',word,det,nonzero)
    for n in (256,1024,3072,8192):
        u=cover(n)
        passed=u[0]*u[1]**2 < 100*10000**3
        print('COVER',word,n,u,passed)
        rec[str(n)]=[u,passed]
        if passed and n>=1024:break
except AssertionError as err:
    import traceback
    rec['guard']=traceback.format_exc()
print('BALL',json.dumps(rec))
raw=json.dumps(dict(center=cen,record=rec)).encode()
pathlib.Path('proof.json').write_bytes(raw)
print('DIGEST','proof.json',len(raw),hashlib.sha256(raw).hexdigest())

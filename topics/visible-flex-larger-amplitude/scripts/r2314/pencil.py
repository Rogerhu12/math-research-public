from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10643]
print(prefix+r'''import sys
from fractions import Fraction
from flint import arb,arb_mat,ctx
src=sys.modules[__name__]
def ex(x):
    p,q=float(x).as_integer_ratio()
    return arb(p)/q

def exq(x):return arb(x.numerator)/x.denominator
def amat(a):return arb_mat([[ex(x) for x in r] for r in a])
def dot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))

def repaired(L,D,K,m):
    X,R=ex(src.X),ex(src.geom.R)
    rx,rxx=[ex(s) for s in src.seam]
    def ch(l,s,d):
        if d==0:return arb(s**l)
        if d==1:return 2*s**(l+1)*l*l/X
        return 4*s**l*l*l*(l*l-1)/(3*X*X)
    J=arb_mat([[ch(l,s,d) for l in range(6)] for s in (-1,1) for d in range(3)]).inv()
    d1=[(m+2*j*(j+m+1))/R for j in range(K)]
    d2=[(m*(m-1)+(4*m+2)*j*(j+m+1)+2*j*(j-1)*(j+m+1)*(j+m+2))/(R*R) for j in range(K)]
    G=[]
    for side in (-1,1):
        for d in range(3):
            active=side==1 or (m%2==0 and d in (0,2)) or (m%2==1 and d==1)
            target=([arb(1)]*K,[rx*v for v in d1],[rx*rx*e+rxx*v for e,v in zip(d2,d1)])[d] if side==1 else [arb(0)]*K
            G.append([ch(l,side,d) if active else arb(0) for l in range(D+1)]+[-v for v in target])
    T=amat(L);H=J*(arb_mat(G)*T)
    for i in range(6):
        for j in range(T.ncols()):T[i,j]-=H[i,j]
    return T

def loaded():
    def unpack(n,sha,mem):
        p=src.get_file(n,sha).read(mem)
        with np.load(io.BytesIO(p),allow_pickle=False) as z:return {k:z[k] for k in z.files}
    cs=unpack(16567381659,"7f31054ada06236aa203c5cd5dbae3db5b5651669caa11344d3593d2e7e98865","geometry-spaces.npz")
    fine=unpack(16564689306,"a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a","coupled-state.npz")
    cfg=[(src.d,src.m,src.k),(src.Do,src.Mo,src.Ko),(59,57,32)]
    bases=[[cs[f"g{i}_m{m}"] for m in range(M+1)] for i,(D,M,K) in enumerate(cfg)]
    zs=[(src.zinit.reshape(1,-1),src.told,"first"),(src.zold,src.told,"later"),(fine["U"],fine["t"],"all")]
    return cfg,bases,zs

def times(x,t):
    q=[Fraction.from_float(float(v)) for v in x];z=Fraction.from_float(float(t))
    if z in q:return [arb(int(v==z)) for v in q]
    w=[Fraction((-1)**i,2 if i in (0,len(x)-1) else 1)/(z-v) for i,v in enumerate(q)];a=sum(w)
    return [exq(v/a) for v in w]

def exact_coefficients(ts,cfg,bases,zs):
    store=[[[{} for h in range(3)] for j in range(len(y[0]))] for y in zs]
    for ig,(L,(D,M,K)) in enumerate(zip(bases,cfg)):
        gr=[ig] if ig<3 else [3,4,5]
        reduced=[repaired(l,D,K,m) for m,l in enumerate(L)]
        for j in gr:
            U,x,mode=zs[j]
            off=0
            for h in range(3):
                for m in range(int(h!=2),M+1,2):
                    nr=reduced[m].ncols()
                    A=amat(U[:,off:off+nr])*reduced[m].transpose()
                    off+=nr
                    for it in range(len(U)):
                        store[j][it][h][m]=[A[it,k] for k in range(A.ncols())]
            assert off==U.shape[1]
    return store

def jet_old(t,x,q,u,v):
    X=src.yk if u else src.xk
    j=np.clip(np.searchsorted(X,x,side="right")-1,0,len(X)-2)
    h=ex(X[j+1])-ex(X[j]);s=(ex(x)-ex(X[j]))/h
    slab,jcontrol=t
    ws=[arb(int(jcontrol==i)) for i in range(26)]
    def value(k,l,n,axis):
        if u:return ex(src.V0[slab,jcontrol,k,n,l,axis])
        if k==len(X)-1:
            b,e=[ex(z) for z in src.seam]
            vals=[dot(ws,[ex(z) for z in src.V0[slab,:,-1,i,l,axis]]) for i in range(3)]
            return (vals[0],b*vals[1],b*b*vals[2]+e*vals[1])[n]
        return ex(src.U0[slab,jcontrol,k,n,l,axis])
    result=[]
    for ax in range(3):
        total=[arb(0)]*5
        for m in range(int(ax!=2),26,2):
            a,ad,add=[value(j,m,b,ax) for b in range(3)]
            z,zd,zdd=[value(j+1,m,b,ax) for b in range(3)]
            y=h*ad;e=h*h*add/2;i=z-a-y-e;k=h*zd-y-2*e;l=h*h*zdd/2-e
            co=(a,y,e,10*i-4*k+l,-15*i+7*k-2*l,6*i-3*k+l)
            p=sum(c*s**j for j,c in enumerate(co))
            d=sum(j*c*s**(j-1) for j,c in enumerate(co) if j)/h
            arg=ex(q)*m;ang=arg.sin() if ax==1 else arg.cos();der=m*(arg.cos() if ax==1 else -arg.sin())
            dd=sum(j*(j-1)*c*s**(j-2) for j,c in enumerate(co) if j>1)/(h*h)
            terms=[d*ang,p*der,dd*ang,d*der,-m*m*p*ang]
            total=[a+b for a,b in zip(total,terms)]
        result.append(total)
    return result

def flatten(M):return [q for row in M for q in row]
def polynomial_basis(xs,t):
    prefix=[arb(1)]
    for x in xs:prefix.append(prefix[-1]*(t-x))
    right=arb(1);answer=[]
    for j in range(len(xs)-1,-1,-1):
        answer.append(right*prefix[j]*(-1)**j/(2 if j==0 or j==len(xs)-1 else 1))
        right*=t-xs[j]
    return answer[::-1]
def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in [(1,2),(2,0),(0,1)]]


def radial2(disk,x,q,cfg,cf):
    X=ex(src.X);R=ex(src.geom.R);r=2*ex(x)/X-1
    u=ex(x)/R;C=math.comb
    E=[arb(0),arb(0)];T=[arb(1),r];D=[arb(0),arb(1)]
    for j in range(2,1+max(g[0] for g in cfg)):
        E.append(4*D[-1]+2*r*E[-1]-E[-2])
        T.append(2*r*T[-1]-T[-2]);D.append(2*T[-2]+2*r*D[-1]-D[-2])
    rows=[]
    for (d,M,K),group in zip(cfg,cf):
        fun={}
        for m in range(M+1):
            if not disk:
                fun[m]=[T[:d+1],[a*2/X for a in D[:d+1]],[a*4/X**2 for a in E[:d+1]]]
                continue
            fun[m]=[]
            for b in range(3):
                A=[u**(m+2*j-b)*math.prod(range(m+2*j-b+1,m+2*j+1))/R**b if m+2*j>=b else arb(0) for j in range(K)]
                fun[m].append([sum((-1)**(i-j)*C(i,j)*C(i+m+j,i)*A[j] for j in range(i+1)) for i in range(K)])
        for raw in group:
            vals=[]
            for h,modes in enumerate(raw):
                y=[arb(0)]*5
                for m,W in modes.items():
                    w=ex(q)*m;a=w.sin() if h==1 else w.cos();b=m*(w.cos() if h==1 else -w.sin())
                    p,v,s=[dot(W[d+1:] if disk else W[:d+1],A) for A in fun[m]]
                    y=[e+f for e,f in zip(y,(v*a,p*b,s*a,v*b,-m*m*p*a))]
                vals.extend(y)
            rows.append(vals)
    return rows

def cardinals(slab,L,R,n):
    lower,upper=[0,1,3,4][slab:slab+2]
    W=[]
    for j in range(n+1):
        u=(1+(arb.pi()*j/n).cos())/2
        t=(lower+u*(upper-lower))/4
        a=[ex(w)*math.comb(25,k)*u**k*(1-u)**(25-k) for k,w in enumerate(src.wt[slab])]
        l=polynomial_basis(L,t);r=polynomial_basis(R,t)
        h,p,q=sum(a),sum(l),sum(r)
        if not j:scale=h*p*q
        W.append([s*p*q/scale for s in a]+[s*h*q/scale for s in l]+[s*h*p/scale for s in r])
    return arb_mat(W)
def transform(n):
    w=[(arb.pi()*k/n).cos()/n for k in range(2*n)]
    return arb_mat([[w[(i*j)%(2*n)]*(1 if i in (0,n) else 2)/(2 if j in (0,n) else 1) for j in range(n+1)] for i in range(n+1)])
def evaluate(n,m):
    s=[(arb.pi()*k/(2*m)).sin() for k in range(4*m)]
    return arb_mat([[s[(m+(2*j+1)*k)%(4*m)] for k in range(n+1)] for j in range(m)]+
                   [[-s[((2*j+1)*k)%(4*m)] for k in range(n+1)] for j in range(m)])
def bins(C,V,m):
    n=C.nrows()-1
    a=[[C[j,i] for j in range(n+1)] for i in range(C.ncols())]
    for c in list(a):
        b=[arb(0)]*(n+2)
        for j in range(n-1,-1,-1):b[j]=b[j+2]+2*(j+1)*c[j+1]
        b[0]/=2;a.append(b[:-1])
    b=[[v*j for j,v in enumerate(c)] for c in a];r=arb.pi()/(2*m)
    g=[sum(abs(v)*j for j,v in enumerate(c))*r*r/2 for c in b]
    P=V*arb_mat(list(map(list,zip(*(a+b)))))
    f=arb("0 +/- 1")
    for j in range(m-1,-1,-1):
        p=[P[j,i] for i in range(len(a))]
        yield p,[v+f*(abs(P[j+m,len(a)+i])*r+g[i]) for i,v in enumerate(p)],r
def out(x):
    # verify the rounding on the enclosure, including Arb radius
    a=math.floor(float(x.lower())*10**13)-2
    b=math.ceil(float(x.upper())*10**13)+2
    assert arb(a)/10**13<x and arb(b)/10**13>x
    return (a,b)
def inspect(loc):
    disk,x,q=loc
    if disk:x*=src.geom.R
    extra=radial2(disk,x,q,cfg,cf)
    report=[];rows=[]
    for slab,A in enumerate(weights):
        T=A*arb_mat([flatten(jet_old((slab,j),x,q,disk,0)) for j in range(26)]+extra)
        nums=[]
        for j in range(n+1):
            a,b,h,k,l=[[T[j,u+5*w] for w in range(3)] for u in range(5)]
            N=cross(a,b)
            nums.append([dot(N,d) for d in (h,k,l)])
        if any(not (a*c-b*b>0) for a,b,c in nums):return ["sign",slab]
        for p,B,r in bins(DCT*arb_mat(nums),V,m):
            a,b,c,u,v,w=B
            if not a*c-b*b>0:return ["unresolved sign",slab]
            du=(u*c-a*w)/(c*c);dv=(v*c-b*w)/(c*c)
            R=[p[0]/p[2]+err*r*abs(du),p[1]/p[2]+err*r*abs(dv)]
            W=[du,dv,du+dv,du-dv]
            rows.append(flatten([out(y) for y in R])+[1 if y>0 else -1 if y<0 else 0 for y in W])
        report.append([out(nums[-1][0]/nums[-1][2]),out(nums[-1][1]/nums[-1][2])])
    H=np.asarray(rows,dtype=np.int64)
    H=np.column_stack((H[:,:4],H[:,4:],-H[:,4:]))
    N=len(H);C=H[:,4:]==1
    if C.all(axis=0).any():return ["strict",np.where(C.all(axis=0))[0].tolist(),report]
    cut=np.minimum.accumulate(np.where(C,N,np.arange(N)[:,None])[::-1],axis=0)[::-1].max(axis=1)
    for j in range(N):
        k=cut[j]
        if k==N:continue
        a,b,c,d=H[j,:4]
        v=H[k:]
        hit=(v[:,0]<=b)&(v[:,1]>=a)&(v[:,2]<=d)&(v[:,3]>=c)
        if hit.any():return ['overlap',j,int(k+np.argmax(hit)),report]
    return ['simple',report]

ctx.prec=320
part=int(os.environ['SECTION'])
cfg,bases,zs=loaded();cf=exact_coefficients([],cfg,bases,zs)
L=[ex(x) for x in zs[0][1]];R=[ex(x) for x in zs[2][1]]
n=3*(25+len(L)+len(R)-2);m=1536
pts=[(disk,x,q) for q in [.16,.77,1.32] for disk,xs in [(0,[.003,.05,.11,.2,src.X*.92,src.X*.99]),(1,[.05,.3,.6,.92])] for x in xs][part::6]
print("DIM",n,pts,flush=True)
weights=[cardinals(i,L,R,n) for i in range(3)]
err=arb("0 +/- 1");DCT=transform(n);V=evaluate(n,m)
ans=[]
for v in pts:
    a=inspect(v)
    ans.append([v,a])
    print("PENCIL",json.dumps(ans[-1]),flush=True)
np.savez("coupled-state.npz",loc=pts,n=n,m=m)
Path("coupled-report.json").write_text(json.dumps(ans)+'\n')
print("FINISHED_COUPLED",len(ans),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
''',end="")

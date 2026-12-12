from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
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
    return arb_mat([[T[i,j] for j in range(T.ncols())] for i in range(D+1)])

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
    store=[[[{} for h in range(3)] for j in range(6)] for t in ts]
    for ig,(L,(D,M,K)) in enumerate(zip(bases,cfg)):
        gr=[ig] if ig<3 else [3,4,5]
        reduced=[repaired(l,D,K,m) for m,l in enumerate(L)]
        for j in gr:
            U,x,mode=zs[j]
            weight=[times(x,t) for t in ts]
            if mode=="first":weight=[v[:1] for v in weight]
            if mode=="later":weight=[v[1:] for v in weight]
            W=arb_mat(weight)
            off=0
            for h in range(3):
                for m in range(int(h!=2),M+1,2):
                    nr=reduced[m].ncols()
                    A=(W*amat(U[:,off:off+nr]))*reduced[m].transpose()
                    off+=nr
                    for it in range(len(ts)):
                        store[it][j][h][m]=[A[it,k] for k in range(A.ncols())]
            assert off==U.shape[1]
    return store

def jet_old(t,x,q,u,v):
    X=src.xk
    j=np.clip(np.searchsorted(X,x,side="right")-1,0,len(X)-2)
    h=ex(X[j+1])-ex(X[j]);s=(ex(x)-ex(X[j]))/h
    bounds=(0,.25,.75,1);slab=0 if t<=.25 else (1 if t<=.75 else 2)
    w=(ex(t)-ex(bounds[slab]))/(ex(bounds[slab+1])-ex(bounds[slab]))
    ws=[ex(z)*math.comb(25,k)*w**k*(1-w)**(25-k) for k,z in enumerate(src.wt[slab])]
    a=sum(ws);ws=[z/a for z in ws]
    def value(k,l,n,axis):
        if k==len(X)-1:
            b,e=[ex(z) for z in src.seam]
            vals=[dot(ws,[ex(z) for z in src.V0[slab,:,-1,i,l,axis]]) for i in range(3)]
            return (vals[0],b*vals[1],b*b*vals[2]+e*vals[1])[n]
        return dot(ws,[ex(z) for z in src.U0[slab,:,k,n,l,axis]])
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

def jet_series(raw,x,q,u,v):
    X=ex(src.X);r=2*ex(x)/X-1
    E=[arb(0),arb(0)]
    T=[arb(1),r];D=[arb(0),arb(1)]
    for k in range(2,75):
        E.append(4*D[-1]+2*r*E[-1]-E[-2])
        T.append(2*r*T[-1]-T[-2]);D.append(2*T[-2]+2*r*D[-1]-D[-2])
    ans=[]
    for h,modes in enumerate(raw):
        y=[arb(0)]*5
        for m,c in modes.items():
            w=ex(q)*m;a=w.sin() if h==1 else w.cos();b=m*(w.cos() if h==1 else -w.sin())
            p=dot(c,T);d=(2/X)*dot(c,D);dd=(2/X)**2*dot(c,E)
            terms=[d*a,p*b,dd*a,d*b,-m*m*p*a]
            y=[a0+b0 for a0,b0 in zip(y,terms)]
        ans.append(y)
    return ans

def forms(t,x,q,cf):
    old=jet_old(t,x,q,0,0)
    for field in cf[:3]:
        add=jet_series(field,x,q,0,0)
        old=[[a+b for a,b in zip(s,v)] for s,v in zip(old,add)]
    p,r,h,j,k=map(list,zip(*old))
    E,F,G=dot(p,p),dot(p,r),dot(r,r)
    D=E*G-F*F
    assert D>0
    n=[c/D.sqrt() for c in cross(p,r)]
    a,b,c=[dot(n,v) for v in (h,j,k)]
    def row(i,u):
        v=ex(u[0]);w=ex(u[1])
        l=a*v+b*w;m=b*v+c*w
        return [v*v*E+2*v*w*F+w*w*G,-2*(v*l+w*m),(G*l*l-2*F*l*m+E*m*m)/D]
    return row
def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in [(1,2),(2,0),(0,1)]]
def price():
    import itertools
    ctx.prec=320
    witness=src.get_file(16571119148,"f1fa86a661b0670d54d1d260be5174878c15ddc4a0de0ba521d74a5cf37db87c").read("convex-hull-witness.json")
    assert hashlib.sha256(witness).hexdigest()=="1eff74d4032a5a4ff01607ac57fc690a09096da64dedd9fc5f7a37e6ffc54ba6"
    trials=json.loads(witness)
    ts=[0.,5/256,.015225383132953851,1.,.5,.25,.75]
    cfg,bases,zs=loaded()
    X=exact_coefficients(ts,cfg,bases,zs)
    data=[]
    for trial in trials:
        for contact in trial['contacts']:
            x,q=contact[:2]
            A=[forms(t,x,q,z) for t,z in zip(ts,X)]
            axes=[(1,j/4) for j in range(-4,5)]+[(j/4,1) for j in range(-3,4)]
            rows=[];key=[]
            for i in range(1,len(ts)):
                for u in axes:
                    I=A[0](i,u);J=A[i](i,u)
                    assert I[0]>0
                    rows.append([(b-a)/I[0] for b,a in zip(J,I)])
                    key.append([ts[i],*u])
            V=np.array([[float(a) for a in z] for z in rows])
            ix=np.array(list(itertools.combinations(range(len(rows)),3)))
            W=np.cross(V[ix,1],V[ix,2])
            gap=np.abs(np.sum(W*V[ix,0],axis=1))/(1.e-65+np.sum(abs(W),axis=1))
            q0=ix[np.argmax(gap)]
            r,a,b=map(list,zip(*(rows[i] for i in q0)))
            w=cross(a,b)
            val=abs(dot(w,r))/sum(map(abs,w))
            lo=int(float(val)*1.e16)-1
            assert val>arb(lo)/10**16
            log=dict(x=x,q=q,tests=[key[i] for i in q0],rows=[[str(v) for v in rows[i]] for i in q0],lo=lo,value=str(val))
            data.append(log)
            print("PRICE_TEST",x,q,log['tests'],lo,str(val),flush=True)
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    np.savez('coupled-state.npz',lower=[v["lo"] for v in data])
    print('FINISHED_COUPLED',len(data),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
price()
''',end="")

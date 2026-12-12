"""Ball enclosures on every angle and radius of two actual material disks.
Use exact binary64 geometry controls. The profile constants and knots are
the decimals in the input. Angle handled by Taylor with last derivative
over the entire interval. Quintic radial splines in Bernstein form.
"""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=154
pi=A.pi()
zero=A(0);one=A(1)
unit=A(0,1)
def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def exact(v):
    a,b=float(v).as_integer_ratio()
    return A(a)/b

def waves(x,n,d,h):
    # Scaled derivative j / j! of cos(m theta), sin(m theta).
    out=[]
    for m in range(n+1):
        u=(m*x).cos();v=(m*x).sin()
        U=[u];V=[v]
        for i in range(1,d+1):
            a=m*h/i
            U.append(-a*V[-1]);V.append(a*U[-2])
        out.append((U,V))
    return out

def slope(x,w,T,d,h,C):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if not turn[0]>0:raise ValueError("turn enclosure")
    c=[alpha.cos()];s=[alpha.sin()];rho=[C/turn[0]]
    for i in range(1,d+1):
        c.append((-h/i)*sum(turn[k]*s[i-1-k] for k in range(i)))
        s.append((h/i)*sum(turn[k]*c[i-1-k] for k in range(i)))
        rho.append(-sum(turn[k]*rho[i-k] for k in range(1,i+1))/turn[0])
    def product(u,v):return [sum(u[k]*v[i-k] for k in range(i+1)) for i in range(d+1)]
    return [[-C*v for v in s],[C*v for v in c],product(c,rho),product(s,rho)]

def angles(offset,w,n,number,d,C):
    h=pi/(2*number)
    records=[]
    for i in range(number):
        x=offset+(2*i+1)*h
        T=waves(x,n,d,h)
        S=waves(x+unit*h,n,d,h)
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C)
        def osc(m,j):return T[m][j][:d]+S[m][j][d:]
        terms=[g[j][:d]+r[j][d:] for j in (2,3)]+[osc(0,0)]
        terms.extend(osc(m,j) for m in range(1,n+1) for j in range(2))
        # Integrate the tangent polynomial from the center. Its last
        # coefficient is an interval, valid for either integration side.
        curves=[[zero]+[h*(g[j][k] if k<d-1 else r[j][k])/(k+1) for k in range(d)] for j in [0,1]]
        records.append((curves,terms))
    # Half turn gives the initial point without a quadrature constant.
    Z=[-sum(sum(X[j][1::2])+(X[j][-1]-X[j][-1])/2*(1-d%2) for X,_ in records) for j in range(2)]
    mark=Z.copy()
    for X,terms in records:
        for j in range(2):
            X[j][0]=Z[j]-sum(v*(-1)**k for k,v in enumerate(X[j]) if k)
            Z[j]=sum(X[j])
    return mark,[Matrix(X+terms) for X,terms in records]

def bernstein(cfg,vec,K):
    n=cfg["modes"];r=cfg["odd_terms"]
    f=cfg["top"];L=cfg["L"];k0=cfg["k0"]
    elev=vec[0];ell=vec[1].exp();b=vec[2]
    h=(ell+K/ell)/2;d=(ell-K/ell)/2
    co=(2*b).cos();si=(2*b).sin()
    knots=cfg["mesh"];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=knots[i]+(knots[i+1]-knots[i])*u
            B={i+5:one}
            for k in range(1,6):
                R={}
                for j,val in B.items():
                    den=t[j+k]-t[j]
                    R[j]=R.get(j,zero)+val*(v-t[j])/den
                    R[j-1]=R.get(j-1,zero)+val*(t[j+k]-v)/den
                B=R
            e=lambda y:1-10*y**3+15*y**4-6*y**5
            a=lambda y:y-6*y**3+8*y**4-3*y**5
            g=lambda y:y*y*(1-y)**3/2
            first=B.get(2,zero)*knots[1]*knots[2]/20
            last=B.get(m+3,zero)*(1-knots[-2])*(1-knots[-3])/20
            body.append([e(v),-k0*L**2*first,L*a(1-v),L*a(v),e(1-v),-L**2*last]+[B.get(j+3,zero) for j in range(m)])
        return mat*Matrix(body)
    coeff=[]
    for axis in range(3):
        B=[[zero]*(2*f+5) for i in range(m+6)]
        def trig(j,sin):return 4+2*j-int(not sin)
        if axis<2:
            B[0][axis]=one;B[1][2+axis]=one
            B[2][trig(1,axis==1)]=one
        else:
            B[3][4]=one;B[4][4]=elev
            B[5][4]=h;B[5][trig(2,False)]=d*co;B[5][trig(2,True)]=d*si
        start=3+axis*m*(n+1+r)
        for i in range(m):
            for j in range(n+1):
                freq=2*j+int(axis<2)
                B[i+6][trig(freq,axis==1) if freq else 4]=vec[start+i*(n+1)+j]
            for j in range(r):
                freq=2*j+(1 if axis<2 else 2)
                B[i+6][trig(freq,axis!=1)]=vec[start+m*(n+1)+i*r+j]
        coeff.append(Matrix(B))
    result=[]
    for i in range(len(knots)-1):
        D=segment(i)
        for H in coeff:result.extend((D*H).tolist())
    return Matrix(result)

def grad(v,h):return [(b-a)*((len(v)-1)/h) for a,b in zip(v,v[1:])]
def down(v,dv):
    # v as Bernstein of degree d with value zero at the right end.
    # Divide by 1-y on a final span of length dv.
    n=len(v)-1
    return [u*(n/((n-j)*dv)) for j,u in enumerate(v[:-1])]
def elevate(v):
    n=len(v)
    return [v[0]]+[(v[i]*(n-i)+v[i-1]*i)*(one/n) for i in range(1,n)]+[v[-1]]
def mulh(v,a,b):
    n=len(v)
    return [v[0]*a]+[(v[i]*(a*(n-i))+v[i-1]*(b*i))*(one/n) for i in range(1,n)]+[v[-1]*b]
def times(p,q):
    a=len(p)-1;b=len(q)-1
    return [sum((p[i]*q[j-i])*(comb(a,i)*comb(b,j-i)) for i in range(max(0,j-b),min(j,a)+1))*(one/comb(a+b,j)) for j in range(a+b+1)]
def zipadd(a,b):return [u+v for u,v in zip(a,b)]
def zipsub(a,b):return [u-v for u,v in zip(a,b)]
def dots(X,Y):
    t=[times(x,y) for x,y in zip(X,Y)]
    return zipadd(zipadd(*t[:2]),t[2])
def make_field(M,k,cfg,last):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    dv=a-b;h=cfg["h"];L=cfg["L"];C=cfg["C"]
    F=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
    dphi=lambda X:[p.derivative()*(one/h) for p in X]
    out=[]
    for x in F:
        u=grad(x,dv)
        v=dphi(x);p=grad(u,dv)
        q=zipadd(mulh(grad(v,dv),a,b),v)
        z=zipsub(dphi(v),mulh(u,a,b))
        # Remove the angular connection terms before the polar
        # factors. These identities use the exact prescribed polar jet.
        if last:
            v=down(v,dv)
            q=down(down(q,dv),dv)
            z=down(down(z,dv),dv)
        out.append([x,[w*(one/L) for w in u],[w*(one/C) for w in v],[w*(one/L**2) for w in p],
                    [w*(one/(L*C)) for w in q],[w*(one/C**2) for w in z]])
    X,U,V,P,Q,D=[list(z) for z in zip(*out)]
    g=[dots(U,U),dots(U,V),dots(V,V)]
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

def project(T):
    return [[p(unit) for p in row] for row in T]

def split(a):
    L=[];R=[]
    while a:
        L.append(a[0]);R.append(a[-1]);a=[(x+y)/2 for x,y in zip(a,a[1:])]
    return L,R[::-1]
def bounds(T):
    def interval(r):
        v=r[0]
        for q in r[1:]:v=v.union(q)
        return v
    return [interval(r) for r in T]

def cross(x,y):
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def pos(a,b,c):return a>0 and c>0 and a*c>b*b
def hull(row):
    x=row[0]
    for r in row[1:]:x=x.union(r)
    return x

def triangle(a,b):
    return [x.union(y) for x,y in zip(a,b)]

def focal(cfg,u,v,G0,G1,GG,last,edge):
    # Any x between endpoints has T(x) = V(x) cross U(x) quadratic.
    # The mixed second derivative has one removable radial factor.
    R=cfg["R1"]
    X,U,V,P,Q,D=[u[i:i+3] for i in range(0,18,3)]
    Y,I,J,Aa,B,C=[v[i:i+3] for i in range(0,18,3)]
    if last:
        Xh=triangle(u[18:20],v[18:20])
        uz,vz=triangle(u[20:],v[20:])
        s=triangle(U,I);t=triangle(V,J)
        Nh=[t[1]*uz-vz*s[1],vz*s[0]-t[0]*uz]
    else:
        Xh=triangle(X[:2],Y[:2])
        uz=U[2].union(I[2])
        Nh=cross(triangle(V,J),triangle(U,I))[:2]
        Q=[x/edge for x in Q];B=[x/edge for x in B]
    if not uz>0:return "height"
    g=[a.union(b).union((a+b-z)/2) for a,b,z in zip(G0,G1,GG)]
    a,b,c=g
    det=a*c-b*b
    if not det>0:return "area"
    area=det.sqrt()
    if not area*dot(Nh,Xh)>R*dot(Nh,Nh):return "cylinder"
    p=cross(V,U);r=cross(J,I)
    m=zipadd(cross(V,I),cross(J,U))
    def interval(f,y):
        d=dot(p,f).union(dot(r,y))
        d=d.union((dot(p,y)+dot(m,f))/3)
        d=d.union((dot(r,f)+dot(m,y))/3)
        return R*d
    l=interval(P,Aa);k=interval(Q,B);n=interval(D,C)
    for s in (1,-1):
        if not pos(area*a+s*l,area*b+s*k,area*c+s*n):return "focal"
    return "pass"

def admissible(cfg,tensors,ng):
    # The constant comparison and all correlated differences
    # have already been formed in the common polynomial basis.
    W=tensors[:3];x=tensors[3:6];y=tensors[6:9];d=tensors[9:12]
    pad=[cfg["eps"]*z for z in W]
    for term in (x,y):
        for side in [1,-1]:
            if not pos(*[p+side*q for p,q in zip(pad,term)]):return "node"
    for h in range(ng):
        u=A(h)/ng;v=A(h+1)/ng
        mixed=[p+(one-(u+v)/2)*l+(u+v)*r/2-((u+v)/2-u*v)*a
            for p,l,r,a in zip(pad,x,y,d)]
        if not pos(*mixed):return "mixed"
    return "pass"

def time_test(cfg,u,v,G0,G1,GG,last,edge,left):
    state=focal(cfg,u,v,G0,G1,GG,last,edge)
    if state=="pass" or left==0:return state
    half=[(x+y)/2 for x,y in zip(u,v)]
    small=[z/4 for z in GG]
    center=[(x+y)/2-z for x,y,z in zip(G0,G1,small)]
    state=time_test(cfg,u,half,G0,center,small,last,edge,left-1)
    if state!="pass":return state
    return time_test(cfg,half,v,center,G1,small,last,edge,left-1)

def prove(cfg,S,T,H,a,b,last,initial,depth,stop,counter):
    raw=bounds(H)
    state=admissible(cfg,raw,cfg["ng"])
    if state=="pass":
        u,v=bounds(S),bounds(T)
        if initial and not raw[12]<cfg["radius"]**2:
            state="radius"
        else:
            W=raw[:3]
            state=time_test(cfg,u,v,zipadd(W,raw[3:6]),zipadd(W,raw[6:9]),raw[9:12],last,a.union(b),min(4,max(0,depth-1)))
    if state=="pass":
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return []
    if depth>=stop:return [float(a),float(b),state]
    mid=(a+b)/2
    L=[list(zip(*(split(row) for row in rows))) for rows in [S,T,H]]
    for i,(e,f) in enumerate([(a,mid),(mid,b)]):
        fail=prove(cfg,L[0][i],L[1][i],L[2][i],e,f,last,initial,depth+1,stop,counter)
        if fail:return fail
    return []

def cover(cfg,X,Y,H,a,b,last,initial,stats,L=zero-one,R=one,level=0):
    interval=L.union(R)
    def point(T):return [[p(interval) for p in row] for row in T]
    count=Counter()
    stop=min(cfg["depth"],5+level)
    fail=prove(cfg,point(X),point(Y),point(H),a,b,last,initial,0,stop,count)
    if not fail:
        stats["ok"]+=count["ok"]
        stats["depth"]=max(stats["depth"],count["depth"])
        stats["resolution"]=max(stats["resolution"],level)
        return []
    if level>=cfg["max_angle"]:
        stats[fail[-1]]+=1
        return [float(L),float(R)]+fail
    mid=(L+R)/2
    return cover(cfg,X,Y,H,a,b,last,initial,stats,L,mid,level+1) or cover(cfg,X,Y,H,a,b,last,initial,stats,mid,R,level+1)

def derivative_dist(X,Y):
    du=[zipsub(a,b) for a,b in zip(X[3:6],Y[3:6])]
    dv=[zipsub(a,b) for a,b in zip(X[6:9],Y[6:9])]
    return [dots(du,du),dots(du,dv),dots(dv,dv)]

def blended_reference(inputs,cfg):
    # The Lobatto quadrature weights are fixed on the *original* time
    # nodes, not on the endpoints selected for actual affine motion.
    s=len(inputs)//2
    assert len(inputs)==2*s+1
    mix=A(str(cfg["fraction"]))
    weights=[mix/(2*s)*(one/2 if i==0 or i==2*s else one)+(1-mix if i==s else 0)
        for i in range(len(inputs))]
    d=cfg["mesh"];h=cfg["h"];L=cfg["L"];C=cfg["C"]
    G=[]
    for k in range(len(d)-1):
        w=[]
        dh=d[k+1]-d[k];last=k+2==len(d)
        for X,wt in zip(inputs,weights):
            U=[];V=[]
            for j in range(3):
                x=[Poly(r) for r in X[18*k+6*j:18*k+6*(j+1)]]
                u=grad(x,dh)
                v=[p.derivative()*(one/h) for p in x]
                if last:v=down(v,dh)
                U.append([p*(one/L) for p in u])
                V.append([p*(one/C) for p in v])
            H=[dots(U,U),dots(U,V),dots(V,V)]
            if not w:w=[[z*wt for z in a] for a in H]
            else:w=[zipadd(row,[z*wt for z in a]) for row,a in zip(w,H)]
        G.append(w)
    return G

def process(section,angles_left,angles_right):
    # Return interval matrix products for the radial and temporal covers.
    stats=Counter();fails=[]
    d=cfg["mesh"];az=cfg["ng"];m=cfg["top"]
    for j in range(section,cfg['quadrant'],4):
        # One matrix product for every angular Taylor coefficient of every
        # radial Bernstein coefficient of the new physical nodes.
        inputs=[(c*o[1][j]).tolist() for c,o in zip(coeff,models)]
        width=cfg["order"]+1
        rows=[[v for row in x for v in row] for x in inputs]
        combined=(cfg["map"]*Matrix(rows)).tolist()
        def at(i):
            v=combined[i]
            return [v[u:u+width] for u in range(0,len(v),width)]
        A0=at(-1)
        center=[make_field(A0,k,cfg,k+2==len(d)) for k in range(len(d)-1)]
        reference=blended_reference(inputs,cfg)
        old=None
        for p in range(M+1):
            if p==M:
                new=center
            else:
                mat=at(p)
                new=[make_field(mat,k,cfg,k+2==len(d)) for k in range(len(d)-1)]
            if old is not None:
                for k,((X,g),(Y,h),W) in enumerate(zip(old,new,reference)):
                    a=one-d[k];b=one-d[k+1];last=k+2==len(d)
                    GG=derivative_dist(X,Y)
                    H=W+[zipsub(u,w) for u,w in zip(g,W)]+[zipsub(u,w) for u,w in zip(h,W)]+GG
                    if p==1:H.append(dots(X[:3],X[:3]))
                    why=cover(cfg,X,Y,H,a,b,last,p==1,stats)
                    if why:fails.append([j,p-1,k]+why)
            old=new
        stats["angles"]+=1
        if j%32==section:log("TRACK",j=j,counter=stats,seconds=time.monotonic()-begin)

        if sum(v for key,v in stats.items() if key not in ["ok","depth","angles","resolution"])>cfg["stop_after"]:break
    jobs_out.put((section,stats,fails))
def main():
    global cfg,coeff,models,M,jobs_out,begin
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    K=exact(raw["K"].item())
    rows=[[exact(x) for x in row] for row in raw["rows"]]
    n=len(cfg["arclength_modes"]);m=len(rows)//2
    assert 2*m+1==len(rows) and K>0
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=A(str(cfg["start_K"]))
    cfg["R1"]=A(str(cfg["R"]))
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))
    cfg["top"]=max(2*cfg["modes"]+1,2*cfg["odd_terms"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["k0"]<0
    # Set the logarithm of the umbilic eigenvalue exactly at the center.
    # Enforce the symmetry of its coefficients as exact identities.
    mid=rows[m]
    mid[n+1]=K.log()/2
    assert all(v==0 for v in mid[:n:2])
    nr=cfg["modes"]+1
    rr=cfg["odd_terms"]
    count=len(cfg["knots"])-2
    for row in rows[:m+1]:
        assert row[n+2]==0 and row[n]>cfg["R1"]
        for i in range(3):
            block=row[n+3+i*count*(nr+rr):n+3+(i+1)*count*(nr+rr)]
            assert all(v==0 for v in block[nr*count:])
    x,y,z=[mid[n+3+i*count*(nr+rr):n+3+i*count*(nr+rr)+nr*count] for i in range(3)]
    assert all(a==b*(-1)**(i%nr) and (i%nr%2==0 or c==0) for i,(a,b,c) in enumerate(zip(x,y,z)))
    assert float(raw["mixture"])==cfg["fraction"] and 0<cfg["fraction"]<1
    assert m==9 and raw["chebyshev_xyz"]
    assert len(rows)==19 and cfg["odd_terms"]==5
    # Exact mirror action on the first ten saved controls.
    V=rows[:m+1]
    for i in range(m-1,-1,-1):
        r=rows[i]
        x,y,z=[r[n+3+j*count*(nr+rr):n+3+j*count*(nr+rr)+nr*count] for j in range(3)]
        head=[q*(-1)**(j+1) for j,q in enumerate(r[:n])]+[r[n],K.log()-r[n+1],zero]
        for W in (y,x,z):
            head.extend([v*(-1)**(j%nr) for j,v in enumerate(W)]+[zero]*(rr*count))
        V.append(head)
    x=[(pi*j/(2*m)).cos() for j in range(2*m+1)]
    def cardinal(i,y):
        value=one
        for j in range(len(x)):
            if i!=j:value*=(y-x[j])/(x[i]-x[j])
        return value
    D=cfg["den"]
    times=cfg["breakpoints"]
    assert times[0]==0 and times[-1]*2==D and all(a<b for a,b in zip(times,times[1:]))
    M=len(times)-1
    mix=[]
    for t in times:
        if t==0 or 2*t==D:
            mix.append([one if j==(0 if not t else m) else zero for j in range(len(V))])
        else:
            mix.append([cardinal(i,one-2*A(t)/D) for i in range(len(V))])
    assert all(sum(a*r[n] for a,r in zip(w,V))>cfg["R1"] for w in mix)
    cfg["map"]=Matrix(mix)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    p=models[0][0][0]
    Q=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    assert p-Q>cfg["radius"]*3/5
    p1=sum(w*model[0][0] for w,model in zip(mix[1],models))
    q1=sum(w*model[0][0] for w,model in zip(mix[1],models[::-1]))
    assert abs(p1-p)>0 or abs(q1-Q)>0
    log("WITNESS",p=str(p),q=str(Q),p1=str(p1),q1=str(q1),gap=str(p-Q),seconds=time.monotonic()-begin)
    assert nt%4==0
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=process,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    stats=Counter();fails=[];seen=set()
    for _ in children:
        k,badges,why=jobs_out.get(timeout=19700)
        assert k not in seen
        seen.add(k)
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(stats=dict(stats),bad=sorted(fails),segments=M,quadrant=nt,gap=str(models[0][0][0]-Q),limit=cfg["limit"])
    dest=out/"line.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ENTIRE_LINE",**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k) for j,p,k,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()

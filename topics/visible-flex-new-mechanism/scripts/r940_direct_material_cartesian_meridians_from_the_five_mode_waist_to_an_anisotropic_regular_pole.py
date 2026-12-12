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
def measure(coeff,cfg):
    angles=cfg["quadrant"];count=cfg["order"]
    L=cfg["length"]
    n=cfg["mesh"]=list(cfg["mesh"])
    cells=len(n)-1
    h=cfg["h"]
    def integ(B):
        # The true value of a Taylor coefficient within its enclosure
        # may depend on angle. Odd interval coefficients do not cancel.
        f=sum(B)
        return sum((f[j]+(-1)**j*f[j])/(j+1) for j in range(len(f)))*(h/len(B))
    volume=zero;upper=zero;sums=zero
    for beta in range(angles):
        M=coeff(beta)
        for k in range(cells):
            dv=n[k+1]-n[k]
            Z=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
            U=[grad(q,dv) for q in Z]
            V=[[p.derivative()*(one/h) for p in row] for row in Z]
            T=[zipsub(times(V[j-2],U[j-1]),times(V[j-1],U[j-2])) for j in range(3)]
            volume+=dv*integ(dots(Z,T))
            # Cauchy Schwarz applied separately on the physical chart cells.
            first=dv*integ(dots(U,U))
            second=dv*integ(dots(V,V))
            upper+=(first*second).sqrt()
            sums+=dv*2*h
    assert abs(sums-pi/2)<A('1e-30')
    assert volume>0
    return volume*(A(8)/3),upper*8
def mesh(name,cart,cfg,out,turn=False):
    # The full longitude order is the material order even for the
    # reflected last arc. Use matched vertices on both sides of the waist.
    n=cfg["samples"];m=cfg["latitude"]
    assert n%4==0 and 4*cfg["quadrant"]%n==0
    az=n//4;step=cfg["quadrant"]//az
    knots=np.array(cfg["knots"])
    half=np.empty((m+1,az+1,3))
    for b in range(az+1):
        j=min(b*step,cfg["quadrant"]-1)
        t=1. if b==az else -1.
        P=np.array([[float(v) for v in row] for row in cart(j)]).reshape(len(knots)-1,3,6,-1)
        P=P@np.power(t,np.arange(P.shape[-1]))
        for i in range(m+1):
            x=i/m
            r=min(np.searchsorted(knots,x,side="right")-1,len(knots)-2)
            u=(x-knots[r])/(knots[r+1]-knots[r])
            a=np.array([comb(5,l)*u**l*(1.-u)**(5-l) for l in range(6)])
            half[i,b]=P[r]@a
    half[:,0,1]=0.;half[:,-1,0]=0.;half[0,:,2]=0.;half[m,:,:2]=0.
    def point(k,j):
        if abs(k)==m:return np.array([0.,0.,np.sign(k)*half[m,0,2]])
        a=(j+(az if turn else 0))%n
        b,r=divmod(a,az)
        x,y,z=half[abs(k),az-r if b%2 else r]
        if b in (1,2):x=-x
        if b>1:y=-y
        if turn:x,y=y,-x
        return np.array([x,y,-z if k<0 else z])
    V=np.vstack([point(-m,0)]+[point(i,j) for i in range(1-m,m) for j in range(n)]+[point(m,0)])
    def key(i,j):
        if i==-m:return 0
        if i==m:return len(V)-1
        return 1+(i+m-1)*n+(j%n)
    faces=[]
    for i in range(-m,m):
        for j in range(n):
            a,b,c,d=key(i,j),key(i,j+1),key(i+1,j),key(i+1,j+1)
            if i!=-m:faces.append([a,b,c])
            if i+1!=m:faces.append([b,d,c])
    F=np.array(faces,dtype=np.int32)
    edges=Counter((int(a),int(b)) for f in faces for a,b in zip(f,f[1:]+f[:1]))
    assert all(x==1 and edges[b,a]==1 for (a,b),x in edges.items())
    assert len(V)-len(edges)//2+len(F)==2
    A0,B0,C0=V[F].transpose(1,0,2)
    normal=np.cross(B0-A0,C0-A0)
    ar=np.linalg.norm(normal,axis=1)
    vol=float(np.sum(normal*A0)/6.)
    assert ar.min()>1.e-10 and vol>0
    file=out/(name+".ply")
    with file.open('wb') as fp:
        fp.write((f"ply\nformat binary_little_endian 1.0\nelement vertex {len(V)}\nproperty double x\nproperty double y\nproperty double z\nelement face {len(F)}\nproperty list uchar int vertex_indices\nend_header\n").encode("ascii"))
        V.astype('<f8').tofile(fp)
        data=np.empty(len(F),dtype=[("count","u1"),("ids","<i4",3)])
        data["count"]=3;data["ids"]=F;data.tofile(fp)
    assert file.stat().st_size<5000000
    log("PLY",name=name,points=len(V),faces=len(F),area=float(ar.sum()/2),volume=vol,
        bytes=file.stat().st_size,sha=hashlib.sha256(file.read_bytes()).hexdigest())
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
    q1=sum(w*model[0][0] for w,model in zip(mix[1],models[::-1]))
    d=cfg["late_divisor"]
    gap=p-((d-1)*Q+q1)/d
    log("LATE",p=str(p),q=str(Q),q1=str(q1),gap=str(gap),interval=[times[1],d*cfg["den"]])
    assert gap>cfg["radius"]*3/5
    def get(i,j):return (coeff[i]*models[i][1][j]).tolist()
    weights=[(v+(d-1 if i==0 else 0))/d for i,v in enumerate(mix[1])]
    def later(j):
        P=coeff[0]*models[0][1][j]*weights[0]
        for i in range(1,len(V)):
            P+=(coeff[i]*models[i][1][j])*weights[i]
        return P.tolist()
    values=[]
    for label,cart,turn in [("initial",lambda j:get(0,j),False),("late8639of8640",later,True),("middle",lambda j:get(m,j),False)]:
        volume,area=measure(cart,cfg)
        log("DOMAIN",name=label,volume=str(volume),area_upper=str(area),elapsed=time.monotonic()-begin)
        mesh(label,cart,cfg,out,turn)
        values.append((volume,area))
    for j in (1,2):
        V0,A0=values[0]
        Vj,Aj=values[j]
        budget=A0 if Vj>V0 else Aj
        r=cfg["R1"]
        lower=abs(Vj-V0)/(budget*4)
        if lower>r:lower=r
        for it in range(55):
            mid=lower+(r-lower)/2
            if mid*budget*(1+mid/cfg["R1"])**2<abs(Vj-V0):lower=mid
            else:r=mid
        assert lower>0 and lower<=cfg["R1"]
        log("VOLUME_DISTANCE",j=j,volume_delta=str(Vj-V0),diameter_factor=str(lower/(2*cfg["radius"])),lower=str(lower))
if __name__=="__main__":main()

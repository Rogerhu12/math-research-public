"""Directed full two-jet normal-flow tests on the physical corrected chiral sphere."""
import hashlib
import json
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
from flint import arb, ctx
import r940_enclose_a_free_cylindrical_waist_and_its_inverse_designed_polar_height_mode as profile

ctx.prec=128
Z=arb(0)
O=arb(1)
P=arb.pi()
NORM_R=arb(71)/250
PI=P
Q=lambda x: arb(x.numerator)/x.denominator if isinstance(x,Fr) else arb(x)
R=lambda a,b: arb(a)/b
S=lambda x: arb(x).sqrt()
H=lambda a,b: arb(a).union(b)


def ends(v):
    return (math.nextafter(float(v.lower()),-math.inf),math.nextafter(float(v.upper()),math.inf))


def pack(seq):
    flat=np.array(seq,dtype=object)
    lo,hi=np.array([ends(x) for x in flat.ravel()]).T
    m=(lo+hi)/2
    e=np.nextafter(np.maximum(m-lo,hi-m),np.inf)
    return m.reshape(flat.shape),e.reshape(flat.shape)


def outward_range(arr,side):
    return np.asarray(arr,dtype=float).min() if side<0 else np.asarray(arr,dtype=float).max()


def pos(x):
    return x.max(Z)


def clamp01(x):
    return x.max(Z).min(O)


def quint(v):
    x=clamp01(v)
    return x**3*(10-15*x+6*x**2),30*x**2*(1-x)**2,60*x*(1-x)*(1-2*x)


def angle_at(u,second):
    # A single cell lies in one closed half of 0 <= u <= pi.
    x=P-u if second else u
    length=R(3,4)*P/(2*(R(14,5)-R(1,4)))
    trans=R(1,25)
    v=(x-length+trans/2)/trans
    z=clamp01(v)
    f,df,ddf=quint(v)
    jump=R(14,5)-R(1,4)
    a=R(14,5)*x-jump*trans*(z**4*(R(5,2)-3*z+z*z)+pos(v-1))
    if second: a=P-a
    e=clamp01((u-R(1,20))/R(3,10))
    b=e*(1-e);p=1-2*e
    a+=R(32,5)*b**4
    k=R(14,5)-jump*f+R(32,5)*4*b**3*p/R(3,10)
    k1=(1 if second else -1)*jump*df/trans+R(32,5)*(12*b**2*p**2-8*b**3)/R(3,10)**2
    k2=-jump*ddf/trans**2+R(32,5)*(24*b*p**3-72*b*b*p)/R(3,10)**3
    # Enlarge interval dependency safely by intersecting the two analytic global bounds.
    k=k.intersection(H(R(1,4),R(21,5)))
    return (-a.sin(),a.cos()),k,k1,k2


class Primitive:
    def __init__(self,n):
        self.n=n;self.left=[(Z,Z)]
        delta=P/n
        error=arb(0,256*delta**3/24)
        for i in range(n):
            u=P*R(2*i+1,2*n)
            T=angle_at(u,i>=n//2)[0]
            self.left.append(tuple(b+delta*x+error for b,x in zip(self.left[-1],T)))
        self.half=self.left[-1]

    def waist(self,u,mid,second):
        k=min(self.n-1,max(0,int(mid*self.n)))
        at=P*k/self.n
        # |T|=1 componentwise gives the integral from the cached exact primitive address.
        d=abs(u-at).upper()
        return tuple(b-c/2+arb(0,d) for b,c in zip(self.left[k],self.half))


class Mass:
    def __init__(self,n):
        self.n=n;self.j=[];self.m=[];self.height=[]
        j=Z
        for i in reversed(range(n)):
            yl,yh=R(i,n),R(i+1,n)
            sl,sh=1-yh**4,1-yl**4
            s=H(sl,sh)
            g,_,_,js,a=profile.functions(s,"pole" if i>=n*0.84 else "waist")
            self.j.append(j)
            self.m.append(R(5,2)*(g+j+H(Z,sh-sl)*js).exp()/a**8)
            j+=(sh-sl)*js
        self.j.reverse();self.m.reverse()
        h=R(1,40)
        for m in self.m:
            self.height.append(h);h+=2*m/n

    def data(self,s,y):
        lo,hi=ends(y)
        i=max(0,min(self.n-1,math.floor(self.n*lo)))
        j=max(0,min(self.n-1,math.floor(self.n*hi)))
        sl=(1-R(i+1,self.n)**4)
        # Integrate j_s on this entire segment and height_y between cached endpoints.
        si=s.union(sl)
        side="pole" if float(si.mid())<.5 else "waist"
        gp,_,_,integrand,_=profile.functions(si,side)
        g,gs,_,js,a=profile.functions(s,side)
        m=R(5,2)*(g+self.j[i]+(s-sl)*integrand).exp()/a**8
        ms=m*(gs+js-6/a)
        lower=self.height[i].lower()
        upper=(self.height[j]+2*self.m[j]/self.n).upper()
        return H(lower,upper),m,ms


def deboor(k,c,d,s):
    i=min(len(c)-1,max(d,next((j for j in range(len(k)-1) if k[j]<=s<k[j+1]),len(c)-1)))
    a=list(c[i-d:i+1])
    for h in range(1,d+1):
        for j in range(d,h-1,-1):
            x=(s-k[i-d+j])/(k[i+1+j-h]-k[i-d+j])
            a[j]=(1-x)*a[j-1]+x*a[j]
    return a[-1]


class Cubic:
    def __init__(self,c):
        nb=len(c);n=nb-3
        k=[Fr(0)]*4+[Fr(i,n) for i in range(1,n)]+[Fr(1)]*4
        c=[Fr(float(v)) for v in c]
        d=[3*(b-a)/(k[i+4]-k[i+1]) for i,(a,b) in enumerate(zip(c,c[1:]))]
        d2=[2*(b-a)/(k[i+4]-k[i+2]) for i,(a,b) in enumerate(zip(d,d[1:]))]
        self.n=n;self.terms=[];self.end=Q(c[-1])
        for i in range(n):
            a,b=Fr(i,n),Fr(i+1,n)
            q=deboor(k,c,3,a);v=deboor(k[1:-1],d,2,a);w=deboor(k[2:-2],d2,1,a)/2
            t=(deboor(k,c,3,b)-q-v*(b-a)-w*(b-a)**2)/(b-a)**3
            self.terms.append(tuple(Q(a) for a in (q,v,w,t)))

    def jet(self,s):
        lo,hi=ends(s)
        low=max(0,min(self.n-1,math.floor(lo*self.n)))
        high=max(0,min(self.n-1,math.floor(hi*self.n)))
        result=None
        for i in range(low,high+1):
            zone=H(R(i,self.n),R(i+1,self.n))
            if not s.overlaps(zone):continue
            x=s.intersection(zone)-R(i,self.n)
            a,b,c,d=self.terms[i]
            val=(a+x*(b+x*(c+x*d)),b+x*(2*c+3*x*d),2*c+6*x*d)
            result=val if result is None else tuple(H(h,k) for h,k in zip(result,val))
        return result


class ModeBank:
    def __init__(self,data,cfg):
        self.groups={}
        for array,key in (("base_coefficients","base_spline"),("correction","correction_spline")):
            n,f=cfg[key]
            raw=data[array];j0=0
            for j in range(f+1):
                for sine in range(2 if j else 1):
                    for ax in ([0,1] if j%2 else [2]):
                        self.groups.setdefault((j,sine,ax),[]).append(Cubic(raw[j0:j0+n]));j0+=n
            if j0!=len(raw):raise ValueError("coefficient layout")
        self.keys=list(self.groups)
        self.c=Q(Fr(float(data["strength"])))
        self.width=[Q(Fr(float(x))) for x in data["width"]]
        # Literal installer parameters were binary64. The simple exact decimal
        # variants are also covered by these parameter intervals.
        self.twist=H(Q(Fr(.95)),R(19,20));self.drop=H(Q(Fr(.51)),R(51,100))
        self.width=[H(x,R(round(float(x.mid())*1000),1000)) for x in self.width]
        self.cols=6+len(self.keys)

    def angular(self,u,mid,second,prim):
        T,k,k1,k2=angle_at(u,second);N=(T[1],-T[0]);wa=prim.waist(u,mid,second)
        e=(u.cos(),u.sin());eu=(-e[1],e[0])
        vec=lambda x,y:(x,y,Z)
        quarter=lambda v:tuple((-y,x,z) for x,y,z in v)
        E=(vec(*e),vec(*eu),vec(-e[0],-e[1]))
        A=(vec(wa[0]-e[0],wa[1]-e[1]),vec(T[0]-eu[0],T[1]-eu[1]),vec(-k*N[0]+e[0],-k*N[1]+e[1]))
        raw=(wa,T,(-k*N[0],-k*N[1]))
        old=[[3*E[d0][i]-R(7,2)*raw[d0][i] if i<2 else Z for i in range(3)] for d0 in range(3)]
        fields=[E,quarter(E),A,quarter(A)]
        for j,sine,ax in self.keys:
            v=(j*u).sin() if sine else (j*u).cos()
            d=j*(j*u).cos() if sine else -j*(j*u).sin()
            xs=(v,d,-j*j*v);axis=[]
            for i,x in enumerate(xs):
                val=[Z,Z,Z];val[ax]=x;axis.append(val)
                old[i][ax]+=sum(c.end for c in self.groups[(j,sine,ax)])*x
            fields.append(axis)
        wanted=[(N[0]/k,N[1]/k),tuple(T[i]-(k1/k**2)*N[i] for i in range(2)),
            tuple((-k-k2/k**2+2*k1**2/k**3)*N[i]-(k1/k)*T[i] for i in range(2))]
        correction=tuple(tuple((self.c*wanted[d][i] if i<2 else Z)-old[d][i] for i in range(3)) for d in range(3))
        fields.extend((((Z,Z,O),(Z,Z,Z),(Z,Z,Z)),correction))
        # [world axis, angular derivative, mode]
        return pack(np.asarray(fields,dtype=object).transpose(2,1,0))

    def radial(self,x,chart,mass):
        if chart=="pole":
            r=x;s=r*r;y=(1-s).sqrt().sqrt()
        else:
            y=x;s=1-y**4;r=s.sqrt()
            ry=-2*y**3/r;ryy=-6*y**2/r-4*y**6/r**3
        h,m0,ms=mass.data(s,y)
        phi=self.twist*(P*s).sin()**2
        phis=self.twist*P*(2*P*s).sin()
        phiss=2*self.twist*P**2*(2*P*s).cos()
        ca,sa=phi.cos(),phi.sin()
        cjets=(ca,-sa*phis,-ca*phis**2-sa*phiss)
        sjets=(sa,ca*phis,-sa*phis**2+ca*phiss)
        terms=[(1,cjets),(1,sjets),(7,cjets),(7,sjets)]
        for j,sine,ax in self.keys:
            v,v1,v2=(sum(ns) for ns in zip(*(c.jet(s) for c in self.groups[(j,sine,ax)])))
            terms.append((j,((1-s)*v,(1-s)*v1-v,(1-s)*v2-2*v1)))
        height=h-self.drop*(1-s)**3
        if chart=="pole":
            hs=-m0/(2*y**3)+3*self.drop*(1-s)**2
            hss=-ms/(2*y**3)-3*m0/(8*y**7)-6*self.drop*(1-s)
            terms.append((0,(height,hs,hss)))
        else:
            terms.append((0,(Z,Z,Z)))
        arr=np.full((6,3,self.cols),Z,dtype=object)
        for i,(j,(v,v1,v2)) in enumerate(terms):
            f=r**j*v
            fr=(j*r**(j-1)*v if j else 0)+2*r**(j+1)*v1
            frr=(j*(j-1)*r**(j-2)*v if j>=2 else 0)+(4*j+2)*r**j*v1+4*r**(j+2)*v2
            arr[0,0,i]=f
            if chart=="pole":
                arr[1,0,i]=fr;arr[3,0,i]=frr
                if j:
                    arr[2,1,i]=r**(j-1)*v
                    arr[4,1,i]=((j-1)*r**(j-2)*v if j>=2 else 0)+2*r**j*v1
                arr[5,0,i]=2*r**j*v1
                if j>=2:
                    arr[5,0,i]+=j*r**(j-2)*v
                    arr[5,2,i]=r**(j-2)*v
            else:
                arr[1,0,i]=-ry*fr;arr[2,1,i]=f/r
                arr[3,0,i]=ryy*fr+ry*ry*frr;arr[4,1,i]=-ry*fr/r;arr[5,2,i]=f/r**2
        if chart!="pole":
            i=len(terms)-1
            arr[0,0,i]=height
            arr[1,0,i]=-2*m0+12*self.drop*y**11
            arr[3,0,i]=-8*ms*y**3-132*self.drop*y**10
            lo,hi=self.width;d=hi-lo
            st,st1,st2=quint((y-lo)/d)
            w=y**4*(1-st)
            wy=4*y**3*(1-st)-y**4*st1/d
            wyy=12*y**2*(1-st)-8*y**3*st1/d-y**4*st2/d**2
            arr[0,0,-1]=w;arr[1,0,-1]=-wy;arr[2,1,-1]=w/r;arr[3,0,-1]=wyy
            arr[4,1,-1]=-wy/r;arr[5,2,-1]=w/r**2
        return pack(arr)

# Every elementary float operation below is padded by more than its binary64
# forward roundoff. The aggregate contraction uses the separate absolute sum.
PAD=4e-15
TINY=1e-290


class Ball:
    def __init__(self,m,e=0):
        self.m=np.asarray(m,dtype=float);self.e=np.asarray(e,dtype=float)

    def __add__(self,o):
        if not isinstance(o,Ball):o=Ball(o)
        v=self.m+o.m;rad=self.e+o.e
        return Ball(v,rad+PAD*(abs(self.m)+abs(o.m)+rad)+TINY)

    __radd__=__add__

    def __neg__(self):
        return Ball(-self.m,self.e)

    def __sub__(self,o):
        return self+-o

    def __rsub__(self,o):
        return -self+o

    def __mul__(self,o):
        if not isinstance(o,Ball):o=Ball(o)
        v=self.m*o.m
        rad=abs(self.m)*o.e+self.e*(abs(o.m)+o.e)
        return Ball(v,rad+PAD*(abs(v)+rad)+TINY)

    __rmul__=__mul__

    def pick(self,*key):
        return Ball(self.m[key],self.e[key])

    def lastsum(self):
        v=self.m.sum(axis=-1);rad=self.e.sum(axis=-1)
        return Ball(v,rad+PAD*(abs(self.m).sum(axis=-1)+rad)+TINY)

    def lower(self):
        return np.nextafter(self.m-self.e,-np.inf)

    def upper(self):
        return np.nextafter(self.m+self.e,np.inf)


def contract(rad,ang):
    rm,re=rad;am,ae=ang
    mul=lambda X,Y:np.einsum("ndlk,nalk->nda",X,Y,optimize=False)
    c=mul(rm,am)
    err=mul(abs(rm),ae)+mul(re,abs(am)+ae)
    mag=mul(abs(rm),abs(am))+err
    # The largest contraction is below 200 products in this input (the bound
    # 1e-12 is valid for a serial sum of even 2048 operations).
    return Ball(c,err+1e-12*mag+TINY)


def lower_geometry(F):
    x,u,v,uu,uv,vv=[F.pick(slice(None),d,slice(None)) for d in range(6)]
    def axis(A,k):return A.pick(slice(None),k)
    c=[axis(u,(i+1)%3)*axis(v,(i+2)%3)-axis(u,(i+2)%3)*axis(v,(i+1)%3) for i in range(3)]
    nm=np.stack([q.m for q in c],axis=-1);ne=np.stack([q.e for q in c],axis=-1)
    minabs=np.maximum(abs(nm)-ne,0);maxabs=abs(nm)+ne
    nlo=np.sqrt(np.sum(minabs*minabs,axis=1))*(1-PAD)-TINY
    nhi=np.sqrt(np.sum(maxabs*maxabs,axis=1))*(1+PAD)+TINY
    good=nlo>0
    a=1/nhi;b=1/np.maximum(nlo,1e-100)
    inv=Ball(((a+b)/2)[:,None],((b-a)/2+PAD*(a+b)+TINY)[:,None])
    n=Ball(nm,ne)*inv
    dot=lambda a,b:(a*b).lastsum()
    g11,g12,g22=dot(u,u),dot(u,v),dot(v,v)
    b11,b12,b22=dot(n,uu),dot(n,uv),dot(n,vv)
    r=Ball(.284,1e-15)
    cols=[(Ball(1.42,1e-15)*Ball(1.42,1e-15)-dot(x,x)).lower(),(dot(x,n)-r).lower()]
    for sign in (-1,1):
        y=r*sign
        a=g11+y*b11;b=g12+y*b12;c=g22+y*b22
        cols.extend((a.lower(),(a*c-b*b).lower()))
    M=np.stack(cols,axis=1)
    good &= np.min(M,axis=1)>0
    return good,M


def stack_blocks(rows):
    return np.stack([x[0] for x in rows]),np.stack([x[1] for x in rows])


def certify(cfg,chart,indir,out):
    src=next(Path(indir).rglob("installed-nonharmonic-physical-cap.npz"))
    m=ModeBank(np.load(src),cfg)
    mass=Mass(cfg["profile_blocks"]);prim=Primitive(cfg["waist_blocks"])
    N=cfg["first_level"]
    pairs=np.array([(i,j) for i in range(2**N) for j in range(2**N)],dtype=np.int64)
    done=[];visited=0;passed=0;minimum=np.full(6,np.inf)
    xend=R(7,8) if chart=="pole" else R(3,4)
    if chart=="waist":
        lower=[O,O,O]
        for j in range(2048):
            u=P*H(R(j,2048),R(j+1,2048))
            mid=(j+.5)/2048
            T,k,du,d2=angle_at(u,j>=1024)
            wa=prim.waist(u,mid,j>=1024);N0=(T[1],-T[0])
            gaps=((R(71,50))**2-(wa[0]**2+wa[1]**2+R(1,40)**2),
                  wa[0]*N0[0]+wa[1]*N0[1]-NORM_R,1-k*NORM_R)
            lower=[min(x,y.lower()) for x,y in zip(lower,gaps)]
        if not all(x>0 for x in lower):raise ValueError(("cylinder",list(map(str,lower))))
        print("cylinder margins",list(map(str,lower)),flush=True)
    for level in range(N,cfg["last_level"]+1):
        d=2**level
        todo=min(len(pairs),max(0,cfg["budget"]-visited))
        if todo==0:break
        rc={};ac={};failed=[]
        for begin in range(0,todo,cfg["local_batch"]):
            ids=pairs[begin:min(todo,begin+cfg["local_batch"])]
            for i in np.unique(ids[:,0]):
                i=int(i)
                if i not in rc:rc[i]=m.radial(xend*H(R(i,d),R(i+1,d)),chart,mass)
            for j in np.unique(ids[:,1]):
                j=int(j)
                if j not in ac:ac[j]=m.angular(P*H(R(j,d),R(j+1,d)),(j+.5)/d,j>=d//2,prim)
            F=contract(stack_blocks([rc[i] for i in ids[:,0]]),stack_blocks([ac[j] for j in ids[:,1]]))
            ok,bounds=lower_geometry(F)
            if ok.any():minimum=np.minimum(minimum,np.min(bounds[ok],axis=0))
            passed+=int(ok.sum());visited+=len(ids)
            failed.extend(ids[~ok].tolist())
        deferred=pairs[todo:]
        print(json.dumps({"level":level,"visited":visited,"passed":passed,"failed_this_level":len(failed),
                          "deferred_at_level":len(deferred)}),flush=True)
        if len(deferred):done.extend((level,int(i),int(j)) for i,j in deferred)
        if not failed:
            pairs=np.empty((0,2),dtype=int)
            break
        if level==cfg["last_level"] or visited>=cfg["budget"]:
            done.extend((level,i,j) for i,j in failed)
            pairs=np.empty((0,2),dtype=int)
            break
        pairs=(2*np.array(failed,dtype=int)[:,None,:]+np.array([[0,0],[0,1],[1,0],[1,1]])).reshape(-1,2)
    remaining=np.asarray(done,dtype=np.int32).reshape(-1,3)
    np.savez_compressed(out/"true-unresolved-rectangles.npz",level_i_j=remaining)
    result={"chart":chart,"seed_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),
            "visited":visited,"proved_leaves":passed,"remaining":len(remaining),"radius":"71/250",
            "diameter":"71/25","positive_lower_margins":minimum.tolist() if passed else []}
    (out/"actual-continuous-cover.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[3]);output.mkdir(parents=True,exist_ok=True)
    certify(cfg,sys.argv[4],sys.argv[2],output)

"""Map a specified conservative density on the exact middle circle to the slow-leg phase."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
sys.path.append(str(Path(__file__).parent/'r508_physical_material_integral'))
from r508_material_scalar import Ball,Scalar,EPS,TINY,root_table,dot_matrix
from root_density_derivatives import traced,derivs

STATE='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
CLOCK='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8'
PFX='2026-12-07-e68bc6c3-amplitude-midpoint-clock'
PI=Ball.endpoints(3.1415926535897927,3.141592653589794)
ALPHA=(-1114+3*Ball(3.).sqrt())/1693
SHIFT=-PI*ALPHA
# Frozen target in normalized physical x=3 theta. These integers specify a
# comparison polynomial. Their selection by a floating calculation is immaterial.
RE=[6598974152,2206493837,1275225298,782149597,491122728,312532041,200486629,129399013,84021650,54929198,36196144,24070044,16168621,10977880,7534851,5226152,3659999,2584991,1838698,1315192,944599,680226,490449,353584,254616,183061,131543,94781,68867,50761,38007,28664,21386]
IM=[0,-25030577,13202859,14380262,11504006,8499719,6062463,4240530,2930067,2008231,1369094,930384,631357,428502,291278,198565,135921,93556,64866,45409,32185,23141,16848,12291,8761,5808,3225,1035,-578,-1390,-1315,-545,454]
def hull(a):
    return np.nextafter(a.c-a.r,-np.inf),np.nextafter(a.c+a.r,np.inf)
def midzero(t):return Ball(0.,t)
def positive(a):
    if np.any(hull(a)[0]<=0):raise ValueError('a map lost orientation')
    return a
def mag(a):return float(np.nextafter(np.max(a.mag()),np.inf))
def widen(a,e):return a+midzero(e)
def column(f):return Ball(np.asarray(f.c)[:,None],np.broadcast_to(f.r,np.shape(f.c))[:,None])
def flatten(x):
    return Ball(np.asarray(x.c).reshape(-1),np.broadcast_to(x.r,np.shape(x.c)).reshape(-1))
def cat(xs):
    return Ball(np.concatenate([flatten(x).c for x in xs]),np.concatenate([flatten(x).r for x in xs]))
def angle_at(x,C,S):
    N=len(C.c); idx=np.rint(np.asarray(x.c)*N/(2*np.pi)).astype(np.int64)
    t=x-2*PI*Ball(idx.astype(float))/N
    tc=widen(Ball(1.),.5*t.mag()**2*(1+5*EPS))
    ts=widen(t,t.mag()**3/6*(1+5*EPS))
    cc,ss=C.at(idx%N),S.at(idx%N)
    return cc*tc-ss*ts,ss*tc+cc*ts
def series(co,si,x,d,ct,identity=False):
    n=np.arange(len(co.c));X=Ball(n[:,None]*1.)*Ball(np.asarray(x.c)[None,:],np.broadcast_to(x.r,np.shape(x.c))[None,:])
    cs,sn=angle_at(X,*ct)
    out=[]
    for j in range(d+1):
        k=Ball(n.astype(float)**j)
        a,b=(cs,sn) if j%4==0 else ((-sn,cs) if j%4==1 else ((-cs,-sn) if j%4==2 else (sn,-cs)))
        v=dot_matrix(co*k,a)+dot_matrix(si*k,b)
        if identity and j<=1:v=v+(x if not j else 1.)
        out.append(v)
    return out
def cosine_only(co,x,ct):return series(co,Ball(np.zeros_like(co.c)),x,0,ct)[0]
def warp(y,ct):
    a=Ball(.43);n=np.arange(1,65);co=Ball(np.zeros(65))
    seq=[Ball(0.)];p=Ball(1.)
    for j in n:
        p=p*a;seq.append(p*(2*(-1)**int(j))/int(j))
    si=Ball(np.array([z.c for z in seq]),np.array([z.r for z in seq]))
    # 2*.43^65/(65*(1-.43)) < 9e-26.
    x=widen(series(co,si,y,0,ct,True)[0],9e-26)
    cy,sy=angle_at(y,*ct)
    B=2*a/(1-a*a);J=(1+a*a)/(1-a*a)+B*cy
    return x,(J,-B*sy,-B*cy)
def dx(a,j):
    J,j1,j2=j;f,f1,f2,f3=a
    return [f,J*f1,J*(J*f2+j1*f1),J*(J*J*f3+3*J*j1*f2+(j1*j1+J*j2)*f1)]
def composition(h,f):
    return [h[0],h[1]*f[1],h[2]*f[1]*f[1]+h[1]*f[2],
      h[3]*f[1]*f[1]*f[1]+3*h[2]*f[1]*f[2]+h[1]*f[3]]
def exact_label(t):
    # Odd degree-one A and B fix 0 and pi and their derivative differs
    # from 1 by <.000027131 on the real line (R516).
    slope=Ball(1.,.000027132)
    return composition([widen(t[0],.000042622),slope,midzero(.054035),midzero(79.790)],t)
class Price:
    def __init__(self,data,notes,secs,diagnostic):
        self.diagnostic=diagnostic
        R=json.loads((secs/(PFX+'-receipt.json')).read_text())
        if R.get('diagnostic',False)!=diagnostic:raise ValueError('comparison/certification receipt mismatch')
        if not R['complete'] or R['state']!=STATE or R['clock']!=CLOCK:raise ValueError('wrong field or missing sections')
        self.r=R
        self.ct=root_table(16384)
        label=json.loads((notes/'2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json').read_text())
        if label['stateSha256']!=STATE or label['timesSha256']!=CLOCK:raise ValueError('wrong northern seed')
        self.hs=Ball(np.r_[0.,3*np.array(label['phase']['physicalOutputLabel'])])
        self.hs=Ball(self.hs.c,np.abs(self.hs.c)*EPS+TINY)
        self.hc=Ball(np.zeros_like(self.hs.c))
        self.f={}
        for tag in ('south','middle'):
            path=secs/R['finite'][tag]
            if hashlib.sha256(path.read_bytes()).hexdigest()!=R['prices'][tag]['finiteFileSha256']:raise ValueError('finite clock identity')
            z=np.array(json.loads(path.read_text()));co=2*z[0::2];co[0]*=.5;si=-2*z[1::2];si[0]=0.
            self.f[tag]=(Ball(co),Ball(si),[R['prices'][tag]['trueMinusFinite'],*R['prices'][tag]['realTrueMinusFiniteDerivatives']])
        Z=Scalar(data/'meta.json',data/'jets.bin')
        turns=json.loads((notes/'2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').read_text())['roots']
        means=json.loads((notes/'2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json').read_text())['result']['bounds']
        self.roots=[]
        for side,(t,b) in enumerate(zip(turns,means)):
            def q128(l,h):
                return Ball.endpoints(np.nextafter(int(l)/2**160,-np.inf),np.nextafter(int(h)/2**160,np.inf))
            cut=q128(t['lowerQ160'],t['upperQ160']);u=q128(*t['uIntervalQ160']);w=Ball.endpoints(*b['physicalW'])
            V,P=traced(Z,cut,side);self.roots.append((u,w,derivs(V,4),derivs(P,2)))
        sign=np.ones(len(RE));sign[0]=.5
        self.ref=(Ball(np.array(RE)*2.*sign)/10**9,Ball(-2.*np.array(IM))/10**9)
        # Re(e^{-ij omega/2} z_j) is set exactly to the value prescribed
        # by the rational three-mode gauge. The imaginary projection is free.
        z0r=[-.24163480899073,-.05628315357809,.02983719725316]
        z0i=[.14795461585170,-.01801985899783,.00629674705262]
        d=[6693124823,6754694398,91678005965]
        br=Ball.endpoints(.69717177049,.70254181488)
        cc=[3*PI*br];ss=[Ball(0.)]
        for j in range(1,4):
            c,s=angle_at(PI*ALPHA*j,*self.ct)
            im=c*z0i[j-1]-s*z0r[j-1];re=3*Ball(d[j-1])/10**12*s
            cc.append(2*(c*re-s*im));ss.append(-2*(s*re+c*im))
        self.qco=Ball(np.array([z.c for z in cc]),np.array([z.r for z in cc]));self.qsi=Ball(np.array([z.c for z in ss]),np.array([z.r for z in ss]))
    def clock(self,y,tag):
        co,si,e=self.f[tag]
        return [widen(v,r) for v,r in zip(series(co,si,y,3,self.ct,True),e)]
    def north(self,f):return series(self.hc,self.hs,f,3,self.ct,True)
    def composed(self,y,tag):
        f=self.clock(y,tag);return composition(self.north(f[0]),f)
    def at_endpoint(self,y,side):
        x,jets=warp(y,self.ct)
        if side:t=self.north(x)
        else:
            f=self.composed(y,'south');g=self.composed(-y,'south')
            t=dx([(a-((-1)**j)*b)*.5 for j,(a,b) in enumerate(zip(f,g))],jets)
        u,w,V,P=self.roots[side]
        def physical(f,j):
            z=Ball(np.zeros_like(f.c))
            return series(z if j%2 else f,f if j%2 else z,y,0,self.ct)[0]
        v,v1,v2,v3,v4=[physical(f,j) for j,f in enumerate(V)]
        p,p1,p2=[physical(f,j) for j,f in enumerate(P)]
        ww=w*w;W=2*widen(v,8.959391e-11)-(p*p+v1*v1)/ww
        W1=(2*v1-2*(p*p1+v1*v2)/ww)/W
        W2=(2*v2-2*(p1*p1+p*p2+v2*v2+v1*v3)/ww)/W-W1*W1
        C=(v2+u*p)/ww-1
        C1=(v3+u*p1)/(ww*C)
        C2=(v4+u*p2)/(ww*C)-C1*C1
        Q1=C1-W1*.5;Q2=C2-W2*.5
        # Physical theta derivatives convert to normalized x derivatives.
        w1,w2,q1,q2=W1/3,W2/9,Q1/3,Q2/9
        t0,t1,t2,t3=t;positive(t1);ell=t2/t1
        c0=3*(-w1*.5-(ell-q1)*5/36)/t1
        c1=3*(-w2*.5-(t3/t1-ell*ell-q2)*5/36)/(t1*t1)-c0*ell/t1
        ap=Ball(1.,.000027132);app=midzero(.054035);appp=midzero(79.790)
        face=c0/ap-(5*app)/(12*ap*ap)
        face_u=c1/(ap*ap)-c0*app/(ap*ap*ap)-5*(appp/(ap*ap*ap)-2*app*app/(ap*ap*ap*ap))/12
        return widen(t0,.000042622),face,face_u
    def middle(self,y):
        x,j=warp(y,self.ct);h=dx(self.composed(y,'middle'),j);u,u1,u2,_=exact_label(h);u=u+SHIFT
        positive(u1)
        a,ax=series(*self.ref,x,1,self.ct)
        b0=a/u1;b1=(ax-b0*u2)/(u1*u1)
        q0,q1=series(self.qco,self.qsi,u,1,self.ct)
        return u,u1,u2,b0-q0,b1-q1

def grid(N):
    for i in range(0,N,256):
        ids=np.arange(i,min(i+256,N),dtype=float)
        yield 2*PI*Ball(ids)/N+midzero(3.141592653589794/N)
def collect(parts):
    return [cat(x) for x in zip(*parts)]
def lookup(rows,U):
    # Periodic, strictly increasing true coordinate. Enlarge lower and
    # upper arrays monotonically; every intersecting original cell is retained.
    H,C,D=rows
    hl,hu=hull(H);cl,cu=hull(C);dl,du=hull(D)
    starts=[];ends=[]
    for k in [-2,-1,0,1,2]:
        h=H+2*PI*k;a,b=hull(h);starts.append(a);ends.append(b)
    starts=np.minimum.accumulate(np.concatenate(starts)[::-1])[::-1]
    ends=np.maximum.accumulate(np.concatenate(ends))
    l,r=hull(U)
    j=np.searchsorted(ends,l,side='left');k=np.searchsorted(starts,r,side='right')
    if np.any(j<1) or np.any(k>=len(ends)) or np.any(j>=k):raise ValueError('lift lookup escaped coverage')
    def bounds(lo,hi):
        lo=np.tile(lo,5);hi=np.tile(hi,5)
        return Ball.endpoints(np.array([np.min(lo[a:b]) for a,b in zip(j,k)]),
                              np.array([np.max(hi[a:b]) for a,b in zip(j,k)]))
    return bounds(cl,cu),bounds(dl,du)

def observe(P,N):
    endpoints=[collect(P.at_endpoint(y,side) for y in grid(N)) for side in range(2)]
    U,J,J2,base,gradient=collect(P.middle(y) for y in grid(N))
    cs,ds=lookup(endpoints[0],U)
    cn,dn=lookup(endpoints[1],U-SHIFT)
    mirror=-U+2*SHIFT
    bmirror,gmirror=lookup((U,base,gradient),mirror)
    csm,dsm=lookup(endpoints[0],mirror)
    l,r=hull(J);m=float(np.min(l));hi=float(np.max(r));B=mag(J2)
    a=Ball(1.)/positive(Ball(m))
    row={}
    for side,label in enumerate(('south','north')):
        H,C,D=endpoints[side];row[label]={'faceAbs':mag(C),'faceLabelDerivativeAbs':mag(D)}
    return {'finiteReference':'32 rational material modes and three phase modes',
        'diagnostic':P.diagnostic,'meshCellsPerCircle':N,'roots':row,
        'middleMapFirst':[m,hi],'middleMapSecondAbs':B,
        'bodyReferenceQError':mag(base+(cn-cs)*.5),
        'bodyReferenceQDerivativeError':mag(gradient+(dn-ds)*.5),
        'pairedReferenceAError':mag((base+bmirror-(cs+csm)*.5)/3),
        'pairedReferenceADerivativeError':mag((gradient-gmirror-(ds-dsm)*.5)/3),
        'bodyDensityErrorMultiplier':mag(a),
        'bodyDensityDerivativeErrorMultiplier':mag(a*a),
        'bodyErrorInQDerivative':mag(B*a*a*a)}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('notes',type=Path);p.add_argument('sections',type=Path)
    p.add_argument('--cells',type=int,default=16384);p.add_argument('--diagnostic',action='store_true')
    t=p.parse_args()
    print(json.dumps(observe(Price(t.data,t.notes,t.sections,t.diagnostic),t.cells),indent=2))

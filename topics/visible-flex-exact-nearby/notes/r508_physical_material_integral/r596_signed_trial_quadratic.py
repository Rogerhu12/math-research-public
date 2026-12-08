"""Signed P6 test moments of the quadratic physical density of five meridians."""
import hashlib
import math
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from material_terminal_directed import Basis
from material_terminal_slab import PhysicalField, on_cell
from r508_material_scalar import Ball, Scalar, dot_matrix
from r508_material_taylor import Taylor, poly
from r596_full_physical_trial_load import design, actual_slopes_guard
from r596_refined_compact_control import shape_models

SCALE=float('2.171e-7')
WTS=np.array([[1.,1.,1.],[-SCALE,0.,SCALE],[1.,-.5,0.],[0.,2.,0.],[0.,-.5,1.]])
UP=1.000000001


def digest(p):
    with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()


def quad(n=26):
    """Enclose all Gauss nodes by rational signs and use Markov on P_n'."""
    def leg(x):
        p,q=Fraction(1),x
        for j in range(2,n+1):
            p,q=q,((2*j-1)*x*q-(j-1)*p)/j
        return p,q
    X=[];weights=[]
    for c in np.polynomial.legendre.leggauss(n)[0]:
        l,r=np.nextafter(c-7e-15,-np.inf),np.nextafter(c+7e-15,np.inf)
        if not (-1<l<r<1) or (X and l<=X[-1]+9e-15):raise ValueError('overlapping Gauss intervals')
        if leg(Fraction(l))[1]*leg(Fraction(r))[1]>=0:raise ValueError('Gauss sign')
        t=Fraction(float(c));p,q=leg(t)
        der=n*(p-t*q)/(1-t*t)
        d=Ball(float(der),2e-15*abs(float(der))+n**4*8e-15)
        x=Ball.endpoints(l,r);w=Ball(2)/((1-x*x)*d*d)
        X.append(c);weights.append(w)
    return Ball(np.asarray(X),np.full(n,8e-15)),Ball(np.array([x.c for x in weights]),np.array([x.r for x in weights]))


class Major:
    """Bounds for a value and its directional variation."""
    def __init__(self,m,e=0):
        self.m=m;self.e=e
    @staticmethod
    def wrap(z):return z if isinstance(z,Major) else Major(abs(z))
    def __add__(self,y):
        y=self.wrap(y);return Major(self.m+y.m,self.e+y.e)
    __radd__=__add__
    __sub__=__add__
    __rsub__=__add__
    def __neg__(self):return self
    def __mul__(self,y):
        y=self.wrap(y);return Major(self.m*y.m,self.e*y.m+self.m*y.e)
    __rmul__=__mul__
    def __truediv__(self,y):
        if y<=0:raise ValueError("positive divisor required")
        return Major(self.m/y,self.e/y)


def second(b,h):
    wi,w2,u,K,p,a,X,M,C,W,I,J,F=b
    z,pt,at,tt,ta,aa,g,gt,gtt=h
    A=X+1;B=C+1;G=-2*g;G2=2*g*g
    L=wi*(p*p+a*a);d=wi*(p*pt+a*at);e=wi*(pt*pt+at*at)
    hx=wi*(tt-u*pt-gt*p);hc=wi*(aa+u*pt+gt*p);hm=wi*(ta-u*at-gt*a)
    dx=hx+G*A;dc=hc+G*B;dm=hm+G*M
    xx=-wi*gt*pt+G*hx+G2*A
    cc=wi*gt*pt+G*hc+G2*B
    mm=-wi*gt*at+G*hm+G2*M
    dw=2*z-2*d-G*L;bw=-e-2*G*d-G2*L
    dk=G*K-wi*gtt;bk=G2*K-G*wi*gtt
    f1=dx*C+X*dc-2*M*dm-dk*W-K*dw
    f2=xx*C+X*cc+dx*dc-dm*dm-2*M*mm-bk*W-dk*dw-K*bw
    t=dw*I
    return w2*J*(f2+f1*(2*g-1.5*t)+F*(G2-3*g*t-1.5*bw*I+1.875*t*t))


def pairs(b,controls):
    q=[second(b,v) for v in controls]
    def cross(i,j):
        s=[a+c for a,c in zip(controls[i],controls[j])]
        return .5*(second(b,s)-q[i]-q[j])
    return [q[0],cross(0,1),(cross(0,2)+2*q[1])/3,cross(1,2),q[2]]


def evaluation(t,x):
    c=t.a[-1].c
    xx=x.c[:,None]
    for z in reversed(t.a[:-1]):c=c*xx+z.c
    norm=sum(abs(v.c) for v in t.a)
    # Directed evaluation of the center polynomial only, including its Gauss node.
    return Ball(c,4e-13*norm+1e-170)


def major(t):
    c=sum(abs(v.c) for v in t.a)
    e=t.e+sum(v.r for v in t.a)
    return Major((c+e)*UP+1e-149,e*UP+1e-149)


def sample_basis(x):
    pol=[Ball(np.ones_like(x.c)),x]
    for j in range(2,7):pol.append(((2*j-1)*x*pol[-1]-(j-1)*pol[-2])/j)
    return [(1-x)/2,(1+x)/2]+[(pol[j]-pol[j-2])/(2*j-1) for j in range(2,7)]


def matrix(mult,weights):
    c=np.asarray(mult.c)@weights.c
    r=np.broadcast_to(mult.r,np.shape(mult.c))@np.abs(weights.c)
    r+=(np.abs(mult.c)+np.broadcast_to(mult.r,np.shape(mult.c)))@np.broadcast_to(weights.r,weights.c.shape)
    return Ball(c,(r+2e-12*(abs(mult.c)@abs(weights.c)))*UP+1e-160)


def three_controls(model,basis):
    out=[[] for _ in range(3)]
    for a in model.a:
        z=matrix(Ball(a.c.T,np.broadcast_to(a.r,np.shape(a.c)).T),basis)
        for k in range(3):out[k].append(z.at(k))
    e=np.broadcast_to(model.e,np.shape(model.a[0].c)).T@(abs(basis.c)+basis.r)
    return [Taylor(o,u*UP+1e-154) for o,u in zip(out,e)]


def meridian_controls(grid,i,left,right,arrays,bases):
    y,p,q,ep,eq=arrays
    h=Ball(grid[i+1])-grid[i]
    def combine(b):return matrix(b,Ball(WTS,np.zeros_like(WTS)))
    y0=combine(Ball(y[i]));y1=combine(Ball(y[i+1]))
    d0=combine(Ball(p[i,0],ep[i,0]))*h;d1=combine(Ball(p[i,1],ep[i,1]))*h
    c0=combine(Ball(q[i,0],eq[i,0]))*h*h;c1=combine(Ball(q[i,1],eq[i,1]))*h*h
    v=y1-y0-d0-c0/2;d=d1-d0-c0;c=c1-c0
    co=[y0,d0,c0/2,10*v-4*d+c/2,-15*v+7*d-c,6*v-3*d+c/2]
    x=Taylor.affine(((Ball(left)-grid[i])+(Ball(right)-grid[i]))/(2*h),(Ball(right)-left)/(2*h))
    zz=poly(co,x);pp=poly([j*co[j] for j in range(1,6)],x)/h
    tt=poly([j*(j-1)*co[j] for j in range(2,6)],x)/(h*h)
    slopes=((zz,0),(pp,0),(zz,1),(tt,0),(pp,1),(zz,2))
    freq=(3*np.arange(47))[:,None]
    real=np.stack([np.sum(f.rng().mag()*freq**j,axis=0) for f,j in slopes],axis=-1)*UP+1e-146
    return [list(z) for z in zip(*[three_controls(f,bases[j]) for f,j in slopes])],real


def all_shapes(L,R):
    import inspect
    from r596_refined_compact_control import __file__ as original
    source=Path(original).read_bytes()
    if hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()!='6c1c214edbbb53a75b40cc214d97e1edbac3e47c':
        raise ValueError('radial shell jet source')
    text=inspect.getsource(shape_models)
    code=text.replace('return model(0),model(1)','return model(0),model(1),model(2)')
    if code==text:raise ValueError('shell second time derivative')
    scope=dict(shape_models.__globals__);exec(code,scope)
    env=dict(north=6.230920331077978,height=1/64,width=1/32,length=7/32,start=1/16)
    got=scope['shape_models'](env,L,R)
    return [([Ball(v[j]) if j<len(v) else Ball(np.zeros(len(L))) for j in range(4)],
               (e+sum(abs(c) for c in v[4:]))*UP+1e-145) for v,e in got]


def tail(R,bb,cc):
    # Circle for the full density in the real time/angle slice.
    wi,w2,u,K,p,a,X,M,C,W,Winv,J,F=bb
    h=cc
    z,pt,at,tt,ta,aa,g,gt,gtt=h
    t=2*R*g
    if t>=.8:return math.inf
    ee=1/(1-t);de=t*ee
    dx=de*(1+X)+ee*wi*R*(tt+u*pt+gt*(p+R*pt))
    dc=de*(1+C)+ee*wi*R*(aa+u*pt+gt*(p+R*pt))
    dm=de*M+ee*wi*R*(ta+u*at+gt*(a+R*at))
    dw=2*R*z+de*wi*(p*p+a*a)+ee*wi*R*(pt*(2*p+R*pt)+at*(2*a+R*at))
    # Universal real bounds come from R497. Include discrete-to-continuous
    # values below separately: cc must hold on the entire REAL angular circle.
    low=.61300-dw
    if low<=.10:return math.inf
    dk=de*K+ee*wi*R*gtt
    v=F+X*dc+C*dx+dx*dc+2*M*dm+dm*dm+K*dw+dk*(W+dw)
    return (w2*ee*v/low**1.5/R**2/(R-1))*UP+1e-142


def polynomial_nodes_fees(b,h,x):
    bb=[evaluation(z,x) for z in b]
    hh=[[evaluation(z,x) for z in q] for q in h]
    # All inputs use cubic center polynomials. The displayed homogeneous
    # formula has time degree at most 39, and a P6 multiplier raises it to 45.
    # Quadrature is applied to the centers only.
    a=pairs(bb,hh)
    eb=[major(z) for z in b];eh=[[major(z) for z in q] for q in h]
    err=[q.e*UP+1e-145 for q in pairs(eb,eh)]
    return a,err


def project(root,part,parts):
    if not 0<=part<parts:raise ValueError('shard')
    master=next(root.rglob('directional-head.json'))
    head=json.loads(master.read_text())
    if head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':
        raise ValueError('R497 state')
    grid=np.array(head['grid'])
    npz=next(root.rglob('known-strong-value.npz'))
    if digest(npz)!='53604ccb3bad8235353e1230272129eb63e1d83cb64d7fca95741ca3be6a4716':
        raise ValueError('measured signed meridian tube')
    with np.load(npz) as z:nodes=z['nodes'];known=z['q2'];cuts=z['cut']
    n=len(nodes)-1;lo=n*part//parts;hi=n*(part+1)//parts
    if n!=4119 or len(grid)!=19602:raise ValueError('meridian clocks')
    mask=np.ones(n,bool)
    rank=np.argsort(known)
    mask[rank[np.cumsum(known[rank])*UP<=2.5e-37]]=False
    phys=next(root.rglob('all-clock.ndjson'))
    if digest(phys)!='279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a':
        raise ValueError('physical coefficient clock')
    rows=sorted([json.loads(a) for a in phys.read_text().splitlines()],key=lambda x:x['l'])
    rr=np.array([z['l'] for z in rows])
    clock=np.asarray(json.loads(next(root.rglob('ritz-clock.json')).read_text()))
    meta=next(p for p in root.rglob("meta.json") if digest(p)=="ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b")
    jets=next(root.rglob("jets.bin"))
    if digest(jets)!="55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5":raise ValueError("physical jets")
    sc=Scalar(meta,jets)
    bs=Basis(1024);af=PhysicalField(sc,bs)
    nm=3*np.arange(47)[:,None]
    roots=bs.root[np.arange(47)[:,None]*np.arange(bs.n)[None,:]%bs.n]
    cm=Ball(roots.real,3e-16);si=Ball(roots.imag,3e-16)
    bases=[cm,-si*nm,-cm*(nm*nm)]
    transform=Ball(cm.c.T/bs.n,np.full(cm.c.T.shape,4e-16/bs.n))
    held=Ball(np.array([[2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523]]))
    A=[matrix(held,Ball(f.c[:4],np.broadcast_to(f.r,f.c.shape)[:4])).at(0) for f in bases]
    y,p,q,params=design(root,grid,head['anchor'])
    ep,eq=actual_slopes_guard(grid,y,head['anchor'])
    pars=matrix(Ball(params.T),Ball(WTS,np.zeros_like(WTS)))
    etas=pars.at(0)/16
    north=6.230920331077978;h=1/64
    outer=north-h*(1/16+7/8+1/32)-2e-14;inner=north-h/16+2e-14
    knots=[grid,nodes,rr,clock[:,0],sc.times,[4.64,5.05,6,6.76,outer,inner]]
    for d in [0,7/32,21/32,7/8]:
        r=north-h*(1/16+d)
        knots.append(np.linspace(r-h/32-3e-14,r+3e-14,132))
    allEdges=np.unique(np.concatenate(knots))
    allEdges=allEdges[(allEdges>=nodes[lo])&(allEdges<=nodes[hi])]
    LL,RR=allEdges[:-1],allEdges[1:]
    parents=np.searchsorted(nodes,LL,'right')-1
    keep=mask[parents];LL=LL[keep];RR=RR[keep];parents=parents[keep]
    inShell=(RR>outer)&(LL<inner)
    shIndex=np.cumsum(inShell)-1
    sm=all_shapes(LL[inShell],RR[inShell]) if inShell.any() else None
    if len(LL)>750000 or np.max(np.bincount(parents-lo,minlength=hi-lo))>50000:
        raise ValueError("summation depth")
    x,w=quad()
    output=np.zeros((hi-lo,7,47,5));num=np.zeros_like(output)
    error2=np.zeros((hi-lo,5));cubic2=np.zeros(hi-lo);feeMode=np.zeros((hi-lo,47,5))
    tally=0
    for segment,(l,r,jj) in enumerate(zip(LL,RR,parents)):
        ir=np.searchsorted(rr,l,'right')-1;ig=np.searchsorted(grid,l,'right')-1
        ik=np.searchsorted(clock[:,0],l,'right')-1
        if not (0<=ir<len(rows) and rows[ir]['l']<=l<r<=rows[ir]['r'] and 0<=ik<len(clock)
                and clock[ik,0]<=l<r<=clock[ik,1] and 0<=ig<len(grid)-1 and grid[ig]<=l<r<=grid[ig+1]
                and nodes[jj]<=l<r<=nodes[jj+1]):
            raise ValueError('common signed clocks')
        L=Ball(r)-l
        try:
            ww,u,k,px,ax,W,C,M,X,J,v,_=on_cell(af,rows[ir],l,r,physical=True)
        except ArithmeticError:
            # The master all-clock fits the field on the source's refined children.
            raise
        w2=ww*ww;wi=w2.recip()
        b=[wi,w2,u,k*wi,px,ax,X,M,C,W,W.recip(),J,Taylor([Ball(0.)]*4,1.885001e-9)]
        hh,real=meridian_controls(grid,ig,l,r,(y,p,q,ep,eq),bases)
        eta=etas
        cw=clock[ik];ca,cb=cw[:2]
        xx=Taylor.affine(((Ball(l)-ca)+(Ball(r)-cb))/(Ball(cb)-ca),L/(Ball(cb)-ca))
        gg=poly([Ball(c) for c in cw[7:10]],xx);gg.e+=cw[10]*(1+1e-13)+1e-150
        gp=poly([Ball(c) for c in cw[3:6]],xx);gp.e+=cw[6]*(1+1e-13)+1e-150
        wmax=float(w2.rng().mag())**.5*UP
        rateErr=2499.092*wmax*wmax if r>4.64 and l<6.76 else 0.
        ds=[Taylor.const(0.) for _ in range(3)]
        if inShell[segment]:
            idx=shIndex[segment]
            ds=[Taylor([v.at(idx) for v in coeff],err[idx]) for coeff,err in sm]
        for c,xi in enumerate((-SCALE,0.,SCALE)):
            g=[f*xi for f in ds]
            for a,(j,k2) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                hh[c][a]=hh[c][a]+g[j]*A[k2]
                real[c,a]+=g[j].rng().mag()*[2.32,.789,3.132][k2]*UP
            g[0]=g[0]+gg*eta.at(c);g[1]=g[1]+gp*eta.at(c)
            g[2].e+=rateErr*eta.at(c).mag()*UP+1e-144
            hh[c]+=g
        dmax=np.max(np.array([[t.rng().mag() for t in row[-3:]] for row in hh]),axis=0)
        continuous=list(real.max(axis=0)*UP)+list(dmax*UP)
        bounds=[float(wi.rng().mag()),wmax*wmax,float(u.rng().mag()),5.,
                1.529*wmax,.707*wmax,8.207,1.476,12.252,7.277,2.,3.,1.886e-9]
        third=min(tail(2.**j,bounds,continuous) for j in range(4,38))
        if not math.isfinite(third):raise ValueError('uncovered complex amplitude')
        # R567 certifies the exact R497 base on |Im(3 theta)|=.07158.
        # The continuous real rows bound Fourier l1, with the compact A3
        # terms included. The degree-46 contour factor exp(46*.07158)<27.
        wide=[bounds[0],bounds[1],bounds[2],5.,1.564*wmax,1.325*wmax,
              8.355,2.815,36.019,8.661,2.654,4.33,.020390]
        bb=[Major(v*UP) for v in wide]
        aa=[Major(27*v*UP) for v in continuous[:6]]+[Major(v*UP) for v in continuous[6:]]
        # Polarizing two controls costs at most 3 times the same majorant,
        # since the sum has double radius. Sum aliases at +/-1024 and beyond.
        alias=3*second(bb,aa).m*8.0e-31*UP+1e-145
        sq,err=polynomial_nodes_fees(b,hh,x)
        xi=((Ball(l)-nodes[jj])+(Ball(r)-nodes[jj+1])+L*x)/(Ball(nodes[jj+1])-nodes[jj])
        basis=sample_basis(xi)
        weights=[a*w for a in basis]
        shape=Ball(np.stack([a.c for a in weights]),np.stack([np.broadcast_to(a.r,x.c.shape) for a in weights]))
        cell=jj-lo
        for c in range(5):
            S=matrix(sq[c],transform);mom=matrix(shape,S)*L/2
            output[cell,:,:,c]+=mom.c;num[cell,:,:,c]+=np.broadcast_to(mom.r,mom.c.shape)+2e-11*abs(mom.c)+1e-170
            e=err[c]
            es=(float(np.sqrt(np.mean(e*e)))+10*alias)*UP+1e-144
            error2[cell,c]+=L.mag()*es**2
            em=np.broadcast_to(e,(bs.n,))@(abs(transform.c)+transform.r)
            feeMode[cell,:,c]+=L.mag()*(em*UP+alias)**2
        cubic2[cell]+=L.mag()*third**2
        tally+=1
        if tally%750==0:print('SIGNED_QUADRATIC_PROGRESS',part,tally,len(LL),flush=True)
    num=num*UP+1e-145
    outpath=root/('quadratic-'+str(part)+'.npz')
    np.savez_compressed(outpath,nodes=nodes[lo:hi+1],nodal=output,rounding=num,model2=error2*UP+1e-143,
        mode2=feeMode*UP+1e-143,cubic2=cubic2*UP+1e-143,omitted2=known[lo:hi]*(~mask[lo:hi]),full2=known[lo:hi],cuts=cuts)
    print('SIGNED_QUADRATIC_P6',json.dumps(dict(first=lo,last=hi,panels=tally,
        model=np.sqrt(np.sum(error2,axis=0)).tolist(),third=float(np.sqrt(cubic2.sum())),
        omitted=float(np.sqrt(known[lo:hi][~mask[lo:hi]].sum())),sha=digest(outpath))),flush=True)


if __name__=='__main__':
    project(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))

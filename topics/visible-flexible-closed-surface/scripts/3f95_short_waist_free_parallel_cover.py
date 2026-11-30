"""Certify the full Gram and the physical normal tube of a free-shape parallel family."""
from fractions import Fraction as Q
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location("base",Path(__file__).with_name("3f95_short_waist_parallel_metric_cover.py"))
P=importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
S,C,H,I,rat=P.S,P.C,P.H,P.I,P.rat
D=S.D


class Field(P.Field):
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as f:
            if str(f["target"])!="R395-original-angular-mean-and-original-inner-marks":
                raise ValueError("different target")
            n=int(f["spans"])
            layout=str(f["basis"])
            self.c=f["c"].copy()
        widths={"waist-v-.045-1-clamped-z-b-c":3,"waist-v-.045-1-clamped-z-b3-c3-b6-c6":5,
                "waist-clamped-dz-b3-c3-b6-c6-b9-c9-dr3-dr6-dr9":10}
        if self.c.shape!=(n-1,widths[layout]):raise ValueError("control shape")
        self.sha=hashlib.sha256(self.c.tobytes()).hexdigest()
        self.ctrl=np.pad(self.c,((3,3),(0,0)))
        self.breaks=list(map(Q,np.linspace(0.,1.,n+1)))
        self.knots=[Q(0)]*5+self.breaks+[Q(1)]*5
        self.edges=[Q(9,200)+Q(191,200)*x for x in self.breaks]

    def channels(self,span,v):
        corr=[[I(0)]*3 for _ in range(10)]
        if span>=0:
            local=(v-rat(self.edges[span]))/rat(self.edges[span+1]-self.edges[span])
            for k in range(self.c.shape[1]):
                corr[k]=[S.bezier(c,local) for c in self.bernstein(span,k)]
        return corr


def shape(field,shoot,kind,lo,hi):
    v,raw=P.flat_or_wall(shoot,[(lo,hi)],kind)
    r0,z0,b0,c0=[list(raw[3*i:3*i+3]) for i in range(4)]
    dr,dz,db,dc=C.extra(raw,v,kind=="flat",hi<=Q(21,100),lo>=Q(706,1000) and hi<=Q(906,1000))
    r=P.add(r0,dr)
    span=-1 if hi<=S.d or kind=="flat" else next(i for i in range(len(field.edges)-1) if field.edges[i]<=lo and hi<=field.edges[i+1])
    a=field.channels(span,v)
    z=P.add(P.add(z0,dz),a[0])
    b=[P.add(P.add(P.scaled(rat(S.eps),b0),db),a[1]),a[3],a[5]]
    c=[P.add(P.add(P.scaled(rat(S.eps),c0),dc),a[2]),a[4],a[6]]
    extra=a[7:10]
    g=P.add(P.product(r0,r0),P.scaled(rat(S.eps**2/2),P.add(P.scaled(64,P.product(b0,b0)),P.scaled(9,P.product(c0,c0)))))
    e=raw[1].square()+raw[4].square()+rat(S.eps**2/2)*(10*raw[7].square()+raw[10].square())
    return r,z,b,c,extra,e,g


def bank(n):
    return [(D.trig_table(n,k,True),D.trig_table(n,k,False)) for k in (3,6,9,1)]


def transverse(r,b,c,h,j,th):
    ar=I(0);at=I(0);az=I(0)
    for k,bx,cx,hx,(co,si) in zip((3,6,9),b,c,h,th):
        ar+=((k*k-1)*bx[j]-k*hx[j])*si
        at+=hx[j]*co
        az-=k*cx[j]*si
    return [ar,at,az]


def prefix(interval):
    """Sequential sums of n intervals with absolute roundoff enclosed at every index."""
    a=interval.l.reshape(-1)
    b=interval.h.reshape(-1)
    n=len(a)
    if n>2**20:raise ValueError("prefix cap")
    # n operations of magnitude at most n*M cost at most gamma_n*n*M;
    # n<=2^20 puts gamma_n below n*2^-52. Include subnormal roundoff.
    M=np.nextafter(max(float(abs(a).max()),float(abs(b).max())),np.inf)
    err=np.nextafter(2*n*n*np.finfo(float).eps*M+2*n*np.finfo(float).tiny,np.inf)
    return I(np.nextafter(np.r_[0.,np.cumsum(a)]-err,-np.inf),np.nextafter(np.r_[0.,np.cumsum(b)]+err,np.inf))


def mean_jets(r,b,c,h,th):
    ir=P.invert(r)
    norm=[[P.product(v,ir) for v in seq] for seq in (b,c,h)]
    vals=[transverse(r,*norm,j,th) for j in range(3)]
    u,du,ddu=vals
    tang=[u[0],1+u[1],u[2]]
    w=S.norm2(tang).sqrt()
    # The increment w-1 needs its correlated small numerator near a nearly circular parallel.
    d=(2*u[1]+S.norm2(u))/(1+w)
    dv=S.dot(tang,du)/w
    dvv=(S.norm2(du)+S.dot(tang,ddu)-dv.square())/w
    n=d.l.size
    pre=[prefix(x) for x in (d,dv,dvv)]
    mean=[x[-1]/n for x in pre]
    mean[0]+=1
    # For theta in cell i use its prefix plus a fraction of cell i. The
    # mean-subtracted derivative primitives enter the true inverse at fixed u.
    width=D.PI/n
    J=[]
    for x,p,m in zip((d,dv),pre, (mean[0]-1,mean[1])):
        left=(p[:-1]-I(np.arange(n))*m)*width
        J.append(left+I(0,1)*(x-m)*width)
    xv=-(J[1]-J[0]*mean[1]/mean[0])/w
    xu=mean[0]/w
    return mean,xv,xu


def angle_position(b,c,h,th,radial,phase=False):
    pos=[I(0),I(0),I(0)]
    mix=[I(0),I(0),I(0)]
    sec=[I(0),I(0),I(0)]
    for k,bb,cc,hh,(co,si) in zip((3,6,9),b,c,h,th):
        sig=(-1 if k in (3,9) else 1) if phase else 1
        bv,cv,hv=bb[radial],cc[radial],hh[radial]
        a=hv-k*bv
        pos=[pos[0]+sig*a*co,pos[1]+sig*bv*si,pos[2]+sig*cv*co]
        mix=[mix[0]+sig*(-k*a-bv)*si,mix[1]+sig*(a+k*bv)*co,mix[2]-sig*k*cv*si]
        sec=[sec[0]-sig*((k*k+1)*a+2*k*bv)*co,sec[1]-sig*((k*k+1)*bv+2*k*a)*si,sec[2]-sig*k*k*cv*co]
    return pos,mix,sec


def evaluate(field,shoot,kind,lo,hi,th,point=None):
    r,z,b,c,h,e,g=shape(field,shoot,kind,lo,hi)
    mean,xv,xu=mean_jets(r,b,c,h,th)
    scale=P.product(P.root(g),P.invert(P.product(r,mean)))
    r=P.product(r,scale)
    b,c,h=[[P.product(x,scale) for x in xs] for xs in (b,c,h)]
    ang=[angle_position(b,c,h,th,j) for j in range(3)]
    p,v,u,a,m,cc=ang[0][0],ang[1][0],ang[0][1],ang[2][0],ang[1][1],ang[0][2]
    vp=[r[1]+v[0],v[1],z[1]+v[2]]
    up=[u[0],r[0]+u[1],u[2]]
    fv=S.dot(vp,up)
    gu=S.norm2(up)
    er=(S.norm2(vp)+2*fv*xv+gu*xv.square()-e)/e
    fr=(fv+gu*xv)*xu/(e*g[0]).sqrt()
    error=(er.square().sqrt()+(er.square()+4*fr.square()).sqrt())/2
    if point is None:
        return r,b,h,er,error
    raw=[*r,*z,*([I(0)]*6)]
    other=angle_position(b,c,h,th,0,True)[0]
    stats=H.one(raw,-1,[th[0][0],th[0][1],th[3][0],th[3][1]],point,[p,v,u,a,m,cc],other)
    stats[5]=float(error.h.max())
    return stats


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(o):
    f=Field(o.field);p=Field(o.parent)
    if f.sha!=o.expected or p.sha!=o.parent_expected:raise ValueError("different physical field")
    shoot=S.F.Bound()
    th=bank(o.angles)
    # Compute the two true mirror-axis radial Rayleigh values, where xi_v is
    # exactly zero by symmetry. The mean and its derivatives use full angular enclosures.
    probe=bank(1536)
    lower=0.
    for j in (75,400,403,440,453,459,460,461,462,465,480):
        v=Q(j,500)
        r,z,b,c,h,e,g=shape(p,shoot,"outer",v,v)
        mean,_,_=mean_jets(r,b,c,h,probe)
        scale=P.product(P.root(g),P.invert(P.product(r,mean)))
        r=P.product(r,scale)
        b,c,h=[[P.product(x,scale) for x in xs] for xs in (b,c,h)]
        for sign in (1,-1):
            co=[I(sign),I(1),I(sign)]
            vr=r[1]+sum((y[1]-k*x[1])*cc for k,x,y,cc in zip((3,6,9),b,h,co))
            vz=z[1]+sum(x[1]*cc for x,cc in zip(c,co))
            at=(vr.square()+vz.square())/e-1
            lower=max(lower,float(np.min(at.l)),float(np.min(-at.h)))
    ep=evaluate(f,shoot,"outer",Q(1),Q(1),probe)
    er,eb,eh=ep[:3]
    point=(er[0]+sum(y[0]-k*x[0] for k,x,y in zip((3,6,9),eb,eh)),I(0),I(0))
    if float(np.min(point[0].l))<1.58:raise ArithmeticError("equator witness intersects static branch")
    sources=[Path(__file__),P.__file__,C.__file__,H.__file__,S.__file__,S.F.__file__,D.__file__]
    ident=dict(archive=sha(o.field),coeff=f.sha,parent_archive=sha(o.parent),parent=p.sha,
               sources={Path(path).name:sha(path) for path in sources},goal=o.goal,rad=o.rad)
    if lower<=o.goal:raise ArithmeticError(("requested goal and actual parent point",o.goal,lower))
    if o.prior:
        prev=json.loads(o.prior.read_text())
        if prev["identity"]!=ident or prev["angles"]>o.angles:raise ValueError("different cover or angle order")
        tasks=[(k,Q(a),Q(b)) for k,a,b in prev["pending"]]
        paid=prev["paid"];mass=Q(prev["paid_mass"])
        if mass<0 or mass>2 or not np.isfinite(paid).all() or paid[5]>=o.goal:raise ArithmeticError("prior")
    else:
        edges=sorted(set(f.edges+[Q(i,o.rad) for i in range(o.rad+1)]+[x for l,h,*_ in shoot.pieces for x in (l,h)]+[S.d,Q(21,100),Q(706,1000),Q(906,1000)]))
        tasks=[(k,a,b) for k in ("flat","outer") for a,b in zip(edges,edges[1:])]
        paid=[float("inf"),float("inf"),0.,0.,float("inf"),0.,float("inf"),float("inf")];mass=Q(0)
    if mass+sum(b-a for k,a,b in tasks)!=2:raise ArithmeticError("forest width")
    pending=[];tested=0
    for kind,lo,hi in tasks:
        for i in range(o.split):
            a=lo+(hi-lo)*i/o.split;b=lo+(hi-lo)*(i+1)/o.split
            st=evaluate(f,shoot,kind,a,b,th,point)
            if not np.isfinite(st).all():raise ArithmeticError((kind,a,b,st))
            tested+=o.angles
            if (st[0]>0 and st[1]>.370000000001 and st[2]<2 and st[3]<3.422499999 and st[4]>0
                    and st[5]<o.goal and st[6]>.370000000001 and st[7]>.862500000001):
                mass+=b-a
                paid=[(min if j in (0,1,4,6,7) else max)(x,y) for j,(x,y) in enumerate(zip(paid,st))]
            else:pending.append([kind,str(a),str(b)])
    if mass+sum(Q(b)-Q(a) for k,a,b in pending)!=2:raise ArithmeticError("final width")
    result=dict(identity=ident,parent_lower=lower,angles=o.angles,paid_mass=str(mass),paid=paid,pending=pending,complete=not pending)
    o.out.write_text(json.dumps(result))
    print(json.dumps(dict(whole=result["complete"],parent_lower=lower,paid=paid,mass=str(mass),pending=len(pending),
         tested=tested,receipt=sha(o.out))),flush=True)


if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("field",type=Path);q.add_argument("parent",type=Path);q.add_argument("out",type=Path)
    q.add_argument("--expected",required=True);q.add_argument("--parent-expected",required=True)
    q.add_argument("--angles",type=int,default=192);q.add_argument("--rad",type=int,default=400)
    q.add_argument("--goal",type=float,default=.00825);q.add_argument("--split",type=int,default=1);q.add_argument("--prior",type=Path)
    main(q.parse_args())

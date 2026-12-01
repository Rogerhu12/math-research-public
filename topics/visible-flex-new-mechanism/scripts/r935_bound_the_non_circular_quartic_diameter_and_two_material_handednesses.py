"""Directed true initial diameter and material witnesses on a non-axisymmetric twofold quartic endpoint."""
from fractions import Fraction as Q
from math import comb,factorial,atan2,pi,isqrt
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import I
from r935_exact_eight_witness_amplitudes_for_an_affine_cartesian_field import davenport,determinant


def F(x):return Q.from_float(float(x))


def add(a,b):
    return [(a[j] if j<len(a) else 0)+(b[j] if j<len(b) else 0) for j in range(max(len(a),len(b)))]


def mul(a,c):return [c*v for v in a]


def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a


def basis(degree,kind):
    ret=[[Q(1)],[Q(0),Q(1)]]
    for k in range(2,degree+1):
        p,q=(Q(2*k-1,k),-Q(k-1,k)) if kind=='L' else (2,-1)
        ret.append(add([0]+mul(ret[-1],p),mul(ret[-2],q)))
    return ret


def combine(co,B):
    p=[Q(0)]
    for x,b in zip(co,B):p=add(p,mul(b,x))
    return trim(p)


def midpoint_sin_cos(turn,k,width):
    a=k*turn;quad=(4*a+Q(1,2))//1;d=a-Q(quad,4)
    top=Q(355,113);low=Q(333,106);x=2*top*d
    co=sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(9))
    si=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(9))
    err=abs(x)**17/factorial(17)+2*abs(d)*(top-low)+top*k*width
    co,si=((co,si),(-si,co),(-co,-si),(si,-co))[quad%4]
    return [I(max(-1,y-err),min(1,y+err)) for y in (co,si)]


SCALE=1<<42
def box(a,b):
    return I(Q((a*SCALE)//1,SCALE),-Q(((-b)*SCALE)//1,SCALE))


def prange(p,l,r):
    if l==r:
        a=Q(0)
        for c in p[::-1]:a=a*l+c
        return box(a,a)
    n=len(p)-1;h=r-l
    a=[sum(comb(j,i)*p[j]*l**(j-i) for j in range(i,n+1))*h**i for i in range(n+1)]
    c=[sum(Q(comb(i,j),comb(n,j))*a[j] for j in range(i+1)) for i in range(n+1)]
    return box(min(c),max(c))


class Body:
    def __init__(self,model,modes,poly,fs):
        self.b=F(model['b'])
        q=[sum(F(row[i]) for row in poly) for i in range(len(poly[0]))]
        self.h=q[0];L=basis(max(len(model['A']),max(j for j,k,n in modes)+1),'L')
        self.A=combine([F(c) for c in model['A']],L);self.Ap=[i*self.A[i] for i in range(1,len(self.A))] or [0]
        self.rad={}
        def addterm(axis,k,t,p):self.rad[axis,k,t]=trim(add(self.rad.get((axis,k,t),[0]),p))
        for i,(j,k,t) in enumerate(modes):
            for axis in range(3):addterm(axis,k,t,mul(L[j],q[1+3*i+axis]))
        C=basis(max(len(f.coef) for f in fs),'C')
        p=[combine([F(a) for a in f.coef],C) for f in fs]
        for axis in range(3):
            a,b,c=q[-9+axis],q[-6+axis],q[-3+axis]
            for k,j in ((1,0),(5,1),(3,2)):
                addterm(axis,k,0,mul(p[j],a));addterm(axis,k,1,mul(p[j],-b if k==3 else b))
            addterm(axis,0,0,mul(p[3],c));addterm(axis,4,0,mul(p[4],c))
        SA=add(self.A,[0,0]+mul(self.A,-1))
        for i,t,sg in ((0,0,1),(1,1,-1)):
            addterm(i,1,t,mul(SA,sg*self.h*Q(3,4)))
            addterm(i,3,t,mul(self.A,self.h/4))
        addterm(2,0,0,[0,1]);self.maxk=max(k for axis,k,t in self.rad)
    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();U=self.b+(1-self.b)*z.sq()
        R=U.sqrt();s=S.sqrt();inv=I(1/R.b,1/R.a);sp=[I(1)]
        for k in range(self.maxk):sp.append(sp[-1]*s)
        A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        C=(6*z*R*A-S*(R*ap+3*(1-self.b)*z*inv*A))*Q(1,4)
        vals={key:prange(p,l,r) for key,p in self.rad.items()}
        for key in ((0,1,0),(1,1,1)):vals[key]+=R
        vals[2,2,0]=vals.get((2,2,0),I(0))+self.h*C
        return [(axis,k,t,box((v*sp[k]).a,(v*sp[k]).b)) for (axis,k,t),v in vals.items()]
    def position(self,rad,trig):
        vals=[I(0),I(0),I(0)]
        for axis,k,t,v in rad:vals[axis]+=v*trig[k][t]
        return [box(v.a,v.b) for v in vals]
    def point(self,z,p):
        return self.position(self.radial(z,z),[midpoint_sin_cos(p,k,Q(0)) for k in range(self.maxk+1)])


def ceiling_sqrt(x):
    # 2^-42 lattice with exact upper rounding.
    return Q(isqrt((x.numerator*SCALE*SCALE)//x.denominator)+1,SCALE)


def true_diameter(body,nz,np_):
    angles=[[midpoint_sin_cos(Q(2*i+1,2*np_),k,Q(1,np_)) for k in range(body.maxk+1)] for i in range(np_)]
    boxes=[]
    for j in range(nz):
        L=Q(2*j,nz)-1;rad=body.radial(L,L+Q(2,nz))
        for p in angles:
            v=body.position(rad,p);boxes.append([(int(t.a*SCALE),int(t.b*SCALE)) for t in v])
    best=0;active=None
    for i,x in enumerate(boxes):
        for j in range(i+1):
            y=boxes[j];d=sum(max(abs(l-b),abs(r-a))**2 for (l,r),(a,b) in zip(x,y))
            if d>best:best=d;active=[i,j]
    return ceiling_sqrt(Q(best,SCALE*SCALE)),active


def squared_lower(x,y,w,parity):
    mx=[sum(a*p[k] for a,p in zip(w,x)) for k in range(3)]
    my=[sum(a*p[k] for a,p in zip(w,y)) for k in range(3)]
    x=[[v-u for v,u in zip(p,mx)] for p in x];y=[[v-u for v,u in zip(p,my)] for p in y]
    var=sum(c*(sum(t*t for t in p)+sum(t*t for t in q)) for c,p,q in zip(w,x,y))
    C=[[sum(c*p[j]*q[i] for c,p,q in zip(w,x,y)) for j in range(3)] for i in range(3)]
    K=davenport(C)
    # Every improper matrix on R^3 is the negative of a proper rotation.
    K=[mul(a,parity) for a in K];hi=max(sum(abs(v) for v in row) for row in K)
    lo=max(K[i][i] for i in range(4))
    for _ in range(34):
        mid=(hi+lo)/2;D=[[mid*(i==j)-K[i][j] for j in range(4)] for i in range(4)]
        positive=all(determinant([row[:n] for row in D[:n]])>0 for n in range(1,5))
        if positive:hi=mid
        else:lo=mid
    return max(Q(0),var-2*hi)


def verify(model,modes,poly,fs,turn,C,reg,cfg):
    body=Body(model,modes,poly,fs)
    D,active=true_diameter(body,*cfg['diameter_cells']);report=[]
    for v in reg['components']:
        x=[];y=[];w=[F(t) for t in v['weights']];w=[t/sum(w) for t in w]
        err=Q(0);tags=[]
        for ix in v['indices']:
            n=C.labels[ix];z=max(Q(-1),min(Q(1),F(n[2])))
            pp=Q(round(atan2(n[1],n[0])/(2*pi)*2**30),2**30)
            tags.append([str(z),str(pp)])
            xx=body.point(z,pp);yy=body.point(z,pp-turn)
            for arr,pos in ((x,xx),(y,yy)):arr.append([(q.a+q.b)/2 for q in pos])
            err=max(err,sum(ceiling_sqrt(sum(((q.b-q.a)/2)**2 for q in pos)) for pos in (xx,yy)))
        val=squared_lower(x,y,w,v['parity'])
        low=max(Q(0),Q(isqrt(val.numerator*SCALE*SCALE//val.denominator),SCALE)-err)
        report.append(dict(parity=v['parity'],lower=str(low),position_error=str(err),tags=tags,weights=[str(t) for t in w]))
    low=min(Q(r['lower']) for r in report);return dict(D_initial_upper=str(D),diameter_boxes=cfg['diameter_cells'],
          diameter_active_cells=active,by_handedness=report,material_over_true_D_lower=str(low/D),
          strict_material_qualification=low>=Q(3,10)*D)

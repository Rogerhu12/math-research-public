"""Enclose actual nonlinear endpoint positions at selected rational material labels."""
from fractions import Fraction as Q
from functools import lru_cache
from math import atan2,pi
from mpmath import iv
from mpmath.libmp import to_rational
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,I,ceiling_sqrt
from r935_enclose_the_actual_cartesian_bicycle_displacement_and_registered_endpoints import DressedEndpoint,BearingPosed


def real(q):
    q=Q(q)
    return iv.mpf(q.numerator)/q.denominator


def lo(v):return Q(*to_rational(v._mpi_[0]))
def hi(v):return Q(*to_rational(v._mpi_[1]))


def inner(v,w):return sum(x*y for x,y in zip(v,w))
def sub(v,w):return [x-y for x,y in zip(v,w)]
def norm2(v):return sum(x**2 for x in v)


@lru_cache(maxsize=50000)
def cs(turn):
    x=2*iv.pi*real(turn%1)
    return iv.cos(x),iv.sin(x)


def table(body,z):
    a={}
    for j,k,t,v in body.radial(z,z):
        x=iv.mpf([real(v.a).a,real(v.b).b])
        a[j,k,t]=a.get((j,k,t),0)+x
    return a


def spatial(a,turn,order):
    X=[real(0) for _ in range(3)]
    for (j,k,t),v in a.items():
        c,s=cs(k*turn)
        X[j]+=v*((c,s)[t] if order==0 else k*(-s,c)[t])
    return X


class Witness:
    def __init__(self,old,state,c,cap,cfg):
        self.model=old['meridian_model'];stages=list(map(tuple,old['stages']))
        args=(self.model,stages,old['degree'],old['radial_degree'],old['phase_degree'])
        p=state['power_controls'];fields=state['fields'];before=len(p[0])-3*len(fields)
        self.X=DressedEndpoint(*args,p,fields,before)
        self.Y=BearingPosed(*args,[q[:before] for q in p])
        self.K=cfg['circle_nodes'];self.steps=cfg['balance_steps'];self.c=list(map(F,c));self.cap=cap
        self.end=max([F(.90)]+[max(abs(F(f['low'])),abs(F(f['high']))) for f in fields])

    @lru_cache(maxsize=24)
    def data(self,z):
        base=table(self.X,z)
        if abs(z)>=self.end:return base,None
        pure=table(self.Y,z);b=F(self.model['b']);m=self.model['m'];n=self.K
        D=real(F(self.model['aspect']))*iv.sqrt(real((1-z*z)*(b+(1-b)*z*z)))
        c=list(map(real,self.c));window=max(Q(0),1-(z/F(.90))**2)**4
        w=real(window);Z=real(z)
        U=[];V=[]
        for j in range(n):
            p=Q(j,n);er=cs(p);cp,sp=cs(m*p)
            u=[v/D for v in spatial(pure,p,1)]
            v=spatial(base,p,1);V.append(v)
            force=[w*(c[2]*cp+c[3]*sp)*v0 for v0 in er]+[w*(c[4]*cp+c[5]*sp)]
            a=[(1+c[1])*(v0/D-u0)+f for v0,u0,f in zip(v,u,force)]
            h=inner(a,u);q=[u0+x-h*u0 for u0,x in zip(u,a)]
            # The exact projection has squared length >=1.
            nn=norm2(q);nn=iv.sqrt(iv.mpf([real(max(Q(1),lo(nn))).a,nn.b]))
            U.append([x/nn for x in q])
        for _ in range(self.steps):
            mean=[sum(v[j] for v in U)/(2*n) for j in range(3)];bb=norm2(mean)
            updated=[]
            for v in U:
                dot=inner(v,mean);den=1+bb-2*dot
                den=iv.mpf([real(max(Q(1,4),lo(den))).a,den.b])
                updated.append([x+2*((dot-bb)*x-(1-dot)*y)/den for x,y in zip(v,mean)])
            U=updated
        angle=w*(c[6]+c[7]*Z);co=iv.cos(angle);si=iv.sin(angle)
        A=[[D*(co*x-si*y)-v[0],D*(si*x+co*y)-v[1],D*zv-v[2]] for (x,y,zv),v in zip(U,V)]
        mean=[sum(a[j] for a in A)/n for j in range(3)]
        A=[sub(a,mean) for a in A]
        d=[w*(c[8]+Z*c[11]),w*c[9],w*(c[10]+Z*c[12])]
        g=c[0]
        if self.cap is not None:
            M=real(F(4.3))*(norm2(d)+sum(norm2(a) for a in A)/n)/real(F(self.cap)**2)
            g/=iv.sqrt(iv.sqrt(iv.sqrt(1+M**4)))
        return base,(A,d,g)

    def point(self,z,p):
        base,v=self.data(z);x=spatial(base,p,0)
        if v is None:return x
        A,d,g=v;n=self.K
        t=[sum(cs(k*(p-Q(j,n)))[1]/k for k in range(1,(n+1)//2))*2/n for j in range(n)]
        return [x[i]+g*(d[i]+sum(a[i]*v for a,v in zip(A,t))) for i in range(3)]


def pair(old,state,c,cap,C,obs,cfg):
    iv.dps=40;W=Witness(old,state,c,cap,cfg);turn=Q(old['turn'])
    hit=obs['anchor']['explicit_pair']['material_labels']
    tags=[(max(Q(-1),min(Q(1),F(n[2]))),Q(round(atan2(n[1],n[0])/(2*pi)*2**30),2**30)) for n in hit]
    intervals=[]
    for delta in (0,-turn):
        x,y=[W.point(z,p+delta) for z,p in tags]
        d=iv.sqrt(norm2(sub(x,y)))
        intervals.append((lo(d),hi(d)))
    (a,b),(l,r)=intervals
    lower=max(Q(0),a-r,l-b)/2
    return dict(labels=[[str(z),str(p)] for z,p in tags],length_intervals=[list(map(str,v)) for v in intervals],lower=str(lower))


def transferable(old,state,c,cap):
    oldcert=state['directed_endpoint'];D=Q(oldcert['diameter_upper']);h=F(c[0])
    amp=D*Q(oldcert['material_ratio_lower'])
    if cap is not None:
        delta=h*F(cap);upper=D+2*delta
    else:
        m=old['meridian_model']
        radius=F(m['aspect'])*max(Q(1),ceiling_sqrt(F(m['b'])))
        center=sum(abs(F(v)) for v in c[8:13])
        extra=h*(center+2*radius);upper=D+2*extra;delta=h*D+extra
    return upper,max(Q(0),amp-2*delta)

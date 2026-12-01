"""Run163 closed moderate-B torus. One Cartesian map generates all six spatial jets."""
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipk, ellipkinc
import torch

B = 1.0 / 256
A = np.sqrt(1-B*B)
ECC = 1.0e-4
RHO = .23
PI = np.pi
TAU = 2*PI
K = PI/(2*ellipk(1-B*B))
DT = torch.float64
TOPIC = Path(__file__).resolve().parents[2]
def tt(x):
    return torch.as_tensor(np.ascontiguousarray(x), dtype=DT)
def clock(q):
    q=np.asarray(q,dtype=np.float64)
    th=q.copy()
    for _ in range(8):
        th -= (th+.25*ECC*np.sin(4*th)-q)/(1+ECC*np.cos(4*th))
    la=1+ECC*np.cos(4*th)
    return th,1/la,4*ECC*np.sin(4*th)/la**3
_saved_heading=None
def normalized_knots():
    extra=B*np.array([.125,.25,.5,1,2,4,8,16,32,64])
    return np.unique(np.r_[np.linspace(0,PI,513),extra,PI-extra])/PI
@lru_cache(1)
def heading_table():
    if _saved_heading is not None:return _saved_heading
    x=normalized_knots(); w=PI*x
    D=np.hypot(np.sin(w),B*np.cos(w))
    Dp=(1-B*B)*np.sin(w)*np.cos(w)/D
    out=np.stack((.5*K*ellipkinc(w-PI/2,1-B*B)/PI,.5*K/D,
                  -.5*PI*K*Dp/D**2),axis=1)
    out[0,0]=-.25; out[-1,0]=.25
    out[-1,1]=out[0,1];out[0,2]=0.;out[-1,2]=0.
    return out
@lru_cache(1)
def heading_controls():
    x=normalized_knots() if _restored_bank is None else _restored_bank[0]
    h=np.diff(x); y,d,dd=heading_table().T
    controls=np.stack((y[:-1],y[:-1]+h*d[:-1]/5,
        y[:-1]+2*h*d[:-1]/5+h*h*dd[:-1]/20,
        y[1:]-2*h*d[1:]/5+h*h*dd[1:]/20,
        y[1:]-h*d[1:]/5,y[1:]),axis=1)
    deriv=5*np.diff(controls,axis=1)/h[:,None]
    return x,(controls,deriv,4*np.diff(deriv,axis=1)/h[:,None])
def heading(w):
    shape=np.shape(w); y=np.asarray(w).reshape(-1)/PI
    n=np.floor(y);x=y-n
    knots,polys=heading_controls()
    j=np.clip(np.searchsorted(knots,x,side="right")-1,0,len(knots)-2)
    u=((x-knots[j])/(knots[j+1]-knots[j]))[:,None]
    vals=[de_casteljau(poly[j],u).reshape(shape) for poly in polys]
    return PI*(vals[0]+n.reshape(shape)/2),vals[1],vals[2]/PI
def frame(w):
    w=np.asarray(w); H=A*np.cos(w); Hp=-A*np.sin(w); Hpp=-H
    V=np.sqrt((1-H)*(1+H))
    Vp=-H*Hp/V; Vpp=-(Hp**2+H*Hpp+Vp**2)/V
    alpha,ap,app=heading(w)
    z=np.zeros_like(w); one=z+1
    e=np.stack((np.cos(alpha),np.sin(alpha),z),-1)
    n=np.stack((-np.sin(alpha),np.cos(alpha),z),-1)
    ez=np.stack((z,z,one),-1)
    mul=lambda x,y:x[...,None]*y
    T=mul(V,e)+mul(H,ez)
    Tp=mul(Vp,e)+mul(V*ap,n)+mul(Hp,ez)
    L=n; Lp=-mul(ap,e); Lpp=-mul(app,e)-mul(ap**2,n)
    N=-mul(H,e)+mul(V,ez)
    Np=-mul(Hp,e)-mul(H*ap,n)+mul(Vp,ez)
    Npp=mul(-Hpp+H*ap**2,e)+mul(-2*Hp*ap-H*app,n)+mul(Vpp,ez)
    psi=-.5*K*np.arcsinh(A*np.sin(w)/B)
    den=np.hypot(B,A*np.sin(w));denp=A*A*np.sin(w)*np.cos(w)/den
    psip=-.5*K*H/den
    psipp=-.5*K*(Hp/den-H*denp/den**2)
    return T,Tp,L,Lp,Lpp,N,Np,Npp,psi,psip,psipp
def bank(w):
    T,Tp,*_=frame(w)
    c=np.cos(2*w); s=np.sin(2*w)
    M=np.stack((np.ones_like(w),c,s),-1)
    D=np.stack((np.zeros_like(w),-2*s,2*c),-1)
    return M[...,None]*T[...,None,:], (M[...,None]*Tp[...,None,:]+D[...,None]*T[...,None,:])
def turn(x,n):
    c=(1,0,-1,0)[n%4]; s=(0,1,0,-1)[n%4]
    return np.stack((c*x[...,0]-s*x[...,1],s*x[...,0]+c*x[...,1],(-1 if n%2 else 1)*x[...,2]),-1)

_restored_bank=None
@lru_cache(1)
def primitive_data():
    # Exact stored representation: each first-quarter primitive is one C2
    # quintic Bezier spline. Derivatives below differentiate that same spline.
    if _restored_bank is not None:
        return _restored_bank
    knots=normalized_knots()
    h=np.diff(knots); nodes,weights=leggauss(32)
    quad=knots[:-1,None]+h[:,None]*(1+nodes[None,:])/2
    values=.5*h[:,None,None]*np.einsum("pijk,i->pjk",bank(PI*quad)[0],weights)*PI
    P=np.concatenate((np.zeros((1,3,3)),np.cumsum(values,axis=0)))
    d,dd=bank(PI*knots); d=d*PI; dd=dd*(PI*PI)
    # Endpoint first/second derivative data are exact quarter transforms
    # in the analytic representation; assign their computed deck explicitly.
    d[-1]=turn(d[0],1); dd[-1]=turn(dd[0],1)
    return assemble_bank(knots,P,d,dd)
def assemble_bank(knots,P,d,dd):
    H=np.diff(knots)[:,None,None]
    Q=np.stack((P[:-1],P[:-1]+H*d[:-1]/5,
        P[:-1]+2*H*d[:-1]/5+H**2*dd[:-1]/20,
        P[1:]-2*H*d[1:]/5+H**2*dd[1:]/20,
        P[1:]-H*d[1:]/5,P[1:]),axis=1)
    offsets=[np.zeros((3,3))]
    for n in range(3): offsets.append(offsets[-1]+turn(P[-1],n))
    return knots,Q,np.stack(offsets),P,d,dd
def de_casteljau(P,x):
    for _ in range(P.shape[1]-1):
        P=(1-x)*P[:,:-1]+x*P[:,1:]
    return P[:,0]
def primitive(w):
    shape=np.shape(w); w=np.mod(np.asarray(w).reshape(-1)/PI,4.)
    n=np.minimum(w.astype(int),3); d=w-n
    knots,Q,offset,_,_,_=primitive_data()
    j=np.clip(np.searchsorted(knots,d,side="right")-1,0,len(knots)-2)
    h=knots[j+1]-knots[j]; x=((d-knots[j])/h)[:,None,None,None]
    pp=Q[j]; deriv=5*np.diff(pp,axis=1)/h[:,None,None,None]
    dderiv=4*np.diff(deriv,axis=1)/h[:,None,None,None]
    rows=[]
    for order,p in enumerate((pp,deriv,dderiv)):
        a0=de_casteljau(p,x); a1=np.zeros_like(a0)
        for k in range(4):
            mask=n==k
            a1[mask]=turn(a0[mask],k)
        if not order: a1+=offset[n]
        rows.append(a1.reshape(shape+(3,3))/PI**order)
    return rows
def mix(t):
    return np.array([.5,.5*ECC*np.cos(2*t),-.5*ECC*np.sin(2*t)])
def phase_origin(t):
    z=primitive(PI*np.arange(4)-t)[0]
    return np.einsum("pij,i->pj",z,mix(t)).mean(axis=0)
def baseline(q,v,time):
    # q and v are independent 1D material axes, time is normalized [0,1].
    q=np.asarray(q); v=np.asarray(v); t=PI*float(time)/2
    th,thq,thqq=clock(q); w=2*th-t
    P=primitive(w)
    G,Gu,Guu=[np.einsum("qij,i->qj",row,mix(t)) for row in P]
    G-=phase_origin(t)
    _,_,L,Lp,Lpp,N,Np,Npp,psi,psip,psipp=frame(w)
    b=v[None,:]+psi[:,None]; c=np.cos(b)[...,None]; s=np.sin(b)[...,None]
    vec=lambda x:x[:,None,:]
    sc=lambda x:x[:,None,None]
    Z=vec(L)*c+vec(N)*s; Z_v=-vec(L)*s+vec(N)*c
    Zu=vec(Lp)*c+vec(Np)*s+sc(psip)*Z_v
    Zu_v=-vec(Lp)*s+vec(Np)*c-sc(psip)*Z
    Zuu=(vec(Lpp)*c+vec(Npp)*s+2*sc(psip)*(-vec(Lp)*s+vec(Np)*c)
         +sc(psipp)*Z_v-sc(psip**2)*Z)
    wu,ww=2*thq,2*thqq
    Fu=vec(Gu)+RHO*Zu
    return [vec(G)+RHO*Z,sc(wu)*Fu,RHO*Z_v,
            sc(wu**2)*(vec(Guu)+RHO*Zuu)+sc(ww)*Fu,
            RHO*sc(wu)*Zu_v,-RHO*Z]

MARK_Q=PI*np.arange(4)/2
MARK_V=np.array([0.,PI])
def warp(q,time):
    th,thq,thqq=clock(q); u=2*th-PI*time/2
    v2=np.sin(u)**2+B*B*np.cos(u)**2
    delta=np.arctan2((1-B)*np.sin(u)*np.cos(u),
                     B*np.cos(u)**2+np.sin(u)**2)
    # atan2(sin u,B cos u)-u is the periodic principal delta.
    w=th+.25*delta
    wt=.5*(1+B/v2)
    wtt=-2*B*(1-B*B)*np.sin(u)*np.cos(u)/v2**2
    return w,wt*thq,wtt*thq**2+wt*thqq
def basis(x,count):
    x=np.asarray(x); i=np.arange(count)
    level=np.maximum(3,np.floor(np.log2(np.maximum(i,1))).astype(int)+1)
    grid=2**level
    j=i.copy()
    for v in np.unique(level[level>3]):
        select=level==v; ids=i[select]-2**(v-1)
        # Bit reversal orders each partially present generation around the circle.
        rev=np.array([int(format(int(k),"0%db"%(v-1))[::-1],2) for k in ids])
        j[select]=2*rev+1
    z=np.remainder(x[:,None]/TAU*grid-j+grid/2,grid)-grid/2
    a=np.abs(z); s=np.sign(z)
    val=np.where(a<1,2/3-a*a+a**3/2,np.where(a<2,(2-a)**3/6,0))
    der=np.where(a<1,(-2*a+1.5*a*a)*s,np.where(a<2,-.5*(2-a)**2*s,0))
    sec=np.where(a<1,-2+3*a,np.where(a<2,2-a,0))
    return val,der*(grid/TAU),sec*(grid/TAU)**2
def qb(q,time,n):
    x,xq,xqq=warp(q,time); raw,d,dd=basis(x,n)
    A=(raw,d*xq[:,None],dd*xq[:,None]**2+d*xqq[:,None])
    z=q[:,None]-MARK_Q
    cards=((1+2*np.cos(z)+np.cos(2*z))/4,
           (-2*np.sin(z)-2*np.sin(2*z))/4,
           (-2*np.cos(z)-4*np.cos(2*z))/4)
    for i,qj in enumerate(MARK_Q):
        rows=(q==qj)
        cards[0][rows,:]=0.; cards[0][rows,i]=1.
    at=basis(warp(MARK_Q,time)[0],n)[0]
    return [tt(y) for y in A],[tt(h@at) for h in cards]
def vb(v,n):
    A=basis(v,n); a=basis(MARK_V,n)[0]
    sign=np.array([1.,-1.])[None,:]
    cards=((1+np.cos(v)[:,None]*sign)/2,-np.sin(v)[:,None]*sign/2,
           -np.cos(v)[:,None]*sign/2)
    for i,vj in enumerate(MARK_V):
        rows=(v==vj)
        cards[0][rows,:]=0.; cards[0][rows,i]=1.
    return [tt(y) for y in A],[tt(h@a) for h in cards]
def mats(q,v,t,n,m):
    return qb(q,t,n),vb(v,m)
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def fieldjet(tables,coef,order=6):
    (A,P),(B1,Q)=tables; n,m,xyz=coef.shape
    flat=coef.reshape(n,m*3)
    left= [(z@flat).reshape(-1,m,3).permute(0,2,1) for z in A]
    anchor=[(z@flat).reshape(-1,m,3).permute(0,2,1) for z in P]
    return [(left[i]@B1[j].T-anchor[i]@Q[j].T).transpose(1,2)
            for i,j in ORDERS[:order]]
def time_basis(t,n):
    return t*np.cos(np.arange(n)*np.arccos(np.clip(2*t-1,-1.,1.)))
def phys_q(x,t):
    th=x+t*PI/4
    return np.mod(th+.25*ECC*np.sin(4*th),TAU)
class Data:
    def __init__(self,q,v,t,n,m,n0=80):
        self.seed=[tt(a) for a in baseline(q,v,t)]
        self.initial=[tt(a) for a in baseline(q,v,0)]
        self.base=mats(q,v,0,n0,n0); self.moving=mats(q,v,t,n,m)
        self.t=t
    def eval(self,coef,fixed):
        fj=fieldjet(self.base,fixed)
        T=tt(time_basis(self.t,coef.shape[0]))
        tj=fieldjet(self.moving,torch.einsum("t,tijc->ijc",T,coef))
        return ([b+y+z for b,y,z in zip(self.seed,fj,tj)],
                [b+y for b,y in zip(self.initial,fj)])
def gram_and_shape(j):
    P,X,Y,XX,XY,YY=j
    n=torch.linalg.cross(X,Y,dim=-1)
    norm=lambda z:torch.sqrt((z*z).sum(-1)+1e-60)
    a=norm(X); area=norm(n); normal=n/area[...,None]
    b=(X*Y).sum(-1)/a; d=area/a
    L=(XX*normal).sum(-1); M=(XY*normal).sum(-1); N=(YY*normal).sum(-1)
    ka=L/a**2; kb=(M/a-b*ka)/d; kc=(N-b*b*ka-2*b*d*kb)/d**2
    curv=(ka+kc).abs()/2+torch.sqrt(((ka-kc)/2)**2+kb**2+1e-30)
    H=[a*a,a*b,b*b+d*d]
    return H,(a,b,d),normal,area,curv,(ka+kc)/2,ka*kc-kb*kb
def relative(H,G,schur):
    a,b,d=schur
    x=(H[0]-G[0])/a**2
    y=((H[1]-G[1])/a-b*x)/d
    z=(H[2]-G[2]-b*b*x-2*b*d*y)/d**2
    norm=(x+z).abs()/2+torch.sqrt(((x-z)/2)**2+y*y+1e-60)
    return x,y,z,norm

# These rational bounds interpret the binary primitive P,d,dd as the nodal
# Hermite data on normalized quarter coordinates; Q is derived, never refit.
@lru_cache(1)
def finite_geometry_bounds():
    from fractions import Fraction as F
    from math import isqrt
    knots,Q,off,P,d,dd=primitive_data()
    den=2**20
    frac=lambda x:F.from_float(float(x))
    hh=[frac(x) for x in knots]
    ec=frac(ECC)
    def lin(a,index,eps):
        return [(frac(a[index,0,j])+eps*frac(a[index,1,j]))/2 for j in range(3)]
    def add(x,y):
        return [a+b for a,b in zip(x,y)]
    def act(x,n):
        a,b,c=x
        return ((a,b,c),(-b,a,-c),(-a,-b,c),(b,-a,-c))[n%4]
    def ceil(x): return -(int((-x.numerator)//x.denominator))
    base=[lin(P,i,ec) for i in range(len(knots))]
    D=[lin(d,i,ec) for i in range(len(knots))]
    DD=[lin(dd,i,ec) for i in range(len(knots))]
    def ssum(a,x,b,y):
        return [a*i+b*j for i,j in zip(x,y)]
    cloud=[]; padding=0; anchor=[F(0)]*3
    for quadrant in range(4):
        for i in range(len(knots)-1):
            h=hh[i+1]-hh[i]; start=add(anchor,act(base[i],quadrant))
            cloud.append([int(x*den//1) for x in start])
            disps=([F(0)]*3,ssum(h/5,D[i],0,D[i]),
                ssum(2*h/5,D[i],h*h/20,DD[i]),
                add(ssum(1,base[i+1],-1,base[i]),
                    ssum(-2*h/5,D[i+1],h*h/20,DD[i+1])),
                add(ssum(1,base[i+1],-1,base[i]),
                    ssum(-h/5,D[i+1],0,DD[i+1])),
                ssum(1,base[i+1],-1,base[i]))
            padding=max(padding,*(ceil(den*sum(abs(x) for x in z)) for z in disps))
        anchor=add(anchor,act(base[-1],quadrant))
    cloud=np.asarray(cloud,dtype=np.int64)
    if np.max(np.abs(cloud))>=2**28:
        raise ArithmeticError("Integer envelope would exceed the proved safe square-sum range")
    d2=0
    for i in range(0,len(cloud),64):
        df=cloud[i:i+64,None,:]-cloud[None,:,:]
        d2=max(d2,int(np.max(np.sum(df*df,axis=-1))))
    diameter=F(isqrt(d2)+1+2*padding+4,den)+2*frac(RHO)
    # At both physical endpoints sin(2t)=0, cos(2t)=+1 or -1.
    # Alternating four-quarter sums cancel the physical centering translation.
    def alt(eps,phase):
        point=lin(P,0,eps) if phase==0 else lin(P,int(np.flatnonzero(knots==.5)[0]),eps)
        end=lin(P,-1,eps); chain=[F(0)]*3; off4=[]
        for n in range(4):
            off4.append(chain); chain=add(chain,act(end,n))
        z=[F(0)]*3
        for j in range(4):
            n=(j-(1 if phase else 0))%4
            tmp=add(off4[n],act(point,n))
            z=ssum(1,z,F((-1)**j,4),tmp)
        return z
    a0=alt(ec,0); a1=alt(-ec,1)
    # Use the terminal absolute vertical component, full initial L1 upper.
    witness=max(F(0),abs(a1[2])-sum(abs(x) for x in a0))
    return {"D_base_upper_units":ceil(den*diameter),
            "material_lower_units":int(den*witness//1),"denominator":den,
            "primitive_nodes":len(knots),"center_padding_units":padding}
def groups(n):
    cuts=[0,8]; j=16
    while j<n:
        cuts.append(j); j*=2
    if cuts[-1]!=n: cuts.append(n)
    return [slice(a,b) for a,b in zip(cuts,cuts[1:])]
def upper_design(fixed):
    # One nonnegative partition (or a subpartition) in each knot generation.
    M=sum(torch.sqrt((fixed[I,J]**2).sum(-1)+1e-48).amax() for I in groups(fixed.shape[0])
          for J in groups(fixed.shape[1]))
    b=finite_geometry_bounds()
    return b["D_base_upper_units"]/b["denominator"]+6*M
def exact_D0(fixed):
    from fractions import Fraction as F
    b=finite_geometry_bounds(); S=b["denominator"]
    cost=0
    for I in groups(fixed.shape[0]):
        for J in groups(fixed.shape[1]):
            # L1 of 3 Cartesian components gives a true bound on Euclidean norm.
            cost+=max(sum(abs(F.from_float(float(z))) for z in row)
                      for row in fixed[I,J].reshape(-1,3))
    D=F(b["D_base_upper_units"],S)+6*cost
    return {**b,"upper_units":-((-D.numerator*S)//D.denominator),
            "coefficient_L1_group_envelope_numerator":str(cost.numerator),
            "coefficient_L1_group_envelope_denominator":str(cost.denominator)}

def primitive_payload():
    knots,_,_,P,d,dd=primitive_data()
    return {"knots":knots,"P":P,"d":d,"dd":dd,"heading":heading_table(),"physical_constants":np.array([A,K])}
def bank_sha(payload):
    import hashlib
    h=hashlib.sha256()
    for key in ("knots","P","d","dd","heading","physical_constants"):
        a=np.asarray(payload[key],dtype="<f8")
        h.update(key.encode("ascii")+b"\0"+str(a.shape).encode("ascii")+b"\0")
        h.update(a.tobytes(order="C"))
    return h.hexdigest()
def restore_primitive(payload):
    global _restored_bank,_saved_heading,A,K
    if bank_sha(primitive_payload())==bank_sha(payload):return
    k=payload["knots"];P,d,dd=[payload[x] for x in ("P","d","dd")]
    constants=payload["physical_constants"]
    if (k.ndim!=1 or k[0]!=0 or k[-1]!=1 or not np.all(np.diff(k)>0) or
        any(x.shape!=(len(k),3,3) for x in (P,d,dd)) or constants.shape!=(2,) or payload["heading"].shape!=(len(k),3) or
        not all(np.all(np.isfinite(x)) for x in payload.values())):
        raise ValueError("Invalid immutable physical primitive")
    A,K=map(float,constants)
    _saved_heading=payload["heading"];heading_table.cache_clear();heading_controls.cache_clear()
    _restored_bank=assemble_bank(k,P,d,dd)
    primitive_data.cache_clear();finite_geometry_bounds.cache_clear()

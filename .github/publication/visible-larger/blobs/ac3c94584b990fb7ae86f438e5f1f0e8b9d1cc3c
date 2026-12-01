"""Full torus of closed spatial Laurent sections, with the actual ten-wave initial metric."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
import hashlib
import numpy as np
import torch
from laurent_reference import baseline, data_at, EPS, RHO, SHORT, RSTAR, N, K
from laurent_section import Angular

PI = np.pi
TAU = 2*PI
DT = torch.float64
TOPIC = Path(__file__).resolve().parents[2]
MARK_Q = np.array([0., PI])
MARK_V = np.array([0., PI])
PROBE_Q = PI*np.arange(4)/2
PROBE_V = MARK_V.copy()


def tt(x):
    return torch.as_tensor(np.ascontiguousarray(x),dtype=DT)


def physical_constants():
    return np.array([EPS,RHO,SHORT,N,RSTAR,K,PI],dtype="<f8")


def constants_sha(c):
    return hashlib.sha256(b"laurent-ten-wave-v1\0"+np.ascontiguousarray(c,dtype="<f8").tobytes()).hexdigest()


def validate_constants(c):
    x = physical_constants()
    if c.shape!=x.shape or c.dtype.str!="<f8" or c.tobytes()!=x.tobytes():
        raise ValueError("Changed original physical constants")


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


def time_basis(t,n):
    return t*np.cos(np.arange(n)*np.arccos(np.clip(2*t-1.,-1.,1.)))


def extra_time(t):
    return t*(1-t)*np.sin(7*np.pi*t)


def cap_width(nm):
    jlast = 5+int(np.ceil(3*min(80,nm)/4))
    return max(3*nm,6+8*jlast)


def degrees(nm):
    return 8*max(1,int(np.ceil((cap_width(nm)-6)/8)))+21


def real_fourier(q,n):
    idx=np.arange(n)
    k=(idx+1)//2
    phase=(idx%2==0)*(idx!=0)*(-np.pi/2)
    w=q[:,None]*k+phase
    return [np.cos(w),-k*np.sin(w),-k*k*np.cos(w)]


def design_to_word(z,width):
    # Each block j>=6 contributes the four tangent fields ez*cos(jv),
    # ez*sin(jv), ex*cos(jv), ex*sin(jv) at the circular origin.
    q=z.shape[0]
    z=torch.nn.functional.pad(z,(0,(-z.shape[1])%4)).reshape(q,-1,4)/4
    az,bz,ax,bx=z.unbind(-1)
    banks=torch.stack((bz,az,-bz,az,ax,-bx,ax,bx),dim=-1).flatten(1)
    return torch.nn.functional.pad(banks,(6+5*8,width-6-5*8-banks.shape[1]))


def cardinal(q):
    sign = np.array([1.,-1.])[None,:]
    return [(1+sign*np.cos(q)[:,None])/2,-sign*np.sin(q)[:,None]/2,
            -sign*np.cos(q)[:,None]/2]


@lru_cache(maxsize=8)
def angular(limit,grid):
    return Angular(limit,np.frombuffer(grid,dtype="<f8"))


class Data:
    def __init__(self,q,v,t,n,m,n0=80):
        q=np.asarray(q,dtype=float);v=np.asarray(v,dtype="<f8");self.t=t
        self.n,self.m,self.n0=n,m,n0
        self.width=cap_width(m)
        self.angular=angular(self.width,v.tobytes())
        self.tables=[([tt(z) for z in fun(q,num)],tt(fun(MARK_Q,num)[0]))
                     for fun,num in [(basis,n),(real_fourier,min(n,n0))]]
        self.cards=[tt(z) for z in cardinal(q)]
        self.C,self.O=([tt(z) for z in x] for x in data_at(q,t))
        self.j0=[tt(z) for z in baseline(q,v,0.)]

    def eval(self,coef,fixed,moment_report=False):
        if self.t == 0.:
            return (self.j0,self.j0,{"mean":0.,"anchor_mean":0.,"anchor_half_minus_mean":0.}) if moment_report else (self.j0,self.j0)
        ang=self.angular; t=self.t
        A=self.tables
        mov=torch.einsum("k,knmi->nmi",tt(time_basis(t,coef.shape[0])),coef).flatten(1)
        ext=fixed[:min(self.n,self.n0),:min(self.m,self.n0)].flatten(1)*extra_time(t)
        def pad(x):
            return torch.nn.functional.pad(x,(0,self.width-x.shape[1]))
        words=[pad(A[0][0][j]@mov)+design_to_word(A[1][0][j]@ext,self.width) for j in range(3)]
        wa=pad(A[0][1]@mov)+design_to_word(A[1][1]@ext,self.width)
        anc=ang.anchor(wa)
        c=self.cards
        def station(x):
            w=words[0]+x*(words[1]+.5*x*words[2])
            card=c[0]+x*(c[1]+.5*x*c[2])
            return ang.coefficients(w,card,anc)
        zero=mov.new_zeros(());one=mov.new_ones(())
        def q1(x):
            return torch.func.jvp(station,(x,),(one,))
        (k,kq),(_,kqq)=torch.func.jvp(q1,(zero,),(one,))
        r = RHO*(ang.r0[None]+ang.evaluate_modes(k,0))
        rq = RHO*ang.evaluate_modes(kq,0)
        rqq= RHO*ang.evaluate_modes(kqq,0)
        rv= RHO*(ang.rv0[None]+ang.evaluate_modes(k,1))
        rqv= RHO*ang.evaluate_modes(kq,1)
        rvv= RHO*(-ang.r0[None]+ang.evaluate_modes(k,2))
        shift=[words[j][:,:3]-c[j]@wa[:,:3] for j in range(3)]
        C=[(base+d)[:,None,:] for base,d in zip(self.C,shift)]
        O,Op,Opp=self.O
        def cv(o,b):
            return torch.einsum("qij,qvj->qvi",o,b)
        result = [C[0]+cv(O,r),C[1]+cv(Op,r)+cv(O,rq),cv(O,rv),
                C[2]+cv(Opp,r)+2*cv(Op,rq)+cv(O,rqq),cv(Op,rv)+cv(O,rqv),cv(O,rvv)],self.j0
        if moment_report:
            def measures(w,b):
                raw=ang.raw(w);a=ang.root(raw,b)
                return ang.moments(ang.adjusted(raw,torch.cat((a,b),dim=-1))-ang.U0[None])
            mg,_=measures(words[0],c[0]@anc[0]); ag,ah=measures(wa,anc[0])
            return (*result,{name:float(torch.linalg.vector_norm(z,dim=-1).max()) for name,z in
                (("mean",mg),("anchor_mean",ag),("anchor_half_minus_mean",ah))})
        return result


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


def upper_design(fixed):
    return fixed.new_tensor(2.801)


def exact_D0(fixed):
    # The selected design reservoir has zero time weight on the initial image.
    den=10**4
    return {"denominator":den,"upper_units":28010,"material_lower_units":6260,
            "base_D_upper_rational":[2801,1000],"four_mark_lower_rational":[626,1000],
            "exact_four_mark_rms_squared":[3929,10000],"initial_ten_wave_g_fixed_before_design":True}

"""Run164 full Cartesian torus, with two periodic point-value constraints."""
from pathlib import Path
from fractions import Fraction
import hashlib
import numpy as np
import torch
from run164_r1277_baseline import baseline

PI = np.pi
TAU = 2 * PI
RHO = 3 / 10
DT = torch.float64
TOPIC = Path(__file__).resolve().parents[2]
MARK_Q = np.array([0., PI])
MARK_V = np.array([PI])
PROBE_Q = PI * np.arange(4) / 2
PROBE_V = np.array([0., PI])


def tt(x):
    return torch.as_tensor(np.ascontiguousarray(x), dtype=DT)


def physical_constants():
    # The binary evaluations of the five constants used by the baseline.
    return np.array([1/100, 3/10, 61/100, 29/25, np.pi], dtype="<f8")


def constants_sha(constants):
    values = np.ascontiguousarray(constants, dtype="<f8")
    prefix = ("r164_physical_constants\0" + str(values.shape) + "\0").encode("ascii")
    return hashlib.sha256(prefix + values.tobytes()).hexdigest()


def validate_constants(saved):
    actual = physical_constants()
    if (saved.dtype.str != "<f8" or saved.shape != actual.shape
            or saved.tobytes(order="C") != actual.tobytes(order="C")):
        raise ValueError("Run164 baseline constants changed from the original parent")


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
def qb(q, n):
    q = np.asarray(q)
    values = basis(q, n)
    sign = np.array([1., -1.])[None, :]
    cards = [(1 + np.cos(q)[:, None] * sign) / 2,
             -np.sin(q)[:, None] * sign / 2,
             -np.cos(q)[:, None] * sign / 2]
    for i, qj in enumerate(MARK_Q):
        rows = np.mod(q, TAU) == qj
        cards[0][rows, :] = 0.
        cards[0][rows, i] = 1.
    at = basis(MARK_Q, n)[0]
    return [tt(y) for y in values], [tt(h @ at) for h in cards]


def vb(v, n):
    v = np.asarray(v)
    at = basis(MARK_V, n)[0]
    cards = [(1 - np.cos(v)[:, None]) / 2,
             np.sin(v)[:, None] / 2, np.cos(v)[:, None] / 2]
    cards[0][np.mod(v, TAU) == PI, 0] = 1.
    return [tt(y) for y in basis(v, n)], [tt(h @ at) for h in cards]


def mats(q, v, n, m):
    return qb(q, n), vb(v, m)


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
class Data:
    def __init__(self,q,v,t,n,m,n0=80):
        self.seed=[tt(a) for a in baseline(q,v,t)]
        self.initial=[tt(a) for a in baseline(q,v,0)]
        self.base=mats(q,v,n0,n0); self.moving=mats(q,v,n,m)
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

def groups(n):
    cuts=[0,8]; j=16
    while j<n:
        cuts.append(j); j*=2
    if cuts[-1]!=n: cuts.append(n)
    return [slice(a,b) for a,b in zip(cuts,cuts[1:])]
def upper_design(fixed):
    maximum = sum(torch.sqrt((fixed[I, J]**2).sum(-1)+1e-48).amax()
                  for I in groups(fixed.shape[0]) for J in groups(fixed.shape[1]))
    return 2.601 + 6 * maximum


def exact_D0(fixed):
    # Evaluated on every frozen XYZ word; all operations here are rational.
    cost = Fraction(0)
    for I in groups(fixed.shape[0]):
        for J in groups(fixed.shape[1]):
            cost += max(sum(abs(Fraction.from_float(float(z))) for z in row)
                        for row in fixed[I, J].reshape(-1, 3))
    den = 2**20
    upper = Fraction(2601,1000) + 6 * cost
    lower = Fraction(73,100)
    return {"denominator": den,
            "upper_units": -((-upper.numerator*den)//upper.denominator),
            "material_lower_units": (lower.numerator*den)//lower.denominator,
            "base_D_upper_rational": [2601,1000],
            "two_mark_lower_rational": [73,100],
            "coefficient_L1_group_envelope_numerator": str(cost.numerator),
            "coefficient_L1_group_envelope_denominator": str(cost.denominator)}

#!/usr/bin/env python3
# NEW UNREGISTERED INPUT; no execution or import has been performed while drafting.
import time
START = time.perf_counter()
import signal
signal.setitimer(signal.ITIMER_REAL, max(0.001, 120.0 - (time.perf_counter() - START)))
import resource
resource.setrlimit(resource.RLIMIT_AS, (1073741824, 1073741824))
import sys
import json
import hashlib
from fractions import Fraction as Q

TAG = "ISP-8542-20261201-unit311-pzero-qopen-chi-zero-nine-original-S12-first"
EXPECTED = {
    "tag": TAG,
    "proof": "f768df8699a7b2970941c095368968fdd27702d1",
    "method": "whole_QQ_z_nine_full_sources_extended_euclid_fixed_S12",
    "source_order": [
        "W12", "Gamma", "PB", "PC", "NB", "NC", "kappaE2", "EB", "EC"
    ],
    "target": "(S0*numerator(Dstar))^12",
    "seconds": 120,
    "address_space_bytes": 1073741824,
    "outer_seconds": 135,
    "no_factorization": True,
    "no_modular_solver": True,
    "keep_all_multiplicities": True
}
given = json.load(sys.stdin)
assert given == EXPECTED, "fixed input mismatch"
ZERO = ()
ONE = (Q(1),)
COUNTS = {"construction_gcd": 0, "construction_division": 0,
          "solver_division": 0, "source_remainder": 0}
CHECKS = []

def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return tuple(p)

def aspoly(p):
    if isinstance(p, (int, Q)):
        return () if not p else (Q(p),)
    return trim(Q(x) for x in p)

def padd(p, q):
    return trim((p[i] if i < len(p) else 0) +
                (q[i] if i < len(q) else 0)
                for i in range(max(len(p), len(q))))

def pneg(p):
    return tuple(-x for x in p)

def psub(p, q):
    return padd(p, pneg(q))

def pscale(p, a):
    a = Q(a)
    return trim(x*a for x in p)

def pmul(p, q):
    if not p or not q:
        return ZERO
    ans = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    ans[i+j] += a*b
    return trim(ans)

def ppow(p, n):
    assert isinstance(n, int) and n >= 0
    ans = ONE
    while n:
        if n & 1:
            ans = pmul(ans, p)
        n //= 2
        if n:
            p = pmul(p, p)
    return ans

def pdiv(p, q, phase="construction_division"):
    assert q, "polynomial division by zero"
    COUNTS[phase] += 1
    a = list(p)
    if len(a) < len(q):
        return ZERO, trim(a)
    out = [Q(0)] * (len(a) - len(q) + 1)
    while a and len(a) >= len(q):
        k = len(a) - len(q)
        c = a[-1] / q[-1]
        out[k] += c
        for j, b in enumerate(q):
            a[k+j] -= c*b
        while a and not a[-1]:
            a.pop()
    return trim(out), trim(a)

def pexact(p, q):
    a, r = pdiv(p, q)
    assert not r, "expected exact polynomial division"
    return a

def pgcd(p, q):
    COUNTS["construction_gcd"] += 1
    while q:
        _, r = pdiv(p, q)
        p, q = q, r
    return pscale(p, 1/p[-1]) if p else ZERO

class RF:
    __slots__ = ("n", "d")
    def __init__(self, n=0, d=None):
        if isinstance(n, RF):
            assert d is None
            self.n, self.d = n.n, n.d
            return
        n, d = aspoly(n), ONE if d is None else aspoly(d)
        assert d, "rational function denominator zero"
        if not n:
            self.n, self.d = ZERO, ONE
            return
        g = pgcd(n, d)
        n, d = pexact(n, g), pexact(d, g)
        scale = 1/d[-1]
        self.n, self.d = pscale(n, scale), pscale(d, scale)
    def __add__(self, other):
        other = RF(other)
        return RF(padd(pmul(self.n, other.d), pmul(other.n, self.d)),
                  pmul(self.d, other.d))
    __radd__ = __add__
    def __neg__(self):
        return RF(pneg(self.n), self.d)
    def __sub__(self, other):
        return self + (-RF(other))
    def __rsub__(self, other):
        return RF(other) + (-self)
    def __mul__(self, other):
        other = RF(other)
        return RF(pmul(self.n, other.n), pmul(self.d, other.d))
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = RF(other)
        assert other.n, "rational function inverse of zero"
        return RF(pmul(self.n, other.d), pmul(self.d, other.n))
    def __rtruediv__(self, other):
        return RF(other) / self
    def __pow__(self, n):
        assert isinstance(n, int)
        if n < 0:
            assert self.n
            return RF(ppow(self.d, -n), ppow(self.n, -n))
        return RF(ppow(self.n, n), ppow(self.d, n))
    def __eq__(self, other):
        other = RF(other)
        return self.n == other.n and self.d == other.d

def checked(name, value):
    value = RF(value)
    assert not value.n, "identity failed: " + name
    CHECKS.append(name)

def pack_poly(p):
    return [[x.numerator, x.denominator] for x in p]

def pack_rf(x):
    x = RF(x)
    return {"numerator": pack_poly(x.n), "denominator": pack_poly(x.d)}

def digest(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode("ascii")
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}

def profile(p):
    return {
        "degree": len(p)-1,
        "nonzero_terms": sum(bool(x) for x in p),
        "max_numerator_bits": max((abs(x.numerator).bit_length() for x in p), default=0),
        "max_denominator_bits": max((x.denominator.bit_length() for x in p), default=0),
        **digest(pack_poly(p))
    }

def emit(phase, **fields):
    print(json.dumps({"tag": TAG, "phase": phase,
                      "elapsed": time.perf_counter()-START, **fields},
                     sort_keys=True, separators=(",", ":")), flush=True)

# All polynomial normalizations above are source construction, not a solver pilot.
# No source-dependent factor selection or root selection occurs.

Z = RF((0, 1))
H = 2*Z**2 - 5*Z + 5
M = 4*Z**2 - 8*Z + 5
T = 6*Z**2 - 15*Z + 10
S = 4*Z**2 - 10*Z + 5
J1 = 5 - 4*Z**2
U = 20*Z**2 - 48*Z + 35
R = (6*Z-5)*(2*Z-1)
KF = 25 - 16*Z - 4*Z**2
APROD = (2*Z-3)*(2*Z-5)
LNUM = 4*Z-5

m, t = M/H, T/H
a = -APROD*LNUM/(4*T*H)
b = M*(2*Z-5)*(2*Z-1)/(4*S*H)
c = M*(2*Z-3)*(6*Z-5)/(4*T*S)
V = M*R/(8*H**2)
L = 2*m-t-1
mathfrakA = t+1-3*m
qstar = APROD*LNUM/(4*T*S)
alpha = Z*(2*Z-3)/S
beta = -H*(2*Z-3)*(2*Z+5)/(S*R)
F = M*KF/(4*H*J1)
B = (M*KF + LNUM*(2*Z-3)**2*(2*Z-5))/(4*H*J1)
C = (M*KF - (2*Z-3)*(2*Z-5)**2)/(4*H*J1)
ell = S**2*APROD/(H*M*J1)
S2 = b+c*t**2
Qpos = 2*V+t**2-2*m*t
Pflat = m**3-3*m*S2/2+(b+c*t**3)/2
J = m*(1-2*b)*(1-2*c)/(2*t*L)+qstar**2
J0 = V*(1-2*b)*(1-2*c)/(2*t*L)+m*qstar**2

checked("weight_sum", a+b+c-1)
checked("m_definition", m-b-c*t)
checked("V_definition", V-m**2+S2/2)
checked("P0_flat", Pflat)
checked("Q2_entire_conic", 2*t**2-5*m*t+5*m**2-5*m+2)
checked("qstar_definition", qstar+c*Qpos/(2*V))
checked("alpha_definition", alpha-c-qstar)
checked("a_qstar_identity", a+(t-1)*qstar)
checked("mathfrakA_image", mathfrakA+4*Z*(Z-1)/H)
checked("L_image", L-LNUM/H)
checked("J_image", J-LNUM**2*J1*U/(16*T**2*S**2))
checked("N2_F_recovery", J0-J*F)

YF = 1-m*F/V
Bbullet = V*t*(1-2*c)/(b*L)
Cbullet = V*(1-2*b)/(c*t*L)
ellbullet = -2*(V+(t-m)*Cbullet)/b
checked("B_full_recovery", B-F-Bbullet*YF)
checked("C_full_recovery", C-F-Cbullet*YF)
checked("ell_full_recovery", ell-ellbullet*YF)
checked("beta_full_recovery", V*beta-(2*F-3*m)*alpha-c*(t-C+m))
chi = -V*beta+c*t/2-m*alpha
checked("chi_raw_flat_image", chi)

HB = B-a-c*ell
HC = C-a*t-b*ell
M2 = 2*F-a*m-b*B-c*C
SA = M2-b*HB-c*HC
dphead = 3*c*(t-m)/2 - 3*c*t*alpha + 3*m*alpha**2
AP = 3*V*M2 + 3*b*(1-2*m)*HB/2 + 3*c*t*(t-2*m)*HC/2
checked("dP_old_unit", 4*V**2*dphead+3*b*c*V*L)
checked("dP_pure_image", dphead+3*M*APROD*LNUM/(8*T*S**2))
Dstar = -AP/dphead
assert Dstar.n, "actual D image identically zero; this fixed input has no alternate path"
kappa = Dstar

# Legal epsilon_new=delta*epsilon_old normalization: delta=1, kappa=Dstar.
# All entries are the SAME original Gram, not a free quadratic model.
w0, r0 = beta, 1+t*beta
n0 = alpha+m*beta
q0 = qstar
q = q0/kappa
h = HB/kappa
j = HC/kappa
s = SA/kappa**2
rzero = RF(0)
rone = RF(1)
G = [
    [rzero,rzero,rzero,rone,t],
    [rzero,rzero,q,w0,r0],
    [rzero,q,s,h,j],
    [rone,w0,h,rzero,ell],
    [t,r0,j,ell,rzero]
]
e = (rone,rzero,rzero,rone,rone)
eps = (rzero,rone,rzero,rzero,rzero)

def vadd(X,Y):
    return tuple(x+y for x,y in zip(X,Y))

def vsub(X,Y):
    return tuple(x-y for x,y in zip(X,Y))

def vscale(a0,X):
    return tuple(a0*x for x in X)

def vmul(X,Y):
    return (X[0]*Y[0],
            X[0]*Y[1]+X[1]*Y[0],
            X[0]*Y[2]+X[1]*Y[1]+X[2]*Y[0],
            X[3]*Y[3], X[4]*Y[4])

def tau(X):
    return a*X[0]+kappa*X[2]+b*X[3]+c*X[4]

def Dapply(X):
    HX = (a*X[0]+kappa*X[2], kappa*X[1], kappa*X[0],
          b*X[3], c*X[4])
    return tuple(sum((G[i][j]*HX[j] for j in range(5)), rzero)
                 for i in range(5))

dvec = Dapply(e)
Factual = tau(dvec)/2
checked("actual_trace_F", Factual-F)
expected_d = (m,n0,M2/kappa,B,C)
for i in range(5):
    checked("actual_d_coordinate_"+str(i),dvec[i]-expected_d[i])

def Pfun(X):
    TX = tau(X)
    X2 = vmul(X,X)
    return tau(vmul(X2,X))/2-3*TX*tau(X2)/2+TX**3

def DPfun(X,Y):
    TX, TY = tau(X),tau(Y)
    X2 = vmul(X,X)
    return 3*tau(vmul(X2,Y))/2 - 3*TY*tau(X2)/2 \
           -3*TX*tau(vmul(X,Y))+3*TX**2*TY

def P2fun(X,Y,W):
    TX, TY = tau(X),tau(Y)
    Y2 = vmul(Y,Y)
    return DPfun(X,W)+3*tau(vmul(X,Y2))/2 \
           -3*TX*tau(Y2)/2-3*TY*tau(vmul(X,Y))+3*TX*TY**2

def Nfun(X):
    TX=tau(X)
    X2=vmul(X,X)
    dminusF=vsub(dvec,vscale(F,e))
    return tau(vmul(dminusF,X2))/2 \
           -TX*tau(vmul(dvec,X))+F*TX**2 \
           +tau(vmul(X,Dapply(X)))/4

def BNfun(X,Y):
    TX,TY=tau(X),tau(Y)
    dminusF=vsub(dvec,vscale(F,e))
    return tau(vmul(dminusF,vmul(X,Y))) \
           -TX*tau(vmul(dvec,Y))-TY*tau(vmul(dvec,X)) \
           +2*F*TX*TY \
           +(tau(vmul(X,Dapply(Y)))+tau(vmul(Y,Dapply(X))))/4

T0,T1,T2,TB,TC=tuple(tuple(row) for row in G)
evec=(tau(vmul(T0,T0)),
      2*tau(vmul(T0,T1)),
      2*tau(vmul(T0,T2))+tau(vmul(T1,T1)),
      tau(vmul(TB,TB)),tau(vmul(TC,TC)))
Evec=vadd(vsub(vsub(evec,vscale(2,Dapply(dvec))),
              vscale(2,vmul(dvec,dvec))),vscale(4*F,dvec))

P0true=Pfun(T0)
P1true=DPfun(T0,T1)
P2true=P2fun(T0,T1,T2)
N0true=Nfun(T0)
N1true=BNfun(T0,T1)
N2true=BNfun(T0,T2)+Nfun(T1)
for name,value in [
    ("actual_P0",P0true),("actual_P1",P1true),("actual_P2",P2true),
    ("actual_N0",N0true),("actual_N1",N1true),("actual_N2",N2true),
    ("actual_E0",Evec[0]),("actual_E1",Evec[1]),
    ("actual_chi_polar",BNfun(T0,eps)/kappa)]:
    checked(name,value)

PB,PC=Pfun(TB),Pfun(TC)
NB,NC=Nfun(TB),Nfun(TC)
kE2,EB,EC=kappa*Evec[2],Evec[3],Evec[4]
AT=alpha**2-c/2
Bbeta=V*beta**2-AT
Gamma=V/2+kappa*Bbeta
Xi=V*dphead/2-AP*Bbeta
checked("Gamma_P2_Xi",dphead*Gamma-Xi)

Aw=-4*(b+c)*V-8*m*F+8*m*(b*B+c*C)-4*(b*B**2+c*C**2) \
   +8*F**2+2*b*c*(ell**2-2*(1+t)*ell)
weighted=kE2+b*EB+c*EC
checked("whole_weighted_mean",weighted-Aw-4*kappa*Bbeta)
K12=16*T*H**3*J1**2
W12=K12*(Aw-2*V)
checked("W12_original_parent",W12-K12*(weighted-4*Gamma))
assert W12.d == ONE, "W12 is not an ordinary polynomial"
assert len(W12.n)-1 == 12 and W12.n[-1] == Q(-73728), "fixed W12 degree/head mismatch"

# These cancellations are exact polynomial identities, not factor selection.
db,dc=B-F,C-F
checked("weighted_first_deviation",
        b*db+c*dc-3*M**2*APROD**2/(16*T*H**2*J1))
checked("weighted_second_deviation",
        b*db**2+c*dc**2 -
        M*APROD**3*(3*M*LNUM*(2*Z-3)+2*H*(6*Z-5))/(64*T*H**3*J1**2))
checked("cross_ell_square",
        b*c*ell**2-S**2*APROD**3*R/(16*T*H**3*J1**2))
checked("cross_ell_linear",
        b*c*(1+t)*ell-M*APROD**2*R*(H+T)/(16*T*H**3*J1))

source_names=EXPECTED["source_order"]
source_values=[W12,Gamma,PB,PC,NB,NC,kE2,EB,EC]
raw=[f.n for f in source_values]
denominators=[f.d for f in source_values]
for name,rf,p,d in zip(source_names,source_values,raw,denominators):
    checked("raw_identity_"+name,RF(p)-RF(d)*rf)
assert len(raw)==9
# Zero sources remain in their original positions; they are never discarded.

S0=H*M*T*S*J1*U*Z*(Z-1)*(2*Z-1)*(2*Z-3)*(2*Z-5)*(4*Z-5)*(6*Z-5)
assert S0.d == ONE
support=pmul(S0.n,Dstar.n)
assert support
target=ppow(support,12)
# S0 consists only of the displayed old paid factors. Dstar.n is paid from
# actual P2 and the original unit kappa*delta^2, never from a root choice.
# This is only a denominator validation cover; NEVER multiply the raw rows by it.
# In particular raw[0] remains the exact degree-12 W12, with denominator ONE.
denominator_cover=ppow(S0.n,6)
support_quotients=[]
for name,d in zip(source_names,denominators):
    qden,rden=pdiv(denominator_cover,d,"source_remainder")
    assert not rden, "denominator support mismatch: "+name
    support_quotients.append(qden)

emit("ALL_NINE_FULL_ORIGINAL_SOURCES",
     checks=len(CHECKS),source_profiles=[profile(p) for p in raw],
     denominator_profiles=[profile(p) for p in denominators],
     W12_degree=12,target_power=12,support_profile=profile(support),
     counters=dict(COUNTS))

def xgcd(p,q):
    old_r,new_r=p,q
    old_s,new_s=ONE,ZERO
    old_t,new_t=ZERO,ONE
    while new_r:
        quotient,remainder=pdiv(old_r,new_r,"solver_division")
        old_r,new_r=new_r,remainder
        old_s,new_s=new_s,psub(old_s,pmul(quotient,new_s))
        old_t,new_t=new_t,psub(old_t,pmul(quotient,new_t))
    if not old_r:
        return ZERO,ZERO,ZERO
    scale=1/old_r[-1]
    return pscale(old_r,scale),pscale(old_s,scale),pscale(old_t,scale)

# Fixed full traversal, including every zero source and every source after gcd=1.
gcd_value=ZERO
gcd_labels=[ZERO for _ in raw]
for i,p in enumerate(raw):
    new_g,u,v=xgcd(gcd_value,p)
    gcd_labels=[pmul(u,x) for x in gcd_labels]
    gcd_labels[i]=padd(gcd_labels[i],v)
    gcd_value=new_g
assert gcd_value, "the fixed nonzero W12 must remain present"
gcd_sum=ZERO
for lab,p in zip(gcd_labels,raw):
    gcd_sum=padd(gcd_sum,pmul(lab,p))
assert gcd_sum==gcd_value, "full nine-source gcd identity failed"
source_quotients=[]
for p in raw:
    qrem,rrem=pdiv(p,gcd_value,"source_remainder")
    assert not rrem, "gcd does not divide an original source"
    source_quotients.append(qrem)

target_quotient,target_remainder=pdiv(target,gcd_value,"source_remainder")
certificate={
    "tag":TAG,
    "source_order":source_names,
    "all_actual_profile":{
        name:pack_rf(value) for name,value in [
            ("a",a),("b",b),("c",c),("m",m),("t",t),("V",V),("L",L),
            ("J",J),("F",F),("B",B),("C",C),("ell",ell),
            ("alpha",alpha),("beta",beta),("qstar",qstar),
            ("dP",dphead),("AP",AP),("Dstar",Dstar),
            ("HB",HB),("HC",HC),("M2",M2),("SA",SA),
            ("Gamma",Gamma),("Xi",Xi),("Aw",Aw),("K12",K12)
        ]
    },
    "source_numerators":[pack_poly(p) for p in raw],
    "source_denominators":[pack_poly(p) for p in denominators],
    "S0":pack_poly(S0.n),
    "support":pack_poly(support),
    "denominator_cover":pack_poly(denominator_cover),
    "denominator_quotients":[pack_poly(p) for p in support_quotients],
    "target":pack_poly(target),
    "gcd":pack_poly(gcd_value),
    "gcd_labels":[pack_poly(p) for p in gcd_labels],
    "source_quotients":[pack_poly(p) for p in source_quotients],
    "target_quotient":pack_poly(target_quotient),
    "target_remainder":pack_poly(target_remainder),
    "checked_identity_names":CHECKS
}

if target_remainder:
    emit("FIXED_TARGET_NOT_MEMBER",
         fixed_target_returned=False,gcd_profile=profile(gcd_value),
         target_remainder_profile=profile(target_remainder),
         certificate=digest(certificate),counters=dict(COUNTS),
         rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    sys.exit(0)

target_labels=[pmul(target_quotient,x) for x in gcd_labels]
literal_target=ZERO
for lab,p in zip(target_labels,raw):
    literal_target=padd(literal_target,pmul(lab,p))
assert literal_target==target, "fixed S^12 ordinary identity failed"

# Return the redundant W12 row to its SAME actual Gamma/three-mean parents.
# Every denominator of these rational multipliers is an old S0 factor;
# the original-variable pullback retains b and c and all finite errors.
primitive_values=source_values[1:]
primitive_names=source_names[1:]
primitive_labels=[
    RF(lab)*RF(den) for lab,den in zip(target_labels[1:],denominators[1:])
]
wlabel=RF(target_labels[0])*RF(denominators[0])
primitive_labels[0]=primitive_labels[0]-4*wlabel*K12
primitive_labels[5]=primitive_labels[5]+wlabel*K12
primitive_labels[6]=primitive_labels[6]+wlabel*K12*b
primitive_labels[7]=primitive_labels[7]+wlabel*K12*c
primitive_sum=RF(0)
for lab,value in zip(primitive_labels,primitive_values):
    primitive_sum=primitive_sum+lab*value
checked("eight_original_parent_identity",primitive_sum-RF(target))
parent_denominator_quotients=[]
for name,lab in zip(primitive_names,primitive_labels):
    qden,rden=pdiv(denominator_cover,lab.d,"source_remainder")
    assert not rden, "original-parent multiplier uses unpaid support: "+name
    parent_denominator_quotients.append(qden)

certificate["target_labels"]=[pack_poly(p) for p in target_labels]
certificate["primitive_parent_order"]=primitive_names
certificate["primitive_parent_labels"]=[pack_rf(x) for x in primitive_labels]
certificate["parent_denominator_quotients"]=[pack_poly(p) for p in parent_denominator_quotients]
certificate["checked_identity_names"]=CHECKS
emit("FIXED_S12_AND_EIGHT_PROFILE_PARENTS_RETURNED",
     fixed_target_returned=True,
     profile_parent_returned=True,
     gcd_profile=profile(gcd_value),
     target_profile=profile(target),
     target_label_profiles=[profile(p) for p in target_labels],
     certificate=digest(certificate),
     checks=len(CHECKS),counters=dict(COUNTS),
     rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)

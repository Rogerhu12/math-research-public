#!/usr/bin/env python3
# ONE UNREGISTERED FIRST: unit211 whole-Phi0/HB, seven original sources.
# Static text only until root registers this exact source/input.
# Fixed target: a2 * S0**18 * S1**36. No factorization or root selection.
import time
START = time.monotonic()
import signal
import resource
import sys
signal.signal(signal.SIGALRM, signal.SIG_DFL)
signal.setitimer(signal.ITIMER_REAL, max(0.001, 120.0 - (time.monotonic() - START)))
resource.setrlimit(resource.RLIMIT_AS, (1073741824, 1073741824))
import hashlib
import json

def _bounded_exception_hook(exc_type, exc_value, tb):
    # No exception repr/argument may persist a computed polynomial payload.
    frames=[]
    while tb is not None:
        frames.append({"function":tb.tb_frame.f_code.co_name,"line":tb.tb_lineno})
        tb=tb.tb_next
    out={"kind":"ERROR","elapsed":time.monotonic()-START,
         "exception_type":exc_type.__name__,"last_frames":frames[-12:],
         "no_terminal_identity_claimed":True}
    print(json.dumps(out,sort_keys=True,separators=(",",":")),file=sys.stderr,flush=True)
sys.excepthook=_bounded_exception_hook
from flint import fmpq, fmpq_mpoly_ctx, fmpq_mat

CTX = fmpq_mpoly_ctx.get(("alpha", "t", "beta", "M", "theta"), "lex")
AA, TT, BB, MM, TH = CTX.gens()
PZERO = CTX.constant(0)
PONE = CTX.constant(1)
PHI = AA**2 + AA + 1
PHI_EDGES = []
R_NODES = []
CHECKS = []
RAW_IDENTITIES = []
META_VERSION = "unit211-whole-phi-zero-seven-original-p18-beta2-first-v1"

def emit(kind, **data):
    obj = {"kind": kind, "elapsed": time.monotonic() - START, **data}
    out = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    if len(out.encode("utf-8")) > 14000:
        raise RuntimeError("bounded metadata record exceeded")
    print(out, flush=True)

def poly_profile(p):
    deg = [-1] * 5
    count = 0
    hh = hashlib.sha256()
    for ex, cc in p.terms():
        ee = tuple(int(v) for v in ex)
        count += 1
        for i in range(5):
            if ee[i] > deg[i]:
                deg[i] = ee[i]
        hh.update(json.dumps([ee, str(cc)], separators=(",", ":")).encode("ascii"))
        hh.update(b"\n")
    return {"terms": count, "degrees": deg, "sha256": hh.hexdigest()}

def pack_poly(p):
    return tuple((tuple(int(x) for x in ex), str(c)) for ex, c in p.terms())

def const_poly(q):
    return CTX.constant(fmpq(q))

def alpha_div(p):
    # Exact division by monic alpha**2+alpha+1; no field embedding.
    groups = {}
    for ex, c in p.terms():
        a = int(ex[0])
        ee = (0, int(ex[1]), int(ex[2]), int(ex[3]), int(ex[4]))
        groups.setdefault(a, {})[ee] = c
    if not groups:
        return PZERO, PZERO
    arr = [CTX.from_dict(groups.get(i, {})) for i in range(max(groups) + 1)]
    quot = PZERO
    for i in range(len(arr) - 1, 1, -1):
        ci = arr[i]
        if not ci.is_zero():
            quot = quot + ci * AA**(i - 2)
            arr[i - 1] = arr[i - 1] - ci
            arr[i - 2] = arr[i - 2] - ci
    rem = arr[0]
    if len(arr) > 1:
        rem = rem + AA * arr[1]
    if p != PHI * quot + rem:
        raise AssertionError("literal Phi division")
    return quot, rem

def pred(p, why="arithmetic"):
    q, r = alpha_div(p)
    if not q.is_zero():
        PHI_EDGES.append((why, p, q, r))
    return r

def pure_check(p, variables):
    allowed = set(variables)
    for ex, c in p.terms():
        for i in range(5):
            if i not in allowed and int(ex[i]):
                raise AssertionError("unexpected variable")
    return p

E_RAW = -AA * (TT + 2)**2
DEL_RAW = fmpq(3, 4) * TT**2 - 3 + 3 * AA * (TT + 2)**2
JSH_RAW = TT**2 + AA * (TT + 2)**2 + 3 * AA - 1
ATOMS = (TT, TT + 2, DEL_RAW, JSH_RAW, BB, BB - 1, BB - 2)
ZEXP = (0, 0, 0, 0, 0, 0, 0)
DEN_CACHE = {ZEXP: PONE}

def den_poly(exps):
    exps = tuple(exps)
    if exps not in DEN_CACHE:
        p = PONE
        for atom, power in zip(ATOMS, exps):
            if power:
                p = p * atom**power
        DEN_CACHE[exps] = p
    return DEN_CACHE[exps]

class R:
    # Rational expression with only the seven registered support atoms.
    __slots__ = ("n", "d", "id")
    def __init__(self, numerator=0, denominator=ZEXP, origin=None):
        if isinstance(numerator, R):
            self.n, self.d, self.id = numerator.n, numerator.d, numerator.id
            return
        raw = numerator if hasattr(numerator, "terms") else const_poly(numerator)
        den = tuple(int(v) for v in denominator)
        if len(den) != 7 or any(v < 0 for v in den):
            raise AssertionError("unregistered denominator")
        qp, nn = alpha_div(raw)
        self.n, self.d = nn, (ZEXP if nn.is_zero() else den)
        self.id = len(R_NODES)
        R_NODES.append((origin, raw, qp, nn, den, self.d))
    def __add__(self, other):
        o = asr(other)
        de = tuple(max(x, y) for x, y in zip(self.d, o.d))
        a = den_poly(tuple(x-y for x,y in zip(de, self.d)))
        b = den_poly(tuple(x-y for x,y in zip(de, o.d)))
        return R(self.n*a + o.n*b, de, ("add", self.id, o.id))
    __radd__ = __add__
    def __neg__(self):
        return R(-self.n, self.d, ("neg", self.id))
    def __sub__(self, other):
        return self + (-asr(other))
    def __rsub__(self, other):
        return asr(other) + (-self)
    def __mul__(self, other):
        o = asr(other)
        de = tuple(x+y for x,y in zip(self.d, o.d))
        return R(self.n*o.n, de, ("mul", self.id, o.id))
    __rmul__ = __mul__
    def __truediv__(self, other):
        if isinstance(other, R) or hasattr(other, "terms"):
            raise TypeError("only registered explicit unit inverses are allowed")
        q = fmpq(other)
        if not q:
            raise ZeroDivisionError
        return R(self.n / q, self.d, ("scalar", self.id, str(q)))
    def __pow__(self, power):
        if not isinstance(power, int) or power < 0:
            raise TypeError("only nonnegative registered powers")
        y = ONE
        x = self
        while power:
            if power & 1:
                y = y*x
            power >>= 1
            if power:
                x = x*x
        return y

def asr(x):
    return x if isinstance(x, R) else R(x)

ZERO = R(0)
ONE = R(1)

def inv_atom(index, power=1):
    ee = [0]*7
    ee[index] = power
    return R(1, tuple(ee), ("old-support-inverse", index, power))

def verify_r(name, left, right):
    l, r = asr(left), asr(right)
    de = tuple(max(x, y) for x, y in zip(l.d, r.d))
    p = (l.n*den_poly(tuple(x-y for x,y in zip(de,l.d))) -
         r.n*den_poly(tuple(x-y for x,y in zip(de,r.d))))
    qq, rr = alpha_div(p)
    if not rr.is_zero():
        raise AssertionError(name)
    RAW_IDENTITIES.append((name, p, qq, de))
    CHECKS.append(name)

def rv(x):
    return [asr(v) for v in x]

def vadd(a,b):
    return [x+y for x,y in zip(a,b)]

def vsub(a,b):
    return [x-y for x,y in zip(a,b)]

def vscale(c,a):
    c = asr(c)
    return [c*x for x in a]

def madd(a,b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]

def msub(a,b):
    return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]

def mscale(c,a):
    c = asr(c)
    return [[c*x for x in row] for row in a]

def transpose(a):
    return [list(row) for row in zip(*a)]

def matmul(a,b):
    bt = transpose(b)
    return [[sum((x*y for x,y in zip(row,col)), ZERO) for col in bt] for row in a]

def matvec(a,v):
    return [sum((x*y for x,y in zip(row,v)), ZERO) for row in a]

def outer(a,b):
    return [[x*y for y in b] for x in a]

def diag(values):
    return [[asr(values[i]) if i==j else ZERO for j in range(len(values))] for i in range(len(values))]

def verify_v(name,a,b):
    if len(a)!=len(b):
        raise AssertionError("vector dimension")
    for i,(x,y) in enumerate(zip(a,b)):
        verify_r(name+":"+str(i),x,y)

def verify_m(name,a,b):
    if len(a)!=len(b):
        raise AssertionError("matrix dimension")
    for i,(x,y) in enumerate(zip(a,b)):
        verify_v(name+":"+str(i),x,y)

emit("START", version=META_VERSION, goal="a2*S0^18*S1^36", max_seconds=120,
     max_address_space=1073741824, phase="whole QQ[alpha]/(alpha^2+alpha+1)")

# ---------- All seven sources and their original ordinary labels ----------
alpha, h, beta, M, theta = R(AA), R(TT), R(BB), R(MM), R(TH)
k = ONE
e = R(E_RAW)
Delta = R(DEL_RAW)
Jsh = R(JSH_RAW)
ih = inv_atom(0)
ie = (alpha+1) * inv_atom(1, 2)
iDelta = inv_atom(2)
iJsh = inv_atom(3)
b = inv_atom(4)
n = 1-b
Rb = 1-2*b
jj = 1+2*b
dc = n*Rb
in_ = beta*inv_atom(5)
iRb = beta*inv_atom(6)
idc = beta**2*inv_atom(5)*inv_atom(6)
s = beta-2
is_ = inv_atom(6)
T3 = 3*(2*alpha+1)*ie
F3 = 2+T3
G3 = h*T3/2
Qsh = h**2/2 + e + 1+3*alpha
H3 = h**2*T3/4-3*Qsh
J3 = h**3*T3/8 + 27*h*(e-1-alpha)/2
iT3 = -e*(2*alpha+1)/9
iG3 = 2*ih*iT3
AF = F3+H3*iDelta
BF = G3+J3*iDelta
aM = jj-b*AF
Kc = Delta*F3*H3+G3*J3-Delta*G3**2-H3**2
Krat = Kc*iDelta**2
Acom = Rb*Delta**2+b**2*Kc
q = s**2+2*s+Krat
U = 3*Jsh*iDelta
iU = Delta*iJsh/3
Cshape = 4-F3-H3*iDelta
Vshape = 2*U-Cshape
Lshape = Krat+(U-2)*Vshape
Alin = U+Cshape-2
Dlin = U*Cshape-Krat
nu = Alin*s+Dlin
vM = h*M*iDelta
theta_star = -s*(s+U)*b*iU
eth = theta-theta_star
DH = 9*(h**2-4)/4
HB = (M**2-DH)/9
EH = 9*h**2*(h**2-4)*iDelta**2/4
T1 = 2*(Lshape**2+EH*Alin*(Dlin-Alin))
T0 = Krat*Lshape**2+EH*(Dlin**2-Alin**2*Krat)
FHB = T1*s+T0
LM = nu*vM+s*Lshape
KM = b*theta*aM*h*M-Rb*(Rb+theta)*Delta-b*(Rb+2*b*theta)*Vshape*Delta
Ktheta = b*aM*h*M-Rb*Delta-2*b**2*Vshape*Delta

verify_r("ie-old-phase",e*ie,1)
verify_r("iT3-old-phase",T3*iT3,1)
verify_r("iG3-old-phase",G3*iG3,1)
verify_r("dc-inverse",dc*idc,1)
verify_r("shape-J-Q",2*Delta+3*Qsh,3*Jsh)
verify_r("shape-V",Vshape,F3-H3*iDelta+h**2*T3*iDelta/2)
verify_r("q-Acom",q,Acom*beta**2*iDelta**2)
verify_r("nu-product",nu+q,(s+U)*(s+Cshape))
verify_r("aM-paid-image",s+Cshape,beta*aM)
verify_r("theta-paid-image",s+U,-beta*U*theta_star*is_)
verify_r("theta-difference",KM-(b*theta_star*aM*h*M-Rb*(Rb+theta_star)*Delta-b*(Rb+2*b*theta_star)*Vshape*Delta),eth*Ktheta)
verify_r("LM-return",LM,q*(s-vM)-beta**3*U*is_*iDelta*(KM-eth*Ktheta))
verify_r("HB-linear-return",FHB,(Lshape**2-EH*Alin**2)*q-(s*Lshape-vM*nu)*LM-9*h**2*nu**2*iDelta**2*HB)

ee, yy, ww = rv((1,0,0)), rv((0,1,0)), rv((0,0,1))
Y2 = rv((Rb,b*F3,b*G3*iDelta))
YW = rv((0,b*G3,b*H3*iDelta))
W2 = rv((Rb*Delta,b*H3,b*J3*iDelta))
BASIS_PRODUCTS = ((ee,yy,ww),(yy,Y2,YW),(ww,YW,W2))
MY = transpose([yy,Y2,YW])
MW = transpose([ww,YW,W2])
G = diag((n,dc,dc*Delta))
Gi = diag((in_,idc,idc*iDelta))

def m3(a,v):
    out = rv((0,0,0))
    for i in range(3):
        for j in range(3):
            out = vadd(out,vscale(a[i]*v[j],BASIS_PRODUCTS[i][j]))
    return out

def mu3(cm):
    out = rv((0,0,0))
    for i in range(3):
        for j in range(3):
            out = vadd(out,vscale(cm[i][j],BASIS_PRODUCTS[i][j]))
    return out

def mx(v):
    return madd(madd(mscale(v[0],diag((1,1,1))),mscale(v[1],MY)),mscale(v[2],MW))

def linear_combination(terms):
    out = rv((0,0,0))
    for cc,vv in terms:
        out = vadd(out,vscale(cc,vv))
    return out

def hn_raw(th,marked):
    an = b*(Rb+jj*th)/4
    cn = -b*Rb*T3/4
    dn = 9*b*Rb*(alpha+2)/4
    bn = b*jj*th*marked/2
    return [[2*an,2*an,bn],
            [2*an,2*(an+cn),bn+h*cn],
            [bn,bn+h*cn,2*dn-2*marked**2*an+2*marked*bn+h**2*cn/2]]

def hn_h(th,vt):
    an = b*(Rb+jj*th)/4
    cn = -b*Rb*T3/4
    dn = 9*b*Rb*(alpha+2)/4
    bn = b*jj*vt/2
    return [[2*an,2*an,bn],
            [2*an,2*(an+cn),bn+h*cn],
            [bn,bn+h*cn,2*dn+b*(-Rb+jj*th)*DH/2+h**2*cn/2]]

def t_vector(th,vt):
    return rv(((n+(1+b)*th)*in_/2,b*th*idc,b*vt*idc*iDelta))

def make_a(hn,tv):
    return madd(msub(mscale(2,matmul(Gi,hn)),mscale(2,mx(tv))),
                mscale(2,madd(outer(ee,matvec(G,tv)),outer(tv,matvec(G,ee)))))

gstar = rv((in_,-in_,0))
Grow = matvec(G,gstar)

def full_d(ac):
    return [list(ac[i])+[b*gstar[i]] for i in range(3)]+[list(Grow)+[ZERO]]

def full_dh(th,vt):
    return full_d(make_a(hn_h(th,vt),t_vector(th,vt)))

HNraw = hn_raw(theta,M)
t_raw = t_vector(theta,theta*M)
Euler = mu3(Gi)
Lraw = vsub(mu3(matmul(matmul(Gi,HNraw),Gi)),m3(vsub(Euler,vscale(2,ee)),t_raw))
ell = rv((-H3*iRb*iDelta*iG3,beta*iG3,0))
ellL = sum((x*y for x,y in zip(ell,Lraw)),ZERO)
verify_r("KM-original-three-N",KM,dc**2*Delta*h*ellL+2*theta*Acom*iT3*iDelta)

N0 = linear_combination((
    (-Rb**2/2,ee),
    (b*Rb**2-b*n*Rb*AF/2,yy),
    (-b*n*Rb*BF*iDelta/2,ww),
    (b*Rb*(1-T3)/2,Y2),
    (-b*Rb*h*T3*iDelta/2,YW),
    (b*Rb*(9*(alpha+2)-DH-h**2*T3/4)*iDelta**2/2,W2)))
Ntheta = linear_combination((
    (-Rb**2*jj/2,ee),
    (-b*Rb*(1+b)*AF/2,yy),
    (-b*Rb*(1+b)*BF*iDelta/2,ww),
    (b*(jj-2*b*AF)/2,Y2),
    (-b**2*BF*iDelta,YW),
    (b*jj*DH*iDelta**2/2,W2)))
Nv = linear_combination(((b*aM*iDelta,YW),(-b**2*BF*iDelta**2,W2)))
fee_hb = 9*b*(-Rb+jj*theta)*iDelta**2/2
verify_v("three-N-six-products",vscale(dc**2,Lraw),
         vadd(vadd(N0,vscale(theta,Ntheta)),
              vadd(vscale(theta*M,Nv),vscale(fee_hb*HB,W2))))
Nbeta = vsub(vscale(nu,vadd(N0,vscale(theta_star,Ntheta))),
             vscale(theta_star*Delta*s*Lshape*ih,Nv))
Nbeta_return = vsub(
    vsub(vsub(vscale(nu*dc**2,Lraw),vscale(theta*Delta*ih*LM,Nv)),
         vscale(fee_hb*nu*HB,W2)),
    vscale(eth,vsub(vscale(nu,Ntheta),vscale(Delta*s*Lshape*ih,Nv))))
verify_v("Nbeta-full-return",Nbeta,Nbeta_return)
verify_r("N-third-coordinate-return",Lraw[1]-b*H3*iRb*iDelta*Lraw[0],b*G3*ellL)

ANraw = make_a(HNraw,t_raw)
Draw = full_d(ANraw)
ONE4 = rv((1,0,0,1))
Graw = diag((n,dc,dc*Delta,b))
Ginv4 = diag((in_,idc,idc*iDelta,beta))
draw = matvec(Draw,ONE4)
Fraw = (1+theta)/2
Dbase = full_dh(ZERO,ZERO)
Dtheta = msub(full_dh(ONE,ZERO),Dbase)
Dv = msub(full_dh(ZERO,ONE),Dbase)
Vtilde = -theta_star*Delta*s*Lshape*ih
Dtilde = madd(mscale(nu,full_dh(theta_star,ZERO)),mscale(Vtilde,Dv))
dtilde = matvec(Dtilde,ONE4)
Ftilde = nu*(1+theta_star)/2

def m4(a,v):
    return m3(a[:3],v[:3])+[a[3]*v[3]]

def mu4(cm):
    return mu3([row[:3] for row in cm[:3]])+[cm[3][3]]

def mean_vector(dd,dv,fv):
    return vadd(vsub(vsub(mu4(matmul(matmul(dd,dd),Ginv4)),
                         vscale(2,matvec(dd,dv))),vscale(2,m4(dv,dv))),
                vscale(4*fv,dv))

Qraw = mean_vector(Draw,draw,Fraw)
Qtilde = mean_vector(Dtilde,dtilde,Ftilde)
verify_r("old-B-mean-identically-zero",Qraw[3],0)
verify_r("new-B-mean-identically-zero",Qtilde[3],0)
verify_r("old-F-full-trace",(n*draw[0]+b*draw[3])/2,Fraw)
verify_r("new-F-full-trace",(n*dtilde[0]+b*dtilde[3])/2,Ftilde)

EWW = [[ZERO,ZERO,ZERO],[ZERO,ZERO,ZERO],[ZERO,ZERO,ONE]]
CDrest = mscale(9*b*(-Rb+jj*theta),matmul(Gi,EWW))
CD4 = [row+[ZERO] for row in CDrest]+[rv((0,0,0,0))]
EDcoef = [
    mscale(nu,CD4),
    mscale(theta*Delta*ih,Dv),
    msub(mscale(nu,Dtheta),mscale(Delta*s*Lshape*ih,Dv))]
fee_values = [HB,LM,eth]
ED = msub(mscale(nu,Draw),Dtilde)
EDfrom = madd(madd(mscale(HB,EDcoef[0]),mscale(LM,EDcoef[1])),mscale(eth,EDcoef[2]))
verify_m("all-D-differences",ED,EDfrom)
edcoef = [matvec(cc,ONE4) for cc in EDcoef]
efcoef = [ZERO,ZERO,nu/2]
nudraw = vscale(nu,draw)
nuDraw = mscale(nu,Draw)
mean_fee = []
for cc,cd,cf in zip(EDcoef,edcoef,efcoef):
    v1 = mu4(matmul(madd(matmul(cc,nuDraw),matmul(Dtilde,cc)),Ginv4))
    v2 = vscale(-2,vadd(matvec(cc,nudraw),matvec(Dtilde,cd)))
    v3 = vscale(-2,vadd(m4(cd,nudraw),m4(dtilde,cd)))
    v4 = vscale(4,vadd(vscale(cf,nudraw),vscale(Ftilde,cd)))
    mean_fee.append(vadd(vadd(v1,v2),vadd(v3,v4)))
expected_mean_diff = rv((0,0,0,0))
for cc,ff in zip(mean_fee,fee_values):
    expected_mean_diff = vadd(expected_mean_diff,vscale(ff,cc))
verify_v("all-three-mean-quadratic-differences",
         vsub(vscale(nu**2,Qraw),Qtilde),expected_mean_diff)

# Literal polynomial regular-trace source, before Phi division.
ft = 2*E_RAW+3*(2*AA+1)
gt = TT*(ft-2*E_RAW)/2
ht = TT**2*(ft-2*E_RAW)/4-3*E_RAW*(TT**2/2+E_RAW+1+3*AA)
jt = TT**3*(ft-2*E_RAW)/8+27*TT*E_RAW*(E_RAW-1-AA)/2
At = ft**2*DEL_RAW**2+(6*gt**2-4*ft*ht)*DEL_RAW+4*ht**2-3*gt*jt
Bt = (4*gt**2-3*ft*ht)*DEL_RAW**2+(6*ht**2-4*gt*jt)*DEL_RAW+jt**2
Ct = 2*ft*gt*DEL_RAW**2+(5*gt*ht-ft*jt)*DEL_RAW+2*ht*jt
P0_RAW = 4*At*Bt-Ct**2
QP0, LPOS = alpha_div(P0_RAW)
P0 = R(P0_RAW,origin=("old-351-unsquared-regular-trace",))
verify_r("literal-P0-tilde-definition",P0,e**4*(4*(F3**2*Delta**2+(6*G3**2-4*F3*H3)*Delta+4*H3**2-3*G3*J3)*
    ((4*G3**2-3*F3*H3)*Delta**2+(6*H3**2-4*G3*J3)*Delta+J3**2)-
    (2*F3*G3*Delta**2+(5*G3*H3-F3*J3)*Delta+2*H3*J3)**2))

OLD_NAMES = ("L_e","L_Y","L_W","H_B","q_Acom","epsilon_theta",
             "Q_e","Q_Y","Q_W","P0_unsquared")
OLD = list(Lraw)+[HB,q,eth]+Qraw[:3]+[P0]
if len(OLD)!=10:
    raise AssertionError("all original labels")
def czero():
    return [ZERO for _ in OLD]
def cbasis(i):
    z = czero()
    z[i] = ONE
    return z
def cadd(a,v):
    return [x+y for x,y in zip(a,v)]
def cscale(c,a):
    return [c*x for x in a]
def csub(a,v):
    return cadd(a,cscale(-1,v))

LMcert = czero()
for i in range(3):
    LMcert[i] = -beta**3*U*dc**2*h*is_*ell[i]
LMcert[4] = s-vM-2*beta*U*theta*is_*iT3
LMcert[5] = beta**3*U*is_*iDelta*Ktheta
verify_r("LM-ten-original-labels",LM,sum((cc*ff for cc,ff in zip(LMcert,OLD)),ZERO))

SEEDS = [FHB,Nbeta[0],Nbeta[2],Qtilde[0],Qtilde[1],Qtilde[2],P0]
CERTS = []
cc = cscale(-(s*Lshape-vM*nu),LMcert)
cc[4] = cc[4]+Lshape**2-EH*Alin**2
cc[3] = cc[3]-9*h**2*nu**2*iDelta**2
CERTS.append(cc)
for i in (0,2):
    cc = cscale(-theta*Delta*ih*Nv[i],LMcert)
    cc[i] = cc[i]+nu*dc**2
    cc[3] = cc[3]-fee_hb*nu*W2[i]
    cc[5] = cc[5]-(nu*Ntheta[i]-Delta*s*Lshape*ih*Nv[i])
    CERTS.append(cc)
for i in range(3):
    cc = cscale(-mean_fee[1][i],LMcert)
    cc[3] = cc[3]-mean_fee[0][i]
    cc[5] = cc[5]-mean_fee[2][i]
    cc[6+i] = cc[6+i]+nu**2
    CERTS.append(cc)
CERTS.append(cbasis(9))

SOURCE_POLYS = []
SOURCE_CERTIFICATES = []
def ordinary_source_certificate(index,seed,cert):
    # Fi = den(seed)*seed, with every Phi correction lifted literally.
    di = den_poly(seed.d)
    fi = seed.n
    cc = [R(di)*v for v in cert]
    common = ZEXP
    for ci,oi in zip(cc,OLD):
        de = tuple(x+y for x,y in zip(ci.d,oi.d))
        common = tuple(max(x,y) for x,y in zip(common,de))
    common_poly = den_poly(common)
    raw = fi*common_poly
    for ci,oi in zip(cc,OLD):
        de = tuple(x+y for x,y in zip(ci.d,oi.d))
        raw = raw-ci.n*oi.n*den_poly(tuple(x-y for x,y in zip(common,de)))
    qp,rr = alpha_div(raw)
    if not rr.is_zero():
        raise AssertionError("seven original certificate "+str(index))
    SOURCE_CERTIFICATES.append((cc,qp,common,di))
    pure_check(fi,(0,1,2))
    SOURCE_POLYS.append(fi)

for i,(seed,cert) in enumerate(zip(SEEDS,CERTS)):
    verify_r("seven-rational-source-"+str(i),seed,
             sum((cc*ff for cc,ff in zip(cert,OLD)),ZERO))
    ordinary_source_certificate(i,seed,cert)
if len(SOURCE_POLYS)!=7 or len(SOURCE_CERTIFICATES)!=7:
    raise AssertionError("complete seven sources before finite algebra")
emit("ALL_SEVEN_ORIGINAL_SOURCES", labels=list(OLD_NAMES), source_count=7,
     original_label_count=10, profiles=[poly_profile(p) for p in SOURCE_POLYS],
     rational_nodes=len(R_NODES), checked_identities=len(CHECKS),
     phi_edges=len(PHI_EDGES), source_support_exponents=[list(r.d) for r in SEEDS])

# ---------- Literal p18, supports and whole quadratic-field arithmetic ----------
P18_LITERAL = fmpq(16,3**9)*AA*LPOS + PHI*TT**18
QP18, P18 = alpha_div(P18_LITERAL)
pure_check(P18,(0,1))
def coefficient_var(p,index,power):
    return CTX.from_dict({tuple(0 if i==index else int(v) for i,v in enumerate(ex)):c
                          for ex,c in p.terms() if int(ex[index])==power})
if P18_LITERAL.degrees()[1]!=18 or coefficient_var(P18_LITERAL,1,18)!=PONE:
    raise AssertionError("literal monic degree18 before Phi quotient")
if P18.degrees()[1]!=18 or coefficient_var(P18,1,18)!=PONE:
    raise AssertionError("whole quadratic field degree18")
P18_PHI, rem = alpha_div(P18-fmpq(16,3**9)*AA*SOURCE_POLYS[6])
if not rem.is_zero():
    raise AssertionError("p18-original-P0-forward")
cpos = fmpq(3**9,16)
back_raw = P0_RAW+cpos*(AA+1)*P18_LITERAL-PHI*(QP0+LPOS+cpos*(AA+1)*TT**18)
if not back_raw.is_zero():
    raise AssertionError("p18-original-P0-reverse")

A2_RAW = E_RAW**2*DEL_RAW**2
NK_RAW = DEL_RAW*ft*ht+gt*jt-DEL_RAW*gt**2-ht**2
QB_RAW = A2_RAW*(BB**2-2*BB)+NK_RAW
CNUM_RAW = 4*E_RAW*DEL_RAW-ft*DEL_RAW-ht
ARAW = (BB-2)*E_RAW*DEL_RAW+CNUM_RAW
TRAW = (BB-2)*DEL_RAW+3*JSH_RAW
NU_RAW = E_RAW*TRAW*ARAW-QB_RAW
S0_RAW = TT*(TT+2)*DEL_RAW*JSH_RAW
S1_RAW = BB*(BB-1)*(BB-2)*NU_RAW
A2 = pred(A2_RAW,"a2")
NK = pred(NK_RAW,"NK")
QB = pred(QB_RAW,"QB")
NU = pred(NU_RAW,"nuRaw")
S0 = pred(S0_RAW,"S0")
S1 = pred(S1_RAW,"S1")
verify_r("Qb-original-commutator",R(QB_RAW),R(A2_RAW)*q)
verify_r("nuRaw-paid-support",R(NU_RAW),R(A2_RAW)*nu)
if NU.degrees()[2]>1:
    raise AssertionError("nuRaw must retain its true linear beta degree")
pure_check(S0,(0,1))
pure_check(A2,(0,1))
pure_check(NK,(0,1))
pure_check(S1,(0,1,2))
emit("P18_AND_FIXED_SUPPORTS", p18=poly_profile(P18), support0=poly_profile(S0_RAW),
     support1=poly_profile(S1_RAW), beta_quadratic=poly_profile(QB_RAW),
     p18_Phi_forward=poly_profile(P18_PHI), p18_P0_two_way=True)

KZERO = (fmpq(0),fmpq(0))
KONE = (fmpq(1),fmpq(0))
K_INVERSES = []
EUCLID_EDGES = []
EUCLID_RESULTS = []
def kz(x):
    return not x[0] and not x[1]
def ka(x,y):
    return (x[0]+y[0],x[1]+y[1])
def kn(x):
    return (-x[0],-x[1])
def ks(x,y):
    return ka(x,kn(y))
def km(x,y):
    a,b0=x
    c,d0=y
    return (a*c-b0*d0,a*d0+b0*c-b0*d0)
def kpoly(x):
    return CTX.constant(x[0])+AA*x[1]
def ki(x):
    if kz(x):
        raise ZeroDivisionError("nonzero whole-field coefficient required")
    norm=x[0]**2-x[0]*x[1]+x[1]**2
    if not norm:
        raise AssertionError("Phi field norm")
    ans=((x[0]-x[1])/norm,-x[1]/norm)
    if km(x,ans)!=KONE:
        raise AssertionError("quadratic coefficient inverse")
    raw=kpoly(x)*kpoly(ans)-1
    fee,rem=alpha_div(raw)
    if not rem.is_zero():
        raise AssertionError("whole-phase inverse lift")
    K_INVERSES.append((x,ans,norm,fee))
    return ans

def utr(a):
    a=list(a)
    while a and kz(a[-1]):
        a.pop()
    return a
def ua(a,b0):
    out=[KZERO]*max(len(a),len(b0))
    for i in range(len(out)):
        out[i]=ka(a[i] if i<len(a) else KZERO,b0[i] if i<len(b0) else KZERO)
    return utr(out)
def un(a):
    return [kn(x) for x in a]
def us(a,b0):
    return ua(a,un(b0))
def um(a,b0):
    if not a or not b0:
        return []
    out=[KZERO]*(len(a)+len(b0)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b0):
            out[i+j]=ka(out[i+j],km(x,y))
    return utr(out)
def uc(a,c):
    return utr([km(x,c) for x in a])
def upow(a,n0):
    out=[KONE]
    while n0:
        if n0&1:
            out=um(out,a)
        n0>>=1
        if n0:
            a=um(a,a)
    return out
def uto(a):
    dd={}
    for i,(x,y) in enumerate(a):
        if x:
            dd[(0,i,0,0,0)]=x
        if y:
            dd[(1,i,0,0,0)]=y
    return CTX.from_dict(dd)
def ufrom(p):
    p=pred(p,"univariate-field-input")
    pure_check(p,(0,1))
    d=int(p.degrees()[1])
    if p.is_zero():
        return []
    out=[KZERO]*(d+1)
    for ex,c in p.terms():
        a0=int(ex[0]);i=int(ex[1])
        if a0 not in (0,1):
            raise AssertionError("canonical phase degree")
        term=(c,fmpq(0)) if a0==0 else (fmpq(0),c)
        out[i]=ka(out[i],term)
    return utr(out)

def udiv(a,b0,why):
    a,b0=utr(a),utr(b0)
    if not b0:
        raise ZeroDivisionError("univariate division by zero")
    r=list(a)
    q=[KZERO]*max(0,len(a)-len(b0)+1)
    ilc=ki(b0[-1])
    while r and len(r)>=len(b0):
        j=len(r)-len(b0)
        cc=km(r[-1],ilc)
        q[j]=ka(q[j],cc)
        for i,bb0 in enumerate(b0):
            r[i+j]=ks(r[i+j],km(cc,bb0))
        r=utr(r)
    q=utr(q)
    raw=uto(a)-uto(q)*uto(b0)-uto(r)
    fee,rem=alpha_div(raw)
    if not rem.is_zero():
        raise AssertionError("literal univariate division "+why)
    EUCLID_EDGES.append((why,uto(a),uto(b0),uto(q),uto(r),fee))
    return q,r

def uxgcd(a,b0,why):
    aa,bb0=list(a),list(b0)
    u0,u1=[KONE],[]
    v0,v1=[],[KONE]
    r0,r1=list(a),list(b0)
    count=0
    while r1:
        qq,rr=udiv(r0,r1,why+":"+str(count))
        r0,r1=r1,rr
        u0,u1=u1,us(u0,um(qq,u1))
        v0,v1=v1,us(v0,um(qq,v1))
        count+=1
    if not r0:
        raise AssertionError("both xgcd inputs zero")
    inv=ki(r0[-1])
    gg,uu,vv=uc(r0,inv),uc(u0,inv),uc(v0,inv)
    raw=uto(uu)*uto(aa)+uto(vv)*uto(bb0)-uto(gg)
    fee,rem=alpha_div(raw)
    if not rem.is_zero():
        raise AssertionError("literal xgcd "+why)
    EUCLID_RESULTS.append((why,uto(aa),uto(bb0),uto(gg),uto(uu),uto(vv),fee))
    return gg,uu,vv

# All seven sources and their complete old labels already exist above.
pu=ufrom(P18)
s0u=ufrom(S0)
s0powu=upow(s0u,18)
BADu, BADleft, BADright = uxgcd(pu,s0powu,"complete-p18-S0-power18")
GOODu,remu=udiv(pu,BADu,"p18-full-multiplicity-factor")
if remu:
    raise AssertionError("Rbad must divide p18")
HBu,remu=udiv(s0powu,BADu,"S0-power18-paid-bad-factor")
if remu:
    raise AssertionError("Rbad must divide S0 power18")
ggcd,gu,gv=uxgcd(GOODu,s0u,"good-support-whole-coprime")
if ggcd!=[KONE]:
    raise AssertionError("good factor retains a bad support")
BAD, GOOD, HBAD=uto(BADu),uto(GOODu),uto(HBu)
mdeg=len(GOODu)-1
if not 0<=mdeg<=18:
    raise AssertionError("fixed finite degree")
S0POW_RAW=S0_RAW**18
SUPPORT_PHI,rem=alpha_div(S0POW_RAW*GOOD-HBAD*P18)
if not rem.is_zero():
    raise AssertionError("literal S0^18 good-to-p18 return")
P18_FACTOR_PHI,rem=alpha_div(P18-BAD*GOOD)
if not rem.is_zero():
    raise AssertionError("literal complete p18 factor")
emit("PURE_SUPPORT_COMPLETE", bad=poly_profile(BAD), good=poly_profile(GOOD),
     full_multiplicity=True, pure_good_degree=mdeg,
     planned_beta_dimension_over_phase=2*mdeg,
     Euclid_edges=len(EUCLID_EDGES), Euclid_returns=len(EUCLID_RESULTS),
     field_inverses=len(K_INVERSES))

# Coefficient-expression DAG: leaves are actual temporary exact polynomials.
# Every relation used below is checked as a literal polynomial identity.
DAG=[]
def dag_poly(p):
    DAG.append(("poly",p))
    return len(DAG)-1
def dag_rational(p,de):
    de=tuple(int(x) for x in de)
    if len(de)!=7 or any(x<0 for x in de):
        raise AssertionError("DAG denominator outside old support")
    DAG.append(("rational",p,de))
    return len(DAG)-1
def dag_add(a,b0):
    DAG.append(("add",a,b0))
    return len(DAG)-1
def dag_neg(a):
    DAG.append(("neg",a))
    return len(DAG)-1
def dag_mul(a,b0):
    DAG.append(("mul",a,b0))
    return len(DAG)-1
def dag_pow(a,n0):
    DAG.append(("pow",a,n0))
    return len(DAG)-1
def dag_sub(a,b0):
    return dag_add(a,dag_neg(b0))
def dag_digest():
    hh=hashlib.sha256()
    for i,node in enumerate(DAG):
        if node[0]=="poly":
            item=(i,"poly",poly_profile(node[1]))
        elif node[0]=="rational":
            item=(i,"rational",poly_profile(node[1]),node[2])
        else:
            item=(i,)+node
        hh.update(json.dumps(item,sort_keys=True,separators=(",",":")).encode("ascii"))
        hh.update(b"\n")
    return hh.hexdigest()

R_LIFT_CACHE={}
R_LIFT_CHECKS=0

def lift_original_r_node(index):
    # Return (the unreduced original expression, its canonical value,
    # Phi correction).  E_node = C_node + Phi*correction_node literally.
    # All seven atoms are original paid supports; no extra inverse enters.
    global R_LIFT_CHECKS
    if index in R_LIFT_CACHE:
        return R_LIFT_CACHE[index]
    origin,raw,qp,nn,de,outde=R_NODES[index]
    canonical=dag_rational(nn,outde)
    local_fee=dag_rational(qp,de)
    if outde!=de and not nn.is_zero():
        raise AssertionError("only zero denominators may normalize")
    if raw != PHI*qp+nn:
        raise AssertionError("original rational-node literal Phi edge")
    kind=origin[0] if origin else "leaf"
    if kind in ("add","mul"):
        ia,ib=origin[1],origin[2]
        ea,ca,da=lift_original_r_node(ia)
        eb,cb,db=lift_original_r_node(ib)
        na,dea=R_NODES[ia][3],R_NODES[ia][5]
        nb,deb=R_NODES[ib][3],R_NODES[ib][5]
        if kind=="add":
            expected_de=tuple(max(x,y) for x,y in zip(dea,deb))
            expected=na*den_poly(tuple(x-y for x,y in zip(de,dea)))+nb*den_poly(tuple(x-y for x,y in zip(de,deb)))
            expression=dag_add(ea,eb)
            correction=dag_add(local_fee,dag_add(da,db))
        else:
            expected_de=tuple(x+y for x,y in zip(dea,deb))
            expected=na*nb
            expression=dag_mul(ea,eb)
            # delta_a*E_b+C_a*delta_b includes the complete Phi cross term.
            correction=dag_add(local_fee,dag_add(dag_mul(da,eb),dag_mul(ca,db)))
        if de!=expected_de or raw!=expected:
            raise AssertionError("original rational binary edge")
    elif kind in ("neg","scalar"):
        ia=origin[1]
        ea,ca,da=lift_original_r_node(ia)
        na,dea=R_NODES[ia][3],R_NODES[ia][5]
        if kind=="neg":
            expected=-na
            expression=dag_neg(ea)
            correction=dag_sub(local_fee,da)
        else:
            divisor=fmpq(origin[2])
            expected=na/divisor
            factor=dag_poly(CTX.constant(1/divisor))
            expression=dag_mul(factor,ea)
            correction=dag_add(local_fee,dag_mul(factor,da))
        if de!=dea or raw!=expected:
            raise AssertionError("original rational unary edge")
    elif kind in ("leaf","old-support-inverse","old-351-unsquared-regular-trace"):
        expression=dag_rational(raw,de)
        correction=local_fee
    else:
        raise AssertionError("unregistered original arithmetic node")
    ans=(expression,canonical,correction)
    R_LIFT_CACHE[index]=ans
    R_LIFT_CHECKS+=1
    return ans

def compose_ten_original_tags(ordinary_roots):
    # First substitute the seven already checked ordinary certificates.
    znode=dag_poly(PZERO)
    old_roots=[znode]*10
    phi_root=ordinary_roots[8]
    for source_root,source_cert in zip(ordinary_roots[:7],SOURCE_CERTIFICATES):
        cc,fee,common,di=source_cert
        for j,cj in enumerate(cc):
            old_roots[j]=dag_add(old_roots[j],
                                 dag_mul(source_root,dag_rational(cj.n,cj.d)))
        phi_root=dag_add(phi_root,
                         dag_mul(source_root,dag_rational(fee,common)))
    # Qb is the positive a2 multiple of the original commutator row q.
    qfee,qrem=alpha_div(QB_RAW*den_poly(q.d)-A2_RAW*q.n)
    if not qrem.is_zero():
        raise AssertionError("literal Qb original tag lift")
    old_roots[4]=dag_add(old_roots[4],
                         dag_mul(ordinary_roots[7],dag_poly(A2_RAW)))
    phi_root=dag_add(phi_root,
                     dag_mul(ordinary_roots[7],dag_rational(qfee,q.d)))
    # Remove all hidden phase reductions of the ten original expressions.
    actual_expressions=[]
    for j,old in enumerate(OLD):
        expr,canonical,fee=lift_original_r_node(old.id)
        actual_expressions.append(expr)
        phi_root=dag_sub(phi_root,dag_mul(old_roots[j],fee))
    return old_roots,phi_root,actual_expressions

def terminal_metadata(kind,ordinary_roots):
    old_roots,old_phi,actual_old=compose_ten_original_tags(ordinary_roots)
    hh=hashlib.sha256()
    for name,p,qp,de in RAW_IDENTITIES:
        hh.update(name.encode("utf-8"))
        hh.update(poly_profile(p)["sha256"].encode("ascii"))
        hh.update(poly_profile(qp)["sha256"].encode("ascii"))
        hh.update(str(de).encode("ascii"))
    emit("FINAL", outcome=kind, exact_outer_target="a2*S0^18*S1^36",
         ordinary_seven_roots=ordinary_roots[:7], ordinary_Qb_root=ordinary_roots[7],
         ordinary_Phi_root=ordinary_roots[8], original_labels=list(OLD_NAMES),
         ordinary_ten_label_roots=old_roots, original_literal_expression_roots=actual_old,
         ordinary_final_Phi_root=old_phi, coefficient_DAG_nodes=len(DAG),
         coefficient_DAG_sha256=dag_digest(), source_count=7, original_label_count=10,
         Phi_lifts=True, all_ten_derived_original_labels_returned=True,
         old_unit_support_only=True, rational_lift_edges=R_LIFT_CHECKS,
         terminal_verification="all literal polynomial edges and exact DAG composition",
         geometry_interface="published 4157/4161/4165 ordinary identities, not reexecuted",
         rational_nodes=len(R_NODES), checked_identities=len(CHECKS),
         Euclid_edges=len(EUCLID_EDGES), original_identity_sha256=hh.hexdigest(),
         RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)

# Predetermined zero-dimensional-algebra branch (good=1), same outer target.
if mdeg==0:
    if GOOD!=PONE:
        raise AssertionError("monic constant good factor")
    znode=dag_poly(PZERO)
    cnode=dag_poly(fmpq(16,3**9)*AA)
    factor=dag_mul(dag_poly(A2_RAW),dag_pow(dag_poly(S1_RAW),36))
    f7=dag_mul(factor,dag_mul(dag_poly(HBAD),cnode))
    pfee=dag_add(dag_poly(SUPPORT_PHI),dag_mul(dag_poly(HBAD),dag_poly(P18_PHI)))
    phi_root=dag_mul(factor,pfee)
    roots=[znode]*7+[znode,phi_root]
    roots[6]=f7
    terminal_metadata("ordinary-target-return-good-degree-zero",roots)
    raise SystemExit(0)

ainv_gcd,ainvu,ainvfee=uxgcd(ufrom(A2),GOODu,"a2-paid-support-inverse")
if ainv_gcd!=[KONE]:
    raise AssertionError("a2 should be supported on S0")
qcoef_u,remu=udiv(um(ainvu,ufrom(NK)),GOODu,"beta-constant-coefficient")
QMON=BB**2-2*BB+uto(remu)
diff_u=us(um(ufrom(A2),remu),ufrom(NK))
QHu,qrem=udiv(diff_u,GOODu,"literal-a2-Qmon-Qb")
if qrem:
    raise AssertionError("a2 Qmon clearing")
QH=uto(QHu)
QH_PHI,rem=alpha_div(A2_RAW*QMON-QB_RAW-GOOD*QH)
if not rem.is_zero():
    raise AssertionError("a2 positive ordinary clearing")
emit("BETA_MONIC_ENVIRONMENT", field_dimension=2*mdeg, QQ_dimension=4*mdeg,
     monic_beta=poly_profile(QMON), a2_positive_return=True,
     denominator_inverse_only_pure_support=True)

# ---------- Fixed finite quotient and all 7 x full-basis columns ----------
REDUCE_EDGES = []
COLUMN_STATES = []
COLUMN_LABELS = []

def core_reduce(raw, why):
    # No saturation or new head inverse here: both polynomials are monic.
    pure_check(raw,(0,1,2))
    r = pred(raw,"finite-reduce-input:"+why)
    qb = PZERO
    qg = PZERO
    while not r.is_zero() and int(r.degrees()[2]) >= 2:
        j = int(r.degrees()[2])
        cc = coefficient_var(r,2,j)
        term = cc * BB**(j-2)
        qb = qb + term
        r = pred(r-term*QMON,"finite-beta-short-division:"+why)
    while not r.is_zero() and int(r.degrees()[1]) >= mdeg:
        j = int(r.degrees()[1])
        cc = coefficient_var(r,1,j)
        term = cc * TT**(j-mdeg)
        qg = qg + term
        r = pred(r-term*GOOD,"finite-t-short-division:"+why)
    fee,check = alpha_div(raw-qb*QMON-qg*GOOD-r)
    if not check.is_zero():
        raise AssertionError("literal finite reduction "+why)
    if not r.is_zero():
        dr = r.degrees()
        if int(dr[0])>1 or int(dr[1])>=mdeg or int(dr[2])>1:
            raise AssertionError("complete finite remainder")
    state = (raw,r,qb,qg,fee)
    REDUCE_EDGES.append((why,state))
    return state

def state_times(state,x,why):
    raw,rem,qb,qg,fee = state
    edge = core_reduce(rem*x,why)
    ans = (raw*x,edge[1],x*qb+edge[2],x*qg+edge[3],x*fee+edge[4])
    if ans[0] != ans[1]+ans[2]*QMON+ans[3]*GOOD+PHI*ans[4]:
        raise AssertionError("full-column recurrence "+why)
    return ans

NQQ = 4*mdeg
def coefficient_vector(p):
    out = [fmpq(0)]*NQQ
    for ex,cc in p.terms():
        ia,it,ib,im,ith = (int(x) for x in ex)
        if im or ith or ia>1 or it>=mdeg or ib>1:
            raise AssertionError("finite vector bounds")
        out[(ib*mdeg+it)*2+ia] += cc
    return out

# Fixed order: source, beta power, t power, whole-phase basis (1,alpha).
# Every original seed has every basis column, including zero columns.
for source_index,fi in enumerate(SOURCE_POLYS):
    base = core_reduce(fi,"source-"+str(source_index))
    for jb in range(2):
        current = base if jb==0 else state_times(base,BB,"source-beta-"+str(source_index))
        for it in range(mdeg):
            phase_states = (current,state_times(current,AA,
                             "column-alpha-%d-%d-%d"%(source_index,jb,it)))
            for ia,col in enumerate(phase_states):
                mon = BB**jb * TT**it * AA**ia
                if col[0] != fi*mon:
                    raise AssertionError("original source-column label")
                COLUMN_STATES.append(col)
                COLUMN_LABELS.append((source_index,jb,it,ia))
            if it+1<mdeg:
                current=state_times(current,TT,
                                   "column-t-%d-%d-%d"%(source_index,jb,it+1))
NCOLS = 7*NQQ
if len(COLUMN_STATES)!=NCOLS or len(COLUMN_LABELS)!=NCOLS:
    raise AssertionError("all seven by whole finite basis")
COLUMN_VECTORS=[coefficient_vector(col[1]) for col in COLUMN_STATES]
column_hash=hashlib.sha256()
for lab,col in zip(COLUMN_LABELS,COLUMN_STATES):
    column_hash.update(json.dumps(lab,separators=(",",":")).encode("ascii"))
    for value in col:
        column_hash.update(poly_profile(value)["sha256"].encode("ascii"))
emit("ALL_FINITE_COLUMNS_COMPLETE", source_count=7, field_dimension=2*mdeg,
     QQ_dimension=NQQ, columns=NCOLS, order="source,beta,t,phase",
     full_columns_sha256=column_hash.hexdigest(), reduction_edges=len(REDUCE_EDGES))

# Exactly 36 edges, for the one fixed target S1^36.  No trial target 1.
TARGET_EDGES=[]
target_rem=PONE
for step in range(36):
    edge=core_reduce(target_rem*S1_RAW,"fixed-S1-power-"+str(step+1))
    TARGET_EDGES.append(edge)
    target_rem=edge[1]
target_vector=coefficient_vector(target_rem)
if len(TARGET_EDGES)!=36:
    raise AssertionError("fixed target exponent")

# Fixed rational RREF on all columns; the whole phase field was represented
# by (1,alpha), so no conjugate or complex embedding has been selected.
matrix_rows=[[COLUMN_VECTORS[j][i] for j in range(NCOLS)]+[target_vector[i]]
             for i in range(NQQ)]
rrmat,rank_aug=fmpq_mat(matrix_rows).rref()
solution=[fmpq(0)]*NCOLS
pivot_rows=[]
nonmember=False
for i in range(NQQ):
    pivot=None
    for j in range(NCOLS+1):
        if rrmat[i,j]:
            pivot=j
            break
    if pivot is None:
        continue
    pivot_rows.append((i,pivot))
    if pivot==NCOLS:
        nonmember=True
    else:
        solution[pivot]=rrmat[i,NCOLS]
if len(pivot_rows)!=int(rank_aug):
    raise AssertionError("RREF complete rank")
rank_sources=int(rank_aug)-(1 if nonmember else 0)
if rank_sources%2:
    raise AssertionError("whole quadratic-field source span has odd QQ rank")
if nonmember:
    emit("FIXED_TARGET_NOT_RETURNED", exact_inner_target="S1^36",
         exact_outer_target="a2*S0^18*S1^36", all_sources=7,
         all_columns=NCOLS, QQ_dimension=NQQ, rank_sources=rank_sources,
         rank_augmented=int(rank_aug), quotient_QQ_length=NQQ-rank_sources,
         target_remainder=poly_profile(target_rem),
         tail_frozen=True, goal_or_order_changed=False)
    raise SystemExit(3)
for i in range(NQQ):
    if sum((solution[j]*COLUMN_VECTORS[j][i] for j in range(NCOLS)),fmpq(0))!=target_vector[i]:
        raise AssertionError("complete all-column target multiplication")

# Full original coefficients, not only a rank statement.
AJ=[PZERO]*7
UB=UG=UP=PZERO
for coeff,lab,col in zip(solution,COLUMN_LABELS,COLUMN_STATES):
    if not coeff:
        continue
    src,jb,it,ia=lab
    AJ[src]=AJ[src]+coeff*BB**jb*TT**it*AA**ia
    UB=UB-coeff*col[2]
    UG=UG-coeff*col[3]
    UP=UP-coeff*col[4]
literal=target_rem-UB*QMON-UG*GOOD-PHI*UP
for a0,fi in zip(AJ,SOURCE_POLYS):
    literal=literal-a0*fi
if not literal.is_zero():
    raise AssertionError("literal full-basis membership return")
emit("WHOLE_FINITE_MEMBERSHIP_RETURN", rank_sources=rank_sources,
     quotient_QQ_length=NQQ-rank_sources, exact_inner_target="S1^36",
     target_power_edges=36, original_source_multipliers=7,
     terminal_remainder_identity=True,
     multiplier_profiles=[poly_profile(x) for x in AJ]+
                         [poly_profile(UB),poly_profile(UG),poly_profile(UP)])

# S1^36 = rem36 + sum S1^(35-j)*(rem_j*S1-rem_(j+1)).
# All 36 literal edges above, and the complete remainder identity, are
# verified.  Large expanded powers/cofactors are kept as this exact DAG.
s1node=dag_poly(S1_RAW)
inner_b=dag_poly(UB)
inner_g=dag_poly(UG)
inner_phi=dag_poly(UP)
for step,edge in enumerate(TARGET_EDGES):
    pow_node=dag_pow(s1node,35-step)
    inner_b=dag_add(inner_b,dag_mul(pow_node,dag_poly(edge[2])))
    inner_g=dag_add(inner_g,dag_mul(pow_node,dag_poly(edge[3])))
    inner_phi=dag_add(inner_phi,dag_mul(pow_node,dag_poly(edge[4])))

# Clear a2 Qmon = Qb+GOOD*QH+Phi*QH_PHI, then
# S0^18 GOOD = HBAD*p18+Phi*SUPPORT_PHI, and finally p18 -> source 7.
# This returns precisely the predetermined a2*S0^18*S1^36, without
# inverting any parameter norm, residual head, beta linear head or support.
a2node=dag_poly(A2_RAW)
s0pow_node=dag_poly(S0POW_RAW)
outer_common=dag_mul(a2node,s0pow_node)
ordinary_roots=[dag_mul(outer_common,dag_poly(a0)) for a0 in AJ]
mixed=dag_add(dag_mul(inner_b,dag_poly(QH)),dag_mul(a2node,inner_g))
p18factor=dag_mul(mixed,dag_poly(HBAD))
ordinary_roots[6]=dag_add(ordinary_roots[6],
                         dag_mul(p18factor,dag_poly(fmpq(16,3**9)*AA)))
qbroot=dag_mul(s0pow_node,inner_b)
phiroot=dag_add(
    dag_add(dag_mul(dag_mul(s0pow_node,inner_b),dag_poly(QH_PHI)),
            dag_mul(outer_common,inner_phi)),
    dag_mul(mixed,dag_add(dag_poly(SUPPORT_PHI),
                         dag_mul(dag_poly(HBAD),dag_poly(P18_PHI)))))
ordinary_roots += [qbroot,phiroot]
if len(ordinary_roots)!=9:
    raise AssertionError("all ordinary source labels")
terminal_metadata("ordinary-fixed-target-return",ordinary_roots)

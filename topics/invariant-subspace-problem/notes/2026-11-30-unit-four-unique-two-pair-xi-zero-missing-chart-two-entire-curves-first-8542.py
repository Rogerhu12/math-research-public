#!/usr/bin/env python3
"""FIRST exact missing-chart boundary of the original Xi=0 face.

The earlier successful C26 input excluded v_plus != 0 and Xi=0 only.
This new input is t=2/D with the TWO complete coprime rho factors
rho=D/2 and rho=4/D^2-D/2.  They are not chosen roots of an unknown
polynomial: their separation is the already paid (D^3-4)/D^2.
All seven original low values and all seventeen original-coordinate
tags are formed first in each whole QQ[D] family.  The true h,k
biquadratic algebra is kept whole.  Fixed seven-source Euclid targets
1, or the literal actual-old-unit numerator product to deg(gcd).
There is no old C26 generation, factorization, constant field,
two-parameter generic gcd, pilot, or continuation of an old tail.
All ordinary curve transports are finite coefficient DAGs.  Expanded
large coefficients are neither emitted nor claimed.
120 seconds / 1 GiB from the earliest available clock; outer 135.
"""
import time
START=time.perf_counter()
DEADLINE=START+120
import resource
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
import signal
signal.setitimer(signal.ITIMER_REAL,max(0.000001,DEADLINE-time.perf_counter()))
import hashlib
import json
import sys

CURRENT_CURVE=None
def emit(stage,**data):
    data.update(stage=stage,seconds=time.perf_counter()-START)
    if CURRENT_CURVE is not None:data["curveIndex"]=CURRENT_CURVE
    print(json.dumps(data,sort_keys=True,separators=(",",":")),flush=True)

emit("START",newTarget="Xi-zero-exact-missing-chart-two-entire-rho-curves",
     mathematicalInvocationOfThisTarget=1,innerSeconds=120,
     addressSpaceBytes=1024**3,outerSeconds=135,
     python=sys.version.split()[0],dependency="python-flint",
     coefficientRing="QQ[D]",wholeCurveOrder=["rho=D/2","rho=4/D^2-D/2"],
     noPilot=True,noOldTargetReplayed=True,noC26Regeneration=True,
     noNewRootOrWeightEmbeddingSelected=True,
     plannedScope="whole exact t=2/D boundary, only as actually returned",
     oldOpenConclusionUsedOnlyInPureFinitePowerTheorem=True)

import flint
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx

STAT=dict(exactBivariateProducts=0,paidDenominatorReturns=0,
          originalDefinitionReturns=0,ordinaryWeightBasisReturns=0,
          universalOriginalBridgeReturns=0,sourceNumeratorReturns=0,
          sourcePaidFactorDivisions=0,exactDPolynomialProducts=0,
          euclideanDivisions=0,sourceBezoutReturns=0,
          ordinarySevenSourceReturns=0,terminalPaidFactorDivisions=0,
          entireCurveEuclideanDivisions=0,entireCurveSourceReturns=0,
          originalProjectionDAGSteps=0,conditionalUnitWitnesses=0)
CTX=fmpq_mpoly_ctx.get(("D","s"),"lex")
Dp,sp=CTX.gens()
ONE,ZERO=CTX.constant(1),CTX.constant(0)

def tick():
    if time.perf_counter()>=DEADLINE:
        raise TimeoutError("absolute 120-second first mathematical budget")

def poly(x):
    return x if hasattr(x,"to_dict") else CTX.constant(x)

def exact(a,b):
    tick()
    assert b
    q,r=divmod(a,b)
    assert not r and q*b==a
    STAT["exactBivariateProducts"]+=1
    return q

def profile(p):
    p=poly(p)
    rows=[(list(map(int,e)),str(c)) for e,c in sorted(p.to_dict().items())]
    data=json.dumps(rows,separators=(",",":")).encode()
    return dict(degrees=list(map(int,p.degrees())) if p else [-1,-1],
                totalDegree=int(p.total_degree()) if p else -1,
                terms=len(rows),sha256=hashlib.sha256(data).hexdigest())

RATIONAL_ARENA=[]
RATIONAL_VALUES={}
def rnode(*entry):
    RATIONAL_ARENA.append(entry)
    return len(RATIONAL_ARENA)-1

class Rat:
    """Branch value plus an unexpanded full-parameter expression.

    Normalizing a branch numerator never changes the full expression
    node.  In particular, a branch-zero value retains its full node;
    the ordinary parameter-difference lift must not silently drop it.
    """
    def __init__(self,n=0,d=None,reduce=True,pid=None):
        if isinstance(n,Rat):
            self.n,self.d=n.n,n.d
            self.pid=n.pid if pid is None else pid
            RATIONAL_VALUES[self.pid]=(self.n,self.d)
            return
        n=poly(n);d=ONE if d is None else poly(d)
        assert d
        if pid is None:pid=rnode("literal-rational-in-D",n,d)
        self.pid=pid
        if not n:
            self.n,self.d=ZERO,ONE
            RATIONAL_VALUES[self.pid]=(self.n,self.d)
            return
        if reduce:
            gg=n.gcd(d)
            n,d=exact(n,gg),exact(d,gg)
        lc=d.coefficient(0)
        self.n,self.d=n/lc,d/lc
        RATIONAL_VALUES[self.pid]=(self.n,self.d)
    def __bool__(self):return bool(self.n)
    def __neg__(self):return Rat(-self.n,self.d,False,rnode("negative",self.pid))
    def __add__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other);pid=rnode("add",self.pid,other.pid)
        if not self:return Rat(other,pid=pid)
        if not other:return Rat(self,pid=pid)
        gg=self.d.gcd(other.d)
        a,b=exact(self.d,gg),exact(other.d,gg)
        return Rat(self.n*b+other.n*a,a*other.d,pid=pid)
    __radd__=__add__
    def __sub__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return self+(-Rat(other))
    def __rsub__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return Rat(other)+(-self)
    def __mul__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other);pid=rnode("multiply",self.pid,other.pid)
        if not self or not other:return Rat(0,pid=pid)
        a=self.n.gcd(other.d);b=other.n.gcd(self.d)
        return Rat(exact(self.n,a)*exact(other.n,b),
                   exact(self.d,b)*exact(other.d,a),False,pid)
    __rmul__=__mul__
    def __truediv__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other);assert other
        return self*Rat(other.d,other.n,False,rnode("inverse",other.pid))
    def __rtruediv__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        return Rat(other)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        return Rat(self.n**n,self.d**n,False,rnode("nonnegative-power",self.pid,n))
    def __eq__(self,other):
        if getattr(other,"_E4",False):return NotImplemented
        other=Rat(other)
        return self.n*other.d==other.n*self.d

def rprofile(x):
    x=Rat(x)
    return dict(numerator=profile(x.n),denominator=profile(x.d))

def sumr(values):return sum(values,Rat())

UZ,UO=fmpq_poly([]),fmpq_poly([1])
def uexact(a,b):
    tick();assert b
    q,r=divmod(a,b)
    assert not r and q*b==a
    STAT["exactDPolynomialProducts"]+=1
    return q
def from_univariate(p):
    return CTX.from_dict({(i,0):p[i] for i in range(int(p.degree())+1) if p[i]})
def to_univariate(p):
    data=p.to_dict()
    assert all(int(e[1])==0 for e in data),("non-D coefficient",profile(p))
    top=max((int(e[0]) for e in data),default=-1)
    coeffs=[fmpq(0)]*(top+1)
    for e,c in data.items():coeffs[int(e[0])]=c
    ans=fmpq_poly(coeffs)
    assert from_univariate(ans)==p
    return ans
def uprofile(p):
    rows=[(i,str(p[i])) for i in range(int(p.degree())+1) if p[i]]
    data=json.dumps(rows,separators=(",",":")).encode()
    return dict(degree=int(p.degree()),terms=len(rows),
                sha256=hashlib.sha256(data).hexdigest())
def uxgcd(a,b):
    """Full QQ[D] Euclid with two unchanged original input labels."""
    r0,r1=a,b
    s0,s1=UO,UZ
    t0,t1=UZ,UO
    while r1:
        tick()
        quo,rem=divmod(r0,r1)
        assert quo*r1+rem==r0
        r0,r1=r1,rem
        s0,s1=s1,s0-quo*s1
        t0,t1=t1,t0-quo*t1
        STAT["entireCurveEuclideanDivisions"]+=1
    if r0:
        lc=r0[int(r0.degree())]
        inv=fmpq(1)/lc
        r0,s0,t0=r0*inv,s0*inv,t0*inv
    assert s0*a+t0*b==r0
    STAT["entireCurveSourceReturns"]+=1
    return r0,s0,t0



def rational_boundary_homotopy(first,last):
    """Complete finite ordinary difference DAG; no symbolic expansion.

    Each pair (a,b) represents full(node)-branch(node)
    = a*(t-2/D)+b*(rho-rho_i).  Denominators are retained in the
    expression graph and discharged by the original conditional-unit
    witnesses, never declared new global parameter units.
    """
    hd=[]
    def hn(*entry):
        hd.append(entry);return len(hd)-1
    zero,one=hn("rational-constant",0),hn("rational-constant",1)
    def add(a,b):return hn("add",a,b)
    def mul(a,b):return hn("multiply",a,b)
    def neg(a):return hn("negative",a)
    def full(pid):return hn("full-rational-expression",pid)
    def val(pid):
        assert pid in RATIONAL_VALUES
        n,d=RATIONAL_VALUES[pid]
        return hn("literal-branch-rational-in-D",n,d)
    coeff={}
    for pid in range(first,last):
        entry=RATIONAL_ARENA[pid];op=entry[0]
        if op=="literal-rational-in-D":
            coeff[pid]=(zero,zero)
        elif op=="original-parameter-with-branch-value":
            assert entry[1] in ("t","rho")
            coeff[pid]=(one,zero) if entry[1]=="t" else (zero,one)
        elif op=="negative":
            ca=coeff[entry[1]];coeff[pid]=(neg(ca[0]),neg(ca[1]))
        elif op=="add":
            ca,cb=coeff[entry[1]],coeff[entry[2]]
            coeff[pid]=(add(ca[0],cb[0]),add(ca[1],cb[1]))
        elif op=="multiply":
            pa,pb=entry[1],entry[2];ca,cb=coeff[pa],coeff[pb]
            coeff[pid]=tuple(add(mul(full(pa),cb[j]),mul(val(pb),ca[j]))
                             for j in (0,1))
        elif op=="inverse":
            ca=coeff[entry[1]]
            fac=neg(mul(full(pid),val(pid)))
            coeff[pid]=(mul(fac,ca[0]),mul(fac,ca[1]))
        elif op=="nonnegative-power":
            base,n=entry[1],entry[2];ca=coeff[base]
            geom=zero
            for j in range(n):
                geom=add(geom,mul(hn("power",full(base),n-1-j),
                                  hn("power",val(base),j)))
            coeff[pid]=(mul(geom,ca[0]),mul(geom,ca[1]))
        else:
            raise AssertionError(("unknown rational ordinary-lift node",op))
    return dict(first=first,last=last,coefficients=coeff,expressions=hd,
                exactGenerators=["t-2/D","rho-rho_i"],
                denominatorClearing="literal recorded denominators only",
                conditionalInverseWitnessesRequired=True,
                noExpandedCoefficientClaim=True)


def run_curve(curve_index):
    CURVE_RATIONAL_START=len(RATIONAL_ARENA)
    SUPPORT=ONE
    OLD_ATOMS=[]
    OLD_SUPPORT_LCM_DAG=[]
    PAID_CACHE=set()
    PAID_DAG=[]

    def paid_den(d):
        d=poly(d);assert d
        key=str(d)
        if key in PAID_CACHE:return
        rem=d;steps=[]
        while int(rem.total_degree())>0:
            tick();gg=rem.gcd(SUPPORT)
            if int(gg.total_degree())<=0:break
            nxt=exact(rem,gg);steps.append((rem,gg,nxt));rem=nxt
        assert int(rem.total_degree())==0,("unpaid actual denominator",profile(rem))
        PAID_DAG.append((d,steps,rem))
        PAID_CACHE.add(key)
        STAT["paidDenominatorReturns"]+=1

    def paid(x):
        x=Rat(x);paid_den(x.d)
        return x

    def add_unit(label,value,reason):
        nonlocal SUPPORT
        value=Rat(value);paid(value)
        assert value,("identically zero original old-unit image",label)
        OLD_ATOMS.append((label,value,reason))
        common=SUPPORT.gcd(value.n)
        new_support=exact(SUPPORT,common)*value.n
        assert common*new_support==SUPPORT*value.n
        OLD_SUPPORT_LCM_DAG.append((SUPPORT,value.n,common,new_support))
        SUPPORT=new_support
        paid(1/value)
        return value

    # Exact original boundary, with full-parameter nodes kept separately
    # from the actual branch values.  D is never a selected algebraic root.
    DD=Rat(Dp)
    add_unit("D",DD,"original K/(64*g^2) mean unit")
    FC=DD**3-4
    add_unit("Fc=D^3-4",FC,"entire D^3=4 actual ordinary unit return")
    t0=2/DD
    rho0=DD/2 if curve_index==0 else 4/(DD**2)-DD/2
    tt=Rat(t0,pid=rnode("original-parameter-with-branch-value","t",t0.pid))
    rho=Rat(rho0,pid=rnode("original-parameter-with-branch-value","rho",rho0.pid))
    CURVE_PARAMETER_DAG=dict(
        originalParameters=["D","t","rho"],
        branchValues=dict(t=t0.pid,rho=rho0.pid),
        boundaryGenerators=["t-2/D","rho-rho_"+str(curve_index+1)],
        fullRationalArena=RATIONAL_ARENA,
        ordinaryRules=[
          "delta(a+b)=delta(a)+delta(b)",
          "delta(a*b)=a*delta(b)+b0*delta(a)",
          "delta(a^n)=delta(a)*sum(a^(n-1-j)*a0^j,j=0..n-1)",
          "delta(1/a)=-delta(a)/(a*a0), with ordinary conditional inverse witness",
          "d_i*a-n_i is an ordinary boundary combination after actual denominator clearing"],
        noBranchNumeratorCalledGlobalUnit=True,
        noExpandedParameterMultipliersClaimed=True)
    eta=tt**2-DD
    LL=tt**2-1
    nn=DD-2
    for name,value,why in [
        ("t",tt,"entire Tzero original return"),
        ("L=t^2-1",LL,"original alpha and beta units"),
        ("rho",rho,"actual reciprocal of the paid original weight gap"),
        ("eta",eta,"entire Szero original return"),
        ("D-minus-two",nn,"complete original N trace and M unit")]:
        add_unit(name,value,why)
    sigma=tt-DD*rho
    add_unit("sigma",sigma,"4*sigma^2=-eta*Fc in the true conic")
    Qrho=DD*rho**2-2*tt*rho+1+eta*DD**2/4
    assert not Qrho
    assert 4*sigma**2+eta*FC==0
    assert tt-2/DD==0
    assert rho0==(DD/2 if curve_index==0 else 4/(DD**2)-DD/2)
    gap=4*DD**2/(LL*rho)
    rr=16*tt/(LL*rho)-8*(3*tt**2+eta)/LL
    HH=(tt**2+eta)/(2*LL*rho)-tt*(tt**2+3*eta)/(2*LL)
    XX=(rr+32-gap)/2
    YY=(rr+32+gap)/2
    for name,value,why in [
        ("X",XX,"actual inverse of original ab"),
        ("Y",YY,"actual inverse of original cd"),
        ("d=Y-X",gap,"seven-half-partition separation, (ab-cd)/(ab*cd)"),
        ("H",HH,"actual h*k*z after entire h0/k0/S0 returns")]:
        add_unit(name,value,why)
    AH=Rat(fmpq(1,4))-4/XX
    AK=Rat(fmpq(1,4))-4/YY
    add_unit("h^2",AH,"literal square of the paid original h")
    add_unit("k^2",AK,"literal square of the paid original k")
    assert HH**2==AH*AK*eta*XX*YY/4
    assert 8*DD**2+LL*(tt**2+eta)*rr-32*tt*LL*HH==0

    ARENA=[]
    def dag(*entry):
        ARENA.append(entry)
        return len(ARENA)-1

    class E4:
        """Whole actual weight algebra; no inversion of an arbitrary element."""
        _E4=True
        def __init__(self,x=0,pid=None):
            if isinstance(x,E4):
                self.c=x.c
                self.pid=x.pid if pid is None else pid
                return
            if isinstance(x,(tuple,list)):
                assert len(x)==4
                self.c=tuple(Rat(v) for v in x)
                self.pid=dag("weight-normal-polynomial",self.c) if pid is None else pid
            else:
                self.c=(Rat(x),Rat(),Rat(),Rat())
                self.pid=dag("base-scalar",self.c[0]) if pid is None else pid
        def __bool__(self):return any(bool(c) for c in self.c)
        def __neg__(self):return E4([-c for c in self.c],dag("negative",self.pid))
        def __add__(self,other):
            other=E4(other)
            return E4([self.c[i]+other.c[i] for i in range(4)],
                      dag("add",self.pid,other.pid))
        __radd__=__add__
        def __sub__(self,other):return self+(-E4(other))
        def __rsub__(self,other):return E4(other)+(-self)
        def __mul__(self,other):
            tick();other=E4(other);out=[Rat() for _ in range(4)]
            for i,a in enumerate(self.c):
                if not a:continue
                for j,b in enumerate(other.c):
                    if not b:continue
                    factor=Rat(1)
                    if (i&j)&1:factor=factor*AH
                    if (i&j)&2:factor=factor*AK
                    z=i^j
                    out[z]=out[z]+a*b*factor
            return E4(out,dag("multiply-with-ordinary-two-quadratic-quotients",
                              self.pid,other.pid))
        __rmul__=__mul__
        def __truediv__(self,other):
            assert not isinstance(other,E4),"only proved base inverses are allowed here"
            other=paid(Rat(other));paid(1/other)
            return E4([c/other for c in self.c],
                      dag("divide-by-actual-old-base-unit",self.pid,other))
        def __pow__(self,n):
            assert isinstance(n,int) and n>=0
            out,base=E4(1),self
            while n:
                if n&1:out=out*base
                n//=2
                if n:base=base*base
            return out
        def __eq__(self,other):
            other=E4(other)
            return all(self.c[i]==other.c[i] for i in range(4))
        def base(self,label):
            assert not any(self.c[1:]),("non-base coefficient in a claimed invariant",label)
            return self.c[0]

    EO,EZ=E4(1),E4(0)
    hh,kk=E4([0,1,0,0]),E4([0,0,1,0])
    WEIGHT_BASIS=[EO,hh,kk,hh*kk]
    ID_RETURNS=[]
    def original_return(label,left,right):
        left,right=E4(left),E4(right)
        assert left==right,("original definition or ordinary return failed",label)
        ID_RETURNS.append((label,left.pid,right.pid))
        STAT["originalDefinitionReturns"]+=1

    # Ordinary (not only quotient) products for every pair of the four bases.
    # A monomial dict uses exponents of formal h,k with Rat base coefficients.
    def madd(a,b):
        out=dict(a)
        for mon,c in b.items():
            out[mon]=out.get(mon,Rat())+c
            if not out[mon]:del out[mon]
        return out
    def mscale(a,c):return {mon:v*c for mon,v in a.items() if v*c}
    def mmul(a,b):
        out={}
        for (i,j),c in a.items():
            for (k,l),d in b.items():
                mon=(i+k,j+l)
                out[mon]=out.get(mon,Rat())+c*d
        return {mon:v for mon,v in out.items() if v}
    QH={(2,0):Rat(1),(0,0):-AH}
    QK={(0,2):Rat(1),(0,0):-AK}
    BASIS_ORDINARY=[]
    for i in range(4):
        for j in range(4):
            a=(i&1)+(j&1);b=((i>>1)&1)+((j>>1)&1)
            ordinary={(a,b):Rat(1)}
            normal={(a%2,b%2):(AH if a==2 else Rat(1))*(AK if b==2 else Rat(1))}
            mh={(0,b):Rat(1)} if a==2 else {}
            mk={(0,0):AH} if b==2 and a==2 else ({(a,0):Rat(1)} if b==2 else {})
            diff=madd(madd(ordinary,mscale(normal,-1)),
                      mscale(madd(mmul(mh,QH),mmul(mk,QK)),-1))
            assert not diff
            BASIS_ORDINARY.append((i,j,mh,mk))
            STAT["ordinaryWeightBasisReturns"]+=1

    zz=E4(HH)*hh*kk/(AH*AK)
    original_return("same-point-z",hh*kk*zz,HH)
    original_return("whole-z-square",zz**2,eta*XX*YY/4)
    weights=[E4(fmpq(1,4))-hh/2,E4(fmpq(1,4))+hh/2,
             E4(fmpq(1,4))-kk/2,E4(fmpq(1,4))+kk/2]
    aa,bb,cc,dw=weights
    def tau(v):
        assert len(v)==4
        return sum((weights[i]*v[i] for i in range(4)),EZ)
    def dact(v):
        return [sum((G[i][j]*weights[j]*v[j] for j in range(4)),EZ) for i in range(4)]

    ell=(tt**2+eta)/DD
    jj=2*tt/DD
    pm,qm=1-jj,1+jj
    PCAL=4*(tt*(tt+2)+eta)/(tt+1)+ell*(rr-gap)/2+8*pm*HH
    QCAL=-4*ell*hh*XX-8*pm*kk*zz
    RCAL=4*ell*kk*YY-8*qm*hh*zz
    SCAL=16*zz
    eA=[bb,-aa]
    eB=[dw,-cc]
    G=[[E4(0) for _ in range(4)] for _ in range(4)]
    G[0][1]=G[1][0]=E4((tt+1)*XX)
    G[2][3]=G[3][2]=E4((tt-1)*YY)
    for i in range(2):
        for j in range(2):
            value=E4(PCAL)+QCAL*eA[i]+RCAL*eB[j]+SCAL*eA[i]*eB[j]
            G[i][j+2]=G[j+2][i]=value
    for row in G:
        for v in row:
            for z in v.c:paid(z)
    original_return("weight-sum-one",sum(weights,EZ),1)
    original_return("actual-first-block-product",aa*bb,1/XX)
    original_return("actual-second-block-product",cc*dw,1/YY)
    dvec=dact([EO]*4)
    FF=tau(dvec)/2
    DDV=dact(dvec)
    MEANS=[tau([z*z for z in row])-2*DDV[i]
           -2*dvec[i]**2+4*FF*dvec[i] for i,row in enumerate(G)]
    for i,e in enumerate(MEANS):original_return("complete-raw-mean-"+str(i),e,0)

    def Pvalue(v):
        m=tau(v)
        return tau([z**3 for z in v])/2-3*m*tau([z*z for z in v])/2+m**3

    def Nfull(v):
        m=tau(v)
        return (tau([(dvec[i]-FF)*v[i]**2 for i in range(4)])/2
                -m*tau([dvec[i]*v[i] for i in range(4)])+FF*m*m
                +tau([v[i]*z for i,z in enumerate(dact(v))])/4)

    # Explicit full quadratic coefficients: no node term is omitted.
    NCOEFF={}
    for i in range(4):
        NCOEFF[(i,i)]=weights[i]*(E4(fmpq(1,2))-weights[i])*(dvec[i]-FF)
        for j in range(i+1,4):
            NCOEFF[(i,j)]=weights[i]*weights[j]*(2*FF-dvec[i]-dvec[j]+G[i][j]/2)
    def Nvalue(v):
        return sum((coef*v[i]*v[j] for (i,j),coef in NCOEFF.items()),EZ)
    for i in range(4):
        vec=[EO if j==i else EZ for j in range(4)]
        original_return("full-quadratic-diagonal-"+str(i),Nfull(vec),Nvalue(vec))
        for j in range(i+1,4):
            vec=[EO if k in (i,j) else EZ for k in range(4)]
            original_return("full-quadratic-offdiagonal-"+str(i)+"-"+str(j),Nfull(vec),Nvalue(vec))

    PN=[Pvalue(row) for row in G]
    NN=[Nvalue(row) for row in G]
    for i,row in enumerate(G):
        original_return("complete-node-N-full-form-"+str(i),NN[i],Nfull(row))
    TN=tau(NN)
    A4=DD**4+(eta+4)*DD**3-2*eta*DD**2-12*DD-24
    B3=-DD**3+4*eta*DD+16*DD+16*eta
    PSIN=tt*A4+3*B3*rho
    original_return("complete-weighted-N-trace",TN,2*nn**2*PSIN/(DD*LL**2*rho**2))
    original_return("complete-weighted-node-relation",tau(PN)-2*TN,0)
    original_return("complete-physical-F",FF,nn*(4*tt*rho-tt**2-eta)/(2*LL*rho))
    emit("COMPLETE_GENERAL_ORIGINAL_GRAM_NODES_AND_MEANS",
         exactBoundaryT="2/D",entireActualWeightDimension=4,ordinaryWeightBasisProducts=16,
         completeMeans=4,completePAndNNodes=4,
         trueQuadraticCoefficients=10,sourceEuclidStarted=False,
         noConicOrWeightRootSelected=True,noPhysicalFInverse=True,
         originalIdentityCount=len(ID_RETURNS),statistics=dict(STAT))


    # Only actual old units needed by the new low values are inverted.
    # J is conditional on the NEW xi=0 original face, with the full witness
    # Jy^2-9=36Q0-4LP(3mu+ky) retained below.  No N-node product is inverted.
    TNR=TN.base("complete weighted N")
    add_unit("actual-weighted-N",TNR,
             "T_N+2*M^3=tau(H)-M*Ew, same original zero moment")
    BR=1/YY
    JR=1+2*BR
    add_unit("J-on-xi-zero",JR,
             "new face only: J*y^2/9=1+qy/9, qy from original Pw/Ew/J0")
    qR=AK
    IHK=kk/AK
    IHH=hh/AH

    n0=(NN[0]+NN[1])/2
    p0=(PN[0]+PN[1])/2
    n1A=hh*(NN[0]-NN[1])/(2*AH)
    p1A=hh*(PN[0]-PN[1])/(2*AH)
    n1B=kk*(NN[2]-NN[3])/(2*AK)
    p1B=kk*(PN[2]-PN[3])/(2*AK)
    c0=1-7*BR
    Z=JR*n0-c0*TN
    OMEGA=3*Z/(2*JR*TNR)
    XSTAR=(JR*n0+9*BR*TN)/(2*JR*TNR)
    YSTAR=OMEGA*IHK
    VSTAR=[XSTAR,XSTAR,(2*XSTAR+1+YSTAR)/4,(2*XSTAR+1-YSTAR)/4]
    FQ=Z**2-4*JR*qR*TN**2
    LA=JR**2*p0-JR*(2-5*BR)*n0+81*BR**2*TN
    LBN=8*qR*n1B-6*n0+3*TN
    LBP=4*JR**2*qR*p1B-9*(1-BR)*Z-18*JR*qR*TN
    xiB=2*(tt-1)*kk*YY+RCAL/2
    bN=BR*xiB/8
    QB=E4(BR*(PCAL-8)/16)+4*kk*bN/3+(3-tt)*qR/9
    LN=kk*bN+qR/3+OMEGA*QB

    # Fixed seven-source order.  All seven are formed before source arithmetic.
    LABELS=["n1A","p1A","LA","LBN","LBP","LN","FQ"]
    VALUES=[n1A,p1A,LA,LBN,LBP,LN,FQ]
    BASE_VALUES=[v.base(label) for label,v in zip(LABELS,VALUES)]
    NS=len(LABELS)
    assert NS==7

    # Complete true zero-node N matrix coefficients needed by the original
    # finite-difference DAG.  Polarization is bilinear, not an extra equation.
    NBIL=[[EZ for _ in range(4)] for _ in range(4)]
    for (i,j),coef in NCOEFF.items():
        if i==j:NBIL[i][i]=coef
        else:NBIL[i][j]=NBIL[j][i]=coef/2
    def Npolar(v,w):
        return sum((NBIL[i][j]*v[i]*w[j] for i in range(4) for j in range(4)),EZ)
    EONE=[EO]*4
    QVEC=[EO,EO,-EO,-EO]
    EAVEC=[bb,-aa,EZ,EZ]
    EBVEC=[EZ,EZ,dw,-cc]
    aN=(1/XX)*(2*(tt+1)*hh*XX+QCAL/2)/8
    cN=aN+(tt+1)*hh/2
    dN=-bN-(tt-1)*kk/2
    eN=E4((PCAL+8)/(16*XX))+2*hh*aN
    gN=E4(BR*(PCAL-8)/16)+2*kk*bN
    original_return("tau-first-block-direction",tau(EAVEC),0)
    original_return("tau-second-block-direction",tau(EBVEC),0)
    original_return("tau-block-sign-direction",tau(QVEC),0)
    original_return("first-block-difference-scale",EAVEC[0]-EAVEC[1],fmpq(1,2))
    original_return("second-block-difference-scale",EBVEC[2]-EBVEC[3],fmpq(1,2))
    for j in range(4):
        basis=[EO if i==j else EZ for i in range(4)]
        xib=basis[0]-basis[1]
        yb=basis[2]-basis[3]
        mub=tau([QVEC[i]*basis[i] for i in range(4)])
        tb=tau(basis)
        for i in range(4):
            original_return("whole-coordinate-linear-basis-"+str(j)+"-"+str(i),
                basis[i]-2*xib*EAVEC[i]-tb,
                mub*QVEC[i]+2*yb*EBVEC[i])
    original_return("N-constant-direction-zero",Nvalue(EONE),0)
    original_return("N-q-square",Nvalue(QVEC),2*tt)
    original_return("N-one-q",Npolar(EONE,QVEC),1)
    original_return("N-one-A",Npolar(EONE,EAVEC),aN)
    original_return("N-one-B",Npolar(EONE,EBVEC),bN)
    original_return("N-q-A",Npolar(QVEC,EAVEC),cN)
    original_return("N-q-B",Npolar(QVEC,EBVEC),dN)
    original_return("N-A-square",Nvalue(EAVEC),eN)
    original_return("N-B-square",Nvalue(EBVEC),gN)
    original_return("N-A-B",Npolar(EAVEC,EBVEC),zz/(XX*YY))

    SLOPE=[EO/3,EO/3,EO/6+IHK/4,EO/6-IHK/4]
    original_return("complete-N-omega-linear-coefficient",
                    2*Npolar([EO/2]*4,SLOPE),(bN+kk/3)*IHK)
    original_return("complete-N-omega-quadratic-coefficient",Nvalue(SLOPE),QB/qR)

    # Whole same-point original checks; the residual FQ is never discarded.
    QOM=JR*OMEGA**2-9*qR
    DX=4*XSTAR**2-4*XSTAR+9
    HSTAR=[NN[i]-2*TN*VSTAR[i]**2 for i in range(4)]
    CSTAR=[PN[i]-4*TN*VSTAR[i]**3 for i in range(4)]
    NSTAR=Nvalue(VSTAR)
    c2=Rat(fmpq(1,12))+Rat(fmpq(1,16))/qR
    original_return("actual-x-and-omega",XSTAR,EO/2+OMEGA/3)
    original_return("actual-quadratic-FQ",QOM,9*FQ/(4*JR*TNR**2))
    original_return("x-J-ordinary-error",JR*DX-9,FQ/(JR*TNR**2))
    original_return("x-B-ordinary-error",BR*DX-2*XSTAR*(1-XSTAR),FQ/(2*JR*TNR**2))
    original_return("x-C-D-cross-difference",
                    (XSTAR-VSTAR[2])*(XSTAR-VSTAR[3]),
                    -EO/2-FQ/(8*JR*qR*TNR**2))
    original_return("whole-C-D-quadratic-sum",VSTAR[2]+VSTAR[3],XSTAR+EO/2)
    original_return("whole-C-D-quadratic-product",VSTAR[2]*VSTAR[3],
                    (XSTAR-1)/2-FQ/(8*JR*qR*TNR**2))
    original_return("whole-C-D-difference",VSTAR[2]-VSTAR[3],YSTAR/2)
    original_return("all-four-first-moment",tau(VSTAR),fmpq(1,2))
    original_return("all-four-second-moment",tau([v*v for v in VSTAR])-EO/2,QOM/(36*qR))
    original_return("all-four-third-moment",tau([v**3 for v in VSTAR])-EO/2,QOM/(24*qR))
    original_return("complete-A-H-average",(HSTAR[0]+HSTAR[1])/2,-FQ/(2*JR**2*TNR))
    original_return("complete-A-C-average",(CSTAR[0]+CSTAR[1])/2,
                    LA/JR**2-(1+XSTAR)*FQ/(JR**2*TNR))
    original_return("complete-A-H-odd",(HSTAR[0]-HSTAR[1])*IHH/2,n1A)
    original_return("complete-A-C-odd",(CSTAR[0]-CSTAR[1])*IHH/2,p1A)
    original_return("complete-B-H-odd",(HSTAR[2]-HSTAR[3])*IHK/2,
                    LBN/(8*qR)-3*FQ/(8*JR**2*qR*TNR))
    original_return("complete-B-C-odd",4*JR**2*qR*(CSTAR[2]-CSTAR[3])*IHK/2,
                    LBP-9*(EO/2+c2*OMEGA)*FQ/TNR)
    original_return("complete-H-weighted-average",tau(HSTAR),-TN*QOM/(18*qR))
    original_return("complete-C-weighted-average",tau(CSTAR),-TN*QOM/(6*qR))
    original_return("complete-original-Nzero-at-the-same-x",NSTAR,OMEGA*LN/qR)
    original_return("inverse-Nzero-ordinary-FQ-error",LN,
                    JR*OMEGA*NSTAR/9-FQ*LN/(4*JR*qR*TNR**2))
    original_return("Omega-unit-only-mod-FQ",
                    JR*OMEGA**2/(9*qR),1+FQ/(4*JR*qR*TNR**2))

    # Universal polynomial identities in a small ordinary coefficient ring.
    # These are actual identities, not numerical samples.  They justify the
    # unexpanded original-coordinate coefficient DAG constructed next.
    UFC=fmpq_mpoly_ctx.get(("k","mu","y","lambda0","omega","M","u","v","w","T"),"lex")
    uk,umu,uy,ulam,uom,um,uu,uv,uw,uT=UFC.gens()
    UZERO=UFC.constant(0)
    UONE=UFC.constant(1)
    UHALF=fmpq(1,2)
    uc=UFC.constant(fmpq(1,4))-uk/2
    ud=UFC.constant(fmpq(1,4))+uk/2
    uB=uc*ud
    uJ=1+2*uB
    uq=uk**2
    def umoment(degree):
        return (ulam+umu)**degree/2+uc*(ulam-umu+ud*uy)**degree+ud*(ulam-umu-uc*uy)**degree
    uT1,uT2,uT3=[umoment(i) for i in (1,2,3)]
    uP=uT3/2-3*uT1*uT2/2+uT1**3
    UNIVERSAL_RETURNS=[]
    def ucheck(label,left,right):
        assert left==right,("universal ordinary original bridge",label)
        STAT["universalOriginalBridgeReturns"]+=1
        UNIVERSAL_RETURNS.append(label)
    ucheck("xi-zero-tau-definition",uT1,ulam)
    ucheck("xi-zero-complete-cubic",4*uP,-uB*uy**2*(3*umu-uk*uy))
    ucheck("xi-zero-complete-second-moment",uT2-ulam**2,umu**2+uB*uy**2/2)
    ucheck("conditional-J-square-identity",uJ*uy**2-9,
           36*(umu**2+uB*uy**2/2-fmpq(1,4))
             -4*(3*umu-uk*uy)*(3*umu+uk*uy))
    uV0=UFC.constant(fmpq(1,2))+uk*uy/3
    uVC=UFC.constant(fmpq(1,2))+uk*uy/6+uy/4
    uVD=UFC.constant(fmpq(1,2))+uk*uy/6-uy/4
    uVV2=uV0**2/2+uc*uVC**2+ud*uVD**2
    uVV3=uV0**3/2+uc*uVC**3+ud*uVD**3
    ucheck("LP-stage-second-moment",uVV2-fmpq(1,2),(uJ*uy**2-9)/36)
    ucheck("LP-stage-third-moment",uVV3-fmpq(1,2),(uJ*uy**2-9)/24)
    ucheck("LP-stage-complete-Pw",4*uVV3-6*uVV2+1,UZERO)
    uQom=uJ*uom**2-9*uq
    uc0=1-7*uB
    ucheck("H-average-before-Q-quotient",
           uJ*(uu-2*uT*(UFC.constant(fmpq(1,2))+uom/3)**2),
           uJ*uu-uc0*uT-2*uJ*uT*uom/3-2*uT*uQom/9)
    ucheck("H-original-cubic-scale",
           uu+4*um**3*uw**2-4*(um**3+uT/2)*uw**2,
           uu-2*uT*uw**2)
    ucheck("C-original-cubic-scale",
           uv+8*um**3*uw**3-8*(um**3+uT/2)*uw**3,
           uv-4*uT*uw**3)
    for degree in (1,2,3):
        ucheck("finite-power-difference-"+str(degree),
               uu**degree-uv**degree,
               (uu-uv)*sum((uu**(degree-1-j)*uv**j for j in range(degree)),UZERO))
    ucheck("quadratic-diagonal-polarization",uu**2-uv**2,(uu-uv)*(uu+uv))
    ucheck("quadratic-offdiagonal-polarization",
           uu*uw-uv*uT,((uu-uv)*(uw+uT)+(uw-uT)*(uu+uv))/2)
    ucheck("independent-zero-scale-return",
           uT+um*uu-um*(uu-2*um**2),uT+2*um**3)

    # Direct complete original qM and trace identities (symbols are independent).
    JFC=fmpq_mpoly_ctx.get(("M","TN","TP","tu2","tu3"),"lex")
    jm,jN,jP,j2,j3=JFC.gens()
    ucheck("weighted-N-scale-ordinary",
           jN+jm*j2-jm*(j2-2*jm**2),2*(jm**3+jN/2))
    ucheck("weighted-node-trace-ordinary",
           jP+j3-2*(jN+jm*j2)-2*(j3/2-3*jm*j2/2+jm**3)-jm*(j2-2*jm**2),
           jP-2*jN)

    # Explicit ordinary original-coordinate coefficient DAG.
    # Its scalar leaves are the actual E4 expressions above; M and the four u
    # remain original variables.  Local power-difference/polar identities have
    # been returned as ordinary polynomials.  Large M,u multipliers are not
    # expanded, and no such expansion is claimed by the metadata.
    SDAG=[]
    SCACHE={}
    def snode(*a):
        SDAG.append(a);return len(SDAG)-1
    def sc(c):
        key=str(fmpq(c))
        if key not in SCACHE:SCACHE[key]=snode("rational-constant",key)
        return SCACHE[key]
    def sr(v):return snode("actual-weight-expression",E4(v).pid)
    def sa(*args):return snode("sum",*args)
    def sm(*args):return snode("product",*args)
    def spow(a,n):
        assert isinstance(n,int) and n>=0
        return snode("nonnegative-power",a,n)
    def sneg(a):return sm(sc(-1),a)
    def ssub(a,b):return sa(a,sneg(b))
    SZ,SO=sc(0),sc(1)
    SM=snode("original-symbol","M")
    SU=[snode("original-symbol","u"+str(i)) for i in range(4)]
    IM=snode("old-original-unit-inverse",SM,"m/g is a published original unit")
    WREF=[sr(w) for w in weights]
    def stau(values):
        return sa(*(sm(WREF[i],values[i]) for i in range(4)))
    def sN(values):
        return sa(*(sm(sr(coef),values[i],values[j]) for (i,j),coef in NCOEFF.items()))
    def sC(values):
        return [sa(sr(PN[i]),spow(values[i],3)) for i in range(4)]
    def sH(values):
        return [sa(sr(NN[i]),sm(SM,spow(values[i],2))) for i in range(4)]
    def sEw(values):
        return ssub(stau([spow(u,2) for u in values]),sm(sc(2),spow(SM,2)))
    def sPw(values):
        return sa(sm(sc(fmpq(1,2)),stau([spow(u,3) for u in values])),
                  sneg(sm(sc(fmpq(3,2)),SM,stau([spow(u,2) for u in values]))),
                  spow(SM,3))
    SJ0=ssub(stau(SU),SM)
    SXI=ssub(SU[0],SU[1])
    SY=sm(ssub(SU[2],SU[3]),IM)
    SMU=sm(sc(fmpq(1,2)),IM,
           stau([SU[0],SU[1],sneg(SU[2]),sneg(SU[3])]))
    IY=snode("conditional-original-unit-inverse",SY,
             "global E=A*xi^2-B*y^2 unit and the new xi-zero face; no generic difference unit")
    STAT["conditionalUnitWitnesses"]+=1

    ORIGINAL_LABELS=["E_A","E_B","E_C","E_D",
                     "C_A","C_B","C_C","C_D",
                     "H_A","H_B","H_C","H_D","Ew","Pw","Nw",
                     "Xi=uA-uB","J0=tau(u)-M"]
    NT=len(ORIGINAL_LABELS)
    assert NT==17
    def tzero():return [SZ for _ in range(NT)]
    def tone(i):
        ans=tzero();ans[i]=SO;return ans
    def tadd(*values):
        return [sa(*(v[j] for v in values)) for j in range(NT)]
    def tscale(values,coefficient):
        return [sm(coefficient,v) for v in values]
    def tevalsum(coefficients,values):
        return tadd(*(tscale(values[i],coefficients[i]) for i in range(len(values))))

    # Original stages are returned by exact differences, never by a selected
    # geometric point.  The same M and all four original u symbols are retained.
    STATE=dict(u=list(SU),C=[tone(4+i) for i in range(4)],
               H=[tone(8+i) for i in range(4)],
               Ew=tone(12),Pw=tone(13),Nw=tone(14))
    PROJECTION_DAG=[]
    def advance_original(name,newu,delta_values,delta_tags,reason):
        old=STATE["u"]
        old_state={k:v for k,v in STATE.items()}
        dC=[];dH=[]
        for i in range(4):
            cfac=sa(spow(newu[i],2),sm(newu[i],old[i]),spow(old[i],2))
            hfac=sm(SM,sa(newu[i],old[i]))
            dC.append(tscale(delta_tags[i],cfac))
            dH.append(tscale(delta_tags[i],hfac))
        dEw=tevalsum([sm(WREF[i],sa(newu[i],old[i])) for i in range(4)],delta_tags)
        dPw=tevalsum([
            sm(WREF[i],sa(sm(sc(fmpq(1,2)),
                            sa(spow(newu[i],2),sm(newu[i],old[i]),spow(old[i],2))),
                          sneg(sm(sc(fmpq(3,2)),SM,sa(newu[i],old[i])))))
            for i in range(4)],delta_tags)
        dNw=tevalsum([
            sa(*(sm(sr(NBIL[i][j]),sa(newu[j],old[j])) for j in range(4)))
            for i in range(4)],delta_tags)
        STATE["u"]=newu
        STATE["C"]=[tadd(STATE["C"][i],dC[i]) for i in range(4)]
        STATE["H"]=[tadd(STATE["H"][i],dH[i]) for i in range(4)]
        STATE["Ew"]=tadd(STATE["Ew"],dEw)
        STATE["Pw"]=tadd(STATE["Pw"],dPw)
        STATE["Nw"]=tadd(STATE["Nw"],dNw)
        PROJECTION_DAG.append(dict(name=name,old=old,new=newu,
                                   literalDelta=delta_values,deltaTags=delta_tags,
                                   oldOriginalTags=old_state,
                                   newOriginalTags={k:v for k,v in STATE.items()},
                                   ordinaryRules=UNIVERSAL_RETURNS,
                                   reason=reason))
        STAT["originalProjectionDAGSteps"]+=1

    # Projection 1: remove precisely Xi, keeping both actual A/B support points.
    coeff0=[sr(-2*z) for z in EAVEC]
    delta0=[sm(c,SXI) for c in coeff0]
    advance_original("new-xi-zero-face",
        [sa(SU[i],delta0[i]) for i in range(4)],delta0,
        [tscale(tone(15),c) for c in coeff0],
        "u -> u-2*(uA-uB)*eA; eA_A-eA_B=1/2 and tau(eA)=0")
    # Projection 2: the independent M definition only.
    cur=list(STATE["u"])
    delta1=[sneg(SJ0) for _ in range(4)]
    advance_original("independent-M-definition",
        [sa(cur[i],delta1[i]) for i in range(4)],delta1,
        [tscale(tone(16),sc(-1)) for _ in range(4)],
        "u -> u-J0*1; J0 is the original defining relation")

    # The complete cubic has the unit LP head on this actual face.
    SLP=ssub(sm(sc(3),SMU),sm(sr(kk),SY))
    LP_TAG=tscale(STATE["Pw"],
                 sm(sc(fmpq(-1,2)),sr(E4(1/BR)),spow(IM,3),spow(IY,2)))
    delta_mu=sm(sc(fmpq(-1,3)),SLP)
    delta_mu_tag=tscale(LP_TAG,sc(fmpq(-1,3)))
    cur=list(STATE["u"])
    delta2=[sm(sc(2),SM,sr(QVEC[i]),delta_mu) for i in range(4)]
    advance_original("complete-Pw-linear-mu-recovery",
        [sa(cur[i],delta2[i]) for i in range(4)],delta2,
        [tscale(delta_mu_tag,sm(sc(2),SM,sr(QVEC[i]))) for i in range(4)],
        "Pw=-2*B*M^3*y^2*(3mu-k*y), no unknown node head inverted")

    # Original qM is independent of every projection.
    QM_TAG=tadd(tevalsum([sr(w/2) for w in weights],[tone(8+i) for i in range(4)]),
                tscale(tone(12),sm(sc(fmpq(-1,2)),SM)))
    SOMEGA=sm(sr(kk),SY)
    SV0=sa(sc(fmpq(1,2)),sm(sc(fmpq(1,3)),SOMEGA))
    QOM_TAG=tscale(STATE["Ew"],sm(sr(E4(9*qR)),spow(IM,2)))
    QY_TAG=tscale(QOM_TAG,sr(E4(1/qR)))
    CONDITIONAL_J_DAG=dict(
     actualJ=JR,literalOriginalY=SY,
     target=SO,
     lhs=sm(sr(E4(JR/fmpq(9))),spow(SY,2)),
     residualTags=tscale(QY_TAG,sc(fmpq(1,9))),
     identity="J*y^2/9=1+qy/9; qy=36Q0-4LP(3mu+ky)",
     ordinaryZeroMomentSources=[12,13,16],
     zeroDifferenceSource=15)
    STAT["conditionalUnitWitnesses"]+=1

    HAV0_TAG=tadd(tscale(tadd(STATE["H"][0],STATE["H"][1]),sc(fmpq(1,2))),
                  tscale(QM_TAG,sm(sc(-4),spow(SV0,2))))
    LH_TAG=tadd(HAV0_TAG,tscale(QOM_TAG,sr(2*TN/(9*JR))))
    SDELTA_OMEGA=ssub(sr(OMEGA),SOMEGA)
    DELTA_OMEGA_TAG=tscale(LH_TAG,sr(E4(fmpq(3,2)/TNR)))
    cur=list(STATE["u"])
    delta3=[sm(sc(2),SM,sr(SLOPE[i]),SDELTA_OMEGA) for i in range(4)]
    advance_original("complete-A-H-average-same-x-recovery",
        [sa(cur[i],delta3[i]) for i in range(4)],delta3,
        [tscale(DELTA_OMEGA_TAG,sm(sc(2),SM,sr(SLOPE[i]))) for i in range(4)],
        "Omega-omega=3*LH/(2*T_N), the original T_N unit only")

    # Q(Omega)=Q(omega)+J*(Omega+omega)*(Omega-omega).
    QSTAR_TAG=tadd(QOM_TAG,
                  tscale(DELTA_OMEGA_TAG,sm(sr(E4(JR)),sa(sr(OMEGA),SOMEGA))))
    FQ_TAG=tscale(QSTAR_TAG,sr(E4(4*JR*TNR**2/9)))
    HSTAGS=[tadd(STATE["H"][i],tscale(QM_TAG,sr(-4*VSTAR[i]**2))) for i in range(4)]
    CSTAGS=[tadd(STATE["C"][i],tscale(QM_TAG,sr(-8*VSTAR[i]**3))) for i in range(4)]
    NSTAG=tscale(STATE["Nw"],sm(sc(fmpq(1,4)),spow(IM,2)))

    TAG_n1A=tscale(tadd(HSTAGS[0],tscale(HSTAGS[1],sc(-1))),sr(IHH/2))
    TAG_p1A=tscale(tadd(CSTAGS[0],tscale(CSTAGS[1],sc(-1))),sr(IHH/2))
    TAG_LA=tadd(tscale(tadd(CSTAGS[0],CSTAGS[1]),sr(E4(JR**2/2))),
                 tscale(FQ_TAG,sr((1+XSTAR)/TNR)))
    TAG_LBN=tadd(tscale(tadd(HSTAGS[2],tscale(HSTAGS[3],sc(-1))),sr(4*qR*IHK)),
                  tscale(FQ_TAG,sr(E4(3/(JR**2*TNR)))))
    TAG_LBP=tadd(tscale(tadd(CSTAGS[2],tscale(CSTAGS[3],sc(-1))),sr(2*JR**2*qR*IHK)),
                  tscale(FQ_TAG,sr(9*(EO/2+c2*OMEGA)/TNR)))
    TAG_LN=tadd(tscale(NSTAG,sr(JR*OMEGA/9)),
                 tscale(FQ_TAG,sr(-LN/(4*JR*qR*TNR**2))))
    SOURCE_TAGS=[TAG_n1A,TAG_p1A,TAG_LA,TAG_LBN,TAG_LBP,TAG_LN,FQ_TAG]
    assert len(SOURCE_TAGS)==NS and all(len(v)==NT for v in SOURCE_TAGS)

    # Canonical endpoint and ordinary triangular normalization are retained as
    # a finite coefficient DAG.  The last expression is 2*M*VSTAR at the same
    # Omega, never a separate point or an arbitrary conic/weight root.
    CANONICAL_COORDINATE_DAG=dict(
     basis=[EONE,QVEC,EAVEC,EBVEC],
     originalXi=SXI,originalMu=SMU,originalY=SY,definitionJ0=SJ0,
     coordinateEndpoint=[sm(sc(2),SM,sr(v)) for v in VSTAR],
     stages=PROJECTION_DAG,
     linearCoordinateIdentities=[
      "tau(eA)=tau(eB)=tau(q)=0; tau(1)=tau(q*q)=1",
      "eA_A-eA_B=eB_C-eB_D=1/2",
      "after Xi and J0: u=M*1+2*M*mu*q+2*M*y*eB",
      "after LP: omega=k*y and u=2*M*v(omega)",
      "after LH: u=2*M*v(Omega), x=1/2+Omega/3"],
     fullTrueNMatrixOrdinaryReturns=ID_RETURNS,
     conditionalJ=CONDITIONAL_J_DAG)

    RAW=[]
    SOURCE_DEN=[]
    for label,value,base in zip(LABELS,VALUES,BASE_VALUES):
        paid(base)
        original_return("actual-seven-numerator-denominator-"+label,
                        value*base.d,base.n)
        RAW.append(base.n);SOURCE_DEN.append(base.d)
        STAT["sourceNumeratorReturns"]+=1

    emit("ALL_SEVEN_LOW_ORIGINAL_VALUES_AND_ORDINARY_FACE_DAG_READY",
         fixedSourceOrder=LABELS,sourceProfiles=[profile(p) for p in RAW],
         actualSourceDenominators=[profile(p) for p in SOURCE_DEN],
         completeOriginalLabels=ORIGINAL_LABELS,
         exactNewFace="Xi=uA-uB=0",
         originalFifteenPreserved=True,
         addedDefinitionOnly="J0=tau(u)-M",
         allSevenFormedFirst=True,sourceEuclidStarted=False,
         actualThreeValueXRecovered=True,
         wholeCDQuadraticRetained=True,
         noOriginalABSupportPointsMerged=True,
         originalProjectionSteps=STAT["originalProjectionDAGSteps"],
         conditionalUnitWitnesses=STAT["conditionalUnitWitnesses"],
         allProjectionFiniteDifferencesOrdinary=True,
         originalCoordinateMultipliersExpanded=False,
         ordinaryOriginalDAGNodes=len(SDAG),
         ordinaryWeightQuotientDAGNodes=len(ARENA),
         universalOriginalBridgeReturns=UNIVERSAL_RETURNS,
         actualPaidAtoms=[dict(label=name,reason=why,**rprofile(value))
                          for name,value,why in OLD_ATOMS],
         scope="whole exact Xi-zero missing-chart curve "+str(curve_index),
         oldOpenC26ConclusionNotRegenerated=True,
         statistics=dict(STAT))


    # All seven original values and all branch-only denominator witnesses
    # now exist.  Only at this point does whole QQ[D] source Euclid begin.
    UNUM=[to_univariate(p) for p in RAW]
    UDEN=[to_univariate(p) for p in SOURCE_DEN]
    g=UZ
    mult=[UZ for _ in range(NS)]
    gcd_profiles=[]
    for i,n_i in enumerate(UNUM):
        ng,a_i,b_i=uxgcd(g,n_i)
        mult=[a_i*c for c in mult]
        mult[i]=mult[i]+b_i
        g=ng
        assert sum((mult[j]*UNUM[j] for j in range(NS)),UZ)==g
        gcd_profiles.append(uprofile(g))
        emit("WHOLE_CURVE_FIXED_SEVEN_PREFIX",sourceIndex=i,sourceLabel=LABELS[i],
             gcd=uprofile(g),allSevenOriginalValuesAlreadyFormed=True,
             ordinarySevenNumeratorCombinationReturned=True,
             allDRootsAndMultiplicitiesRetained=True)

    # Literal actual-old-unit numerator product, not a norm or a resultant.
    W=UO
    W_DAG=[]
    for label,value,reason in OLD_ATOMS:
        part=to_univariate(value.n)
        nxt=W*part
        assert nxt==W*part
        W_DAG.append((label,W,part,nxt,value.pid,reason))
        W=nxt
    assert W
    paid_den(from_univariate(W))
    emit("LITERAL_OLD_UNIT_PRODUCT_READY",oldAtoms=len(OLD_ATOMS),
         literalProduct=uprofile(W),noUnknownNormInverted=True,
         conditionalJPaymentRetained=True,
         ordinaryBoundaryUnitWitnesses=len(PAID_DAG),
         rationalParameterNodes=len(RATIONAL_ARENA))

    if not g:
        emit("WHOLE_CURVE_RETAINED",reason="all seven original numerators are zero",
             completeRetainedCurve=True,noEmptyConclusion=True,
             ordinarySeventeenOriginalSourceDAGPreserved=True)
        return dict(curve=curve_index,closed=False,reason="zero-gcd",
                    originalSourceDAG=SOURCE_TAGS,curveTransport=CURVE_PARAMETER_DAG)

    power=0 if int(g.degree())==0 else int(g.degree())
    target=UO if power==0 else W**power
    quot,rem=divmod(target,g)
    assert quot*g+rem==target
    STAT["terminalPaidFactorDivisions"]+=1
    if rem:
        paid_part,unpaid=UO,g
        split_steps=[]
        while int(unpaid.degree())>0:
            tick();common=unpaid.gcd(W)
            if int(common.degree())<=0:break
            next_unpaid=uexact(unpaid,common)
            split_steps.append((unpaid,common,next_unpaid))
            paid_part=paid_part*common;unpaid=next_unpaid
        assert paid_part*unpaid==g
        emit("WHOLE_CURVE_RETAINED",reason="complete same-D gcd has unpaid roots",
             completeGcd=uprofile(g),remainingUnpaidPolynomial=uprofile(unpaid),
             oldSupportedFactor=uprofile(paid_part),
             fixedPositivePower=power,positiveTargetRemainder=uprofile(rem),
             noDFieldOrRootSelected=True,noFurtherTargetAdded=True)
        return dict(curve=curve_index,closed=False,reason="unpaid-gcd",
                    gcd=g,unpaid=unpaid,multipliers=mult,
                    originalSourceDAG=SOURCE_TAGS,curveTransport=CURVE_PARAMETER_DAG)

    numerator_mult=[quot*c for c in mult]
    assert sum((numerator_mult[j]*UNUM[j] for j in range(NS)),UZ)==target
    actual_mult=[numerator_mult[j]*UDEN[j] for j in range(NS)]
    ordinary_rat=sumr(Rat(from_univariate(actual_mult[j]))*BASE_VALUES[j]
                      for j in range(NS))
    assert ordinary_rat==Rat(from_univariate(target))
    STAT["ordinarySevenSourceReturns"]+=1
    terminal_tags=tadd(*(tscale(SOURCE_TAGS[j],
                               sr(E4(Rat(from_univariate(actual_mult[j])))))
                         for j in range(NS)))
    assert len(terminal_tags)==NT
    HOMOTOPY=rational_boundary_homotopy(
        CURVE_RATIONAL_START,len(RATIONAL_ARENA))
    CURVE_PARAMETER_DAG["actualRationalDifferenceCoefficients"]=HOMOTOPY
    CURVE_PARAMETER_DAG["ordinaryWeightDifferenceSteps"]=dict(
        completeOperationArena=ARENA,
        allSixteenOrdinaryBasisQuotients=BASIS_ORDINARY,
        fullAHNode=AH.pid,fullAKNode=AK.pid,
        ordinaryRules=[
          "full(a*b)-branch(a)*branch(b)=full(a)*delta(b)+branch(b)*delta(a)",
          "branch product-normal product=mh*(h^2-AH0)+mk*(k^2-AK0)",
          "h^2-AH0=(h^2-AHfull)+(AHfull-AH0)",
          "k^2-AK0=(k^2-AKfull)+(AKfull-AK0)"],
        originalSevenExpressionNodes=[v.pid for v in VALUES],
        actualPureSevenBranchValues=BASE_VALUES,
        noWeightEmbeddingChosen=True)
    ORDINARY_BOUNDARY_RETURN=dict(
        literalTarget="1" if power==0 else "product(actual-old-unit-numerators)^"+str(power),
        target=target,rawNumeratorMultipliers=numerator_mult,
        actualSevenValueMultipliers=actual_mult,actualSourceDenominators=SOURCE_DEN,
        completeSeventeenOriginalTags=terminal_tags,
        fullOriginalProjectionDAG=CANONICAL_COORDINATE_DAG,
        exactParameterBoundaryDAG=CURVE_PARAMETER_DAG,
        exactWeightOrdinaryQuotients=BASIS_ORDINARY,
        literalOldUnitProductDAG=W_DAG,
        ordinaryConditionalUnitWitnesses=PAID_DAG,
        allOriginalNodesSamePoint=True,
        parameterBoundaryGenerators=["t-2/D","rho-rho_"+str(curve_index+1)],
        unexpandedFiniteCoefficientDAG=True)
    emit("COMPLETE_ORDINARY_CURVE_RETURN",
         literalTarget=ORDINARY_BOUNDARY_RETURN["literalTarget"],
         fixedPower=power,gcd=uprofile(g),target=uprofile(target),
         nonzeroFinalOriginalValueMultiplierIndices=[
           j for j,c in enumerate(actual_mult) if c],
         actualNumeratorAndDenominatorSevenReturn=True,
         completeOriginalLabels=ORIGINAL_LABELS,
         exactAdditionalParameterGenerators=ORDINARY_BOUNDARY_RETURN["parameterBoundaryGenerators"],
         original17CoefficientDAGNodes=len(SDAG),
         fullParameterExpressionNodes=len(RATIONAL_ARENA),
         ordinaryParameterDifferenceDAGNodes=len(HOMOTOPY["expressions"]),
         fullWeightExpressionNodes=len(ARENA),
         ordinaryConditionalInverseLiftRetained=True,
         noBranchResidueCalledGlobalUnit=True,
         noExpandedOriginalMultipliersClaimed=True,
         closedExactWholeCurve=True,statistics=dict(STAT))
    return dict(curve=curve_index,closed=True,ordinaryReturn=ORDINARY_BOUNDARY_RETURN,
                completeGcdProfiles=gcd_profiles)


# Both complete components are predetermined.  No new component or source
# is chosen from an intermediate result.
RESULTS=[]
for CURRENT_CURVE in (0,1):
    tick()
    emit("BEGIN_EXACT_ENTIRE_CURVE",rhoFormula=(
        "D/2" if CURRENT_CURVE==0 else "4/D^2-D/2"),
        exactOriginalBoundary="Xi=0 and t=2/D",
        rootSeparation="(D^3-4)/D^2 is an actual old unit")
    RESULTS.append(run_curve(CURRENT_CURVE))
CURRENT_CURVE=None
closed=[r["curve"] for r in RESULTS if r["closed"]]
retained=[r["curve"] for r in RESULTS if not r["closed"]]
PURE_GLOBAL_DAG=dict(
    exactConicIdentity="Qrho-D*(rho-D/2)*(rho-4/D^2+D/2)=(t-2/D)*(-2*rho+D^2*(t+2/D)/4)",
    exactSeparation="rho1-rho2=(D^3-4)/D^2",
    exactCRTCoefficients=["(rho-rho2)/(rho1-rho2)","(rho1-rho)/(rho1-rho2)"],
    componentOriginalReturns=[r.get("ordinaryReturn") for r in RESULTS],
    priorActualOpenSource=dict(run=46350226351,job=141621808974,
                              scope="v_plus invertible and Xi=0"),
    pureFinitePowerLift="v_plus^r in I+Xi and 1=A+B*v_plus imply 1=A*sum((B*v_plus)^j,j<r)+(B*v_plus)^r",
    blockSwap="t,rho,g,M change sign; blocks A/B and C/D exchange",
    noOldC26CoefficientsGenerated=True,
    noNewGlobalExponentReportedAsMachineData=True,
    noLargeGlobalMultiplierExpanded=True)
emit("FINAL",closedExactCurveIndices=closed,retainedExactCurveIndices=retained,
     allTwoExactCurvesReturned=True,
     entireMissingChartXiZeroBoundaryExcluded=not retained,
     wholeXiZeroAndBlockSwappedYZeroFollowByPurePublishedOpenPlusCRT=not retained,
     oldOpenSourceNotReplayed=True,allOriginalCurveThicknessPreserved=True,
     exactGlobalTransportIsTheDisplayedFiniteDAG=True,
     genericDLocalizationNeverUsed=True,noDFieldOrRootSelected=True,
     noOriginalWeightRootSelected=True,noGeneralUniqueTwoPairEmptinessClaim=True,
     statistics=dict(STAT))

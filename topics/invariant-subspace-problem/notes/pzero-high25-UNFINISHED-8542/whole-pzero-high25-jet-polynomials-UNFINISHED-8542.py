# Relative sparse polynomials for the whole high-jet return. A coefficient
# whose numerator vanishes in a residue algebra is still a complete fraction
# with its ordinary D*raw-N parent. Only literal absent powers are omitted.
def make_jet_polynomials(runtime,ordinary,finite,transport,payments,ring,physical_points,chart_label):
    FF=finite["FiniteFraction"]
    zero,one,expr=ordinary["zero"],ordinary["one"],ordinary["expr"]
    points=tuple(expr(v) for v in physical_points)
    n=len(points)
    empty_exp=(0,)*n
    class JetPolynomial:
        __slots__=("terms",)
        def __init__(self,terms):self.terms=terms
        def __neg__(self):
            return JetPolynomial({k:-v for k,v in self.terms.items()})
        def __add__(self,b):
            t=dict(self.terms)
            for k,v in lift(b).terms.items():t[k]=t[k]+v if k in t else v
            return JetPolynomial(t)
        __radd__=__add__
        def __sub__(self,b):return self+(-lift(b))
        def __rsub__(self,b):return lift(b)+(-self)
        def __mul__(self,b):
            t={}
            for k,a in self.terms.items():
                for r,c in lift(b).terms.items():
                    power=tuple(i+j for i,j in zip(k,r))
                    val=a*c
                    t[power]=t[power]+val if power in t else val
            return JetPolynomial(t)
        __rmul__=__mul__
        def __pow__(self,h):
            assert type(h) is int and h>=0
            result=lift(1)
            a=self
            while h:
                if h%2:result=result*a
                h//=2
                if h:a=a*a
            return result
        def __truediv__(self,q):
            assert isinstance(q,(int,runtime["fmpq"])) and q
            return JetPolynomial({k:v/q for k,v in self.terms.items()})
        def paid_divide(self,scalar,name):
            assert isinstance(scalar,FF) and scalar.ring is ring
            origin=runtime["unit_origin"](name,scalar)
            return JetPolynomial({k:v.divide(scalar,origin) for k,v in self.terms.items()})
    def lift(x):
        if isinstance(x,JetPolynomial):return x
        if isinstance(x,FF):
            assert x.ring is ring
            return JetPolynomial({empty_exp:x})
        assert isinstance(x,(int,runtime["fmpq"]))
        if not x:return JetPolynomial({})
        return JetPolynomial({empty_exp:FF(ring,x)})
    variables=tuple(JetPolynomial({tuple(int(i==j) for i in range(n)):FF(ring,1)})
                    for j in range(n))
    def monomial(powers):
        return ordinary["productx"](p**e for p,e in zip(points,powers))
    def value(f):
        return ordinary["sumx"](transport["transport"]((c,))[0]["raw"]*monomial(e)
                                for e,c in sorted(f.terms.items()))
    def ordinary_zero(f,role):
        result=transport["zeroCertificate"]()
        coefficient_returns=[]
        for exponent,coefficient in sorted(f.terms.items()):
            runtime["tick"]()
            assert not coefficient.n,(role,exponent,"uncancelled finite coefficient")
            v=transport["transport"]((coefficient,))[0]
            d=payments["denominator"](coefficient)
            assert v["num"].i==zero.i and d["operand"].i==v["den"].i
            c=v["error"].scale(d["witness"])+d["error"].scale(v["raw"])
            c.bind(v["raw"],(chart_label,role,exponent),
                   "w*(D*raw-0)+(1-wD)*raw with actual denominator payment",
                   dict(fraction=v,denominator=d,fullExponent=exponent))
            result=result+c.scale(monomial(exponent))
            coefficient_returns.append(dict(exponent=exponent,fraction=coefficient,
                    physicalCoefficient=v["raw"],fee=c,denominator=d))
        result.bind(value(f),(chart_label,role),"evaluate each positively returned coefficient",
                    dict(physicalPoints=points,allMonomials=f.terms,cofactors=coefficient_returns))
        return result
    def diff(left,right,role):
        left,right=lift(left),lift(right)
        f=left-right
        c=ordinary_zero(f,role)
        c.bind(value(left)-value(right),(chart_label,role,"coordinate-difference"),
               "literal coefficientwise sparse subtraction, before or after substitution",
               dict(left=left,right=right,difference=f,physicalPoints=points,positiveFee=c.value))
        return c
    return dict(lift=lift,variables=variables,value=value,ordinaryZero=ordinary_zero,
                difference=diff,points=points,JetPolynomial=JetPolynomial)

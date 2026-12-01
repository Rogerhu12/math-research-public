# Polynomials in actual low Gram, jet and position entries with scoped
# nonreduced coefficients. Positive physical inverse pairs may be reduced
# only with the literal ordinary error attached to that particular pair.
def make_scoped_relative_polynomials(runtime,ordinary,scope,values,points,chart):
    zero,one,expr=ordinary["zero"],ordinary["one"],ordinary["expr"]
    sm,prod=ordinary["sumx"],ordinary["productx"]
    C=ordinary["Certificate"];E=scope.E
    rows,labels=scope.idem_error.generators,scope.idem_error.labels
    pt=tuple(expr(a) for a in points);n=len(pt);ez=(0,)*n
    coerce=values["coerce"];V=values["Value"]
    inverse_pairs=[]
    def blank():return C(rows,labels)
    class Poly:
        __slots__=("terms",)
        def __init__(self,terms):self.terms=terms
        def __neg__(self):return Poly({e:-a for e,a in self.terms.items()})
        def __add__(self,z):
            terms=dict(self.terms)
            for e,a in lift(z).terms.items():terms[e]=terms[e]+a if e in terms else a
            return Poly(terms)
        __radd__=__add__
        def __sub__(self,z):return self+(-lift(z))
        def __rsub__(self,z):return lift(z)+(-self)
        def __mul__(self,z):
            terms={}
            for e,a in self.terms.items():
                for f,b in lift(z).terms.items():
                    k=tuple(i+j for i,j in zip(e,f));c=a*b
                    terms[k]=terms[k]+c if k in terms else c
            return Poly(terms)
        __rmul__=__mul__
        def __pow__(self,k):
            assert type(k) is int and k>=0
            out=lift(1);f=self
            while k:
                if k%2:out=out*f
                k//=2
                if k:f=f*f
            return out
        def __truediv__(self,q):
            assert isinstance(q,(int,runtime["fmpq"])) and q
            return Poly({e:a/q for e,a in self.terms.items()})
    def lift(x):
        if isinstance(x,Poly):return x
        if isinstance(x,V):return Poly({ez:x})
        if isinstance(x,(int,runtime["fmpq"])) and not x:return Poly({})
        return Poly({ez:coerce(x)})
    var=tuple(Poly({tuple(int(i==j) for j in range(n)):coerce(1)}) for i in range(n))
    def mon(e):return prod(x**k for x,k in zip(pt,e) if k)
    def ev(p):return sm(a.raw*mon(e) for e,a in sorted(lift(p).terms.items()))
    def register_inverse(i,j,payment):
        assert 0<=i<n and 0<=j<n and i!=j
        assert payment["operand"].i==pt[i].i and payment["witness"].i==pt[j].i
        assert payment["error"].labels==labels
        assert payment["error"].value.i==(E*(one-pt[j]*pt[i])).i
        assert not {i,j}.intersection(k for a,b,_ in inverse_pairs for k in (a,b))
        inverse_pairs.append((i,j,payment))
    def reduce_zero(p,role):
        p=lift(p);tot=blank();groups={};details=[]
        for ea,c in sorted(p.terms.items()):
            runtime["tick"]()
            ex=list(ea)
            for i,j,pay in inverse_pairs:
                h=min(ex[i],ex[j])
                if not h:continue
                ex[i]-=h;ex[j]-=h
                v=pt[i]*pt[j]
                geom=sm(v**k for k in range(h))
                old_fee=pay["error"].scale(-c.raw*mon(ex)*geom)
                tot=tot+old_fee
                details.append(dict(exponents=ea,pair=(i,j),cancelled=h,fee=old_fee,positive=pay))
            k=tuple(ex)
            groups[k]=groups[k]+c if k in groups else c
        for k,c in sorted(groups.items()):
            assert not c.finite and c.canonical.i==zero.i,(chart,role,k,"nonzero scoped coefficient")
            tot=tot+c.fee.scale(mon(k))
        tot.bind(E*ev(p),(chart,"ordinary-relative-polynomial",role),
            "pay each positive physical inverse cancellation, then every complete lower coefficient",
            dict(points=pt,polynomial=p,remainingCoefficients=groups,exactInverseErrors=details,
                 nonreducedScopedAlgebra=scope.kernel.ring.id,sourceScope=scope.origin))
        return tot
    def row(p,h,name,origin):
        p=lift(p)
        h.bind(E*ev(p),(chart,"scoped-relative-row",name),
               "evaluate the stated relative polynomial at the actual complete physical operands",
               dict(polynomial=p,allPoints=pt,source=origin))
        return dict(poly=p,fee=h,origin=origin,name=name)
    def derive(p,terms,name):
        p=lift(p);res=p;fee=blank();spec=[]
        for factor,source in terms:
            factor=lift(factor)
            assert source["fee"].labels==labels
            res=res-factor*source["poly"]
            fee=fee+source["fee"].scale(ev(factor));spec.append((factor,source))
        remainder=reduce_zero(res,name)
        return row(p,fee+remainder,name,dict(coefficientwise=remainder,inputs=spec,residual=res))
    def remove(p,weighted,payment,name):
        p=lift(p);v=ev(p)
        h=weighted["fee"].scale(payment["witness"])+payment["error"].scale(v)
        return row(p,h,name,dict(positiveWeighted=weighted,paidUnit=payment,target=v))
    def coefficient(p,j,k):
        terms={}
        for powers,a in lift(p).terms.items():
            if powers[j]!=k:continue
            norm=list(powers);norm[j]=0;terms[tuple(norm)]=a
        return Poly(terms)
    return dict(lift=lift,points=pt,variables=var,eval=ev,zero=reduce_zero,blank=blank,
                row=row,derive=derive,remove=remove,registerInverse=register_inverse,
                coefficient=coefficient)

# Whole p=0, full 25 actual sources: finite algebras and exact fractions.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.

def make_finite_algebras(runtime, arithmetic):
    remember = runtime["remember"]
    tick = runtime["tick"]
    CF = arithmetic["CF"]
    linear_columns = arithmetic["linear_columns"]
    serial = [0]
    def new_id():
        serial[0] += 1
        return serial[0]

    class FieldAlgebra:
        def __init__(self, field):
            self.field, self.dim, self.id = field, 1, new_id()
            self.zero, self.one = field.zero, field.one
            self.basis = (field.one,)
            remember("FIELD_ALGEBRA_DEFINITION",
                     dict(algebra=self.id,field=field.field_id,dimension=1))
        def coerce(self, value):
            return self.field.element(value)
        scalar = coerce
        def coords(self, value):
            return [self.coerce(value)]
        def from_coords(self, values):
            assert len(values)==1
            return self.coerce(values[0])

    class Tower:
        def __init__(self, parent, coefficients, name, origin):
            self.parent, self.field, self.id = parent,parent.field,new_id()
            self.coefficients = tuple(parent.coerce(x) for x in coefficients)
            assert len(self.coefficients)>=2
            assert self.coefficients[-1]==parent.one
            self.degree = len(self.coefficients)-1
            self.dim = self.degree*parent.dim
            self.name = name
            self.origin = origin
            self.zero = TowerElement(self,[])
            self.one = TowerElement(self,[parent.one])
            self.generator = TowerElement(self,[parent.zero,parent.one])
            basis = []
            for j in range(self.degree):
                for b in parent.basis:
                    values = [parent.zero for _ in range(j)]+[b]
                    basis.append(TowerElement(self,values))
            self.basis = tuple(basis)
            assert len(self.basis)==self.dim
            value = self.zero
            for c in reversed(self.coefficients):
                value = value*self.generator+self.coerce(c)
            assert not value
            remember("MONIC_TOWER_DEFINITION",
                     dict(algebra=self.id,parent=parent.id,field=self.field.field_id,
                          variable=name,degree=self.degree,dimension=self.dim,
                          coefficients=self.coefficients,basis=self.basis,
                          actualRelationValue=value,ordinaryOrigin=origin))
        def coerce(self, value):
            if isinstance(value,TowerElement) and value.ring is self:
                return value
            return TowerElement(self,[self.parent.coerce(value)])
        def scalar(self, value):
            return self.coerce(self.parent.scalar(value))
        def coords(self, value):
            value = self.coerce(value)
            answer = []
            for c in value.coefficients:
                answer.extend(self.parent.coords(c))
            assert len(answer)==self.dim
            return answer
        def from_coords(self, values):
            assert len(values)==self.dim
            n=self.parent.dim
            return TowerElement(self,[self.parent.from_coords(values[j*n:(j+1)*n])
                                      for j in range(self.degree)])
        def reduce(self, values):
            original = [self.parent.coerce(x) for x in values]
            out = list(original)
            while out and not out[-1]:
                out.pop()
            quotient = [self.parent.zero for _ in range(max(0,len(out)-self.degree))]
            while len(out)>self.degree:
                shift = len(out)-self.degree-1
                c = out[-1]
                quotient[shift] = quotient[shift]+c
                for j, a in enumerate(self.coefficients):
                    out[shift+j] = out[shift+j]-c*a
                while out and not out[-1]:
                    out.pop()
            while len(out)<self.degree:
                out.append(self.parent.zero)
            if any(quotient):
                rebuilt = [self.parent.zero for _ in range(
                    max(len(original),len(quotient)+self.degree))]
                for j,c in enumerate(out):
                    rebuilt[j]=rebuilt[j]+c
                for i,c in enumerate(quotient):
                    for j,a in enumerate(self.coefficients):
                        rebuilt[i+j]=rebuilt[i+j]+c*a
                while rebuilt and not rebuilt[-1]:
                    rebuilt.pop()
                old=list(original)
                while old and not old[-1]:
                    old.pop()
                assert rebuilt==old
                remember("ACTUAL_MONIC_TOWER_REMAINDER",
                         dict(algebra=self.id,field=self.field.field_id,
                              input=original,model=self.coefficients,
                              quotient=quotient,remainder=out))
            return tuple(out)

    class TowerElement:
        __slots__=("ring","coefficients")
        def __init__(self, ring, values):
            self.ring=ring
            self.coefficients=ring.reduce(values)
        def __bool__(self):
            return any(self.coefficients)
        def __neg__(self):
            return TowerElement(self.ring,[-x for x in self.coefficients])
        def __add__(self,other):
            other=self.ring.coerce(other)
            return TowerElement(self.ring,[a+b for a,b in zip(self.coefficients,
                                                             other.coefficients)])
        __radd__=__add__
        def __sub__(self,other):
            return self+(-self.ring.coerce(other))
        def __rsub__(self,other):
            return self.ring.coerce(other)+(-self)
        def __mul__(self,other):
            other=self.ring.coerce(other)
            n=self.ring.degree
            out=[self.ring.parent.zero for _ in range(2*n-1)]
            for i,a in enumerate(self.coefficients):
                if a:
                    for j,b in enumerate(other.coefficients):
                        if b:
                            out[i+j]=out[i+j]+a*b
            return TowerElement(self.ring,out)
        __rmul__=__mul__
        def __truediv__(self,other):
            if isinstance(other,(int,runtime["fmpq"],CF)):
                coefficient=self.ring.field.element(other)
                assert coefficient
                return self*self.ring.scalar(self.ring.field.inverse(coefficient))
            raise TypeError("finite-algebra division requires a paid unit witness")
        def __pow__(self,exponent):
            assert isinstance(exponent,int) and exponent>=0
            out,base=self.ring.one,self
            while exponent:
                if exponent&1:
                    out=out*base
                exponent//=2
                if exponent:
                    base=base*base
            return out
        def __eq__(self,other):
            try:
                other=self.ring.coerce(other)
            except (AssertionError,TypeError):
                return False
            return self.coefficients==other.coefficients

    class Restriction:
        def __init__(self,parent,idempotent,label):
            self.parent,self.field,self.id=parent,parent.field,new_id()
            self.idempotent=parent.coerce(idempotent)
            self.origin = dict(label=label,parent=parent.id,actualIdempotent=self.idempotent,
                               completeSplitOrigin=runtime["idempotent_origin"](self.idempotent))
            assert self.idempotent
            assert self.idempotent*self.idempotent==self.idempotent
            ambient_columns=tuple(tuple(parent.coords(self.idempotent*b))
                                  for b in parent.basis)
            scan=linear_columns(ambient_columns,self.field,
                                ("idempotent-basis",label))
            self.selected=tuple(row["column"] for row in scan["completeScans"]
                                if row["pivotRow"] is not None)
            self.lift_basis=tuple(self.idempotent*parent.basis[i] for i in self.selected)
            self.index_map={j:i for i,j in enumerate(self.selected)}
            self.pivots=scan["pivots"]
            self.dim=len(self.selected)
            assert 1<=self.dim<=parent.dim
            self.zero=RestrictedElement(self,[self.field.zero]*self.dim)
            self.one=RestrictedElement(self,self.coordinates_in_basis(self.idempotent))
            self.basis=tuple(RestrictedElement(
                self,[self.field.one if i==j else self.field.zero for i in range(self.dim)])
                for j in range(self.dim))
            assert self.one.lift()==self.idempotent
            remember("EXACT_IDEMPOTENT_SUBALGEBRA",
                     dict(algebra=self.id,parent=parent.id,field=self.field.field_id,
                          label=label,idempotent=self.idempotent,
                          selectedColumns=self.selected,liftBasis=self.lift_basis,
                          dimension=self.dim,completeBasisScan=scan,
                          unitCoordinates=self.one.coefficients))
        def coordinates_in_basis(self,value):
            value=self.parent.coerce(value)
            assert self.idempotent*value==value
            v=list(self.parent.coords(value))
            tags={}
            for row in sorted(self.pivots):
                vector,source_tags=self.pivots[row]
                factor=v[row]
                if not factor:
                    continue
                v=[x-factor*y for x,y in zip(v,vector)]
                for j,c in source_tags.items():
                    tags[j]=tags.get(j,self.field.zero)+factor*c
                    if not tags[j]:
                        del tags[j]
            assert not any(v)
            assert all(j in self.index_map for j in tags)
            answer=[self.field.zero for _ in range(self.dim)]
            for j,c in tags.items():
                answer[self.index_map[j]]=c
            reconstructed=self.parent.zero
            for c,b in zip(answer,self.lift_basis):
                reconstructed=reconstructed+self.parent.scalar(c)*b
            assert reconstructed==value
            return answer
        def coerce(self,value):
            if isinstance(value,RestrictedElement) and value.ring is self:
                return value
            lifted=self.idempotent*self.parent.coerce(value)
            return RestrictedElement(self,self.coordinates_in_basis(lifted))
        def scalar(self,value):
            return self.coerce(self.parent.scalar(value))
        def coords(self,value):
            return list(self.coerce(value).coefficients)
        def from_coords(self,values):
            assert len(values)==self.dim
            return RestrictedElement(self,values)

    class RestrictedElement:
        __slots__=("ring","coefficients","_lift")
        def __init__(self,ring,values):
            assert len(values)==ring.dim
            self.ring=ring
            self.coefficients=tuple(ring.field.element(x) for x in values)
            self._lift=None
        def lift(self):
            if self._lift is None:
                out=self.ring.parent.zero
                for c,b in zip(self.coefficients,self.ring.lift_basis):
                    out=out+self.ring.parent.scalar(c)*b
                self._lift=out
            return self._lift
        def __bool__(self):
            return any(self.coefficients)
        def __neg__(self):
            return RestrictedElement(self.ring,[-x for x in self.coefficients])
        def __add__(self,other):
            other=self.ring.coerce(other)
            return RestrictedElement(self.ring,[a+b for a,b in zip(self.coefficients,
                                                                  other.coefficients)])
        __radd__=__add__
        def __sub__(self,other):
            return self+(-self.ring.coerce(other))
        def __rsub__(self,other):
            return self.ring.coerce(other)+(-self)
        def __mul__(self,other):
            other=self.ring.coerce(other)
            product=self.lift()*other.lift()
            coordinates=self.ring.coordinates_in_basis(product)
            answer=RestrictedElement(self.ring,coordinates)
            assert answer.lift()==product
            remember("IDEMPOTENT_ALGEBRA_PRODUCT",
                     dict(algebra=self.ring.id,left=self,right=other,
                          actualAmbientProduct=product,result=answer))
            return answer
        __rmul__=__mul__
        def __truediv__(self,other):
            if isinstance(other,(int,runtime["fmpq"],CF)):
                coefficient=self.ring.field.element(other)
                assert coefficient
                return self*self.ring.scalar(self.ring.field.inverse(coefficient))
            raise TypeError("finite-algebra division requires a paid unit witness")
        def __pow__(self,exponent):
            assert isinstance(exponent,int) and exponent>=0
            out,base=self.ring.one,self
            while exponent:
                if exponent&1:
                    out=out*base
                exponent//=2
                if exponent:
                    base=base*base
            return out
        def __eq__(self,other):
            try:
                other=self.ring.coerce(other)
            except (AssertionError,TypeError):
                return False
            return self.coefficients==other.coefficients

    class FiniteFraction:
        # A pair in a finite algebra is allowed to have zero denominator.
        # No such denominator is inverted. Its actual paid source image is
        # inserted into the fixed support product and ordinary bridge.
        __slots__=("ring","n","d","node")
        def __init__(self,ring,n=0,d=None,node=None,leaf_key=None):
            if isinstance(n,FiniteFraction):
                assert n.ring is ring and d is None
                self.ring,self.n,self.d,self.node=n.ring,n.n,n.d,n.node
                return
            self.ring=ring
            self.n=ring.coerce(n)
            self.d=ring.one if d is None else ring.coerce(d)
            if node is None:
                # Preserve the actual unreduced operand. Distinct physical
                # leaves can have identical values on a residual field.
                if leaf_key is None:
                    assert d is None and isinstance(n,(int,runtime["fmpq"]))
                    leaf_key=("rational",runtime["fmpq"](n))
                self.node=remember("FINITE_FRACTION_LEAF",
                    dict(algebra=ring.id,leafKey=leaf_key,inputNumerator=n,
                         inputDenominator=d,numerator=self.n,denominator=self.d))
            else:
                assert leaf_key is None
                self.node=node
            candidates = ring.coords(self.d) if self.d else ring.coords(self.n)
            scale = next((c for c in candidates if c), None)
            if scale is not None and scale != ring.field.one:
                inverse = ring.field.inverse(scale)
                before_n, before_d = self.n, self.d
                self.n = ring.scalar(inverse)*self.n
                self.d = ring.scalar(inverse)*self.d
                self.node = remember(
                    "FINITE_FRACTION_COEFFICIENT_SCALE",
                    dict(parent=self.node,field=ring.field.field_id,
                         scalar=scale,inverse=inverse,
                         beforeNumerator=before_n,beforeDenominator=before_d,
                         actualNumerator=self.n,actualDenominator=self.d,
                         scalarOnlyPaidModuloPhi=True))
        def __bool__(self):
            return bool(self.n)
        def coerce(self,value):
            return value if isinstance(value,FiniteFraction) and value.ring is self.ring else FiniteFraction(self.ring,value)
        def __neg__(self):
            node=remember("FINITE_FRACTION_NEGATE",dict(parent=self.node,
                          actualNumerator=-self.n,actualDenominator=self.d))
            return FiniteFraction(self.ring,-self.n,self.d,node)
        def __add__(self,other):
            other=self.coerce(other)
            n=self.n*other.d+other.n*self.d
            d=self.d*other.d
            node=remember("FINITE_FRACTION_ADD",
                          dict(left=self.node,right=other.node,
                               actualNumerator=n,actualDenominator=d))
            return FiniteFraction(self.ring,n,d,node)
        __radd__=__add__
        def __sub__(self,other):
            return self+(-self.coerce(other))
        def __rsub__(self,other):
            return self.coerce(other)+(-self)
        def __mul__(self,other):
            other=self.coerce(other)
            n,d=self.n*other.n,self.d*other.d
            node=remember("FINITE_FRACTION_MULTIPLY",
                          dict(left=self.node,right=other.node,
                               actualNumerator=n,actualDenominator=d))
            return FiniteFraction(self.ring,n,d,node)
        __rmul__=__mul__
        def divide(self,other,unit_origin):
            other=self.coerce(other)
            n,d=self.n*other.d,self.d*other.n
            node=remember("FINITE_FRACTION_PAID_DIVISION",
                          dict(left=self.node,right=self.coerce(other).node,
                               unitOrigin=unit_origin,actualNumerator=n,
                               actualDenominator=d,
                               denominatorMayVanishInNecessaryModel=True))
            return FiniteFraction(self.ring,n,d,node)
        def __truediv__(self,other):
            if isinstance(other,(int,runtime["fmpq"])):
                assert other
                return self.divide(other,dict(kind="nonzero_QQ_scalar",value=other))
            raise TypeError("nonconstant quotient requires an explicit ordinary unit origin")
        def __rtruediv__(self,other):
            raise TypeError("use divide with the actual denominator payment")
        def __pow__(self,exponent):
            assert isinstance(exponent,int) and exponent>=0
            n,d=self.n**exponent,self.d**exponent
            node=remember("FINITE_FRACTION_POWER",
                          dict(parent=self.node,exponent=exponent,
                               actualNumerator=n,actualDenominator=d))
            return FiniteFraction(self.ring,n,d,node)
        def cleared_equal(self,other,label):
            other=self.coerce(other)
            difference=self.n*other.d-other.n*self.d
            assert not difference
            remember("EXACT_CLEARED_FRACTION_IDENTITY",
                     dict(label=label,left=self.node,right=other.node,
                          actualCrossDifference=difference))
        def numerator_zero(self,label):
            assert not self.n
            remember("EXACT_CLEARED_FRACTION_ZERO",
                     dict(label=label,operand=self.node,
                          numerator=self.n,denominator=self.d))

    return dict(FieldAlgebra=FieldAlgebra,Tower=Tower,TowerElement=TowerElement,
                Restriction=Restriction,RestrictedElement=RestrictedElement,
                FiniteFraction=FiniteFraction)

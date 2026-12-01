# Scoped lift of every finite weight expression to its actual physical
# ordinary operand. Static incomplete input, no import or run.
def make_scoped_weight_values(runtime,ordinary,scope,substitution):
    expr,one,zero=ordinary["expr"],ordinary["one"],ordinary["zero"]
    K=scope.kernel;ring=K.ring;E=scope.E
    evaluate=substitution["evaluate"]
    cp1=K.field_model**0
    cp0=cp1-cp1
    remember=runtime["remember"]
    class Value:
        __slots__=("finite","raw","canonical","fee","origin")
        def __init__(self,finite,raw,fee,origin):
            self.finite=ring.coerce(finite)
            self.raw=expr(raw)
            self.canonical=evaluate(K.lift(self.finite))
            self.fee=fee
            self.origin=origin
            fee.bind(E*(self.raw-self.canonical),(K.label,"true-weight-lift"),
                     "scoped arithmetic difference with actual operands",origin)
        def __neg__(self):
            finite=-self.finite
            normal=scope.ordinary_zero(-K.lift(self.finite)-K.lift(finite),
                            (K.label,"negative-weight-lift"))
            return Value(finite,-self.raw,-self.fee+normal,
                         dict(parent=self,canonicalRemainder=normal,op="negative"))
        def __add__(self,b):
            b=coerce(b);finite=self.finite+b.finite
            normal=scope.ordinary_zero(K.lift(self.finite)+K.lift(b.finite)-K.lift(finite),
                             (K.label,"add-weight-lift"))
            return Value(finite,self.raw+b.raw,self.fee+b.fee+normal,
                         dict(left=self,right=b,canonicalRemainder=normal,op="add"))
        __radd__=__add__
        def __sub__(self,b):return self+(-coerce(b))
        def __rsub__(self,b):return coerce(b)+(-self)
        def __mul__(self,b):
            b=coerce(b);finite=self.finite*b.finite
            normal=scope.ordinary_zero(K.lift(self.finite)*K.lift(b.finite)-K.lift(finite),
                              (K.label,"multiply-weight-lift"))
            fee=self.fee.scale(b.raw)+b.fee.scale(self.canonical)+normal
            return Value(finite,self.raw*b.raw,fee,
                         dict(left=self,right=b,canonicalRemainder=normal,op="multiply"))
        __rmul__=__mul__
        def __pow__(self,k):
            assert type(k) is int and k>=0
            finite=self.finite**k
            normal=scope.ordinary_zero(K.lift(self.finite)**k-K.lift(finite),
                          (K.label,"power-weight-lift",k))
            geom=ordinary["sumx"](self.raw**(k-1-j)*self.canonical**j for j in range(k))
            return Value(finite,self.raw**k,self.fee.scale(geom)+normal,
                         dict(parent=self,power=k,geometric=geom,canonicalRemainder=normal,op="power"))
        def __truediv__(self,c):
            assert isinstance(c,(int,runtime["fmpq"])) and c
            return self*coerce(runtime["fmpq"](1)/c)
        def invert(self,finite_inverse,physical_witness,scoped_unit_error,origin):
            v=ring.coerce(finite_inverse);w=expr(physical_witness)
            assert self.finite*v==ring.one
            canonical=evaluate(K.lift(v))
            assert scoped_unit_error.value.i==(E*(one-w*self.raw)).i
            finite_fee=scope.ordinary_zero(cp1-K.lift(self.finite)*K.lift(v),
                                 (K.label,"actual-old-inverse-to-canonical"))
            physical_times_canonical=finite_fee-self.fee.scale(canonical)
            inverse_fee=physical_times_canonical.scale(w)-scoped_unit_error.scale(canonical)
            return Value(v,w,inverse_fee,dict(operand=self,scope=E,op="paid-inverse",
                         finiteInverse=v,physicalWitness=w,origin=origin,
                         actualPhysicalTimesCanonical=physical_times_canonical,
                         trueFieldUnitRemainder=finite_fee,oldUnitFee=scoped_unit_error))
        def change_raw(self,new_raw,physical_difference,origin):
            new_raw=expr(new_raw)
            assert physical_difference.value.i==(E*(new_raw-self.raw)).i
            return Value(self.finite,new_raw,physical_difference+self.fee,
                         dict(previous=self,actualDifference=physical_difference,
                              origin=origin,op="change-physical-representative"))
        def check(self,finite_value,name):
            assert self.finite==ring.coerce(finite_value)
            remember("ACTUAL_NAMED_WEIGHT_LIFT_AND_ALL_ORIGINAL_FEES",
                     dict(name=name,ring=ring.id,selector=E,
                          actualValue=self,finiteValue=finite_value))
            return self
    constants={}
    def coerce(x):
        if isinstance(x,Value):return x
        assert isinstance(x,(int,runtime["fmpq"]))
        q=runtime["fmpq"](x);k=str(q)
        if k not in constants:
            finite=ring.scalar(q)
            fee=scope.ordinary_zero(cp1*q-K.lift(finite),(K.label,"QQ-constant",k))
            constants[k]=Value(finite,expr(q),fee,dict(QQ=q,field=ring.field.field_id))
        return constants[k]
    def generator(cp,finite,name):
        finite=ring.coerce(finite)
        fee=scope.ordinary_zero(cp-K.lift(finite),(K.label,"actual-generator",name))
        return Value(finite,evaluate(cp),fee,dict(name=name,polynomial=cp,finite=finite))
    return dict(Value=Value,coerce=coerce,generator=generator)

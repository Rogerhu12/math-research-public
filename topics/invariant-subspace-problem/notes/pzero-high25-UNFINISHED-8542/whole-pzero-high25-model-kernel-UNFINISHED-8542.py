# Whole p=0, full 25 actual sources: canonical lifts and ordinary model kernel.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.
# Normal forms are used only with the complete exact quotient operands below.

def make_model_kernel(runtime,arithmetic,finite):
    remember=runtime["remember"]
    tick=runtime["tick"]
    CTX=runtime["fmpq_mpoly_ctx"].get(("position_Z","xi","e","z"),"lex")
    cp0,cp1=CTX.constant(0),CTX.constant(1)
    cpZ,cpxi,cpe,cpz=CTX.gens()
    CF=arithmetic["CF"]
    FieldAlgebra,Tower,Restriction=(finite[n] for n in
                                  ("FieldAlgebra","Tower","Restriction"))
    TowerElement,RestrictedElement=(finite[n] for n in
                                   ("TowerElement","RestrictedElement"))
    variable_map={"e":cpe,"xi":cpxi,"position_Z":cpZ}

    class Kernel:
        def __init__(self,ring,label):
            self.ring,self.field,self.label=ring,ring.field,label
            self.lift_cache={}
            self.model_records=[]
            self.monic=[]
            self.restrictions=[]
            self.field_model=CTX.from_dict({
                (0,0,0,i):ring.field.phi[i]
                for i in range(int(ring.field.phi.degree())+1)
                if ring.field.phi[i]})
            self.field_record=dict(kind="actual_phi",polynomial=self.field_model,
                                   field=ring.field.field_id,phi=ring.field.phi)
            self._collect(ring)
            self.projector=self.lift(ring.one)
            if self.restrictions:
                # A tower does not change its parent's unit. The final
                # restriction's actual idempotent is the current unit image.
                assert self.projector==self.restrictions[-1]["idempotent"]
                self.projection_model=self.restrictions[-1]
            else:
                assert self.projector==cp1
                self.projection_model=None
            # Variable order is Z > xi > e > z. Each model is monic in its
            # own variable and has coefficients only in the lower variables.
            self.divisors=list(reversed(self.monic))+[self.field_record]
            self.generators=[r["polynomial"] for r in self.divisors]
            if self.projection_model is not None:
                self.generators.append(self.projection_model["polynomial"])
            remember("COMPLETE_CANONICAL_MODEL_KERNEL",
                     dict(label=label,algebra=ring.id,field=ring.field.field_id,
                          context=("position_Z","xi","e","z"),
                          monicModels=self.monic,
                          allRestrictionModels=self.restrictions,
                          phi=self.field_record,projector=self.projector,
                          ordinaryGenerators=self.generators))

        def lift(self,value):
            if isinstance(value,(int,runtime["fmpq"])):
                return CTX.constant(value)
            key=id(value)
            prior=self.lift_cache.get(key)
            if prior is not None:
                assert prior[0] is value
                return prior[1]
            if isinstance(value,CF):
                assert value.field is self.field
                result=CTX.from_dict({
                    (0,0,0,i):value.v[i] for i in range(int(value.v.degree())+1)
                    if value.v[i]})
            elif isinstance(value,TowerElement):
                variable=variable_map[value.ring.name]
                result=cp0
                for coefficient in reversed(value.coefficients):
                    result=result*variable+self.lift(coefficient)
            elif isinstance(value,RestrictedElement):
                # lift() is an exact ambient value with the full selected
                # basis and coefficient-field Bezout records already stored.
                result=self.lift(value.lift())
            else:
                raise TypeError(("unsupported canonical finite value",type(value).__name__))
            self.lift_cache[key]=(value,result)
            return result

        def _collect(self,ring):
            if isinstance(ring,FieldAlgebra):
                assert ring.field is self.field
                return
            self._collect(ring.parent)
            if isinstance(ring,Tower):
                variable=variable_map[ring.name]
                lower=[self.lift(c) for c in ring.coefficients[:-1]]
                polynomial=variable**ring.degree
                for i,c in enumerate(lower):
                    polynomial=polynomial+c*variable**i
                parent_unit=self.lift(ring.parent.one)
                actual_unital_polynomial=polynomial+(parent_unit-cp1)*variable**ring.degree
                record=dict(kind="whole_monic_tower",algebra=ring.id,
                            parent=ring.parent.id,variable=ring.name,degree=ring.degree,
                            coefficients=ring.coefficients,lowerLifts=lower,
                            polynomial=polynomial,parentUnitImage=parent_unit,
                            actualUnitalPolynomial=actual_unital_polynomial,
                            leadingUnitDifference=(parent_unit-cp1)*variable**ring.degree,
                            definition=ring.origin)
                self.monic.append(record)
                self.model_records.append(record)
            elif isinstance(ring,Restriction):
                idem=self.lift(ring.idempotent)
                record=dict(kind="actual_idempotent_component",algebra=ring.id,
                            parent=ring.parent.id,idempotent=idem,
                            polynomial=idem-cp1,actualIdempotent=ring.idempotent,
                            selectedBasis=ring.lift_basis,
                            definition=ring.origin,
                            onlyResidualPhiComponent=True)
                self.restrictions.append(record)
                self.model_records.append(record)
            else:
                raise TypeError(("unregistered finite algebra",type(ring).__name__))

        def triangular_reduce(self,polynomial,label):
            tick()
            value=polynomial
            quotients=[]
            for j,record in enumerate(self.divisors):
                divisor=record["polynomial"]
                quotient,remainder=divmod(value,divisor)
                assert quotient*divisor+remainder==value
                quotients.append(quotient)
                value=remainder
            exact=value
            for quotient,record in zip(quotients,self.divisors):
                exact=exact+quotient*record["polynomial"]
            assert exact==polynomial
            remember("ACTUAL_TRIANGULAR_POLYNOMIAL_REMAINDER",
                     dict(label=label,kernel=self.label,dividend=polynomial,
                          divisors=self.divisors,quotients=quotients,
                          remainder=value,expandedExactReturn=exact))
            return value,quotients

        def normal_return(self,polynomial,label,expected=None):
            first,qfirst=self.triangular_reduce(polynomial,(label,"first"))
            if self.projection_model is None:
                remainder=first
                tags=qfirst
            else:
                projected=self.projector*first
                remainder,qsecond=self.triangular_reduce(projected,(label,"projected"))
                tags=[a+b for a,b in zip(qfirst,qsecond)]+[-first]
            rebuilt=remainder
            for a,g in zip(tags,self.generators):
                rebuilt=rebuilt+a*g
            assert rebuilt==polynomial
            if expected is not None:
                assert remainder==self.lift(expected)
            record=dict(label=label,kernel=self.label,actualInput=polynomial,
                        allOrdinaryModelTags=tags,
                        allOrdinaryModelGenerators=self.generators,
                        actualRemainder=remainder,actualExpandedReturn=rebuilt)
            remember("EXACT_ORDINARY_MODEL_NORMAL_RETURN",record)
            return remainder,tags,record

        def value_product(self,left,right,result,label):
            polynomial=self.lift(left)*self.lift(right)
            return self.normal_return(polynomial,label,result)

        def field_column_identity(self,sources,basis,column_tags,target,label):
            # Matrix provenance is first contracted to every original source,
            # including syntactic zeros. No field or model inverse is hidden.
            ring=self.ring
            n=ring.dim
            assert len(sources)==25 and len(basis)==n
            coefficients=[ring.zero for _ in range(25)]
            for index,scalar in column_tags.items():
                source_index,basis_index=divmod(index,n)
                assert 0<=source_index<25
                coefficients[source_index]=coefficients[source_index]+ring.scalar(scalar)*basis[basis_index]
            actual_sum=ring.zero
            for a,source in zip(coefficients,sources):
                actual_sum=actual_sum+a*source
            assert actual_sum==target
            coefficient_lifts=[self.lift(a) for a in coefficients]
            source_lifts=[self.lift(x) for x in sources]
            target_lift=self.lift(target)
            difference=target_lift
            for a,numerator in zip(coefficient_lifts,source_lifts):
                difference=difference-a*numerator
            remainder,tags,record=self.normal_return(
                difference,(label,"all25-expanded-base"),ring.zero)
            assert not remainder
            assert target_lift==sum((a*numerator for a,numerator in
                    zip(coefficient_lifts,source_lifts)),cp0)+sum(
                    (a*g for a,g in zip(tags,self.generators)),cp0)
            result=dict(label=label,field=ring.field.field_id,dimension=n,
                        actual25Coefficients=coefficients,
                        lifted25Coefficients=coefficient_lifts,
                        actual25Numerators=sources,lifted25Numerators=source_lifts,
                        target=target,targetLift=target_lift,
                        allModelTags=tags,allModelGenerators=self.generators,
                        completeKernelReturn=record)
            remember("EXPANDED_COMPLETE_25_FIELD_BASE",result)
            return result

    return dict(Kernel=Kernel,context=CTX,zero=cp0,one=cp1,
                variables=(cpZ,cpxi,cpe,cpz))

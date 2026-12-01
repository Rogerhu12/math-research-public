# Whole p=0, full 25 actual sources: finite ordinary expressions and certificates.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.
# The literal published-certificate operand binding follows successful 4242
# dfe19185e1becd19a1bc57ff654c357c9b2d093e, lines 1148-1375.
# No former entry, numeric output, or frozen calculation is imported.

def make_ordinary_expressions(runtime):
    remember=runtime["remember"]
    nodes=[]
    index={}
    polynomials=[]
    polynomial_index={}
    external=[]
    units=[]
    homomorphisms=[]
    differences=[]
    fractions=[]

    def node(record):
        key=tuple(record)
        found=index.get(key)
        if found is not None:
            return found
        found=len(nodes)
        nodes.append(key)
        index[key]=found
        return found

    class X:
        __slots__=("i",)
        def __init__(self,i):
            self.i=i
        def __add__(self,other):
            other=expr(other)
            if self.i==zero.i:return other
            if other.i==zero.i:return self
            return X(node(("add",self.i,other.i)))
        __radd__=__add__
        def __neg__(self):
            if self.i==zero.i:return self
            rec=nodes[self.i]
            if rec[0]=="negative":return X(rec[1])
            return X(node(("negative",self.i)))
        def __sub__(self,other):
            return self+(-expr(other))
        def __rsub__(self,other):
            return expr(other)+(-self)
        def __mul__(self,other):
            other=expr(other)
            if self.i==zero.i or other.i==zero.i:return zero
            if self.i==one.i:return other
            if other.i==one.i:return self
            return X(node(("multiply",self.i,other.i)))
        __rmul__=__mul__
        def __truediv__(self,other):
            if isinstance(other,(int,runtime["fmpq"])):
                assert other
                return self*expr(runtime["fmpq"](1)/other)
            raise TypeError("ordinary expression division requires an actual unit certificate")
        def __pow__(self,power):
            assert isinstance(power,int) and power>=0
            if power==0:return one
            if power==1:return self
            if self.i==zero.i:return zero
            if self.i==one.i:return one
            return X(node(("power",self.i,power)))

    zero=X(node(("rational","0")))
    one=X(node(("rational","1")))

    def expr(value):
        if isinstance(value,X):
            return value
        if isinstance(value,(int,runtime["fmpq"])):
            return X(node(("rational",str(runtime["fmpq"](value)))))
        raise TypeError(("not a scalar ordinary expression",type(value).__name__))

    def polynomial(value,ambient):
        ambient=tuple(ambient)
        key=(id(value),ambient)
        if key not in polynomial_index:
            polynomial_index[key]=len(polynomials)
            polynomials.append(dict(value=value,ambient=ambient))
        ix=polynomial_index[key]
        assert polynomials[ix]["value"] is value
        return X(node(("polynomial",ix)))

    def symbol(name):
        return X(node(("symbol",str(name))))

    def sumx(values):
        out=zero
        for v in values:
            out=out+expr(v)
        return out

    def productx(values):
        out=one
        for v in values:
            out=out*expr(v)
        return out

    def children(record):
        if record[0] in ("add","multiply"):
            return record[1],record[2]
        if record[0] in ("negative","power","inverse"):
            return (record[1],)
        return ()

    def topo(roots):
        seen,order=set(),[]
        stack=[(expr(r).i,False) for r in roots]
        while stack:
            ix,done=stack.pop()
            if ix in seen:
                continue
            if done:
                seen.add(ix)
                order.append(ix)
            else:
                stack.append((ix,True))
                for child in reversed(children(nodes[ix])):
                    if child not in seen:
                        stack.append((child,False))
        return order

    def external_certificate(canonical,role,operand_map,source_map,target):
        # All source operands and their actual images are fixed here. Each
        # external coefficient means the literal image of the fixed
        # published ordinary certificate, never an unbound new variable.
        record=dict(canonical=canonical,role=role,
                    completeOperandMap=operand_map,
                    completeOriginalSourceMap=source_map,
                    actualTarget=expr(target).i)
        ix=len(external)
        external.append(record)
        witness=X(node(("published_certificate_witness",ix)))
        error=X(node(("published_certificate_error",ix)))
        tag_images={}
        for label,actual_source in source_map.items():
            tag_images[label]=X(node(("published_certificate_tag",ix,str(label))))
        record.update(
            witness=witness.i,ordinaryError=error.i,
            witnessDefinition=dict(kind="literal_certificate_homomorphism",
                    fixedCanonical=canonical,role=role,part="witness",
                    allOperands=operand_map,allSourceImages=source_map),
            ordinaryErrorDefinition=dict(kind="literal_certificate_homomorphism",
                    fixedCanonical=canonical,role=role,part="ordinary-error",
                    allOperands=operand_map,allSourceImages=source_map),
            allOriginalTagDefinitions={
                label:dict(kind="literal_certificate_homomorphism",
                     fixedCanonical=canonical,role=role,part="cofactor",
                     sourceLabel=label,allOperands=operand_map,
                     allSourceImages=source_map)
                for label in source_map},
            allOriginalTagImages={k:v.i for k,v in tag_images.items()},
            errorSourceSum=sumx(tag_images[k]*expr(source_map[k])
                               for k in source_map).i)
        return witness,error,tag_images,ix

    def inverse(operand,definition):
        operand=expr(operand)
        assert definition is not None
        record=dict(actualOperand=operand.i,completeDefinition=definition)
        ix=len(units)
        units.append(record)
        result=X(node(("inverse",operand.i,ix)))
        record["actualInverseNode"]=result.i
        return result

    def hom(roots,symbol_map,poly_map=None,label="literal-homomorphism"):
        mapping={str(k):expr(v) for k,v in symbol_map.items()}
        poly_map={} if poly_map is None else {
            tuple(k):tuple(expr(x) for x in v) for k,v in poly_map.items()}
        cache={}
        unit_images=[]
        external_images=[]
        for ix in topo(roots):
            rec=nodes[ix]
            op=rec[0]
            if op=="rational":
                value=X(ix)
            elif op=="symbol":
                value=mapping.get(rec[1],X(ix))
            elif op=="polynomial":
                p=polynomials[rec[1]]
                images=poly_map.get(p["ambient"])
                if images is None:
                    value=X(ix)
                else:
                    value=zero
                    if hasattr(p["value"],"to_dict"):
                        terms=p["value"].to_dict().items()
                    else:
                        terms=[((j,),p["value"][j])
                               for j in range(int(p["value"].degree())+1)
                               if p["value"][j]]
                    for powers,coefficient in terms:
                        term=expr(coefficient)
                        for image,power in zip(images,powers):
                            if int(power):
                                term=term*image**int(power)
                        value=value+term
            elif op=="add":
                value=cache[rec[1]]+cache[rec[2]]
            elif op=="multiply":
                value=cache[rec[1]]*cache[rec[2]]
            elif op=="negative":
                value=-cache[rec[1]]
            elif op=="power":
                value=cache[rec[1]]**rec[2]
            elif op=="inverse":
                operand=cache[rec[1]]
                if operand.i==rec[1]:
                    value=X(ix)
                else:
                    parent=units[rec[2]]
                    binding=dict(
                        kind="literal_parent_inverse_certificate_homomorphism",
                        actualParentUnitRecord=parent,parentOperand=rec[1],
                        imageOperand=operand.i,completeSymbolMap=mapping,
                        completePolynomialMap=poly_map,
                        witnessDefinition=dict(kind="homomorphism_of_parent_witness",
                          actualParent=parent,symbolMap=mapping,polynomialMap=poly_map),
                        ordinaryErrorDefinition=dict(kind="homomorphism_of_parent_error",
                          actualParent=parent,symbolMap=mapping,polynomialMap=poly_map),
                        allOriginalTagImages=dict(kind="homomorphism_of_parent_tags",
                          actualParent=parent,symbolMap=mapping,polynomialMap=poly_map))
                    value=inverse(operand,binding)
                    unit_images.append(dict(parentNode=ix,imageNode=value.i,
                                            actualBinding=binding))
            elif op in ("published_certificate_witness","published_certificate_error",
                        "published_certificate_tag"):
                parent=external[rec[1]]
                binding=dict(kind="literal_published_certificate_homomorphism",
                             actualParent=parent,actualParentNode=ix,role=op,
                             tag=(rec[2] if len(rec)>2 else None),
                             completeSymbolMap=mapping,completePolynomialMap=poly_map,
                             witnessDefinition=dict(parent=parent,part="witness",
                                  symbolMap=mapping,polynomialMap=poly_map),
                             ordinaryErrorDefinition=dict(parent=parent,part="ordinary-error",
                                  symbolMap=mapping,polynomialMap=poly_map),
                             allOriginalTagImages=dict(parent=parent,part="all-tags",
                                  symbolMap=mapping,polynomialMap=poly_map))
                j=len(external)
                external.append(binding)
                value=X(node((op,j,*rec[2:])))
                external_images.append(dict(parentNode=ix,imageNode=value.i,
                                            actualBinding=binding))
            else:
                raise AssertionError(("unknown ordinary homomorphism node",op))
            cache[ix]=value
        images=[cache[expr(r).i] for r in roots]
        record=dict(label=label,actualRoots=[expr(r) for r in roots],images=images,
                    completeSymbolMap=mapping,completePolynomialMap=poly_map,
                    actualNodeImages=cache,inverseCertificateImages=unit_images,
                    publishedCertificateImages=external_images)
        homomorphisms.append(record)
        remember("COMPLETE_FINITE_ORDINARY_HOMOMORPHISM",record)
        return images

    def difference(roots,variable,replacement,label):
        replacement=expr(replacement)
        cache,quotients={},{}
        for ix in topo(roots):
            rec=nodes[ix]
            op=rec[0]
            if op=="symbol" and rec[1]==variable:
                image,quotient=replacement,one
            elif op in ("symbol","rational","polynomial"):
                # Polynomial leaves have declared independent ambient names;
                # a changing variable must be exposed before this operation.
                if op=="polynomial":
                    assert variable not in polynomials[rec[1]]["ambient"]
                image,quotient=X(ix),zero
            elif op in ("published_certificate_witness","published_certificate_error",
                        "published_certificate_tag"):
                raise AssertionError("published certificate outside fixed difference domain")
            elif op=="add":
                image=cache[rec[1]]+cache[rec[2]]
                quotient=quotients[rec[1]]+quotients[rec[2]]
            elif op=="negative":
                image,quotient=-cache[rec[1]],-quotients[rec[1]]
            elif op=="multiply":
                image=cache[rec[1]]*cache[rec[2]]
                quotient=quotients[rec[1]]*X(rec[2])+cache[rec[1]]*quotients[rec[2]]
            elif op=="power":
                image=cache[rec[1]]**rec[2]
                quotient=quotients[rec[1]]*sumx(
                    X(rec[1])**(rec[2]-1-j)*cache[rec[1]]**j for j in range(rec[2]))
            elif op=="inverse":
                if quotients[rec[1]].i==zero.i:
                    image,quotient=X(ix),zero
                else:
                    parent=units[rec[2]]
                    definition=dict(kind="finite_inverse_difference",
                         actualParentUnitRecord=parent,parentOperand=rec[1],
                         imageOperand=cache[rec[1]].i,variable=variable,
                         replacement=replacement.i,
                         actualOperandQuotient=quotients[rec[1]].i,
                         witnessDefinition=dict(parent=parent,variable=variable,
                                                image=replacement.i,part="witness"),
                         ordinaryErrorDefinition=dict(parent=parent,variable=variable,
                                                image=replacement.i,part="ordinary-error"),
                         allOriginalTagImages=dict(parent=parent,variable=variable,
                                                image=replacement.i,part="all-tags"))
                    image=inverse(cache[rec[1]],definition)
                    quotient=-quotients[rec[1]]*X(ix)*image
            else:
                raise AssertionError(("unknown finite difference node",op))
            cache[ix],quotients[ix]=image,quotient
        record=dict(label=label,actualRoots=[expr(r) for r in roots],
                    variable=variable,replacement=replacement,
                    actualImages=[cache[expr(r).i] for r in roots],
                    actualQuotients=[quotients[expr(r).i] for r in roots],
                    completeNodeImages=cache,completeNodeQuotients=quotients)
        differences.append(record)
        remember("FULL_FINITE_DIFFERENCE",record)
        return record["actualImages"],record["actualQuotients"]

    fraction_cache={}
    def literal_fraction(roots):
        for ix in topo(roots):
            if ix in fraction_cache:
                continue
            rec=nodes[ix]
            op=rec[0]
            if op in ("symbol","rational","polynomial","published_certificate_witness",
                      "published_certificate_error","published_certificate_tag"):
                result=(X(ix),one)
            elif op=="add":
                a,b=fraction_cache[rec[1]]
                c,d=fraction_cache[rec[2]]
                result=(a*d+c*b,b*d)
            elif op=="multiply":
                a,b=fraction_cache[rec[1]]
                c,d=fraction_cache[rec[2]]
                result=(a*c,b*d)
            elif op=="negative":
                a,b=fraction_cache[rec[1]]
                result=(-a,b)
            elif op=="power":
                a,b=fraction_cache[rec[1]]
                result=(a**rec[2],b**rec[2])
            elif op=="inverse":
                a,b=fraction_cache[rec[1]]
                result=(b,a)
            else:
                raise AssertionError(("unknown literal fraction node",op))
            fraction_cache[ix]=result
            fractions.append(dict(input=ix,operation=op,
                 actualChildren=[dict(node=j,numerator=fraction_cache[j][0].i,
                                      denominator=fraction_cache[j][1].i)
                                 for j in children(rec)],
                 numerator=result[0].i,denominator=result[1].i))
        return [fraction_cache[expr(r).i] for r in roots]

    class Certificate:
        def __init__(self,generators,labels,coefficients=None,value=None):
            self.generators=tuple(expr(g) for g in generators)
            self.labels=tuple(labels)
            assert len(self.generators)==len(self.labels)
            self.c=tuple(zero for _ in self.labels) if coefficients is None else tuple(
                    expr(c) for c in coefficients)
            assert len(self.c)==len(self.labels)
            self.value=sumx(c*g for c,g in zip(self.c,self.generators)) if value is None else expr(value)
        def __add__(self,other):
            assert self.labels==other.labels
            assert tuple(x.i for x in self.generators)==tuple(x.i for x in other.generators)
            return Certificate(self.generators,self.labels,
                [a+b for a,b in zip(self.c,other.c)],self.value+other.value)
        def __neg__(self):
            return Certificate(self.generators,self.labels,[-x for x in self.c],-self.value)
        def __sub__(self,other):
            return self+(-other)
        def scale(self,scalar):
            scalar=expr(scalar)
            return Certificate(self.generators,self.labels,
                               [scalar*c for c in self.c],scalar*self.value)
        def bind(self,actual,label,rule,complete_operands):
            record=dict(label=label,actualTarget=expr(actual),
                        ordinaryValue=self.value,coefficients=self.c,
                        allGenerators=self.generators,allLabels=self.labels,
                        exactRule=rule,completeOperands=complete_operands)
            remember("FULL_ORDINARY_IDENTITY_BINDING",record)
            self.value=expr(actual)
            return self

    def basis_certificate(generators,labels,index0):
        coefficients=[zero for _ in labels]
        coefficients[index0]=one
        return Certificate(generators,labels,coefficients,expr(generators[index0]))

    return dict(X=X,expr=expr,zero=zero,one=one,node=node,nodes=nodes,
                polynomial=polynomial,polynomials=polynomials,symbol=symbol,
                sumx=sumx,productx=productx,children=children,topo=topo,
                external_certificate=external_certificate,external=external,
                inverse=inverse,units=units,hom=hom,homomorphisms=homomorphisms,
                difference=difference,differences=differences,
                literal_fraction=literal_fraction,fractions=fractions,
                Certificate=Certificate,basis_certificate=basis_certificate)

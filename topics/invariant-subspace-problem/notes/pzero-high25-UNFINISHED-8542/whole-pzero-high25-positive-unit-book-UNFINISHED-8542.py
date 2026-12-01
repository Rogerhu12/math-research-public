# Positive comparison of two actual fractions which happen to have the
# same finite value after clearing. The genuine denominator payments and
# the ambient polynomial cofactor vector are all needed, even when both
# finite denominators vanish. Static incomplete input.
def make_positive_unit_book(runtime,ordinary,kernel,adapter,chart):
    one,zero,expr=ordinary["one"],ordinary["zero"],ordinary["expr"]
    book={};state={}
    def connect(transport,payments):
        assert not state
        state.update(transport=transport,payments=payments)
    def fixed(operand,witness,fee,origin):
        operand,witness=expr(operand),expr(witness)
        assert fee.labels==adapter["labels"]
        fee.bind(one-witness*operand,(chart,"physical-unit"),
                 "finite old or selected-chart witness with complete positive error",origin)
        return dict(operand=operand,witness=witness,error=fee,origin=origin)
    def transfer(older,operand,diff,origin):
        # diff = operand-old. Do not reverse the physical or model boundary.
        operand=expr(operand);v=older["operand"];w=older["witness"]
        assert diff.value.i==(operand-v).i
        return fixed(operand,w,older["error"]-diff.scale(w),
                     dict(old=older,difference=diff,origin=origin))
    def compare(left,right,role):
        tr,pay=state["transport"],state["payments"]
        a,b=tr["transport"]((left,right))
        assert left.ring is kernel.ring and right.ring is kernel.ring
        assert left.n*right.d==right.n*left.d
        cross=a["n"]*b["d"]-b["n"]*a["d"]
        normal=adapter["localZero"](cross,(role,"complete-lifted-cross-product"))
        cleared=a["error"].scale(b["den"])-b["error"].scale(a["den"])+normal
        d=pay["multiply"](pay["denominator"](left),pay["denominator"](right))
        value=a["raw"]-b["raw"]
        result=cleared.scale(d["witness"])+d["error"].scale(value)
        result.bind(value,(chart,role),"positive cross multiplication and both original denominators",
                    dict(left=a,right=b,fieldDifference=normal,crossPolynomial=cross,
                         unreversedError=cleared,positivePaidProduct=d))
        return result
    def register(name,fraction,payment):
        image=state["transport"]["transport"]((fraction,))[0]
        assert image["raw"].i==payment["operand"].i
        item=book.setdefault(name,dict(exact={},representative=(fraction,payment)))
        item["exact"][payment["operand"].i]=payment
    def register_direct(name,payment):
        # Z and dA must be available before any fraction uses their inverses.
        item=book.setdefault(name,dict(exact={},representative=None))
        item["exact"][payment["operand"].i]=payment
    def resolve(origin,x,rows,labels):
        assert tuple(labels)==adapter["labels"] and tuple(a.i for a in rows)==tuple(a.i for a in adapter["rows"])
        assert origin["kind"]=="bound_original_or_selected_position_unit"
        assert origin["physicalChart"]["chart"]["ring"] is kernel.ring
        name=origin["name"];ff=origin["denominatorFraction"]
        item=book[name]
        if x.i in item["exact"]:actual=item["exact"][x.i]
        else:
            old,pay=item["representative"]
            h=compare(ff,old,("separate-fee-for-same-named-physical-support",name))
            actual=transfer(pay,x,h,dict(bound=origin,representative=old))
            item["exact"][x.i]=actual
        h=-actual["error"]
        h.bind(x*actual["witness"]-one,(chart,name,"division-witness-sign"),
               "reverse the complete old ordinary unit fee",
               dict(actual=actual,physicalDenominator=x,boundFraction=ff))
        return actual["witness"],h,actual
    return dict(connect=connect,fixed=fixed,transfer=transfer,compare=compare,
                register=register,registerDirect=register_direct,resolve=resolve,book=book)

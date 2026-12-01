# Whole p=0, full 25 actual sources: arithmetic module.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.
# This file is loaded only by the future single registered entry.
# No former FIRST entry or mathematical output is imported.
#
# All values below are exact. Coefficient inverses have QQ[z]/phi Bezout
# witnesses; source-level inverse payments are handled by the bridge module.

def make_arithmetic(runtime):
    fmpq = runtime["fmpq"]
    fmpq_poly = runtime["fmpq_poly"]
    fmpq_mpoly_ctx = runtime["fmpq_mpoly_ctx"]
    tick = runtime["tick"]
    remember = runtime["remember"]
    UP0, UP1 = fmpq_poly([]), fmpq_poly([1])
    ZZ = fmpq_poly([0, 1])

    def up(value):
        if isinstance(value, fmpq_poly):
            return value
        if isinstance(value, (tuple, list)):
            return fmpq_poly(value)
        return fmpq_poly([value])

    def udiv(a, b, label):
        tick()
        a, b = up(a), up(b)
        assert b
        q, r = divmod(a, b)
        assert q*b+r == a
        assert not r or int(r.degree()) < int(b.degree())
        remember("QQ_UNIVARIATE_DIVISION",
                 dict(label=label, dividend=a, divisor=b,
                      quotient=q, remainder=r))
        return q, r

    def uxgcd(a, b, label):
        a0, b0 = up(a), up(b)
        r0, r1 = a0, b0
        s0, s1, t0, t1 = UP1, UP0, UP0, UP1
        steps = []
        while r1:
            q, r = udiv(r0, r1, (label, len(steps)))
            steps.append((r0, r1, q, r))
            r0, r1 = r1, r
            s0, s1 = s1, s0-q*s1
            t0, t1 = t1, t0-q*t1
        if r0:
            scale = fmpq(1)/r0[int(r0.degree())]
            r0, s0, t0 = r0*scale, s0*scale, t0*scale
        assert s0*a0+t0*b0 == r0
        remember("QQ_UNIVARIATE_BEZOUT",
                 dict(label=label, left=a0, right=b0, gcd=r0,
                      leftCofactor=s0, rightCofactor=t0, divisions=steps))
        return r0, s0, t0

    class Field:
        def __init__(self, phi, field_id):
            self.phi = up(phi)
            self.field_id = field_id
            assert self.phi and int(self.phi.degree()) >= 1
            assert self.phi[int(self.phi.degree())] == 1
            self.inverse_cache = {}
            self.zero = CF(self, 0)
            self.one = CF(self, 1)
            self.z = CF(self, ZZ)

        def element(self, x=0):
            if isinstance(x, CF):
                assert x.field is self
                return x
            return CF(self, x)

        def reduce(self, value, label):
            value = up(value)
            if not value or int(value.degree()) < int(self.phi.degree()):
                return value
            quotient, remainder = divmod(value, self.phi)
            assert quotient*self.phi+remainder == value
            assert not remainder or int(remainder.degree()) < int(self.phi.degree())
            remember("ACTUAL_PHI_REMAINDER",
                     dict(field=self.field_id, label=label, value=value,
                          phi=self.phi, quotient=quotient, remainder=remainder))
            return remainder

        def inverse(self, x):
            x = self.element(x)
            assert x
            key = tuple(str(x.v[i]) for i in range(int(x.v.degree())+1))
            if key in self.inverse_cache:
                return self.inverse_cache[key]
            gcd, a, b = uxgcd(x.v, self.phi,
                             ("coefficient-inverse", self.field_id, key))
            assert gcd == UP1
            quotient, inverse = udiv(a, self.phi,
                                    ("inverse-representative", self.field_id, key))
            cofactor = b+quotient*x.v
            assert inverse*x.v+cofactor*self.phi == UP1
            answer = CF(self, inverse)
            remember("COEFFICIENT_INVERSE_ORDINARY",
                     dict(field=self.field_id, operand=x.v,
                          inverse=inverse, phi=self.phi, phiCofactor=cofactor))
            self.inverse_cache[key] = answer
            return answer

    class CF:
        __slots__ = ("field", "v")
        def __init__(self, field, value=0):
            self.field = field
            if isinstance(value, CF):
                assert value.field is field
                self.v = value.v
            else:
                self.v = field.reduce(up(value), "coefficient-operation")
        def __bool__(self):
            return bool(self.v)
        def __neg__(self):
            return CF(self.field, -self.v)
        def __add__(self, other):
            other = self.field.element(other)
            return CF(self.field, self.v+other.v)
        __radd__ = __add__
        def __sub__(self, other):
            return self+(-self.field.element(other))
        def __rsub__(self, other):
            return self.field.element(other)+(-self)
        def __mul__(self, other):
            other = self.field.element(other)
            return CF(self.field, self.v*other.v)
        __rmul__ = __mul__
        def __truediv__(self, other):
            return self*self.field.inverse(other)
        def __rtruediv__(self, other):
            return self.field.element(other)*self.field.inverse(self)
        def __pow__(self, exponent):
            assert isinstance(exponent, int) and exponent >= 0
            result, base = self.field.one, self
            while exponent:
                if exponent & 1:
                    result = result*base
                exponent //= 2
                if exponent:
                    base = base*base
            return result
        def __eq__(self, other):
            if isinstance(other, CF) and other.field is not self.field:
                return False
            return self.v == self.field.element(other).v

    def trim(a):
        out = list(a)
        while out and not out[-1]:
            out.pop()
        return out

    def padd(a, b, zero):
        return trim([(a[i] if i < len(a) else zero) +
                     (b[i] if i < len(b) else zero)
                     for i in range(max(len(a), len(b)))])

    def pneg(a):
        return trim([-x for x in a])

    def psub(a, b, zero):
        return padd(a, pneg(b), zero)

    def pmul(a, b, zero):
        if not a or not b:
            return []
        out = [zero for _ in range(len(a)+len(b)-1)]
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        out[i+j] = out[i+j]+ai*bj
        return trim(out)

    def pscale(a, c):
        return trim([x*c for x in a])

    def pdiv(a, b, field, label):
        tick()
        a, b = trim(a), trim(b)
        assert b
        original = list(a)
        quotient = [field.zero for _ in range(max(0, len(a)-len(b)+1))]
        inv = field.inverse(b[-1])
        while a and len(a) >= len(b):
            shift, scalar = len(a)-len(b), a[-1]*inv
            quotient[shift] = quotient[shift]+scalar
            for j, bj in enumerate(b):
                a[shift+j] = a[shift+j]-scalar*bj
            a = trim(a)
        quotient = trim(quotient)
        assert padd(pmul(quotient, b, field.zero), a, field.zero) == original
        assert not a or len(a) < len(b)
        remember("FIELD_POLYNOMIAL_DIVISION",
                 dict(field=field.field_id, label=label, dividend=original,
                      divisor=b, quotient=quotient, remainder=a))
        return quotient, a

    def pxgcd(a, b, field, label):
        a0, b0 = trim(a), trim(b)
        r0, r1 = a0, b0
        s0, s1, t0, t1 = [field.one], [], [], [field.one]
        steps = []
        while r1:
            q, r = pdiv(r0, r1, field, (label, len(steps)))
            steps.append((r0, r1, q, r))
            r0, r1 = r1, r
            s0, s1 = s1, psub(s0, pmul(q, s1, field.zero), field.zero)
            t0, t1 = t1, psub(t0, pmul(q, t1, field.zero), field.zero)
        if r0:
            inv = field.inverse(r0[-1])
            r0, s0, t0 = pscale(r0, inv), pscale(s0, inv), pscale(t0, inv)
        assert padd(pmul(s0, a0, field.zero), pmul(t0, b0, field.zero),
                    field.zero) == r0
        remember("COMPLETE_EG_BEZOUT",
                 dict(field=field.field_id, label=label, left=a0, right=b0,
                      gcd=r0, leftCofactor=s0, rightCofactor=t0,
                      allDivisions=steps))
        return r0, s0, t0

    def dot(a, b, zero):
        assert len(a) == len(b)
        out = zero
        for x, y in zip(a, b):
            out = out+x*y
        return out

    def matvec(a, x, zero):
        return [dot(row, x, zero) for row in a]

    def matmul(a, b, zero):
        assert not a or len(a[0]) == len(b)
        if not a:
            return []
        columns = [list(x) for x in zip(*b)]
        return [[dot(row, col, zero) for col in columns] for row in a]

    def eye(n, zero, one):
        return [[one if i == j else zero for j in range(n)] for i in range(n)]

    def linear_columns(columns, field, label, target=None):
        # Every column must already have been constructed. The caller passes
        # an immutable tuple to prevent a successful early pivot truncation.
        assert isinstance(columns, tuple)
        n = len(columns[0]) if columns else (len(target) if target is not None else 0)
        assert all(len(c) == n for c in columns)
        pivots = {}
        ranks, nodes = [], []
        for index, source in enumerate(columns):
            tick()
            v = list(source)
            provenance = {index: field.one}
            for row in sorted(pivots):
                if not v[row]:
                    continue
                old, tags = pivots[row]
                factor = v[row]
                v = [x-factor*y for x, y in zip(v, old)]
                for j, a in tags.items():
                    provenance[j] = provenance.get(j, field.zero)-factor*a
                    if not provenance[j]:
                        del provenance[j]
            row = next((j for j, x in enumerate(v) if x), None)
            if row is not None:
                inv = field.inverse(v[row])
                v = [x*inv for x in v]
                provenance = {j:a*inv for j,a in provenance.items()}
                pivots[row] = (v, provenance)
            nodes.append(dict(column=index, remainder=v, provenance=provenance,
                              pivotRow=row))
            ranks.append(len(pivots))
        result = dict(field=field.field_id, label=label, columns=columns,
                      completeScans=nodes, scanRanks=ranks, pivots=pivots)
        if target is not None:
            v = list(target)
            tags = {}
            for row in sorted(pivots):
                if not v[row]:
                    continue
                old, proof = pivots[row]
                factor = v[row]
                v = [x-factor*y for x, y in zip(v, old)]
                for j, a in proof.items():
                    tags[j] = tags.get(j, field.zero)+factor*a
                    if not tags[j]:
                        del tags[j]
            check = [field.zero for _ in range(n)]
            for index, scalar in tags.items():
                check = [x+scalar*y for x,y in zip(check, columns[index])]
            assert [x+y for x,y in zip(check, v)] == list(target)
            result.update(target=list(target), member=not any(v),
                          actualTargetRemainder=v, memberColumnTags=tags)
        remember("FULL_COLUMN_SCAN", result)
        return result

    def independent_columns(columns, field, label):
        scans = linear_columns(tuple(columns), field, label)
        indices = [node["column"] for node in scans["completeScans"]
                   if node["pivotRow"] is not None]
        basis = [columns[i] for i in indices]
        return basis, indices, scans

    def krylov_minimal_polynomial(algebra, value, identity, label):
        # Over a true field, n+1 powers are linearly dependent. All columns up
        # to the first dependence and its complete actual identity are kept.
        field = algebra.field
        powers = [identity]
        pivots = {}
        history = []
        for degree in range(algebra.dim+1):
            tick()
            v = list(algebra.coords(powers[-1]))
            relation = {degree: field.one}
            for row in sorted(pivots):
                old, tags = pivots[row]
                if not v[row]:
                    continue
                factor = v[row]
                v = [x-factor*y for x,y in zip(v, old)]
                for j,a in tags.items():
                    relation[j] = relation.get(j,field.zero)-factor*a
                    if not relation[j]:
                        del relation[j]
            row = next((i for i,x in enumerate(v) if x), None)
            history.append(dict(degree=degree,remainder=v,relation=relation))
            if row is None:
                polynomial = [relation.get(j,field.zero) for j in range(degree+1)]
                assert polynomial[-1] == field.one
                actual = algebra.zero
                for coefficient, power in zip(polynomial,powers):
                    actual = actual+algebra.scalar(coefficient)*power
                assert not actual
                remember("EXACT_KRYLOV_ANNIHILATOR",
                         dict(field=field.field_id,label=label,dimension=algebra.dim,
                              value=value,identity=identity,powers=powers,
                              polynomial=polynomial,allRows=history,
                              actualZero=actual))
                return polynomial
            inv = field.inverse(v[row])
            pivots[row] = ([x*inv for x in v],
                           {j:a*inv for j,a in relation.items()})
            powers.append(powers[-1]*value)
        raise AssertionError("finite Krylov bound failed")

    def unit_nil_split(algebra, value, identity, label):
        field = algebra.field
        polynomial = krylov_minimal_polynomial(algebra,value,identity,label)
        valuation = next(i for i,x in enumerate(polynomial) if x)
        h = polynomial[valuation:]
        assert h and h[0]
        if valuation == 0:
            unit_part, nil_part = identity, algebra.zero
            a, b = [field.one], []
        elif len(h) == 1:
            unit_part, nil_part = algebra.zero, identity
            a, b = [], [field.inverse(h[0])]
        else:
            tn = [field.zero for _ in range(valuation)]+[field.one]
            gcd, a, b = pxgcd(tn,h,field,(label,"Tn-h"))
            assert gcd == [field.one]
            def evaluate(p):
                out = algebra.zero
                for coefficient in reversed(p):
                    out = out*value+algebra.scalar(coefficient)*identity
                return out
            unit_part = evaluate(a)*(value**valuation)
            nil_part = evaluate(b)*evaluate(h)
        assert unit_part+nil_part == identity
        assert unit_part*nil_part == algebra.zero
        assert unit_part*unit_part == unit_part
        assert nil_part*nil_part == nil_part
        assert nil_part*(value**valuation) == algebra.zero
        h1 = h[1:]
        inv = algebra.zero
        for coefficient in reversed(h1):
            inv = inv*value+algebra.scalar(coefficient)*identity
        inv = -inv*algebra.scalar(field.inverse(h[0]))*unit_part
        assert value*inv == unit_part
        record = dict(field=field.field_id,label=label,value=value,identity=identity,
                      polynomial=polynomial,nilExponent=valuation,h=h,
                      bezoutA=a,bezoutB=b,unitIdempotent=unit_part,
                      nilIdempotent=nil_part,unitInverse=inv)
        remember("UNIT_NIL_SPLIT_RESIDUAL_FIELD_ONLY",record)
        runtime["register_idempotent_origin"](unit_part,record,"unit")
        runtime["register_idempotent_origin"](nil_part,record,"nil")
        return unit_part,nil_part,inv,record

    # The dual-number Faddeev identities use only rational 1/k.
    # They do not invert a polynomial leading coefficient or determinant.
    def dual_add(x,y):
        return (x[0]+y[0],x[1]+y[1])
    def dual_neg(x):
        return (-x[0],-x[1])
    def dual_mul(x,y):
        return (x[0]*y[0],x[0]*y[1]+x[1]*y[0])
    def dual_scale(x,c):
        return (x[0]*c,x[1]*c)
    D0, D1 = (UP0,UP0),(UP1,UP0)

    def dual_matrix_product(a,b):
        columns=list(zip(*b))
        answer=[]
        for row in a:
            out=[]
            for column in columns:
                value=D0
                for x,y in zip(row,column):
                    value=dual_add(value,dual_mul(x,y))
                out.append(value)
            answer.append(out)
        return answer

    def det_adjugate_dual(matrix,label):
        n=len(matrix)
        assert n and all(len(row)==n for row in matrix)
        B=[[D1 if i==j else D0 for j in range(n)] for i in range(n)]
        history=[]
        adjugate=None
        c=None
        for k in range(1,n+1):
            tick()
            product=dual_matrix_product(matrix,B)
            trace=D0
            for i in range(n):
                trace=dual_add(trace,product[i][i])
            c=dual_scale(trace,-fmpq(1,k))
            if k==n:
                adjugate=[[dual_scale(x,(-1)**(n-1)) for x in row] for row in B]
            nextB=[[dual_add(product[i][j],c) if i==j else product[i][j]
                    for j in range(n)] for i in range(n)]
            history.append(dict(k=k,B=B,matrixTimesB=product,c=c,nextB=nextB))
            B=nextB
        assert all(x==D0 for row in B for x in row)
        determinant=dual_scale(c,(-1)**n)
        actual=dual_matrix_product(matrix,adjugate)
        assert actual==[[determinant if i==j else D0 for j in range(n)] for i in range(n)]
        remember("DUAL_DETERMINANT_ADJUGATE",
                 dict(label=label,matrix=matrix,determinant=determinant,
                      adjugate=adjugate,allFaddeevRows=history,
                      exactMatrixReturn=actual))
        return determinant,adjugate

    return dict(Field=Field,CF=CF,up=up,udiv=udiv,uxgcd=uxgcd,
                trim=trim,padd=padd,pneg=pneg,psub=psub,pmul=pmul,
                pscale=pscale,pdiv=pdiv,pxgcd=pxgcd,dot=dot,matvec=matvec,
                matmul=matmul,eye=eye,linear_columns=linear_columns,
                independent_columns=independent_columns,
                krylov_minimal_polynomial=krylov_minimal_polynomial,
                unit_nil_split=unit_nil_split,
                det_adjugate_dual=det_adjugate_dual,
                UP0=UP0,UP1=UP1,ZZ=ZZ)

# An actual transfer whose first quadratic-twist point belongs to a rank-one Mordell–Weil group

Pending independent review. In the interpolation formula of pending-actual-quadratic-transfer-of-an-original-mixed-symbol.md use \(P_0=(-38025/289,2151240/4913)\), \(Q_0=(-144,1980)+(-219,0)\), \(A=1,c=-1\). The quadratic discriminant in that formula before primitive integer normalization equals
\[
 \left(\frac{574199622700848}{59769829899025}\right)^2D,\quad
 D=-37302200010337307623858040541
   =-3\cdot11\cdot73\cdot107\cdot137\cdot239\cdot269\cdot6709\cdot1546219\cdot1583851.
\]
All displayed prime factors can be tested by trial division up to their square roots. The quadratic is irreducible and distinct from the fiber quadratics: its linear coefficient is nonzero, while the two earlier fibers have zero linear coefficient. Directly substitute the root with \(+\sqrt{\operatorname{disc}}\) from the displayed signed square ratio. For either \(d=137,219\), if the anti point has coordinates \((x,y\sqrt D)\), send it to \((D x/g^2,D^2y/g^3)\), \(g=\gcd(d,|D|)\). This gives on \(E_{n_d}\), \(n_d=d|D|/g^2\), the actual rational points
\[
 \begin{array}{c|r|l}
 d &n_d&\text{point}\\ \hline
 137&272278832192243121342029493&
 (13553136235138264636272047856/25,\quad
   1364389673581773702827418070564367172573996/125)\\
 219&170329680412499121570128039&
 (-199592199606794003416487696/289,\quad
 -695434747502244925439053428382362098259780/4913)
 \end{array}
\]
Their signs change together for the opposite root. The nonzero ordinates show nontorsion by the rational torsion argument for all congruent-number curves. The resulting mixed symbol occurs in the actual transfer identity of the preceding note.

Here the usual 2-Selmer dimensions are respectively 3 and 5. In particular the rational rank of the first curve is exactly one and \(\Sha(E_{n_{137}}/\mathbf Q)[2]=0\). The rank of the second lies between one and three. The following implementation includes the finite local conditions and reproduces the dimensions from the displayed factorization.

For an odd squarefree \(n\), take the split two-descent coordinates \(x,x-n\). Outside \(2n\) the usual condition is the unramified condition and is automatic for these signed \(S\)-units. Thus global squareclasses lie in two copies of the span of \(-1,2\), and the prime divisors of \(n\). At each odd prime \(v\mid n\) the two torsion-point Kummer images \((-1,-n),(n,2)\) are a basis of the full local usual condition: their valuation vectors are independent and \(E(\mathbf Q_v)/2E(\mathbf Q_v)\) has dimension two. At \(v=2\) those same two vectors remain independent (\(-1\) is nonsquare; 2 in the second vector has odd valuation). A third independent vector is \((1,1-4n)\), realized by \(x=1/4\), since \(64(x^3-n^2x)=1-16n^2\) is a 2-adic square. Its first coordinate is trivial and its second is the nontrivial unit 5 modulo 8; it is independent of the two torsion vectors. The local dimension is three by the formal 2-adic line and full two-torsion. At infinity the two connected components give the line spanned by \((-1,-n)\). These are therefore the entire local Kummer images. For each place the following binary matrix calculation imposes membership in that span.

```python
from math import isqrt

factors = [3, 11, 73, 107, 137, 239, 269, 6709, 1546219, 1583851]
assert all(all(p % v for v in range(2, isqrt(p) + 1)) for p in factors)

def rank(vectors):
    pivots = {}
    for value in vectors:
        while value:
            index = value.bit_length() - 1
            if index not in pivots:
                pivots[index] = value
                break
            value ^= pivots[index]
    return len(pivots)

def selmer_dimension(primes):
    from math import prod
    n = prod(primes)
    places = [2] + primes
    units = [-1] + places
    columns = [0] * (2 * len(units))
    offset = 0
    for v in places + [0]:
        width = 1 if v == 0 else (3 if v == 2 else 2)
        def squareclass(x):
            if v == 0:
                return int(x < 0)
            e = 0
            while x % v == 0:
                x //= v
                e ^= 1
            if v == 2:
                return e + 2 * (x % 8 in [3, 7]) + 4 * (x % 8 in [3, 5])
            return e + 2 * (pow(x, (v-1)//2, v) != 1)
        def local(x, y):
            return squareclass(x) | (squareclass(y) << width)
        image = [local(-1, -n), local(n, 2)]
        if v == 2:
            image.append(local(1, 1-4*n))
        tests = []
        for test in range(1 << (2*width)):
            if any((test & vec).bit_count() % 2 for vec in image):
                continue
            if rank(tests + [test]) > len(tests):
                tests.append(test)
        for side in range(2):
            for j, unit in enumerate(units):
                vec = squareclass(unit) << (side*width)
                for k, test in enumerate(tests):
                    if (vec & test).bit_count() % 2:
                        columns[side*len(units)+j] |= 1 << (offset+k)
        offset += len(tests)
    return len(columns) - rank(columns)

assert selmer_dimension([v for v in factors if v != 137]) == 3
assert selmer_dimension([v for v in factors if v not in [3, 73]]) == 5
```

This is a rank-one statement for the actual first transfer twist, not a finiteness theorem for mixed zero-cycles on the product of the two different twist curves. In particular it does not discard the norm term or resolve a usual Sha at infinitely many primes.
# A rank-zero character in the original quadratic neighbor representation

Let \(E/\mathbf Q\) be non-CM, with rational cube \(J=j(E)\). Write \(\delta=[\Delta]=[J-1728]\) in the rational squareclass group. The equality follows from \(c_6^2=(J-1728)\Delta\); also \(\Delta=(c_4/\sqrt[3]J)^3\). For every actual nonsplit-normalizer prime \(p>37\), use its real character
\[
 D_p=p^*d_{K_p}^{[p=3\bmod4]},\qquad p^*=(-1)^{(p-1)/2}p
\]
from [the quadratic neighbor construction](R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). Put
\[
 \mathcal C=\langle-1,3,\ \ell:\ell\text{ prime},\ \ell=5\bmod12\rangle
       \ \subset\ \mathbf Q^\times/\mathbf Q^{\times2}.
\]
There is no bound on the support in this subgroup. Write \(H=\operatorname{den}(J)\).

* If \(\delta D_p\in\mathcal C\), the specified rational \(p\)-neighbor twist has rank zero. All the [finite-place denominator](R2119-one-cyclotomic-norm-for-all-rational-invariants-in-the-quadratic-neighbor-test.md) and [complex height](R2119-the-complex-disk-total-height-and-actual-Cartan-depths-of-the-quadratic-neighbor-test.md) bounds for its torsion sum apply. In particular, a nonintegral \(J\) with even one pole order divisible by \(p^2\), or with any larger actual exceptional prime on the same curve, is impossible under this condition. For integral \(J\) the same character excludes three attained layers at primes at least \(p\) for sufficiently large \(p\).
* Let \(T\) be a finite nonempty set of actual exceptional primes on this curve, \(T'=T\setminus\{\max T\}\), and let \(W=\langle D_p:p\in T'\rangle\). If \(H>1\), then
\[
                  \delta W\ \cap\ \mathcal C=\varnothing.                    \tag{1}
\]
Thus a single linear system in the parity of valuations at the excluded primes tests every character of the same field at once. Section 3 gives an actual-prime exclusion in which the quotient fields are unrestricted and the test can use several columns.
* In particular, suppose \(p=11\bmod24\) and
\[
       \delta=[\pm3^e p D],\qquad e\in\{0,1\},\qquad
       D>0\text{ squarefree, all }\ell\mid D\text{ equal }5\bmod12.           \tag{2}
\]
Every possible original \(K_p\) puts \(\delta D_p\) in \(\mathcal C\). The preceding single-character conclusions therefore require no choice of \(K_p\). Section 4 supplies infinitely many distinct non-CM rational cube inputs for which every mod-\(r\) image is surjective for \(r>37\). In this example the specified genuine pole allows \(p=59\) under its Tate congruence and tests both possible quotient fields.

## 1. A rational uniform upper bound on the character spaces

Put \(M_d:Y^2=X^3+d^3\) for a rational nonzero parameter \(d\), taken modulo squares. The rank-zero result used here is classical: it is the theorem attributed to Nagell in I. Connell, *Elliptic Curve Handbook* (February 1999), Proposition 3.6.11, pp. 357–358. Proposition 3.6.3 gives the standard two-isogeny rank formula. [Connell's original handbook, Proposition 3.6.11 and its proof](https://vixra.org/pdf/2312.0014v1.pdf#page=210). We give the local argument to fix both signs, the prime three and the application to the present twists.

For \(d\in\mathcal C\), first write a signed squarefree representative. The rational three-isogeny on \(Y^2=X^3+b\) has target \(Y^2=X^3-27b\). In particular \(M_{3d}\) maps to \(Y^2=X^3-729d^3\), which is isomorphic to \(M_{-d}\) by dividing coordinates by \(3^2,3^3\). Thus we may assume \(3\nmid d\); every prime dividing \(d\) is then \(5\bmod12\), and \(d\) is odd of either sign.

Translating the rational two-torsion root to zero gives the isogenous pair
\[
   V^2=U(U^2-3dU+3d^2),\qquad
   V'^2=U'(U'^2+6dU'-3d^2).
\]
For a model \(y^2=x(x^2+A x+B)\), the descent sends a nonzero \(x\) to \([x]\) and the rational point \((0,0)\) to \([B]\). A class in the image has a signed squarefree representative \(a\mid B\) and a solution in coprime integers \(u,v\) of
\[
                n^2=a u^4+A u^2v^2+(B/a)v^4 .                            \tag{3}
\]
The identity and the kernel point can be treated separately. For other points the support assertion follows at a prime outside \(B\) because a negative \(x\)-valuation is even and, for positive \(x\)-valuation, \(x^2+Ax+B\) is a unit. Writing \(x=a u^2/v^2\) gives (3); its rational square on the left is an integer.

If \(\ell\mid a\) and \(\ell\mid d\), write \(h=d/\ell,\ e=a/\ell\); both are \(\ell\)-units. Divide the right side by \(\ell\). If it is nonzero modulo \(\ell\), its valuation before division is exactly one, impossible. The first and last terms force \(u,v\) both units for a possible zero, by coprimality. With \(z=u^2/v^2\), reduction gives either
\[
      e z^2-3h z+3h^2/e=0,\qquad\text{or}\qquad
      e z^2+6h z-3h^2/e=0.
\]
Their discriminants are \(-3h^2\) and \(48h^2\). Both are nonsquares for \(\ell=5\bmod12\). Hence neither descent image contains an \(\ell\) from \(d\). The first quadratic factor \(U^2-3dU+3d^2\) is positive on the real line, so the first image consists of \(1,3\). On the second model only \(1,-1,3,-3\) remain, and \(-3\) is present. For the class \(-1\), (3) becomes \(n^2=-u^4+6du^2v^2+3d^2v^4\). If \(3\nmid u\), the right side is \(-1\bmod3\); if \(3\mid u\), its valuation is one, since \(3\nmid dv\). This rules out both \(-1\) and its product \(3\) with \(-3\). The two images have orders two and two, giving \(2^{\operatorname{rank} M_d}=2\cdot2/4=1\). This uses no parity conjecture or estimate for varying ranks.

Write \(\Delta=t^3\). The two possible neighbor targets before their quadratic character have coefficients \(-1728 t^3\) and \(-1728 t^{-3}\), rationally equivalent by scaling coordinates with \(t^2,t^3\). From the first curve, the rational three-isogeny gives the coefficient \(46656t^3=6^6t^3\). Dividing coordinates by \(6^2,6^3\) identifies the result with \(M_t\). Since \([t]=[\Delta]=\delta\), twisting by a character \(\chi\) gives rational isogeny to \(M_{\delta\chi}\). Thus every character with \(\delta\chi\in\mathcal C\) has zero rational rank. This applies to a character space over a multiquadratic extension of \(\mathbf Q\), since the points with that sign are the rational quadratic-twist points after tensoring with \(\mathbf Q\). The rational cube hypothesis makes the common real cubic field in [the cross-prime theorem](R2119-all-original-neighbor-characters-on-one-mordell-curve.md) equal to \(\mathbf Q\).

## 2. Consequences for original prime and composite orders

For \(\chi=D_p\) the first assertion follows by applying the actual rational signed-neighbor construction on the rank-zero twist. At a true pole \(q\) with \(p^2\mid v_q(H)\), one has \(H^{1/p}\ge(2p-1)^p>N_p\), contradicting the torsion bound. If \(r>p\) is another actual exceptional prime, its Tate constraint gives \(pr\mid v_q(H)\) and \(q\ge2r-1\) at every pole, with the same contradiction. Otherwise for \(H>1\) retain the exact norm budget, including the product across distinct rational \(J\) for fixed \(p\). For integral \(J\) the complex-disk height bound and the full original period inequality give the indicated sufficiently-large-\(p\) three-layer exclusion.

For (1), the [composite-order theorem](R2119-a-regular-quadratic-representation-from-composite-order-neighbors.md) places the full regular representation of \(\operatorname{Gal}(\mathbf Q(\sqrt W)/\mathbf Q)\) in the Mordell group tensored with \(\mathbf Q\) when \(H>1\). It includes every product character, also when the listed \(D_p\) have a relation. The trivial direction is the nontorsion original point in the cross-prime theorem. Each character therefore has positive rational twist rank. Section 1 gives (1).

The earlier single-prime test covered \(\delta D_p=1,-3\). [R1923](../results/R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) supplies separate size restrictions for its stripped conductors in the applicable parity rows. No size threshold for the support product \(D\) is imposed here. If \(\delta\in\mathcal C\) already, the original point itself is on a rank-zero curve; its torsion-rational-invariant classification in the cross-prime theorem must be used. This observation alone does not furnish an unrestricted non-CM family. The explicit family below has \(\delta\notin\mathcal C\).

## 3. Which characters the original ramification forces

Let \(v_{\rm bad}\) record, modulo two, the valuations at 2 and at every prime \(r>3\) with \(r\ne5\bmod12\). Its kernel on rational squareclasses is exactly \(\mathcal C\). Only the finite support of the actual classes is needed. For \(H>1\), (1) asserts precisely that \(v_{\rm bad}(\delta)\) is outside the span of the columns \(v_{\rm bad}(D_p)\), \(p\in T'\). Equivalently, some linear functional supported on these finitely many bad primes vanishes on all the columns and takes value one on the original discriminant. This test retains every valuation of the rational classes and permits arbitrary numbers of ramified primes.

For (2), [R1318, §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) puts every odd prime ramified in \(K_p\) in the squareclass support of \(\delta\). Its own \(p\) is unramified. By [R15, §4](../results/R15-ramification-splitting-and-cube-numerator.md), since \(p=3\bmod8\), the positive squarefree \(k_p\) with \(K_p=\mathbf Q(\sqrt{-k_p})\) is odd. These statements give \(D_p=[p k_p]\), with every prime of \(k_p\) either three or a divisor of \(D\). Consequently \(\delta D_p\in\mathcal C\) whatever the actual quotient field.

More generally assume \(\delta\) is odd and all primes \(r>3,\ r\ne5\bmod12\) in its support form a nonempty set \(V\) of primes \(11\bmod24\). If every element of \(V\) belongs to \(T'\), form the directed graph on \(V\) with an arrow from \(p\) to a distinct \(r\) when \(K_p\) ramifies at \(r\). There can be no directed two-cycle by the mutual-ramification theorem. The columns for \(p\in V\), restricted to these bad rows, form the identity plus the directed adjacency matrix (in the row-for-ramified-prime convention). All other bad rows vanish by R1318 and the oddness of each \(k_p\). If there is no directed cycle, a topological ordering makes this square block triangular with diagonal one. Some product of its columns then equals \(v_{\rm bad}(\delta)\), which is the all-ones vector on \(V\). This contradicts (1). Thus the supposed set of exceptional primes must have a directed cycle of length at least three. In particular it is impossible when \(1\le |V|\le2\). For larger \(V\), it suffices that the tournament with allowed arrows \(p\to r\) only when \((r/p)=1\) be acyclic; the ramification calculation in the cross-prime theorem proves this arrow condition.

One cannot deduce column-span membership from the absence of a two-cycle alone. On a directed three-cycle the columns of identity plus adjacency span the even-weight subspace, which omits the all-ones vector. The congruences of the permitted Legendre orientations for such a triangle can be assigned to three primes \(11\bmod24\) by successive use of Dirichlet and quadratic reciprocity. Taking each formal \(K_p\) ramified just at its successor gives that matrix; this illustrates the limitation of the local character tests and makes no assertion that the labels arise from a single exceptional elliptic curve.

## 4. An infinite family with an exact admissible pole and an unconditional conclusion for every prime above 37

Use the single original candidate \(p=59\) and the auxiliary good prime \(q=1181\). Write \(d=295=5\cdot59\) and \(b=d^3\). The point
\[
 P=(-24895/11^2,\ 5481900/11^3)\in M_d(\mathbf Q)
\]
is verified by the integer identity \(5481900^2=(-24895)^3+d^3\,11^6\). On this Mordell curve the rational torsion is killed by six, as shown by reduction at primes \(2\bmod3\) in the cross-prime theorem. There is no rational three-torsion: its abscissa would be zero, which requires \(d^3\) square, or have cube \(-4d^3\), impossible over \(\mathbf Q\). The displayed point is not two-torsion, so it has infinite order.

Map \(P=(x,y)\) by the rational three-isogeny and a scaling to
\[
 B:\ C_6^2=C_4^3-1728d^3,\qquad
 M=\left(4\frac{x^3+4b}{x^2},\
          8y\frac{x^3-8b}{x^3}\right).
\]
These are the usual degree-three functions from \(M_d\) to the curve of coefficient \(-27b\), followed by scaling by \((4,8)\). Put \(T_2=(12d,0)\) and \(Q=M+T_2\). For any nonexceptional point of this coordinate chart, the pair \((C_4,C_6)\) gives the rational Weierstrass equation
\[
                 y_0^2=x_0^3-(C_4/48)x_0-C_6/864.
\]
Its discriminant equals \(d^3\), its two-division sign is \(\delta=[295]\), and \(J=(C_4/d)^3\).

The fixed \(q=1181\) is prime by trial division through 31. It is \(1\bmod59,\ 1\bmod5,\ 5\bmod12\); it divides none of the discriminant primes of \(B\). Cubing is a bijection on \(\mathbf F_q\), so \(\#B(\mathbf F_q)=q+1=1182\). The descent coordinate of \(M\) for \(T_2\) is \(3\), since
\[
 x(M)-12d=4(x+d)(x-2d)^2/x^2,\qquad x+d=10800/121=3(60/11)^2.
\]
The descent class of \(T_2\) itself is \(3(12d)^2\). The reduction of \(Q\) therefore has trivial descent class. The character on \(B(\mathbf F_q)\) is nontrivial since \(T_2\) has class \(3\) and \((3/q)=-1\). Its kernel has odd order \(591\). In particular \(m_0Q\) is in the formal group at \(q\), where \(m_0=59\cdot591=34869\) is odd. At \(59\), the rational \(x\)-coordinate of \(P\) is a unit, and the formula for \(M\) then has unit \(x(M)\). The displayed model of \(B\) is minimal there, since its constant coefficient has valuation three. The reduction of \(M\) is a nonsingular point of the cuspidal special fiber, whose nonsingular group over \(\mathbf F_{59}\) is additive. Thus \(59M\) belongs to the formal group at \(59\).

For the local parameter \(z=-C_4/C_6\) at the identity of \(B\), one has
\[
                   z(m_0Q)\equiv87q\pmod{q^2}.                               \tag{4}
\]
Here is a fixed-size calculation in ordinary Python, using Jacobian projective coordinates \((X,Y,Z)\) with affine coordinates \(X/Z^2,Y/Z^3\). The operations in the calculation give a primitive final triple over \(\mathbf Z/q^2\); the additional checks show that every intermediate sum or doubling used below gives a primitive triple. Identity inputs are handled as the identity.

```python
import math

q, d = 1181, 295
N = q*q
assert all(q % k for k in range(2, math.isqrt(q) + 1))
assert 5481900**2 == (-24895)**3 + d**3 * 11**6

def inv(x):
    return pow(x, -1, N)

x = -24895 * inv(121) % N
y = 5481900 * inv(1331) % N
X = 4 * (x**3 + 4*d**3) * inv(x*x) % N
Y = 8 * y * (x**3 - 8*d**3) * inv(x**3) % N
slope = Y * inv(X - 12*d) % N
xq = (slope*slope - X - 12*d) % N
yq = (slope*(X-xq) - Y) % N

def primitive(triple):
    result = tuple(value % N for value in triple)
    assert any(value % q for value in result)
    return result

def double(P):
    x, y, z = P
    w, u = 3*x*x, 4*x*y*y
    x3 = w*w - 2*u
    return primitive((x3, w*(u-x3) - 8*y**4, 2*y*z))

def add(P, Q):
    if P is None:
        return Q
    x, y, z = P
    X, Y, Z = Q
    u, v = x*Z*Z % N, X*z*z % N
    s, t = y*Z**3 % N, Y*z**3 % N
    h, w = (v-u) % N, (t-s) % N
    if h == 0:
        if w == 0:
            return double(P)
        assert w % q
        return (1, 1, 0)
    x3 = w*w - h**3 - 2*u*h*h
    return primitive((x3, w*(u*h*h-x3) - s*h**3, z*Z*h))

R, A, n = None, (xq, yq, 1), 59*591
while n:
    if n % 2:
        R = add(R, A)
    n //= 2
    if n:
        A = double(A)
assert (xq, yq) == (871155, 590098)
assert R == (655148, 1260067, 929447)
assert -R[0] * R[2] * inv(R[1]) % N == 87*q
```

For every positive odd \(h\) prime to \(q\), take the point \(mQ\) with
\[
                         m=m_0\,1181^{\,59^2-1}h.
\]
Standard good formal-group multiplication, or its logarithm with unit leading derivative and valuation preserved on \(v_q(z)\ge1\), gives \(v_q(z(mQ))=59^2\) by (4). Hence the *exact* pole order of its rational invariant is \(-v_qJ=6\cdot59^2\). The place 59 is not a pole. Indeed \(mQ=mM+T_2\); here \(mM\) is in the 59-adic formal group. The translation formula
\[
           x(T_2+mM)-12d=\frac{3(12d)^2}{x(mM)-12d}
\]
shows \(v_{59}(x(mQ)-12d)\ge4\). Thus \(J\equiv1728\bmod59\), allowing the supersingular \(1728\) residue at the candidate prime. The positive integers \(h\) give infinitely many distinct rational invariants since \(Q\) is nontorsion and the function \((C_4/d)^3\) has finite fibers. Their pole ensures they are all non-CM.

Suppose any curve of one of these invariants had an exceptional prime \(r>37\). Its pole at \(q\) forces \(r\mid6\cdot59^2\), so \(r=59\). Quadratic twisting leaves the discriminant squareclass and \(J\) unchanged. R1318 and the oddness of \(k_{59}\) leave \(K_{59}=\mathbf Q(i)\) or \(\mathbf Q(\sqrt{-5})\): only 5 may divide the positive odd \(k_{59}\), since 59 is unramified there. At \(q\), both fields split and \(q=1\bmod59\), so this particular pole does allow the required Tate congruence and the Cartan field's local splitting. In the first candidate \(\delta D_{59}=5\); in the second it is \(1\). Both twists have rank zero by Section 1. The pole order is divisible by \(59^2\), contradicting the finite norm bound for either candidate. This proves surjectivity for every \(r>37\) on every member. No claim about other local conditions passing on these curves is needed.

The earlier all-prime family in [R2052, Part III](../results/R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) used a quartic denominator test in the \(p=5\bmod12\) branch. Here \(59=11\bmod24\), and the original pole and the rank-zero test use the actual two-division class \(295\). For unrestricted \(J\) the zero-rank squareclasses need not occur in the required character coset.


## 5. Independent verification and the new use of the classical theorem

The source is commit `34f4cc5556f40a055721b61a0c907280f7641926`,
blob `d76a023478c9434e17a146da94ed594a94690292`.
Root and global independently read all 17,914 characters.
Root directly read Connell's original handbook, Proposition 3.6.3
and its proof, Proposition 3.6.11 and its proof, and the preceding
attribution to Nagell. The source linked in §1 is a complete copy
of that handbook. The zero-rank result itself is classical.
What is applied here is its whole squareclass subgroup to the
actual characters of the one original neighbor representation.

Root checked the exact reciprocity row in R15 §4: when the
original $p=3\bmod8$, equation (4.2) there forces the defining
positive squarefree radicand of $K_p$ to be odd. Thus §3 does
not assume that dyadic wild inertia is trivial or cyclic.
The valuation quotient includes the row at two before the
odd-radicand specialization; no unwanted squareclass is silently
removed in the linear test.

Root translated the displayed fixed Python certificate into
independent BigInt arithmetic modulo $1181^2$. Every projective
operation used was primitive, and the resulting values were
\[
 Q=(871155,590098)\pmod{1181^2},\qquad
 [34869]Q=(655148:1260067:929447)
\]
in the displayed Jacobian convention, with
$z([34869]Q)=102747=87\cdot1181\bmod1181^2$.
There were 20 nontrivial projective operations, all checked
for primitivity. Global independently used an affine local
calculation, obtaining $z([591]Q)=734582\bmod1181^2$;
multiplication by 59 gives the same nonzero depth-one residue.
The rational-point identity and primality of 1181 were checked
as exact integers.

The formal-group argument uses only a fixed ordinary local
parameter and the exact nonzero residue, and hence gives the
exact order $6\cdot59^2$ for every allowed $h$ in the infinite
family. At 59 the translation by the rational two-torsion point
is retained; it is not replaced by a claim that $mQ$ itself is
in the formal group there. Its invariant is integral with the
specified supersingular reduction.

The resulting family supplies a complete surjectivity conclusion
for its stated original rational invariants. It does not bound
exceptional primes on rational invariants whose actual character
coset avoids the zero-rank subgroup. Those cosets, general
noncube invariants, and all other remaining original cases are
still part of the uniformity problem.

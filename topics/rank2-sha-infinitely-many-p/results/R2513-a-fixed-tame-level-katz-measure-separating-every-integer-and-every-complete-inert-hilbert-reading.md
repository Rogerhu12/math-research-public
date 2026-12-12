# R2513 — A fixed tame level Katz measure separating every integer and every complete inert Hilbert reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-tame-level-katz-measure-separating-every-integer-and-every-complete-inert-hilbert-reading.md)。以下保留全部证明正文。

# A fixed tame level Katz measure separating every integer and every complete inert Hilbert reading

Take the data $E,N,a,p,q,m,\kappa,\eta$ of [the fixed-level residue separation](../notes/2026-12-12-all-depth-fixed-level-contractions-and-separation-of-the-unary-residues-without-raising-the-level.md). Recall $E:y^2=x^3+225$, $p,q$ are inert in the target CM field, $p^m\mid q+1$ and $a$ is a positive nonsquare, nonsquare also at both primes. We separate the **individual integers** in each coefficient at the same tame level $M_0=\operatorname{lcm}(16N,4a)$. This uses divided congruences of varying weights on the ordinary locus. It does not give a fixed classical weight.

Use an unramified coefficient ring $W$ sufficiently large for the expansions below and put $R=W/p^m$. Lift $\kappa$ to the root of $\kappa^2=a$ in $W$. For coefficient index $k\ge1$ and unary variable $n$ write
$$
      B=pqk-a n^2,\quad t=\kappa n,\quad r^2=-B,\quad
      r\equiv t\bmod p,\qquad v=\frac{r+t}{2\kappa}.
$$
Use only $B>0$, $p\nmid n$ and $q\nmid n$. Then $v\in\mathbf Z_p^\times$ because $r/t$ is the square root of $1-pqk/(a n^2)$ close to $1$. For every locally constant even function $f:\mathbf Z_p^\times\to R$ define
$$
        \mathcal D_\eta(f)=\sum_{k\ge1}X^k
             \sum_n \frac{f(v)}{r}\,Z_\eta(pqk-a n^2,n).             \tag{1}
$$
$Z_\eta$ is the complete sum with the old marking character and logarithmic line weights of the residue separation theorem, including the single type $\bar u=\kappa n$ at $p$. This is a bounded measure on $\mathbf Z_p^\times/\{\pm1\}$ valued in Katz modular forms modulo $p^m$ of tame level $\Gamma_1(M_0)$. It has the following exact properties.

* At each $k$ we can recover every $Z_\eta(B,n)$ from (1), including its exact precision modulo $p^m$. The modulus in $p^m\mid q+1$ is independent of how finely the measure is tested.
* As $\eta$ runs over all odd characters modulo $60$, some measure is nonzero if and only if there is a nonzero full one-conductor Hilbert derivative reading modulo $p^m$ for some fundamental field split at $2,3,5$ and inert at $p,q$. Either implies finiteness of the full usual $\Sha(E/\mathbf Q)[p^\infty]$.

## A four-variable harmonic extension

In the crystal coordinates of the preceding theorem put
$$
    D=u^2+pbc,\qquad U=u+t,\qquad V=u-t .
$$
Then $pQ=t^2-D$ on the quaternary lattice and $V\in pW$. Up to nonzero scalar the harmonic equation is
$$
              (p\,\partial_U\partial_V+\partial_b\partial_c)P=0 .
$$
On the chart where $U$ is a unit let $r=\sqrt D\equiv u\bmod p$ and $x=-b/(u+r)$. For each fixed integer $i\ge0$ and **every** sufficiently large odd integer $L$ there is a degree-$L$ harmonic polynomial approximating
$$
                         \frac{(r+t)^{L+1}}r\, x^i                   \tag{2}
$$
to any fixed precision, uniformly as $L$ increases. Off this chart it vanishes to that precision on the lattice.

To prove this, the function (2) is itself harmonic. The identities for $x$ in [the all-depth ternary calculation](../notes/2026-12-12-all-witt-depths-of-the-full-heegner-derivative-on-the-same-study-prime-quaternion-lattice.md) show that $x^i$ is harmonic in the ternary variables and its gradient is orthogonal to the radial gradient. The remaining radial operator is $\partial_r^2+2r^{-1}\partial_r-\partial_t^2$, which kills $r^{-1}(r+t)^{L+1}$. At $c=0$ the restriction is
$$
             2(-1)^i b^i U^{L+1}(U+V)^{-i-1}.
$$
Truncate this series in $V/U$ through degree $L-i$, writing the result as $b^i F(U,V)$. Extend it by the exact polynomial
$$
   P_{L,i}=b^i\sum_{s\ge0}
       \frac{(-pbc)^s}{s!(i+1)(i+2)\cdots(i+s)}
                             \partial_U^s\partial_V^s F.             \tag{3}
$$
The empty product is one. Successive terms cancel under the Laplacian and the sum terminates. In a term starting with $U^{L-i-j}V^j$ the derivative factor apart from the sign and $p^s$ is
$$
                \binom{L-i-j}{s}\binom js\big/\binom{s+i}i .
$$
This formula also holds for the infinite untruncated series with generalized integer binomials. The denominator divides out against the initial coefficient $\binom{i+j}{i}$ and $\binom js$, since their product divided by $\binom{s+i}i$ equals $\binom{i+j}{i+s}$. In particular the polynomials are integral. The untruncated extension is the expansion of (2) by uniqueness of the recurrence in powers of $bc$ after extracting $b^i$. These series converge: on the unit chart the factor $p^s V^{j-s}$ has valuation at least $j$, and each $j$ entails only $s\le j$. Omitted terms have $j>L-i$. On the nonunit chart both $U,V$ are multiples of $p$, so the terms retained have valuation at least $L-i-s\ge (L-i)/2$. This proves the claims. In particular the exponents no longer have to approach a designated weight $p$-adically.

## Divided congruences and the auxiliary level

Choose for each actual line quotient a fixed polynomial lifting its local reading in $x$ modulo $p^m$, as in the all-depth calculation. Use the same polynomial at every weight. Take a polynomial $F_0$ over $W[1/p]$ with only even powers, integral-valued on $\mathbf Z_p^\times$, approximating $f$ modulo $p^m$ there. Such polynomials follow for instance by extending by zero to $\mathbf Z_p$ and approximating residue indicators by binomial polynomials. Explicitly a base-$p$ digit modulo $p$ is $\binom z{p^j}\bmod p$ by Lucas and continuity. Products of the digit tests $1-(\binom z{p^j}-d)^{p-1}$ give a residue indicator modulo $p$, and raising the product to a high $p$-power gives the indicator modulo $p^m$. Average with the reflection by $-1$. Multiply by a sufficiently high power $z^{(p-1)p^A}$ with $A\ge m$ to place all exponents above any threshold without changing the values modulo $p^m$ on units. The denominator bound of the coefficients is unaffected by this shift.

Write $F_0(z)=\sum_L d_L z^{L+1}$ with odd $L$, $v_p(d_L)\ge-e$. Take the shift large enough for the approximations (3) through $p^{m+e}$ for every required monomial. Multiply the polynomials by $(2\kappa)^{-L-1}$ and use the coefficients $d_L$. For each physical line separately the resulting combined weight on the unit chart is
$$
                   r^{-1}F_0(v)\cdot J_{\rm line}(x)\pmod {p^m},      \tag{4}
$$
and on the other chart it vanishes modulo $p^m$. In (4) before reducing one uses the **same lifted** reading polynomial throughout. Hence integrality is obtained before using any identity for the line logarithm. The arguments $v$ lie in $\mathbf Z_p^\times$ on this chart also for any other vector of the old lattice, before imposing the $q$ support. Approximate the finitely many harmonic polynomials globally through $p^{m+e}$ on the original lattice, which preserves (4). All bases at transported targets can be fixed compatibly, using crystallinity of the prime-to-$p$ isogenies as in the residue separation proof.

Form the linear combination of the ordinary harmonic theta series of the respective weights $L+2$ at the initial tame level with $q$ present, using the **same integral lifts** of the finite line weights at every degree. Its expansion is integral and reduces to (1) by (4). By the [Katz divided congruence principle, §§1.1–1.2](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf) this is an integral function on the ordinary trivialization tower. We explain why the reduction descends without assuming $p^{m+e}\mid q+1$.

For the change of auxiliary level, take the Tate expansions after an element of $\Gamma_1(M_0)$ on the common full prime-to-$p$ level, with the ordinary differential trivialized by the Tate parameter. For each weight the same finite lattice operator acts on the residue labels. Indeed the harmonic Fourier transformation in degree $L$ contributes the power of the automorphy factor absorbed by the weight $L+2$ slash, leaving the common Weil action of the quaternary lattice. This also follows directly for inversion by Fourier transforming a harmonic polynomial times a Gaussian, and translation does not involve the polynomial. The old discriminant action is trivial on the prescribed labels for $\Gamma_1(M_0)$ and the varying action is on the $q$ labels only. Thus the combined polynomials occurring in each transformed expansion are still (4) on the old lattice, with the finite weights transformed independently. In particular we may reduce the finite operator at precision $p^m$ **after** forming (4).

By the finite-ring Fourier calculation of the residue separation theorem the transformed weights differ from the initial ones by constants on lines and split shell differences. The constant errors vanish by the full Hecke trace at each lift, since (4) is the same scalar on every line of a source. For a split error the two horizontal translations at fixed $B,n$ preserve the chosen type, old orientation, optimal order and the scalar $r^{-1}f(v)$. Hence their complete sums agree. This cancellation uses even the coefficients at fractional indices in the transformed expansion. No increase of the order of the logarithm has occurred. The Katz expansion principle now gives invariance of the reduction on the ordinary tower, and finite étale descent there removes the auxiliary level. This gives the claimed Katz form. For clarity these are functions on the tower with ordinary trivialization, not sections of one fixed power of the Hodge line. Linearity, boundedness and compatibility under partition of a residue ball follow directly from (1) and injectivity of expansion.

## Exact recovery of the physical sums

For fixed $k$ we have the inverse formula
$$
                    n=v+\frac{pqk}{4a v}.                           \tag{5}
$$
It is obtained by multiplying $t+r$ and $t-r$. In particular equality of two parameters up to sign forces equality of the integers up to the same sign. More precisely the difference of the right sides for two units is their difference times a unit, and likewise for opposite signs. Taking $p^s>2\sqrt{pqk/a}$ therefore isolates each pair by an even ball indicator of modulus $p^s$. The two terms in (1) are equal since both $r$ and $Z_\eta$ reverse sign. Their common factor $2/r$ is invertible. This proves exact recovery at fixed $m$, however large $s$ is.

Suppose a fundamental field of discriminant $-B$ as in the statement gives a nonzero reading. Choose $n$ by the Chinese remainder theorem so that $a n^2\equiv-B\bmod pq$, possible by the two nonsquare hypotheses, and use $k=(B+a n^2)/(pq)$. The two choices of root at $q$ and the choice of generator cost only units. At fixed $B,n$ the complete sums for the distinct split old orientations can be separated by the old scalar residues modulo $60$ as in the fixed weight-three test. Opposite residues have opposite readings: negate the embedding and apply residue Frobenius to restore the chosen $p$-type. Negation reverses the relative logarithm with the assigned root held fixed, and Frobenius fixes the full derivative reading by the rational sign argument in the all-depth ternary calculation. Hence odd character inversion, of order prime to $p$, detects the specified reading. Conversely nonzero in a measure implies nonzero for some old sum, and the prime-to-$pq$ conductor trace and Hecke norm argument of residue separation supplies a nonzero fundamental reading. Its finite-level Kummer implication gives the stated finiteness.

Thus finiteness tests using the *entire* varying-discriminant family have one fixed tame level for a fixed $a$. This does not yet prove nonvanishing of the measures for infinitely many distinct $p$.

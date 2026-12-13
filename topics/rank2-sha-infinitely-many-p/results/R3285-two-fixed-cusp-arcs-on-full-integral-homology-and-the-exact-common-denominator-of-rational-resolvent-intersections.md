# R3285 — Two fixed cusp arcs on full integral homology and the exact common denominator of rational resolvent intersections

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-fixed-cusp-arcs-on-full-integral-homology-and-the-exact-common-denominator-of-rational-resolvent-intersections.md)。以下保留全部证明正文。

# Two fixed cusp arcs on full integral homology and the exact common denominator of rational resolvent intersections

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $N=\operatorname{cond}(E)$. There are a fixed rational number $x/d$ with $(d,N)=1$, a fixed good prime $j$ and a fixed integral polynomial $P$ in good Hecke operators such that the following construction works. Take any nonempty finite set $S$ of sufficiently large split study primes, depths $a_p\ge2$ and $D=\prod_{p\in S}p^{a_p}$. Put $s_p=\ell\Sha(E/\mathbf Q)[p^{a_p}]$. There are common levels $M=Nqr$ as in the [joint level theorem](../notes/2026-12-13-many-study-primes-share-one-double-steinberg-level-with-a-product-density-and-one-integral-winding-quotient.md), with $q,r\equiv-1\bmod d$, for which we use the **full** lattice
$$
              H=H_1(X_0(M),\mathbf Z)^+ .
$$
There is no quotient by old forms, new restriction, or saturation step in the calculation. Use the absolute cycles
$$
 W=(1-W_q)(1-W_r)(T_j-1-j)\{0,\infty\},\qquad
 Y=\{x/d,-x/d\},
$$
of opposite complex signs. Write $Y^*$ for $Z\mapsto\langle Z,Y\rangle$, the integral intersection functional on $H$. At a single auxiliary good prime $t$ put
$$
 R=P(T)(T_t-2)+3P(E),\qquad
 I_b(z)=Y^*\big((R^{2b}+z)^{-1}W\big)\qquad(b\ge1,\ z>0,\ z\in\mathbf Q).
$$
Here $P(E)$ is the integer obtained by evaluating on the old elliptic curve. One can choose the same $t$ for every $b$. Then:

1. Each $I_b$ is a nonzero rational function vanishing at infinity, regular for all real $z>0$. For every positive rational $z$ with $v_p(z)>2ba_p$ at each $p\in S$, the reduced denominator of $I_b(z)$ has $S$-part
$$
                           B_b=\prod_{p\in S}p^{(2ba_p-s_p)_+}.          \tag{1}
$$
2. There is an infinite sequence $z_i\to+\infty$ with $I_b(z_i)\ne0$, $I_b(z_i)\to0$ in the reals, whose reduced denominators have pairwise gcd **exactly** $B_b$. One can choose the first two after excluding any further finite set of external primes from both denominators. They can be calculated by determinants of integral endomorphisms on $H$.
3. At $b=1$ a nontrivial common denominator so obtained forces finiteness of the original entire usual primary at each of its prime divisors. If all $p\in S$ have positive original corank, the same construction gives pairwise coprime denominators.

## A fixed odd dual test

Take the primitive rational minus modular symbol of $E$. There is an element $\gamma\in\Gamma_0(N)$ for which its value on $\{0,\gamma0\}$ is nonzero. Indeed paths from a base cusp to its translates represent the images of the fundamental group and span the absolute homology: one can take a lift of a loop based at an interior point, then attach a path from the cusp and its translated reverse. Loops may avoid the elliptic points and cusps on the compact curve. If $\gamma0=x/d$ in lowest terms, then $(d,N)=1$. The odd symbol satisfies $F_E^-(0)=0$ for $F_E^-(y)=\Phi_E^-(\{y,\infty\})$, so $F_E^-(x/d)\ne0$. Choose $d>0$ and this $x$ once. Rational and primitive integral normalization differ only by a unit at every sufficiently large study prime.

Impose $q,r\equiv-1\bmod d$. The simultaneous Chebotarev choice is still available. Indeed $\mathbf Q(\mu_d)$ is unramified at the old bad primes, and each old division field is unramified at every prime dividing $d$ after excluding those finitely many study primes. Any common subfield is unramified at all finite places, hence trivial. The vector, private-inertia and central adjustments in the joint level theorem remain available over this fixed abelian marking, with $r\nmid d$. In particular both endpoints of $Y$ are equivalent to zero at level $M$, so it is an absolute cycle and conjugation negates it.

For the distinguished positive lift $g_p$ at each $p\in S$, the [native path comparison](../notes/2026-12-13-all-native-cusp-paths-on-a-strong-steinberg-lift-satisfy-one-integral-old-symbol-formula.md) now gives
$$
               \Phi_{g_p}^-(Y)\equiv
                      8u_p F_E^-(x/d)\pmod {p^{a_p}},
                       \qquad u_p\in\mathbf Z_p^\times .                \tag{2}
$$
The four terms on a path to infinity add with signs $+,-,-,+$ at $x,-x,-x,x$ modulo $d$, and reversing the second endpoint gives the factor two. This is a unit. If $v_p^+$ denotes a primitive generator of the saturated positive homology eigenline, the intersection functional it gives on negative homology is a primitive eigenfunctional there. Indeed the opposite signs are in perfect duality over $\mathbf Z_p$ for $p$ odd, and all good Hecke operators are self-adjoint for it. Multiplicity one identifies this functional with $\Phi_{g_p}^-$ up to a unit. Consequently $Y^*(v_p^+)$ is a unit. This uses the primitive functional on the full opposite lattice, with no pairing index inserted a second time.

## A scalar on the full absolute lattice

Use the [one-prime construction](../notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md), including in its finite list all residual representations on the full lattice, even the old systems. The proof applies unchanged: at a moving place inertia is unramified or unipotent, and residual irreducible systems unramified at both moving places lower to the fixed old level. In that case $P$ kills the other old packets. Thus on every residual summand except the original one, $R$ is invertible, with residual eigenvalue $3P(E)$. On the true double positive line inside the original summand its eigenvalue $\lambda_p$ has exact valuation $a_p$. We need no restriction on its values on the other constituents of that same residual summand.

In fact the projection of $W$ to this full original summand is **already on the double positive line**, by the [integral winding theorem](../notes/2026-12-13-the-two-steinberg-congruence-factors-are-exactly-the-pairing-index-of-one-saturated-winding-line-on-the-classical-modular-curve.md). It is $d_p v_p^+$ with $v_p(d_p)=s_p$: the unnormalized sign operators introduce only the unit four, the pairing index contributes $2a_p$, and the central value has valuation $2a_p+s_p$. All remaining components of $W$ are in the integral complementary summand where $R$ acts invertibly. Thus locally
$$
           I_b(z)=\frac{d_p Y^*(v_p^+)}{\lambda_p^{2b}+z}
                            + J_{b,p}(z),                              \tag{3}
$$
where the second term is integral for $v_p(z)>0$ and has no pole in that open disk. Formula (2) proves (1), including the case of an integral or zero intersection. The pole at $-\lambda_p^{2b}$ has nonzero residue by (2) and $d_p\ne0$. Thus $I_b$ is not identically zero. Every eigenvalue of $R$ is real since the good Hecke operators are commuting self-adjoint operators for the positive Hodge metric. Hence the inverse exists for every positive real $z$ and its norm is at most $1/z$. This proves real decay for the fixed level.

## Removing every external common denominator

Take $C=D^{2b+1}$. Given finitely many external primes to be avoided, let $n$ be their product, with the empty product one. Take $z=Cm/n$ for any arbitrarily large positive integer $m$ prime to $n$. Then
$$
             I_b(z)=nY^*\big((nR^{2b}+Cm)^{-1}W\big).
$$
For $\ell\mid n$ the matrix is invertible modulo $\ell$, so such a prime never divides the reduced denominator. This also preserves the required study valuations. Adding all external denominator primes already obtained to the exclusion list at each step produces the stated sequence; take $m$ large enough for $z$ to increase unboundedly and avoid the finitely many roots of $I_b$. For the determinant calculation write $A=nR^{2b}+Cm$. The numerator before reduction can be taken as
$$
                 \det(A+n W Y^*)-\det A
$$
with denominator $\det A$, by the rank-one determinant identity. All inputs are integral maps on full absolute homology of positive sign. There is no claim here that the gcd is greater than one without a further arithmetic argument. The missing horizontal assertion is that it exceeds one for study sets avoiding each prescribed finite list.

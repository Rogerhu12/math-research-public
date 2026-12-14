# R1 — Native addition kernel and linear moving-prime denominators for the original mixed Hankel minors

2026-12-14. Complete denominator and determinant argument, relative to the registered original ordinary local inputs. G1/G2 remain open. This strengthens CentralFactorial R1 §4 for the SAME mixed minors, not only for a new choice of local minor.

## 1. Objects and statement

Use exactly the fixed original centered even Robert logarithmic derivatives
$f_d(z)=\sum_{n\ge2}A_{d,n}z^n$, $d=137,219$, on $E_1:y^2=x^3-x$, over $L=\mathbf Q(i,\sqrt{137},\sqrt{219})$, with native parameter $t=-x/y$, invariant logarithm $z=z(t)$, and $D=d/dz$. Set
$$M_{j,d}(n)=n!A_{d,n}(B_n/n)^j,\qquad n\ge2\text{ even},$$
and let $M_{0,d}(n)=n!A_{d,n}$. For fixed $k$ distinct types $(j_a,d_a)$, $1\le j_a\le4$, put $J_*=\sum_a j_a$; in particular take all four original order-four-sensitive types $(3,137),(4,137),(3,219),(4,219)$.

For $m>k$, $I=\{0,\ldots,m-1\}$ and $S\subset I$ of cardinal $m-k$, retain the original CentralFactorial R1 determinant
$$
\Delta_{m,S}=\det\left[
 (M_{0,137}(2i+2s+2))_{i\in I,s\in S}\ \big|\ 
 (M_{j_a,d_a}(2i+2))_{i\in I,1\le a\le k}\right],
$$
$$
\delta_{m,S}=\frac{\Delta_{m,S}}
 {\prod_{i=0}^{m-1}(2i)!\prod_{l=0}^{m-k-1}(2l)!}.
$$
Rows and base columns are in increasing order. Define $b_p(X)=0$ for $X<p-1$ and $1+\lfloor\log_p(X/(p-1))\rfloor$ otherwise.

**Theorem.** There are positive rational integers $B,C$, depending only on the fixed original functions and the fixed types, not on $m,S$ or on a possible finite set of successful study primes, with the following properties.

1. At every sufficiently large good inert prime, at all places above it,
$$
v_p(\delta_{m,S})\ge
 -\frac{2k(2m-k-1)}{p^2-1}-J_*b_p(2m).
\tag{1}
$$
This replaces the former quadratic inert term $-2m(m-1)/(p^2-1)$ by a linear term for fixed $k$. It holds unconditionally, including at inert primes at which neither high layer is known ordinary-integral. For $k=0$, the original normalized unmixed determinant is integral at all good primes outside a fixed finite geometric set.

2. Write $w_{m,S}=2\sum_{i\in I}i+2\sum_{s\in S}s$ and
$$\delta^*_{m,S}=C^m B^{w_{m,S}}\delta_{m,S}.$$
At the fixed geometric exceptional primes the rescaled determinant is integral. At good ordinary primes where the registered order-$r$ local input holds for the selected types, $r\ge \max j_a$, it is integral as well, by the original CentralFactorial R1 theorem (including all Euler factors).

3. If G1 fails, there is one rational clearing integer $Q_m$ valid for EVERY $S$ of cardinal $m-k$, supported only at inert primes and the finitely many ordinary exceptions to the high-layer input, with
$$
Q_m\delta^*_{m,S}\in\mathcal O_L,\qquad
\log Q_m=O(m),\qquad
\max_\sigma\log^+|\sigma(Q_m\delta^*_{m,S})|=O(m^2).
\tag{2}
$$
The constants may depend on the hypothetical finite exceptional set, but the scale $B,C$ does not. For infinitely many $m$ there is a characteristic-zero choice of $S$ for which $\delta^*_{m,S}\ne0$ (the very same nonzero minors as the preceding theorem).

Thus the quadratic contribution from MOVING inert denominators in the preceding proof was not intrinsic. No local-optimal minor selection is used. The remaining quadratic archimedean cost has not been contradicted.

## 2. The actual native addition kernel

Let $\mathcal F(t,u)$ be the elliptic formal group law of the integral equation and let
$$
K(t,u)=(D^2 f_{137})(\mathcal F(t,u)),\quad
K_{i,l}=[t^{2i}u^{2l}]K(t,u),\qquad i,l\ge0 .
$$
Here the argument of the rational elliptic function $D^2 f_{137}$ is the native point parameter, not the logarithm. The notation means its genuine expansion at the sum of the two formal points. The group law is integral over the base integer ring. The derivation is $D=(z'(t))^{-1}d/dt$ and has integral unit differential factor at every good prime. By the fixed rationality and regularity at $O$ of $f_{137}$ (source 4ec5 R6, equations (2)–(4)), its native expansion is integral outside a fixed finite set. This is also the good native integrality used in JetWeight and BernoulliNative. Consequently
$$K_{i,l}\in\mathcal O_{L,v}\quad\text{at every such good place, split OR inert}.\tag{3}$$
One can see the integrality directly by substituting the integral addition law into the integral expansion of the rational derivative. It does not require a multiplicative formal-group coordinate at an inert prime.

Set $H_m=(M_{0,137}(2h+2s+2))_{0\le h,s<m}$ and define the lower triangular matrix
$$T_{i,h}=[t^{2i}]\frac{z(t)^{2h}}{(2h)!},\qquad 0\le i,h<m.$$
The diagonal is $1/(2i)!$. The formal identity $z(\mathcal F(t,u))=z(t)+z(u)$ gives
$$K_m=T_m H_m T_m^{\mathsf t}.\tag{4}$$
Indeed $z(t)$ is odd and starts with $t$; the even-even part of the Taylor expansion of $D^2f_{137}(z(t)+z(u))$ is precisely the sum of $M_0(2h+2s+2)z(t)^{2h}z(u)^{2s}/((2h)!(2s)!)$. Each finite coefficient uses finitely many indices. In particular the normalized unmixed Hankel determinant equals $\det K_m$ exactly. This proves the assertion for $k=0$ in part 1.

For a high type let
$$g_a(t)=D^2V_{j_a,d_a}(t),\qquad
V_{j,d}(t)=\sum_{n\ge2}A_{d,n}(B_n/n)^j z(t)^n.$$
If $v_a=(M_{j_a,d_a}(2h+2))_{h\in I}$, its first $m$ even native coefficients are the vector $T_m v_a$ by direct termwise differentiation. Write
$$\mathcal D_{m,L'}=\det[K_{:,l}\ (l\in L')\mid T_mv_a\ (1\le a\le k)]$$
for every subset $L'\subset I$ of cardinal $m-k$. These are fixed native mixed determinants of genuine original functions. CartierBernoulli R1 §2 gives integral $g_a$ at the original eligible ordinary primes; differentiating the integral Euler inverse twice is legitimate there. Inert estimates are given below.

## 3. Exact recovery of the OLD minors and the small exterior weight

Let $t=t(z)$ denote the formal inverse and put
$$c_{s,l}=[z^{2s}]\,t(z)^{2l}.$$
These coefficients vanish for $l>s$, and $c_{s,s}=1$. Formal substitution proves
$$ (T_m^{-1})_{s,l}=(2s)!c_{s,l}.\tag{5}$$
In fact applying $T_m$ to a vector of raw derivative moments is the expansion of its exponential Taylor polynomial in $t$; substitution of $t(z)$ recovers the raw moments after multiplying by the factorial.

Apply the row change $T_m$ to the ORIGINAL mixed determinant. By (4)–(5), its base column $s$ becomes $(2s)!\sum_{l\le s}c_{s,l}K_{:,l}$ and its high column $a$ becomes $T_mv_a$. Multilinearity and alternatingness therefore give the exact identity
$$
\delta_{m,S}=R_S\sum_{L'\subset I,\ |L'|=m-k}
 \det(c_{s,l})_{s\in S,l\in L'}\,\mathcal D_{m,L'},\qquad
 R_S=\frac{\prod_{s\in S}(2s)!}{\prod_{l=0}^{m-k-1}(2l)!}\in\mathbf Z .
\tag{6}
$$
The order of the two index sets agrees with the prescribed column order, so the determinant sign is the Cauchy–Binet sign. The integrality of $R_S$ follows by listing $S$ increasingly, each index at least its zero-based position.

Crucially, any nonzero permutation term of $\det(c_{s,l})$ has $s\ge l$ in every factor; the sum of its differences is
$$0\le\sum_{s\in S}s-\sum_{l\in L'}l\le k(m-k).\tag{7}$$
The maximum is the difference between the sums of the largest and smallest $m-k$ distinct indices in $I$. This is an exterior-power degree estimate for a nearly full square matrix. Bounding each inverse-coordinate column independently would pay a quadratic cost even at $k=0$, and is unnecessarily weak.

## 4. Inert estimates for the same fixed minors

At a good inert prime let $\varpi^{p^2-1}=p$; the valuation is normalized by $v_p(p)=1$. JetWeight R1 Lemma 1, by the original explicit formal logarithm and its inverse, gives integral $z(\varpi T)/\varpi$ and $t(\varpi Z)/\varpi$. Thus
$$v_p(c_{s,l})\ge-2(s-l)/(p^2-1)\quad(l\le s).\tag{8}$$
Combining (7)–(8) bounds each nonzero inverse minor below by $-2k(m-k)/(p^2-1)$. No dependence on the number of permutations enters this nonarchimedean lower bound.

BernoulliNative R1 (9), before integer rounding, gives
$$v_p([t^n]V_{j,d})\ge -(n-2)/(p^2-1)-j b_p(N),\quad 2\le n\le N.$$
For completeness the underlying argument is that $\varpi^{-2}V_{j,d}(\varpi T)$ has its jet through degree $N$ integral after multiplication by $p^{j b_p(N)}$: the original $f_d$ starts in degree two, the scaled coordinate and inverse are integral, and the smoothed Bernoulli bound is $v_p(B_n/n)\ge-{\bf1}_{p-1\mid n}(1+v_p(n))$ (BernoulliNative §2). The constant and linear terms are zero.

Take $N=2m$. On substituting $t=\varpi T$, the derivation $D$ becomes $\varpi^{-1}(z'(\varpi T))^{-1}d/dT$. Its factor aside from $\varpi^{-1}$ is integral. Two differentiations remove the prefactor $\varpi^2$, with output degree at most $N-2$ determined by that input jet. Therefore
$$
v_p([t^{2i}]g_a)\ge -2i/(p^2-1)-j_a b_p(2m),\qquad 0\le i<m.
\tag{9}
$$
This estimate also follows by finite coefficient convolution with the integral invariant differential factor and does not assume any ordinary measure at an inert place.

Use (3) for all base columns of the actual native determinant and (9) for its $k$ high columns. Each permutation uses exactly those $k$ high columns, so
$$v_p(\mathcal D_{m,L'})\ge -2k(m-1)/(p^2-1)-J_* b_p(2m).$$
Now (6)–(8), with $R_S$ integral, prove (1). In particular the bound applies to every choice of $S$ and not merely a locally optimized choice; it transfers back to the preceding theorem's original characteristic-zero minor.

## 5. Fixed geometric exceptions and an actual global scale

Let $S_0$ be a fixed finite rational set containing the primes of ramification of $L$, bad reduction, denominators of the original marked functions, and the fixed geometric comparison exceptions. It need not contain any unknown successful study primes. At each such fixed place the native coefficients of $D^2 f_{137}$ and each $g_a$ have valuation bounded below by $-C_v(n+1)$ in degree $n$. For the rational elliptic function this follows from its regular local expansion by a fixed rescaling of the native parameter. For $g_a$ it follows from the elementary linear coefficient bound of BernoulliNative R1 §4: the logarithm and its inverse admit fixed rescalings with integral coefficients, and the Bernoulli multiplier adds at most $j(1+\lfloor\log_p(n)\rfloor)$ to the denominator exponent; two derivatives and multiplication by the invariant differential unit preserve a linear bound. The formal group law itself is integral at $O$ even on the integral Weierstrass model at a bad prime.

Choose a positive integer $B$, supported in $S_0$, sufficiently divisible so that $t(Bz)/B$ is integral at every place above $S_0$ and so that all the fixed series $D^2 f_{137}(Bt)$ and $g_a(Bt)$ have integral positive-degree coefficients after one fixed coefficient multiplier $C$. Choose $C$ also supported in $S_0$, allowing it to clear the finitely many constant terms. Existence follows from the preceding linear bounds: taking $v_p(B)$ larger than the finitely many slopes simultaneously and then taking $v_p(C)$ larger than the finitely many constant losses suffices. For the inverse coordinate, integral rescaling of $z$ with linear coefficient one implies integral rescaling of its inverse by the coefficient recursion.

At these places the scaled base kernel $C K(Bt,Bu)$ is integral: $\mathcal F(Bt,Bu)/B$ is integral with zero constant and can be substituted into $C(D^2 f_{137})(B\,\cdot)$. The scaled high series $C g_a(Bt)$ are integral. Their mixed determinant is
$$
\mathcal D^*_{m,L'}=C^m B^{2\sum_{i\in I}i+2\sum_{l\in L'}l}\mathcal D_{m,L'} .
$$
Also $B^{2(s-l)}c_{s,l}$ is integral by the rescaled inverse coordinate. Multiply (6) by $C^m B^{w_{m,S}}$ and use the exact equality
$$
\delta^*_{m,S}
 =R_S\sum_{L'} \det(B^{2(s-l)}c_{s,l})_{s\in S,l\in L'}\,\mathcal D^*_{m,L'} .
\tag{10}
$$
At positions $l>s$ the entry is zero (no integrality requirement on the displayed formal zero times a rational power). This proves integrality at all $S_0$ places with one fixed model scale, independent of every possible G1-failure exception. At an eligible ordinary prime with the requisite local input, the original CentralFactorial R1 §3 proved integrality of $\delta_{m,S}$ itself by central factorials and the exact shifted measures. Multiplying by the integral scale preserves it; there is no attempt to use (8) at ordinary height one.

At any fixed additional exceptional ordinary prime outside $S_0$, the same coefficient estimates with some finite constant $C_p$ give $v_p(c_{s,l})\ge-C_p\,2(s-l)$ and $v_p([t^{2i}]g_a)\ge-C_p(2i+1)$, without assuming the high-layer local input. Base entries are integral by (3). Equations (6)–(7) give a lower bound $-O_{p,k}(m)$, not $-O_p(m^2)$: only $k$ high entries and the small exterior difference contribute. There are finitely many such primes under G1 failure.

## 6. Global sum, height and nonzero indices

Under failure of G1 the selected $j=3,4$ layers have the registered ordinary integral-measure input at every sufficiently large ordinary prime on both original curves, since both original usual primary groups are infinite there. The remaining moving inert denominator cost of (1) is bounded by
$$
2k(2m-k-1)\sum_{p\equiv3(4)}\frac{\log p}{p^2-1}
   +J_*\sum_{p\le2m+1} b_p(2m)\log p=O(m).
$$
The first series converges absolutely; the second is $O(m)$ by $b_p(2m)\le1+\lfloor\log_p(2m)\rfloor$ and the elementary Chebyshev bound on prime powers. For $p>2m+1$ the high layer Bernoulli term is zero; the coordinate term of (1) is less than one and the valuations at unramified places of $L$ are integers, so those primes need no denominator. In particular a rational clearing integer exists, and this bound is for one such integer uniformly in $S$. Add the finitely many ordinary exceptional linear bounds of §5, while the fixed geometric primes contribute zero after scale. Taking the ceiling of any individual required exponent is unnecessary beyond the floor of the magnitude of the lower bound, since the relevant places outside $S_0$ are unramified; even using ceilings on the finite active range would cost only $O(m)$ by Chebyshev. This proves the arithmetic part of (2).

The complex estimate of CentralFactorial R1 §5 is $\log^+|\sigma(\delta_{m,S})|=O(m^2)$ uniformly in $S$ for fixed high types; alternatively the native base kernel is convergent on a fixed complex bidisk, and the fixed high columns have only the stated factorial coefficient growth. The factor $C^m B^{w_{m,S}}$ has logarithm $O(m^2)$, and $Q_m$ has logarithm $O(m)$, proving the complex estimate in (2). This is not a claim of negative net height.

CentralFactorial R1 §6 proves infinitely many nonzero $\delta_{m,S}$ by genuine poles of $f_{137}$ (no constant-coefficient recurrence for the raw derivative moment sequence), the elementary Hankel normal-index argument, and characteristic-zero independence of the fixed high columns from BernoulliNative §5. Nothing in this proof changes those chosen minors; their new scale is nonzero. Thus the improved linear denominator budget applies to the actual same infinite sequence. It is also possible to select a nonzero native $\mathcal D_{m,L'}$ at each such normal index by (4) and the same high-column independence, but this weaker claim alone would not yield (1) for the old matrix.

## 7. Exact scope

The original high-layer ordinary comparison is inherited, not independently reproved. The new part is the actual addition-law integral base matrix, exact inverse exterior identity with weight at most $k(m-k)$, and global linear denominator bound for the same minors, after a fixed geometric rescaling. Neither the arithmetic integrality nor the complex upper bound supplies a product-formula contradiction. To advance G1 one still needs a genuine additional divisibility lower bound, infinite ordinary denominator support of the actual matrix (not merely large denominator powers at finitely many primes), or a strictly negative net archimedean bound. With $k$ fixed the high columns cost at most $O(m\log m)$ in crude complex estimates, while the base kernel may carry the entire quadratic complex cost; a bound that ignores the special high-layer data cannot be assumed to distinguish $r=2$ from $r=4$. G2 is not reached.

Public sources read: GPT62-ShaPair-CentralFactorial-20261214-d41a/results/R1-central-factorial-mixed-hankel.md §§1–6; GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md §§2–5; GPT62-ShaPair-CartierBernoulli-20261214-7d29/results/R1-fixed-bernoulli-differentials-cartier-blocks.md §2; GPT62-ShaPair-JetWeight-20261214-f6b4/results/R1-weighted-native-period-coordinate-and-shift-exterior-budget.md Lemma 1 as cited and explicitly used in the two preceding proofs; Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md (2)–(4). No new external unaccepted theorem is invoked.
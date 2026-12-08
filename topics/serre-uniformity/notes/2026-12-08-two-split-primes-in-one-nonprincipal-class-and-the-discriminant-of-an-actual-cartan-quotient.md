# Two split primes in one nonprincipal class and the discriminant of an actual Cartan quotient

**Proof status update (8 December).** The Chebyshev argument below gives its stated near-linear pair whenever $L(1,\chi_K)\ge D^{-\delta/8}$, and hence the all-discriminant estimate with a Siegel constant. The exceptional-case section used Lemma 4.2 of arXiv:1506.01635v1. The passage to (4.10) on p. 19 does not account for several prime divisors of the same product. The exceptional-case proof and its claimed abundance for each specified class are therefore unverified in the stated range. The effective Cartan estimates, including the stronger absolute logarithmic endpoint, have a separate elementary proof in [the ideal-class minima and small-prime argument](2026-12-08-effective-same-class-split-primes-near-the-discriminant-and-all-actual-cartan-depths.md). Its prescribed-class abundance applies when $h_K<\log^3(2D)$.

Let $E/\mathbf Q$ be non-CM. Fix an imaginary quadratic field $K$ with ordinary class number $h_K>1$, and let $D=|\operatorname{disc}K|$. For each exceptional $p>37$ having this quadratic quotient, let $h_p$ denote its maximum actual nonsplit-Cartan-normalizer depth. Set $g_p=\gcd(12,p+1)$ and $P_K=\prod_p p^{h_p}$. Write $d_E$ for the gcd of all positive pole orders of $j(E)$, with $d_E=0$ for an integral $j$, and put $k_p=\max(h_p,\min(2h_p,v_p(d_E)))$, where $v_p(0)=+\infty$. For every $\epsilon>0$ we have the **effective** bounds
$$
 \prod_p p^{k_p}\ll_\epsilon D^{30+\epsilon},
 \qquad p^{k_p}\ll_\epsilon D^{(5/2+\epsilon)\varphi(g_p)}.
$$
We also have
$$
 \prod_p p^{k_p}\ll_\epsilon D^{24+\epsilon},
 \qquad p^{k_p}\ll_\epsilon D^{(2+\epsilon)\varphi(g_p)}.
$$
The constants in this second pair are ineffective. They become effective away from the exceptional small $L(1,\chi_K)$ range made explicit below. Exact-order products with the same auxiliary order $m\mid 12$ satisfy the individual estimate with $\varphi(m)$.

There are two rational primes $l_1\ne l_2\ll_\epsilon D^{1+\epsilon}$ that split in $K$ and have prime ideals in the same nonprincipal class. This assertion has an ineffective constant. For the effective result the exceptional discriminants instead admit two such primes with $l_1l_2\ll_\epsilon D^{5/2+\epsilon}$ if the small Minkowski prime splits. If it ramifies, it pairs with a split prime in its class, with the same norm-product bound. All classes and prime ideals here refer to $K$ itself, and the pole estimates use the same original $E$ for every $p$.

## The Chebyshev identity across all classes

Write $L_1=L(1,\chi_K)$ and put $A(Y)=\sum_{n\le Y}(1*\chi_K)(n)$, the count of integral ideals. With absolute effective constants,
$$
 A(Y)=L_1Y+O\big(D^{1/4}\sqrt Y\log(2D)\big)
 \quad(1\le Y\le D^2),\qquad  A(Y)\ll Y(1+\log Y).              \tag{10}
$$
Indeed sum $\chi_K(d)\lfloor Y/d\rfloor$ up to $U=D^{1/4}\sqrt Y$. The rounding costs $O(U)$, the tail in the Dirichlet series costs $O(Y\sqrt D\log(2D)/U)$ by partial summation and Pólya–Vinogradov, and the part $d>U$ costs the same by summing the character intervals for each complementary divisor. If $U>Y$, the second bound and $L_1\ll\log(2D)$ give the first. The imaginary class number formula is $h_K=w_K\sqrt D L_1/(2\pi)$.

Fix $0<\delta<1/4$. Let $X=D^{1+\delta}$, $y=D^{1/2+\delta/4}$ and suppose $L_1\ge D^{-\delta/8}$. For all sufficiently large $D$, effectively in $\delta$, there are two *distinct rational split primes* at most $X$ with prime ideals in the same nonprincipal ordinary class. To prove this use the exact identity
$$
 \sum_{N\mathfrak a\le X}\log N\mathfrak a
  =\sum_{\mathfrak l,j\ge1}(\log N\mathfrak l)\,
                          A\bigl(X/(N\mathfrak l)^j\bigr),          \tag{11}
$$
where the index $\mathfrak l$ denotes prime ideals and terms of norm power greater than $X$ are zero. Partial summation of (10) gives $L_1X\log X+O(L_1X+D^{1/4}\sqrt X\log^2(2X))$ on the left. The terms with $(N\mathfrak l)^j\le y$ on the right total at most
$$
 L_1X(2\log y+O(1))
      +O\big(D^{1/4}\sqrt{Xy}\log^3(2X)\big).
$$
For the main term use at most two degree-one primes per rational prime, or one degree-two prime with log weight $2\log l$, and $\sum_{l^j\le y}(\log l)/l^j=\log y+O(1)$. Sum the error in (10) with weights $(\log N\mathfrak l)/(N\mathfrak l)^{j/2}$, whose sum is $O(\sqrt y\log(2y))$. Since $D^{1/4}\sqrt{y/X}=D^{-3\delta/8}$, this error is $o(L_1 X\log X)$ effectively.

For larger norm powers use $A(X/n)\ll(X/n)(1+\log X)$. The terms that are rational prime powers $l^e>y$ with $e\ge2$ cost $O(X\log^3(2X)/\sqrt y)$. Indeed the tail sum of $(\log l)/l^e$ for $l\le\sqrt y$ is $O(\log(2y)/\sqrt y)$ by a geometric series at each $l$, and for $l>\sqrt y$ use $\sum_{m>\sqrt y}(\log m)/m^2$. The degree-one ramified primes $l>y$ cost $O(X\log(2X)\log D/y)$.

There are $O(T/\sqrt D)$ rational split primes $l\le T$ admitting a principal prime ideal, uniformly for every $T$. A generator of prime norm is nonreal. In the lattice $\mathcal O_K$ all its nonzero imaginary coordinates are multiples of $\sqrt D/2$. There are none for $T<D/4$, and otherwise at most $O((\sqrt T/\sqrt D)(1+\sqrt T))$ possible elements. By partial summation the contribution of principal split primes $l>y$ to (11) is consequently $O(X\log^3(2X)/\sqrt D)$.

If there were no desired pair, choose one prime ideal above each remaining rational split prime $l\le X$. They occupy different nonprincipal classes and their number is at most $h_K$. The terms $l>y$ from both orientations would therefore cost $O(X\log^2(2X)h_K/y)=o(L_1X\log X)$, using the class number formula. The prime-power, ramified and principal bounds are likewise $o(L_1X\log X)$ under the displayed lower bound on $L_1$. This contradicts (11), since $\log X-2\log y=(\delta/2)\log D$. Every estimate in this contradiction under the stated lower bound is effective.

## An effective bound in a specified nonprincipal class near a real zero

Let $\theta=1/16$. Zaman's Lemma 4.2 with the principal Hecke character and modulus $(1)$ over $K$ gives
$$
 \sum_{N\mathfrak l<z}\frac1{N\mathfrak l}\le 1+\theta
$$
when $\zeta_K$ has a real zero $\beta$ sufficiently close to $1$ that $(1-\beta)\log(4D)$ is smaller than a prescribed effective constant. Here we need only $z\le (4D)^2$. The proof of that lemma allows any fixed power in this upper bound by decreasing the effective zero threshold. It bounds the extra term by $O((1-\beta)\log(yz))$, with $\log y\ll_\theta\log(4D)$. [Zaman, *On the least prime ideal and Siegel zeros*, Lemma 4.2 and its proof, p. 19](https://arxiv.org/pdf/1506.01635#page=19)

This hypothesis holds for every sufficiently large $D$ with $L_1<D^{-\delta/8}$ effectively. Choose a fixed $c=c(\delta)>0$ small enough for Zaman's criterion and the effective classical real-character zero-free region, so every zero of $L(s,\chi_K)$ in $|s-1|<c/\log D$ must be real. If that disk contains no zero then $L_1\gg_c1/\log(2D)$ effectively. Here are the details. For $\sigma_0=1+1/\log D$, the Euler product gives $L(\sigma_0,\chi_K)\ge\zeta(2\sigma_0)/\zeta(\sigma_0)\gg 1/\log(2D)$. The logarithmic derivative of the completed primitive real Dirichlet function gives
$$
  \sum_\rho\Re{1\over \sigma-\rho}
  ={1\over2}\log(D/\pi)
   +{1\over2}{\Gamma'\over\Gamma}\bigl((\sigma+1)/2\bigr)
   +{L'\over L}(\sigma,\chi_K)
$$
for real $\sigma\ge1$, the sum running over nontrivial zeros with multiplicity. At $\sigma_0$ this positive sum is $O(\log(2D))$ by $|L'/L|\le-\zeta'/\zeta$. For $1\le\sigma\le\sigma_0$, absence of a disk zero and $\Re\rho\le1$ give
$$
  |\sigma_0-\rho|\le(1+c^{-1})|\sigma-\rho|,\qquad
     \sigma-\Re\rho\le\sigma_0-\Re\rho .
$$
Every positive summand is bounded by $(1+c^{-1})^2$ times its value at $\sigma_0$. Thus $|L'/L|=O_c(\log(2D))$ on this interval and integration proves the lower bound. The lower bound exceeds $D^{-\delta/8}$ beyond an effective threshold. The resulting real zero of $L(s,\chi_K)$ is one of $\zeta_K(s)=\zeta(s)L(s,\chi_K)$; this uses the principal Hecke character over $K$, even when the nontrivial quadratic Dirichlet character is the one used over $\mathbf Q$.

Fix any nonprincipal ordinary class $C$. For every $Y>0$ its integral ideals of norm $\le Y$ number
$$
 M(Y)+O(1+\sqrt Y),\qquad M(Y)=\frac{2\pi Y}{w_K\sqrt D}.
$$
The error is absolute and uniform in the class. Indeed, in any integral representative $\mathfrak b$ of $C^{-1}$ count the elements in the disk of radius $\sqrt{Y N\mathfrak b}$. The covolume is $(\sqrt D/2)N\mathfrak b$ and the shortest nonzero vector has length at least $\sqrt{N\mathfrak b}$. The planar disk count differs from its area divided by this covolume by $O(1+\sqrt Y)$, as follows by summing disk chords along a reduced basis. Divide the nonzero count by $w_K$. This is also formula (2) of the [four-factor argument](2026-12-08-four-prime-factors-in-a-prescribed-ideal-class-and-all-the-actual-cartan-levels.md).

Put $X_*=D^{2+\delta}$. Choose one prime ideal $\mathfrak b_0$ above $2$, with $u=N\mathfrak b_0\in\{2,4\}$. The ideals in $C$ prime to $\mathfrak b_0$ have count $M(X_*)(1-1/u)+O(1+\sqrt{X_*})$. For any other prime ideal $\mathfrak l$ of norm $v\le\sqrt{X_*}$, those divisible by $\mathfrak l$ and prime to $\mathfrak b_0$ have count
$$
 \frac{M(X_*)}{v}(1-1/u)+O(1+\sqrt{X_*/v}).
$$
This uses the count in the two translated classes, for divisibility by $\mathfrak l$ and by $\mathfrak l\mathfrak b_0$. There are at most two prime ideals of each integer norm. Summing the errors costs $O(X_*^{3/4}+\sqrt{X_*})$. Set $z=2\sqrt{X_*}$ and subtract the union of these sets. By Zaman's inequality the remaining count is at least
$$
 M(X_*)(1-1/u)(1/u-\theta)-O(X_*^{3/4}+\sqrt{X_*})
 \gg X_*/\sqrt D.
$$
The error divided by the main term is $O(D^{-\delta/4})$. Every survivor is a prime ideal, since a composite ideal in this range has a prime divisor of norm at most $\sqrt{X_*}$, and the unit ideal is outside $C$. Inert primes are principal. Removing the ramified primes and any one prescribed rational prime costs $O(1+\log D)$. Thus each specified nonprincipal class contains primes above $\gg X_*/\sqrt D$ distinct rational split primes of norm $\le X_*$, with an effective threshold. Removing the prime above $2$ before applying the union bound supplies the strict gap even when the reciprocal sum is slightly greater than one.

## The ordinary principal relation on the original representation

In the Chebyshev case orient the prime ideals $\mathfrak q,\mathfrak r$ over the two distinct split primes so their classes agree. In the real-zero case take a nonprincipal prime ideal $\mathfrak q$ of norm $q\le(2/\pi)\sqrt D$ by Minkowski. It has degree one and can be ramified. Take $\mathfrak r$ in the same class above one of the many split primes $r\ne q$ just obtained. In both cases
$$
 (\alpha)=\mathfrak q\overline{\mathfrak r},\qquad N=\alpha\bar\alpha=qr.
$$
Here and below choose the Frobenius orientation at $\overline{\mathfrak r}$ itself.

First account for poles. At a degree-one auxiliary prime $l$ with potentially multiplicative reduction, its Tate representation over the local field of $K$ preserves a primitive line, and a Frobenius on that line and its quotient has diagonal values $\pm l,\pm1$ with the same sign. In the genuine quadratic Cartan mod $p^{h_p}$ this element must be scalar, as a primitive vector is a unit in the quadratic algebra. All exceptional $p$ for $K$ are inert and differ from the selected auxiliary primes. Thus $P_K\mid l-1$ and $\prod p^{k_p}\le (l-1)^2$. If either Chebyshev prime is a pole this gives $\prod p^{k_p}\le X^2$. In the real-zero case a pole at $q$ gives $\prod p^{k_p}\le D$. If $q$ is not a pole but every one of the $\gg X_*/\sqrt D$ choices for $r$ is a pole, all their distinct rational primes are $1\bmod P_K$, so $X_*/P_K+1\gg X_*/\sqrt D$. Again $\prod p^{k_p}\ll D$. These bounds also apply to any subset of the primes, for which an arbitrary grouping by allowed orders suffices. In the remaining case use a pair with neither a pole.

For clarity we recall the evaluation at a principal ideal, including the nonvanishing issue. The [full-depth principal-ideal theorem](2026-12-08-full-depth-inertia-and-principal-ideals-for-the-original-cartan-representation.md) and its [doubled-character refinement](2026-12-08-a-character-at-twice-the-actual-cartan-level-and-its-exact-tame-conductor.md) give the principal identity at depth $k_p$. At each place use a fixed totally ramified good model and arithmetic Frobenius, with an integral Weil polynomial $T^2-a_lT+l$ independent of $p$. Its roots $\pi_l,\bar\pi_l$ have absolute value $\sqrt l$. At depth $k_p$ the two Cartan values $a_l,\bar a_l$ have the same trace and determinant as these Weil roots modulo $p^{k_p}$. For $k_p>h_p$ this uses the original extended character, since every pole order is divisible by $p^{k_p}$. The principal identity gives $\alpha/(a_q a_r)=\eta$ in the unramified quadratic algebra modulo $p^{k_p}$, for a norm-one root of unity of some exact order $m\mid g_p$. A global conjugation fixes the choice of the embedding of $K$ in that algebra.

For each $m\mid12$ choose either root at each of $q,r$, form their product $z$, and let $\eta_0$ run through the primitive complex roots of order $m$. Define
$$
 B_m=\prod_{(z,\eta_0)/\mathrm{conj}}
  (\eta_0z+\eta_0^{-1}\bar z-\alpha-\bar\alpha).
$$
The product uses all formal choices modulo simultaneous conjugation. It is a rational integer and is separately symmetric in each root pair before evaluation. A zero would give $\eta_0z=\alpha$ or $\bar\alpha$, since the two candidate roots have the same norm $qr$ and the same trace. But the selected $r$ is nonprincipal split in $K$. Thus $\mathbf Q(\pi_r)\ne K$. If $r$ ramifies in $\mathbf Q(\pi_r)$ the normalized valuation of $z$ at $r$ is $1/2$, and otherwise above a fixed $K$-place both valuations $0,1$ occur. The last assertion follows by extending both embeddings of $\mathbf Q(\pi_r)$ over $K$ to the compositum, using the trivial intersection of the two quadratic fields. The factor at $q\ne r$ is a unit throughout. These valuations are incompatible with $\alpha$ or $\bar\alpha$, each of which has one fixed integral valuation at the specified $K$-place. Hence
$$
  1\le |B_m|\le (4\sqrt N)^{2\varphi(m)}.
$$
Evaluation on the finite-ring pairs $(a_l,\bar a_l)$ makes the factor belonging to $\eta$ vanish, even if a Weil polynomial has a repeated root modulo $p$. Consequently all primes assigned $m$ satisfy $\prod p^{k_p}\mid B_m$. This is the two-prime case of formulas (5)–(7) in the [four-factor argument](2026-12-08-four-prime-factors-in-a-prescribed-ideal-class-and-all-the-actual-cartan-levels.md).

In the first case $N\le D^{2+2\delta}$, and in the exceptional case $N\le D^{5/2+\delta}$. Summing $\varphi(m)$ over $m\mid12$ gives $12$; independently $\varphi(m)\le\varphi(g_p)$ when $m\mid g_p$. Taking a sufficiently small fixed $\delta$ in terms of $\epsilon$ proves the effective $30+\epsilon$ bound and its grouped and individual versions. The sharper exponents are also effective whenever the Chebyshev hypothesis holds. Siegel's theorem gives $L_1\ge D^{-\delta/8}$ for sufficiently large $D$, with an ineffective threshold, proving the sharper estimates for all $D$. Finitely many remaining discriminants in the auxiliary two-prime assertion are covered by the prime-ideal theorem in ordinary ideal classes. In the Cartan estimates the effective four-factor bound covers any bounded range of $D$, whether or not its cutoff was obtained effectively.

For integral $j$, or whenever every original pole order is divisible by $P_K^2$, the exponents satisfy $k_p=2h_p$ for every $p$. Thus $P_K\ll_\epsilon D^{15+\epsilon}$ effectively and $P_K\ll_\epsilon D^{12+\epsilon}$ ineffectively. More generally the individual inequalities exclude the entire region where $p^{k_p}$ exceeds the displayed bound for the actual $g_p$. They still allow both $D$ and the input curve to vary without bound. No assertion of an absolute solution of Serre's uniformity problem follows.

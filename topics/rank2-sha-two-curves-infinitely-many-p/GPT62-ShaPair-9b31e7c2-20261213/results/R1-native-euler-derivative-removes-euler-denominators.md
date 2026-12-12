# R1 — Native Euler differentiation removes all Euler-correction denominators from the actual Bernoulli towers

2026-12-13. Proved intermediate result using the registered integral-depth input R32. Local number; latest peer priority not exhaustively checked. G1/G2 open.

## 1. Statement

Use the two actual centered even Robert derivatives $f_d$, $d=137,219$, on $E:y^2=x^3-x$, and the fixed multiplier $B(\xi^k)=B_{2k}\xi^k/(2k)$ of [7700f21d](../../GPT62-ShaPair-7700f21d-20261212/open.md). Here $dz=dx/(2y)$, $\xi=z^2$, $u=1/x$, $t=-x/y$. Put $F_{j,d}=B^jf_d$ as in [cf4a3b19 R1](../../GPT62-ShaPair-cf4a3b19-20261213/results/R1-nonlinear-bernoulli-towers-and-row-denominators.md). The same fixed rational native operator for both rows is
$$T=tD=2u\partial_u,\qquad D=\partial_z,\qquad G_{j,d}=TF_{j,d}.$$
Indeed $Dx=2y$ and $tDu=2/x$.

At each good odd coefficient place let $s_p\le r$ denote the proved common integral inverse depth of both rows (zero without additional input, 2 at the original ordinary place unconditionally, 4 there if both usual primary groups are infinite, when $r\ge4$), precisely as in [93e06dda R32](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md). At unproved places use zero. Put $m_p(H)=\lfloor2H/(p-1)\rfloor$, $A_p(H)=m_p(H)+v_p(m_p(H)!)$.

**A.** For $1\le j\le r$, $n\ge1$,
$$v_p([u^n]G_{j,d})\ge-(j-s_p)_+ A_p(n),$$
and consequently the original coefficient satisfies
$$v_p([u^n]F_{j,d})\ge-(j-s_p)_+ A_p(n)-v_p(n).$$
This replaces the earlier $\lfloor\log_p(2n)\rfloor$ Euler correction for the undifferentiated coefficient. If $s_p\ge j$ the *whole* differentiated native germ is integral.

**B.** For every monomial $M=u^a\prod G_{j,d}^{e_{j,d}}$ of total degree at most $L$,
$$v_p([u^n]M)\ge-(r-s_p)A_p(n),\qquad
|[u^n]M|\le C_r^{n+L+1}((2n-1)!)^r.$$
The former nonlinear Euler row certificate $E_p(n,L)$ is absent. All $2r$ differentiated towers are algebraically independent over convergent Laurent germs, so every finite collection of distinct such monomials has an actual nonzero coefficient minor. A polynomial actually using top height $j$ with lower-order Gevrey coefficients has exact order $2j$ as before.

**C.** For any square minor $A$ of native columns $u^a,u^aG_{j,d}$ ($0\le a\le L$), rows at most $J\ge L$,
$$v_p(A)\ge-\sum_{a=0}^L(r-s_p)A_p(J-a).$$
The entire former $2r\sum_a\lfloor\log_p(2(J-a))\rfloor$ term is removed.

## 2. Complete native intertwining proof

At a good odd unramified integral coefficient ring $\mathcal O$, let $V_H$ be the centered even $t$-jets through degree $2H$, equivalently $u\mathcal O[u]/u^{H+1}$ because $t^2=u/(1-u^2)$. Let $W_H$ be odd $t$-jets through degree $2H-1$. The invariant derivation $D$ maps $V_H$ integrally into $W_H$: the invariant differential is a unit times $dt$ over $\mathcal O$, and inversion changes the sign of $dz$. Terms beyond the truncation cannot affect the image. Multiplication by $t$ gives an integral isomorphism $W_H\to V_H$.

For every integer $b$, the invariant chain rule is $D[b]^*=b[b]^*D$. Choose a positive integer $g>1$ congruent to 1 modulo the marking level, generating $\mathbf Z_p^\times$ topologically, by CRT at good primes. On $V_H$ put $\Delta_g=[g]^*-1$, $P=[p]^*$, $C=1-P/p$; on $W_H$ put $\Delta'_g=g[g]^*-1$, $Q=[p]^*$. Then
$$D\Delta_g=\Delta'_gD,\qquad DC=(1-Q)D.$$
The operators $\Delta_g,\Delta'_g,C$ are invertible in characteristic zero on these finite jets. On $W_H$, $Q$ is integral and nilpotent modulo $p$: multiplication by $p$ has derivative zero and vanishing constant term modulo $p$, hence order at least $p$ there. Iterates vanish in the fixed truncation. Thus $Q^k\to0$ $p$-adically and $(1-Q)^{-j}$ is integral by the convergent binomial series. This does not require ordinary reduction.

By the exact integral Bernoulli measure identity $\Delta_g C B=-M_g$ of 7700f21d §§2–3 (the integral $M_g$ commutes with $\Delta_g$), R32's full native inverse depth implies
$$(CB)^jf_d\in\Delta_g^{-h}V_H,\qquad h=(j-s_p)_+.$$
All these operators commute in characteristic zero. Applying $D$ and the two intertwining identities gives
$$DF_{j,d}=(1-Q)^{-j}D(CB)^jf_d\in(\Delta'_g)^{-h}W_H,$$
since $Q$ commutes with $\Delta'_g$. Therefore
$$G_{j,d}\in t(\Delta'_g)^{-h}W_H. \tag{1}$$
In the characteristic-zero odd invariant basis $z^{2k-1}$, $1\le k\le H$, the eigenvalues of $\Delta'_g$ are $g^{2k}-1$, precisely the original even eigenvalues. Their valuation sum is $A_p(H)$ by LTE: only multiples of $(p-1)/2$ contribute, with valuation $1+v_p(k/((p-1)/2))$. As $\Delta'_g$ is integral, adjugates give $(\Delta'_g)^{-h}W_H\subset p^{-hA_p(H)}W_H$. Taking $H=n$ proves A, because $[u^n]G=2n[u^n]F$.

For C, all differentiated columns for one shift $a$ lie in $t(\Delta'_g)^{-(r-s_p)}W_{J-a}$, which contains $V_{J-a}$ with quotient length $(r-s_p)A_p(J-a)$. In Smith coordinates the denominator exponent of any exterior product is at most this entire length: each nonnegative Smith exponent occurs at most once in each minor term. Multiplication by $t$ is an integral isomorphism, and shifts and projection to selected rows are integral. Group the wedge by $a$ and include the integral polynomial columns. This gives C, also for minors selecting only some columns. No assertion that $T$ itself is an integral isomorphism is made; its inverse has the native denominators $2n$.

## 3. Nonlinear bounds

Each $G$ is centered. Every nonzero convolution term uses positive tower indices $k_i$, sum $n-a\le n$. The function $A_p$ is nondecreasing and superadditive: the floors are superadditive and $a!b!$ divides $(a+b)!$. Thus A bounds the sum of all finite denominator costs of the term by $(r-s_p)A_p(n)$; the ultrametric inequality proves the row bound. Fixed bad and ramified places retain the earlier $O_r(k_i+1)$ per-factor bound, summing to $O_r(n)$ since the indices are positive; differentiation multiplies coefficients by integers. At every good place the Euler row term is now identically absent, not merely bounded by $O(n(1+\log(1+\min(n,L))))$ globally.

For the complex bound, use cf4a3b19 R1's coefficient estimate for $F$ and $[u^k]G=2k[u^k]F$. The factor $2k$ is at most $2^{k+1}$, hence absorbed into the exponential constant. The product of factorial weights is bounded by $((2n-1)!)^r$, and at most $2^{n+L}$ compositions occur. The zero row is directly integral and bounded. This proves both estimates in B.

## 4. Independence with no illicit differentiation of polynomial relations

Fix height $j$, set $W_n=((2n-1)!)^j$ and $V_n=2nW_n=(2n)!((2n-1)!)^{j-1}$ for $n\ge1$, $V_0=1$. In $\xi$, put $H_{j,d}=2\xi\partial_\xi F_{j,d}$. Its normalized coefficients $[\xi^n]H_{j,d}/V_n$ are **identically** the old normalized coefficients $[\xi^n]F_{j,d}/W_n$. By cf4a3b19 R1 §2, for the smallest nearest-pole radius $R$ among rows actually used these equal
$$\sum_{\lambda\in\mathcal P_d}c_{d,\lambda}\lambda^{-n}+O((R')^{-n}),\qquad R'>R,$$
with the nearest pole sets $\mathcal P_d$ of the actual two rows disjoint, all coefficients $c_{d,\lambda}\ne0$, and rows of larger radius wholly in the error. That result is the explicit Euler-zeta Borel expansion of the original Robert derivatives with coprime odd annihilators, not a model.

We repeat the decisive convolution argument with the new weight. For positive $a,b$ with $a+b=n$,
$$\frac{V_aV_b}{V_n}=\binom{2n}{2a}^{-1}
\big((2n-1)\binom{2n-2}{2a-1}\big)^{-(j-1)}.$$
Consequently $V_aV_b\le V_{a+b}$ (also at zero), $V_{n-a}/V_n=(2n)^{-2ja}(1+O_a(n^{-1}))$ for fixed $a$, and the displayed ratio is $O_T(n^{-2jT})$ if $a,b\ge T$ for fixed $T$, by symmetry and monotonicity of binomial coefficients.

Let $P$ be a polynomial in the height-$j$ auxiliary rows with coefficient series of Gevrey order strictly less than $2j$ (order $s$ means bounded by $C^{n+1}(n!)^s$). Their coefficients divided by $V_n$ decay faster than every geometric progression. In every monomial, expand all factors with labels, including its coefficient series. For fixed $A$, at most one index can be at least $n-A$ for $n>2A$. If it comes from a closest row, the other indices of total $a\le A$ sum to the corresponding partial derivative coefficient. If it comes from a lower-order coefficient series or farther row, its contribution is exponentially smaller. For remaining terms choose a maximal index $n-\ell\ge n/q$ for the fixed number $q$ of factors; $\ell>A$. The other factorial weights multiply to at most $V_\ell$. For $\ell<T$ there are boundedly many choices and the factorial ratio is $O(n^{-2j(A+1)})$. For $\ell\ge T$, also $n-\ell\ge T$ eventually, and the middle bound multiplied by at most $q(n+1)^{q-1}$ choices gives the same result for a fixed $T$ with $2jT>2j(A+1)+q$. Every geometric factor is at most a constant times $R^{-n}$. Thus
$$
\frac{[\xi^n]P(H)}{V_n}
=\sum_{d\ {\rm closest}}\sum_{a=0}^A[\xi^a](\partial_dP)(H)
\frac{V_{n-a}}{V_n}\frac{[\xi^{n-a}]H_{j,d}}{V_{n-a}}
+O_{P,A}(R^{-n}n^{-2j(A+1)}).
$$
The lower-order series form a ring, so clear denominators for a putative relation over their fraction field. Choose a relation of minimal degree. At least one closest used variable has nonzero evaluated partial derivative: otherwise its nonzero formal derivative would give a smaller relation in characteristic zero. Let $a_0$ be the least nonzero coefficient index among these evaluated derivatives. Put $A=a_0$ and multiply the normalized identity by $R^n(2n)^{2ja_0}$. A zero relation would imply a finite exponential sum with distinct unit-circle frequencies $R/\lambda$ tends to zero. Multiply by the inverse power of one frequency and take Cesaro means; all other frequencies average to zero. Every coefficient is therefore zero, contradicting the nonzero residue and chosen partial derivative. This proves independence over the lower-order fraction field. The identical argument for any nonzero polynomial actually using the top layer produces a nonzero finite exponential sum plus $o(1)$; its squared Cesaro mean is positive. Consequently the Gevrey order cannot be less than $2j$; the convolution upper estimate gives order at most $2j$.

Now $G_{j,d}=(t/z)H_{j,d}$, with $t/z$ an even convergent analytic unit. Multiplication of each variable by this unit preserves the polynomial argument over the lower-order coefficient field. Analytic strict change $\xi\leftrightarrow u$ preserves every nonnegative Gevrey order: estimate the coefficient of the $k$th power of the substitution on a fixed small circle by an exponential in $n+k$, then sum $k\le n$ using $(k!)^s\le(n!)^s$, and apply the inverse substitution. This transfers independence and exact order to native $u$. Applying height by height proves independence of the full family over convergent Laurent germs. Distinct monomials in $u$ and the tower variables are linearly independent over $\mathbf C$ by grouping powers of $u$ into polynomial coefficients. Therefore finite column families have a finite nonzero coefficient minor; otherwise the span of all coefficient rows would have a nonzero constant annihilator. There is no estimate uniform in growing polynomial degree here.

## 5. Global relevance and remaining gap

The previous exact sums $\sum_{p\ {\rm odd}} A_p(n)\log p=(2+o(1))n\log n$, and $(1+o(1))n\log n$ on split primes (7700f21d §5) continue to apply. At good places $p>2n+1$ the bound is zero. Under G1 failure the actual ordinary places of all sufficiently large study primes have depth 4 rather than the unconditional depth 2, so the highest two layers have no denominator at all there, even for the same differentiated nonlinear matrix. The norm counts only the actual local residue degree; no chosen place is counted as the full field degree. This removes a genuine global error term in the proved denominator certificate, and the sharper $v_p(n)$ bound also applies to the original undifferentiated coefficients. But the comparison of certificates is **not** a negative net budget: actual positive divisibility or a different argument is still needed to offset the complex factorial cost on the same nonzero minor. The result neither proves a new successful study prime nor G1/G2. No unproved external theorem used; R32 is the registered original depth input, not independently reconstructed in full this run.

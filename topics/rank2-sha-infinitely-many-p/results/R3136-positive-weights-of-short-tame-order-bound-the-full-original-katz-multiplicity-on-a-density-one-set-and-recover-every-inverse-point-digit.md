# R3136 — Positive weights of short tame order bound the full original Katz multiplicity on a density-one set and recover every inverse point digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-positive-weights-of-short-tame-order-bound-the-full-original-katz-multiplicity-on-a-density-one-set-and-recover-every-inverse-point-digit.md)。以下保留全部证明正文。

# Positive weights of short tame order bound the full original Katz multiplicity on a density-one set and recover every inverse point digit

Let $Q_p(X)$ denote the original ordinary point quotient for $E_{225}$, $F_p=Q_p^2$, and $\gamma=1+p$. Use the strong split old ray and the fixed common periods of [the native square identity](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Put $s_p=\operatorname{ord}_0 Q_p$ in characteristic zero and $N=p-1$. On a set of relative natural density one in this ray,
$$
                          2s_p\le(1/2+o(1))\varphi(p-1).                \tag{1}
$$
The quantity on the left is the total multiplicity at the original center of the anticyclotomic Katz series for $E_{225}$. The proof uses critical values of positive weight with a reduced tame Galois orbit. The same reduction works for arbitrarily many fixed digits of the actual inverse-weight point.

## The cost of a shortened orbit

Fix an integer $r\ge1$ and assume $r\mid N$ and $3\mid N/r$. For all sufficiently large $p$ subject to these conditions, put $M=N/r$. The positive-weight critical value at $X=\gamma^r-1$ is nonzero, and
$$
 2s_p\le 2v_p Q_p(\gamma^r-1)\le
     (r+1/2+o_r(1))\,\frac{\varphi(M)}2.                              \tag{2}
$$
Here and in (1), $v_p(p)=1$. The error in (2) tends to zero for each fixed $r$.

We give the higher-weight changes to [the weight-one-shift norm calculation](../notes/2026-12-13-the-first-positive-tame-critical-value-reads-the-inverse-cm-point-digit-and-bounds-the-full-original-anticyclotomic-order.md). For the two rows $D=A,C$, put $\delta=\omega_p(\psi_B/\bar\psi_B)$ and take
$$
 \lambda_{D,r,j}=\psi_D^{-1}(\psi_B/\bar\psi_B)^{-r}\delta^{rj},
 \quad j\in(\mathbf Z/M)^\times,\quad j=1\bmod3.                    \tag{3}
$$
If $M$ is odd, one may represent each $j$ by an odd integer. Thus the old powers in (3) match on the old sixth roots of unity. The infinity exponents in the geometric ideal convention are $-r-1,r$. The tame residue character of the local split ratio has order $M$ and kernel of size $r$. Every member has positive sign: the infinity contribution relative to $D$ is $(-1)^r$, the two inverse ramified split characters multiply to the local value $(-1)^{rj}=(-1)^r$, and all nonsplit old characters are preserved. At good primes no epsilon changes. The associated weight $2r+2$ is even, with trivial central character.

The primitive coefficient in the approximate functional equation still has absolute weight $1/|z|$ at a primitive generator $z$, and the folded rational part is $\chi_K(m)/m$. The Mellin weight is
$$
                 W_r(x)=e^{-x}\sum_{i=0}^r x^i/i!.
$$
For fixed $r$ it is decreasing, has $W_r(0)=1$ and satisfies $W_r(x)\ll_r e^{-x/2}$. Using $H=r$ in [the bounded-index average, (5)–(13)](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md) proves that the mean of the central values over the displayed exponents is bounded and bounded away from zero. Fixed extra exponent congruences can be treated separately as in the weight-one shift. Positivity for the self-dual trivial-central-character forms gives the same bound for the mean absolute value, and Galois conjugacy of the critical values gives nonvanishing at every member.

On the same algebraic lattice $\Lambda=\Omega\mathcal O_K$ and old rational modulus $f$ as in the weight-one shift, use the algebraic torsion function
$$
 H_r(P)=e^*_{r,r+1}(P,0)/A_\Lambda^r,\qquad
 B_{D,r,j}=\sum_{m\in(\mathcal O_K/fp)^\times}
                       \rho_{D,r,j}(m)H_r(\Omega m/(fp)).
$$
Here $\rho$ is the finite character multiplying $\bar m^r/m^{r+1}$ in (3). Since the difference between the two exponents is one for every $r$, the lattice dilation still contributes exactly one power of $p$. Thus $B_{D,r,j}/p$ is the period-normalized critical value up to a nonzero fixed factor depending on $r$ and the old data. The archimedean mean of $|B_{D,r,j}|$ is $O_r(p)$.

A fixed $c_r$ makes $c_r p^r B_{D,r,j}$ integral. For the denominator detail, the coefficient of $w^r$ in the translated Kronecker theta series is a polynomial in the completed zeta value at $P+z$ (with antiholomorphic coordinate held fixed), the Weierstrass functions there and the lattice invariants. Its degree in zeta is at most $r+1$, and its term of degree $r+1$ has constant coefficient. This follows by expanding the exponential of the translated logarithmic theta difference in $w$; its linear term involves the zeta value and all higher logarithmic terms use its derivatives or fixed lattice constants. Taking the coefficient of $z^r$, $r\ge1$, differentiates the top power at least once, leaving degree at most $r$ since every positive derivative of zeta is algebraic in the Weierstrass functions. By [Bannai–Kobayashi, Theorem 1.17](https://arxiv.org/pdf/math/0610163) the resulting coefficient is $H_r$ times a fixed nonzero rational factor. The mixed torsion points have integral Weierstrass coordinates up to a fixed factor and $fpE_1^*(P)$ is integral up to a fixed factor, by the telescoping addition formula in the weight-one shift. This gives the claimed $p^r$ denominator. At infinity all conjugates also have polynomial house in $p$ for fixed $r$.

The local Katz epsilon formula now uses a uniformizer character of valuation $-r-1$, and its conductor-one Gauss sum has exponent $\pm rj$. Exactly as at positive one, this gives
$$
 v_p(c_rp^r B_{D,r,j})=
 v_p\tau(\omega^{\pm rj}) + v_p\mathscr K_{D,r,j},\qquad
 v_p\mathscr K_{D,r,j}\ge0,                                           \tag{4}
$$
where $\mathscr K$ denotes the associated integral Katz evaluation. At native $j=1$ its value for $A$ has valuation $2v_pQ_p(\gamma^r-1)$, because the reference series is a unit and the old constant is a unit. The Gauss valuations are $k/M$ for representatives $k$ of the signed exponents $j$ modulo $M$. Their mean tends to $1/2$ by inclusion-exclusion on units in a single residue class modulo three. Since $K\subset\mathbf Q(\zeta_M)$ and over $K$ the Galois action on division points is scalar, all $d_r=\varphi(M)/2$ of these exponents occur uniformly among the conjugates, up to harmless roots of unity. Complex conjugation fixes the real torsion sum as at positive one. Apply the product formula to $c_rp^r B_{A,r,1}$. Its archimedean mean log is at most $(r+1)\log p+O_r(1)$, and (4) charges $(1/2+o_r(1))d_r$ for the Gauss valuations before counting the one native Katz valuation. This proves (2), using $v_p(\gamma^r-1)=1$ for fixed $r$ and sufficiently large $p$.

## Density one within the old ray

Take $r=\ell$ prime, $\ell>3$ outside the old conditions. Whenever $\ell\mid p-1$ one has $3\mid (p-1)/\ell$ and $\varphi((p-1)/\ell)\le\varphi(p-1)/(\ell-1)$. Hence (2) gives coefficient at most $(\ell+1/2)/(2(\ell-1))+o_\ell(1)$ in front of $\varphi(p-1)$. For any fixed lower cutoff $L$, the primes in the old ray with no divisor $\ell>L$ of $p-1$ from a finite list have relative density $\prod_\ell(1-1/(\ell-1))$. Indeed impose $\ell\nmid p-1$ in the cyclotomic field of the product of the listed primes. Its intersection with the fixed normal field defining the old conditions is trivial after excluding old ramified primes: an intersection would be an abelian extension of $\mathbf Q$ unramified at every finite prime. This proves the product by Chebotarev and the Chinese remainder theorem. Choosing longer finite lists makes the product arbitrarily small. For every $\epsilon>0$, the primes where the coefficient exceeds $1/2+\epsilon$ thus have relative density zero. A standard diagonal choice gives (1) on a single set of density one: for each $k$ choose a threshold beyond which the exceptional set for $1/2+1/k$ has relative counting proportion below $1/k$, and use increasing thresholds. Equivalently one can exclude the exceptions in each consecutive block using these nested exceptional sets.

## All inverse digits in an adjustable tame field

Let $m\ge1$, $p>m+2$, and $h\ge1$ with $p\nmid h$. Define rational interpolation coefficients
$$
      a_i=\prod_{0\le j\le m,\ j\ne i}\frac{-1-jh}{(i-j)h},
      \qquad 0\le i\le m.
$$
Whenever the strong-ray square identity holds,
$$
 F_p(\gamma^{-1}-1)\equiv
       \sum_{i=1}^m a_i F_p(\gamma^{ih}-1)\pmod{p^{m+1}}.             \tag{5}
$$
Indeed $\gamma^w=(1+p)^w$ modulo $p^{m+1}$ is a polynomial in $w\in\mathbf Z_p$ from the terms $\binom wj p^j$, $0\le j\le m$. Each coefficient at order $p^j$ has degree at most $j$. Substituting in the integral $F_p(\gamma^w-1)$ gives a polynomial of degree at most $m$ modulo $p^{m+1}$. All denominators in the Lagrange coefficients are $p$-units and the missing $i=0$ value is zero.

In (5), if $h\mid N$ all positive ratios lie in $L_{\rm old}(\zeta_{N/h})$ for a single fixed number field $L_{\rm old}$. To see this, at weight $u=ih$ the local tame character is $\delta^u$ of order dividing $N/h$. Its two local epsilon factors in the two rows agree, including uniformizer values, and their Euler factors also agree when $\delta^u=1$. Common infinity and period normalizations cancel. The ratio is therefore the ratio of the two archimedean critical values times the same fixed algebraic constant; the denominator is nonzero by the unit reference. Express the ratio by the two algebraic torsion sums at order $fp$ if $\delta^u\ne1$, and at the fixed old order $f$ otherwise. An automorphism fixing the common old torsion, the old coefficients, the square-identity constant and $\zeta_{N/h}$ acts on the moving division points by a single scalar and fixes every character value. The two scalar character multipliers agree since the scalar is one modulo $f$ and both rows have the same moving tame character. The ratio is fixed. For fixed $h,m$ its absolute height is $O_{h,m}(\log p)$ by the denominator and polynomial-house bounds above, also if a finite number of $p$ are omitted. With $h=N$, formula (5) uses only the fixed field $L_{\rm old}$ and critical ratios of fixed old conductor, with weights now as large as $m(p-1)$. The fixed-weight height bound is only asserted for fixed $h,m$.

The two conclusions use different kinds of uniformity. The density-one estimate fixes a finite family of weights before sending $p$ to infinity. Formula (5) is an integral congruence even when the chosen spacing changes with $p$. Neither result produces a prime-independent upper bound for $s_p$ or establishes $s_p=1$ infinitely often.

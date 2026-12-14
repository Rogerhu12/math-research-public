# R4432 — A uniform finite depth for every ordinary Fermat digit from positive rationals and the two Iwahori components

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-uniform-finite-depth-for-every-ordinary-fermat-digit-from-positive-rationals-and-the-two-iwahori-components.md)。以下保留全部证明正文。

# A uniform finite depth for every ordinary Fermat digit from positive rationals and the two Iwahori components

For $q=19,37$, let $C_q(p,j;n)$ be the fixed positive rational of the [translated norm products](../notes/2026-12-14-linear-depth-congruences-simultaneously-on-every-prime-free-translate-of-the-positive-ordinary-fermat-products.md). Write $A_{p,q}$ for the exact oriented multiplier in the [positive product comparison](../notes/2026-12-14-the-positive-rational-fermat-products-read-the-oriented-ordinary-derivative-at-split-primes-and-the-signed-inert-digit-through-the-same-filter.md), $\alpha$ for the unit root at a split prime, and $m_{q,p}\in\mathbf Z_p$ for the integral first ordinary derivative of the original definite measure. At every sufficiently large split prime the following bound is simultaneous in the prime-to-$p$ index $n$, the precision $a$ and the depth $j$:
$$
 \frac{\log_p C_q(p,j;n)}p \equiv
     \alpha^j a_n(f_0)\frac{A_{p,q}}p\,m_{q,p} \pmod {p^a},
 \qquad j\ge 9+dM.                                                       \tag{1}
$$
Here $a\ge1$, and the following explicit choices suffice:
$$
\begin{array}{c|ccc}
 &R&M&d\\ \hline
1\le a\le(p-5)/2 &a&a&2\\
\text{all }a &2a+2&a+\lfloor\log_p R\rfloor&2+\lceil\log_p(R+1)\rceil .
\end{array}
$$
In the subscripts and bounds $\log_p R$ for a positive integer $R$ denotes the real logarithm to base $p$. The logarithm of a rational local unit in (1) denotes the usual $p$-adic logarithm. The study-prime cutoff is absolute for this fixed pair. No threshold depending on the precision or on the initial Fourier index enters the second row.

At every such prime $e_{p,q}=v_p(A_{p,q}/p)$ belongs to $\{0,1\}$. Consequently the case $n=1$ of (1), at precision $a+e_{p,q}$, recovers the original ordinary derivative modulo $p^a$ by division by the displayed known multiplier. For example take the single formula $j=11+3(\frac{-3}{p})$. At a split prime it gives $j=14$ and (1) recovers $m_{q,p}\bmod p$, including the possible extra digit in the multiplier. At an inert prime it gives $j=8$ and the Fermat quotient of the very same rational construction reads the signed first digit by (2) of the positive comparison. A unit in the recovered native digit suffices for finiteness of the entire usual $\Sha(F_q/\mathbf Q)[p^\infty]$ in the corresponding case. The proof below supplies a uniform finite precision. It gives no unconditional infinitude of such units.

## All tame forms of weight $p+1$ at split primes are ordinary

The curve $X_0(27)$ has genus one, six cusps and no elliptic points. For even $k\ge4$ the dimension of the full cuspidal space is $3(k-2)$. For $p\nmid27$, the index at level $27p$ is $36(p+1)$, there are twelve cusps and no elliptic points, so $\dim S_2(\Gamma_0(27p))=3p-2$. When $p$ splits the one level-$27$ form $f_0=\theta(D)$ gives one ordinary root and one positive-slope root. All $p$-new weight-two forms with trivial character are ordinary, including their old translates at primes dividing $27$. Hence the weight-two ordinary dimension is $3(p-1)$. [Hida's control theorem, §1, (C1)–(C2)](https://www.math.ucla.edu/~hida/jamsOffP.pdf), with $\psi=\omega_p^2$, gives precisely the same ordinary dimension at weight $p+1$ and trivial character. There is no ordinary $p$-new vector of this weight at Iwahori level: its $U_p$ eigenvalue has valuation $(p-1)/2$. Thus the ordinary part is made of stabilizations from tame level $27$. The dimension already equals the entire dimension at tame level. In particular $T_p$ is invertible on its integral Fourier lattice. Modulo $p$ this is the coefficient-extraction operator $\mathcal U$ in weight $p+1$. The reduction of the lattice gives all characteristic-$p$ cusp forms of that weight, by base change: the higher cohomology obstruction is dual to negative weight. Equivalently work at the fine auxiliary tame level and pass to the invariants of its fixed tame group.

## A bound for the filtration of an integral Iwahori expansion

Let $k\equiv2\bmod(p-1)$, $k\ge2$, and let $g$ be a characteristic-zero cusp form with trivial character of level $27p$ whose Fourier expansion at infinity is $p$-integral. The reduction of that expansion is the expansion of a tame-level $27$ cusp form of filtration at most $(p+1)k$. We give the degree calculation because the lattice allows denominators at the other Iwahori component.

Work unramified locally, on the fine tame cover $X_1(27)$ with an additional cyclic subgroup of order $p$. Its regular model has two components $C_\infty,C_0$, meeting transversally at the supersingular points. Under the forgetful map the component with the canonical subgroup maps isomorphically to the tame curve and the other by Frobenius, up to the tame marking. These are the Deligne–Rapoport two components; see [Deligne and Rapoport, V.1.15–1.20, in particular Theorem V.1.16 and Variant V.1.18, pp. 100–102 of the original PDF](https://publications.ias.edu/deligne/paper/367). Write $d_0=\deg\omega$ on the tame fine curve. There are $(p-1)d_0$ intersection points by the simple zeros of the Hasse invariant. The degree of the Hodge bundle on $C_0$ is at most $p d_0$, and $C_0^2=-(p-1)d_0$ because $C_\infty+C_0$ is a principal fiber.

Integrality of the expansion gives nonnegative vertical order on the component containing the infinity cusp. Let $b>0$ be the pole order on $C_0$, when such a pole exists. As a section of $\omega^k(bC_0)$ the form restricts nontrivially to $C_0$ by minimality. Regularity of this section follows by checking every codimension-one valuation on the regular model, including the horizontal divisors. Its line bundle on $C_0$ therefore has nonnegative degree. Thus
$$
                      b(p-1)d_0\le kp d_0 .
$$
If there is no pole put $b=0$. On $C_\infty$ there are at worst $b$ poles in order at each supersingular point. Multiplication by the $b$th power of Hasse clears them, without changing the expansion, and produces weight $k+(p-1)b\le(p+1)k$. At the cusps of this component the resulting section vanishes, since the original section vanished on the horizontal cusp divisors. It is invariant under the tame diamonds and descends to tame level $27$. One can enlarge the unramified coefficients in this argument and descend the result by the Fourier expansion. This calculation uses only the integral structure at the infinity cusp under consideration.

For a nonzero mod-$p$ tame form of filtration $w$ one has, when its extraction is nonzero,
$$
                 w(\mathcal U g)\le p+(w-1)/p .                           \tag{2}
$$
Indeed $V\mathcal U g=g-\Theta^{p-1}g$, where $V$ substitutes the $p$th power of the Fourier variable, and Katz's theta operator raises weight by at most $p+1$. The two terms on the right can be given the same weight using Hasse. The filtration of $Vh$ is $p$ times that of $h$, by Frobenius, coefficient conjugation, and minimality with respect to division by Hasse. This proves (2); see also [Katz, *A result on modular forms in characteristic $p$*](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf) for the characteristic-$p$ theta operator. The filtration stays congruent to $k$ modulo $p-1$.

For $k=t(p-1)+2$, $1\le t\le R$, let $d$ be as above. Starting with $w_0\le(p+1)k$, iteration gives
$$
              w_i\le p+1+w_0/p^i .
$$
This follows by using the fixed point $p+1$ of the affine bound in (2). For $R\le(p-5)/2$ already $w_2<2p$. For general $R$, $d=2+\lceil\log_p(R+1)\rceil$ also gives $w_d<2p$. A positive filtration below $2p$ congruent to two is at most $p+1$. Hence after $d$ extractions the reduction lies in weight $p+1$ (use Hasse if the weight is two). The latter entire space has invertible extraction. If $g$ belongs to the nonordinary summand, its extractions tend to zero in its finite-dimensional classical space and therefore eventually vanish modulo $p$. This forces $\mathcal U^d g=0\bmod p$. Iterating on the integral nonordinary lattice of **the same** Iwahori level gives
$$
             \mathcal U^{dM}(1-e)V_{k,27p}\ \subset\ p^M V_{k,27p},        \tag{3}
$$
where $V$ is the Fourier lattice and $e=\lim_h\mathcal U^{h!}$. From level $27p^2$ one preliminary extraction suffices to enter Iwahori level. Indeed every trivial-character conductor-exponent-two newform has zero $U_p$; on the old translates at level $27p^2$, coefficient extraction lands at level dividing $27p$. This follows on the usual degeneracy basis from $\mathcal U V_p=1$ and the good Hecke relation. Integrality is preserved on expansions. Thus (3) holds there after $1+dM$ extractions, with no congruence-index loss.

## A finite approximation of the actual logarithm

Use the genuine double-$p$-depleted, fully $q$-traced families from the positive comparison. Write $H(s)$ for the sum of the four orientations with both harmonics and both cubic characters. Its derivative is $G^+$ with the original positive rational logarithm coefficients. Put $\mathcal D=\mathcal U^2(\mathcal U^2-1)^2$. The [full endpoint calculation](../notes/2026-12-14-linear-depth-congruences-simultaneously-on-every-prime-free-translate-of-the-positive-ordinary-fermat-products.md) shows $\mathcal D H(0)=0$ identically. Each $H(t(p-1))$, $t\ge1$, is a genuine classical form of weight $k=t(p-1)+2$ and level $27p^2$. The two unary depletions require at most $V_p^2$ separately, their product stays at this common level, and the full $q$-trace removes the auxiliary prime also at Fourier indices divisible by $q$. A split prime has $6\mid p-1$, as required for the harmonic and the old trace phases. After $\mathcal D$ each of these expansions is divisible by $p$, because the degree-$t(p-1)$ powers of the local units are one modulo $p$ and the constant slice has been killed.

For $x$ any of the marked unit coordinates use the actual logarithm polynomial
$$
       \frac{\log_p x}{p}\equiv
       \frac{1}{p(p-1)}
       \sum_{r=1}^{R}\frac{(-1)^{r+1}}r(x^{p-1}-1)^r\pmod {p^a}.
$$
The terms discarded have valuation at least $r-1-v_p(r)$. For $R=a\le(p-5)/2$ each discarded $r<p$ suffices and $r\ge p$ gives valuation at least $p-2$. For $R=2a+2$ the bound follows from $v_p(r)\le(r-1)/2$. Expand the powers by the binomial theorem, apply the signed weights of the actual angular sums, and then apply $\mathcal D$. The constant term drops out. Thus $\mathcal D G^+/p$ modulo $p^a$ is a linear combination of integral forms $\mathcal D H(t(p-1))/p$ for $1\le t\le R$. Each coefficient has valuation at least $-\lfloor\log_p R\rfloor$, with no denominator divisible by $p$ when $R=a<p$. Since extraction and the ordinary projector preserve the uniform Fourier norm, one can apply $1-e$ before extracting. Applying (3) to each integral classical form gives
$$
           \mathcal U^{1+dM}(1-e)\mathcal D G^+/p=0\bmod p^a            \tag{4}
$$
on all Fourier coefficients at once. This avoids a radius or projector estimate that might depend without bound on the study prime.

The preceding comparison identifies $e\mathcal D G^+$ with its exact multiple of the stabilized $f_0^\alpha$ and calibrates it on $n=1$. To recover $\log_p C_q(p,j;n)/p$ one takes the $n$th coefficient of $\mathcal U^{j-6}\mathcal D G^+/p$ and applies $L_\kappa(Z)$ in the backward shift, of degree at most two. The smallest extraction exponent is therefore $j-8$. Formula (4) gives (1) for the stated range.

Finally $v_p(\log_p\gamma)=1$, $1-\pi/\alpha$ is a unit, and $\alpha-1$ is a unit at all large split primes. Indeed $\alpha=1\bmod p$ would give $a_p(f_0)=1$ by Hasse and then $\#F_1(\mathbf F_p)=p$, contradicting the rational point of order three on the good reduction of the Fermat cubic. A possible additional valuation comes from $\alpha+1$ or, when $\kappa=1$, from $\Phi_3(\alpha)$, and these alternatives are disjoint for $p>3$. The norm of $\alpha+1$ is $p+a_p(f_0)+1<p^2$. For $\Phi_3$ its norm is
$$
             p^2+p(a_p(f_0)-1)+a_p(f_0)^2+a_p(f_0)+1.
$$
For large $p$ it lies strictly between $0$ and $2p^2$. If divisible by $p^2$ it must equal $p^2$. The resulting identity and the Hasse bound first force the integer $a_p(f_0)$ into a fixed bounded interval below $1$, and then bound $p$ itself, an impossibility for large $p$. This proves $e_{p,q}\le1$ and the asserted finite-depth recovery.

# R1909 — An explicit cyclotomic factor of the annular sum forced by infinitely many unit layers of the original determinant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-explicit-cyclotomic-factor-of-the-annular-sum-forced-by-infinitely-many-unit-layers-of-the-original-determinant.md)。以下保留全部证明正文。

# An explicit cyclotomic factor of the annular sum forced by infinitely many unit layers of the original determinant

Take the coefficient-$225$ curve and the genuine opposite Mellin series $F^-=PU$ of the original trivial tame marked ray at $q=\lambda\bar\lambda$, with $\kappa=\deg P$. Use the same generator and compatible roots as in [the global unit roots](../notes/2026-12-11-global-unit-roots-in-every-fixed-real-layer-and-the-two-cubic-annuli-of-the-original-signed-determinant.md). With $X=1+T$ put $D=q^{-1}\log(U(T)^q/(\varphi U)(X^q-1))$, an integral additive measure. Define two bounded measures on the multiplicative group $\mathbf Z_q^\times$ by
$$
 \mathcal M(B)=\sum_{j\ge0}q^jD(q^jB),\qquad
 u_a(X)=\frac{1-X^a}{1-X},\qquad
 \mathcal C(T)=q^{-1}\log\frac{u_a(X)^q}{u_a(X^q)}.                 \tag{1}
$$
Here $a$ is a fixed positive integer prime to $q$; in the second expression one first uses the additive Amice transform and then restricts the corresponding measure to the units. The sum in the first expression converges in the norm of bounded measures. The second measure actually has full mass on the units in the sense that its restriction to $q\mathbf Z_q$ is zero.

Let $F_0$ be any nontrivial real subfield of $\mathbf Q(\zeta_q)$ of degree $d$ with $q\nmid h(F_0)$. Let $\psi$ be a nontrivial character of $\mathrm {Gal}(F_0/\mathbf Q)$, embedded in $\mathbf Z_q^\times$, and choose $a$ with $\psi(a)\ne1$. Use $\mathcal M_\psi,\mathcal C_\psi\in\Lambda=\mathbf Z_q[[1+q\mathbf Z_q]]$ for the Mellin components, evaluating at a wild character $\nu$ by integrating $(\psi\nu)^{-1}$. Then
$$
 \bigl(|A_n|=1\text{ on an unbounded set of levels}\bigr)
      \quad\Longrightarrow\quad
                        \mathcal M_\psi\in\mathcal C_\psi\,\Lambda.   \tag{2}
$$
Thus failure of this divisibility forces an exterior prime factor at every sufficiently high level. The primes cannot be confined to a fixed finite set, and the [simultaneous block estimate](../notes/2026-12-11-simultaneous-blocks-in-the-size-of-the-original-signed-integers-and-frobenius-restrictions-on-a-mixed-marked-ray.md) then applies without its unit alternative at high levels.

## The integral global unit generator on the full wild tower

Write $L_b$ for the real abelian field of degree $d q^b$ obtained from $F_0$ and the degree-$q^b$ layer of the cyclotomic $\mathbf Z_q$-extension of $\mathbf Q$. In the maximal real field of conductor $q^{b+1}$ put $d_{b+1}^{\rm full}=(1-\zeta_{b+1})(1-\zeta_{b+1}^{-1})$ and let $v_b$ be its norm to $L_b$. Thus $\mathrm N_{L_{b+1}/L_b}v_{b+1}=v_b$. The ideal of $v_b$ is the unique prime over $q$, and for every $\tau\in G_b=\mathrm {Gal}(L_b/\mathbf Q)$, $v_b^{\tau-1}$ is a global unit. The units so obtained generate, modulo sign, a subgroup of exact index
$$
                             2^{[L_b:\mathbf Q]-1} h(L_b).            \tag{3}
$$

For completeness write $e=[L_b:\mathbf Q]$, $y_\tau=\log|\tau v_b|$ at the fixed real embedding, and use the integral augmentation basis $\tau-1$ for $\tau\ne1$. The regulator of these $e-1$ units is the absolute determinant of convolution with $y$ on the augmentation hyperplane. The integral augmentation basis on the target has determinant one in the coordinates obtained by deleting the identity component; the regulator introduces no factor $e$. Reflection of the columns only changes the sign. The nontrivial eigenvalues in absolute value are $|\sum_\tau\chi(\tau)y_\tau|$. If the primitive inducing character has conductor $q^s$, transitivity of the cyclotomic norm reduces this sum exactly to $\sum_{a\bmod q^s}^*\chi(a)\log|1-\zeta_s^a|$. The pairing of $a,-a$ accounts for the two factors of $d_s^{\rm full}$. Expanding $\log|1-z|=-\mathrm {Re}\sum_{k\ge1}z^k/k$ first at radius less than one and then passing to the limit gives $-\tau(\chi_{\rm prim})L(1,\bar\chi_{\rm prim})$ for this even character. In particular all eigenvalues are nonzero. Multiplying, the absolute finite Gauss sums give $\sqrt{|\mathrm {disc}(L_b)|}$ by the conductor-discriminant formula. The analytic class number formula applied to $\zeta_{L_b}=\prod_\chi L(s,\chi_{\rm prim})$ proves (3).

Every $h(L_b)$ is prime to $q$. Induct on $b$. In $L_{b+1}/L_b$ the unique prime above $q$ is totally ramified, no other prime ramifies, and all archimedean places remain real. The ambiguous class number formula therefore gives $|\mathrm {Cl}(L_{b+1})^{\mathrm {Gal}(L_{b+1}/L_b)}|=h(L_b)/[\mathcal O_{L_b}^\times:\mathcal O_{L_b}^\times\cap\mathrm N(L_{b+1}^\times)]$. A nontrivial finite abelian $q$-group acted on by a $q$-group has a nontrivial fixed subgroup, by counting the orbits. This proves the induction.

It follows from (3) that the ordinary integral augmentation ideal, tensored with $\mathbf Z_q$, maps isomorphically to the pro-$q$ completion of the global units via $v_b$. On the nontrivial tame $\psi$ component that ideal is the whole group-ring component: $q\nmid d$ and the corresponding tame idempotent kills augmentation. Moreover $\sigma_a-1$ is invertible on this component, since its image after wild augmentation is $\psi(a)^{\pm1}-1$, a unit. We may therefore use the honest global unit $v_b^{\sigma_a-1}$ as the generator. The norm maps take these generators to one another and take their exponent vectors by the ordinary group-ring quotient. The inverse limit of this part of the global units is consequently free of rank one over $\Lambda$ with this specified generator.

## Reading the two measures on that same generator

At each base level of conductor $q^s$, take the actual relative norm $\eta_{m,s}$ of the marked inverse-character pair as in (1) of the global-unit proof; use its norm further down to $L_{s-1}$. Its pro-$q$ local image converges as $m\to\infty$ by the restricted norm calculation there. On any unbounded sequence of levels with signed rational norm $A_{m+1}=\pm1$, these are actual global units at every fixed base. The compactness and abelian Leopoldt injection for each base put the local limits in the inverse limit of the global pro-$q$ units. The norms commute throughout. On the $\psi$ component, this produces a single exponent in $\Lambda$ relative to the generator just found.

Here is its Fourier comparison. Let $\theta=\psi\nu$ have exact conductor $q^s$, let $\tau(\theta)=\sum_a^*\theta(a)\zeta_s^a$, and take the $\theta$-weighted sum of the conjugate logarithms. The original $b$ and old elementary factors are constant on these conjugacies. The normalized polynomial pair tends to one at every fixed base, by the root product in the global-unit proof. At the base level itself the remaining expression from $U$ is
$$
       \sum_{a\bmod q^s}^{*}\theta(a)\log_q U(\zeta_s^a-1)
             =\sum_{a\bmod q^s}^{*}\theta(a)D(\zeta_s^a-1).
$$
Indeed the Frobenius correction in the defining Dwork identity factors through level $s-1$ after taking the logarithm; for $s=1$ it is constant. The marking phase has zero logarithm. Primitivity annihilates that entire correction. On climbing $j\ge1$ more levels, the successive full-fibre sums of conjugate logarithms add exactly
$$
     q^j\tau(\theta)\int_{q^j\mathbf Z_q^\times}
                             \theta(x/q^j)^{-1}\,dD(x).
$$
The zeroth summand has the same formula with $j=0$. These equalities use the full sum over $a$ because the real norm paired the two fibres $a,-a$. In the limit the reading of the original real norm is exactly $\tau(\theta)\mathcal M_\psi(\nu)$.

For the explicit global generator the same real half-sum of logarithms becomes $\sum_b^*\theta(b)\log_q u_a(\zeta_s^b)$, with the fixed $a$ of (1). The Amice series in (1) is integral because $u_a(1+T)$ is an integral unit and its $q$th power agrees with $u_a((1+T)^q)$ modulo $q$. For any $q$th-root fibre the product of the $u_a(w)$ equals $u_a(w^q)$, because raising the roots of unity to the $a$th power permutes them. The identity holds by continuity also above $1$. Thus the trace of $\mathcal C$ over the $q$ translates is zero, proving its stated support on the unit ball. Primitivity kills the lower-layer logarithm as before and gives the reading $\tau(\theta)\mathcal C_\psi(\nu)$. Applying the common group-ring exponent to the generator evaluates it at $\theta^{-1}$. With inverse-character Mellin convention these evaluations give one integral Iwasawa series in $\nu$; equivalently one may apply the standard inversion automorphism on the wild group. Cancelling the same nonzero Gauss sum and using equality at all finite characters proves (2), since finite-character evaluation detects equality in all finite group-ring quotients.

## The cubic branches and a specific irregular branch

For every sufficiently large sifted $q$ the real cubic subfield $F_0$ satisfies the class-number assumption unconditionally. Its discriminant is $q^2$. For a generator $\epsilon$ of its units modulo sign over $\mathbf Z[\omega]$, put its real logarithms in decreasing order $l_1\ge l_2\ge l_3$. The regulator $R=(l_1^2+l_2^2+l_3^2)/2$ is at least $(l_1-l_3)^2/4$. Since $\epsilon$ generates the cubic field, the discriminant of its minimal polynomial is at least $q^2$ and at most $64\exp(2(l_1-l_3))$ by bounding its three conjugate differences. Thus $R\ge(\log q-\log8)^2/4$ at large $q$. If $\psi$ is cubic, the class number formula gives $h(F_0)R=q|L(1,\psi)|^2/4$. The elementary character-sum bound $|\sum_{n\le x}\psi(n)|\ll\sqrt q\log q$ follows by expanding the primitive character in additive Fourier series and summing the reciprocal distances of its frequencies. Truncating $L(1,\psi)$ at $\sqrt q(\log q)^2$ by partial summation gives $|L(1,\psi)|\le\frac12\log q+O(\log\log q)$. Hence $h(F_0)\le(1/4+o(1))q$. In particular (2) holds on both cubic branches.

There is also a finite test for the Fourier determinants at $q=67$. The marked poles stay simple at $67$, the conductor $90$ is invertible, and the ordinary split axis has tame quotient of order $11$. The Mellin and primitive-character constructions used here require only these good-reduction and marking conditions at this prime. For (2) use the full real subfield of conductor $67$, which has class number one by Masley's Example 3.1 and Theorem 3.2. The irregular pair $(67,58)$ is in Kellner's Table A.3. [Masley, *Class numbers of real cyclic number fields with small conductor*](https://www.numdam.org/article/CM_1978__37_3_297_0.pdf#page=15) [Kellner, *On irregular prime power divisors of the Bernoulli numbers*](https://www.ams.org/mcom/2007-76-257/S0025-5718-06-01887-4/S0025-5718-06-01887-4.pdf#page=39)

Write $\omega$ here for the Teichmüller character modulo $67$ and take $\psi=\omega^8$, of order $33$, so $\psi(x)^{-1}\equiv x^{58}$ on units. At wild augmentation $\mathcal C_\psi(1)\equiv0\bmod67$. In fact using $X=e^z$ in (1), the even moment of degree $j\ge2$ is $(1-q^{j-1})(a^j-1)B_j/j$. The denominator at $j=58$ introduces no factor $67$. On the original side all $j\ge1$ annular summands of $\mathcal M$ vanish modulo $67$, and the same unit-character congruence gives exactly
$$
    \mathcal M_{\omega^8}(1)\equiv
       \left[(X\partial_X)^{58}\log U(X-1)\right]_{X=1}\pmod {67}.   \tag{4}
$$
Indeed the integral of $x^{58}$ on the $67$-multiples vanishes modulo $67$. In logarithmic coordinates the differentiated Frobenius term is $67^{57}$ times an integral positive derivative and vanishes as well. All positive logarithmic derivatives here are integral since $U$ is an integral unit. The reduction of $U$ is $T^{-\kappa}\overline{F^-}(T)$, so (4) uses only the original marked opposite finite jet through degree $\kappa+58$. A nonzero value of (4) proves that all sufficiently high signed integers for this fixed prime have exterior support. This note does not evaluate that jet, and exterior support on a fixed ray alone does not settle the infinite set of nonzero study derivatives.

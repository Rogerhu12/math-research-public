# R3028 — No short relation among the two moving study-prime Frobenius labels and fixed split labels at large angular conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-no-short-relation-among-the-two-moving-study-prime-frobenius-labels-and-fixed-split-labels-at-large-angular-conductors.md)。以下保留全部证明正文。

# No short relation among the two moving study-prime Frobenius labels and fixed split labels at large angular conductors

Fix $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $2/3<\beta<1$. Take split primes $q\asymp X$ with $p=P^+(q-1)>X^\beta$, and choose one of the two places of $K$ over $q$. Set $m=(q-1)/p$ and let $\ell_q:\mathbf F_q^\times\to\mathbf F_p$ be any surjective additive discrete log. All nonvanishing assertions are independent of its scaling. Write $\ell_q(\alpha)$ for reduction at the chosen place. For an ordinary study prime $p$ write $\pi_p,\bar\pi_p$ for the two algebraic CM Frobenius roots, and $t=a_p(E)$. For fixed split rational primes away from the bad primes, pairwise distinct, let $\alpha_1,\ldots,\alpha_k$ be generators of one prime ideal over each. The case $k=0$ is included.

**Theorem.** Except at $O_\beta(X^{2-2\beta})$ of these conductors, one has $\ell_q(p)\ne0$ without any splitting condition on $p$. At the ordinary study primes, for $1\le H\le X^{O(1)}$ there are at most
$$
      O_{\beta,k,\alpha}\bigl((1+H)^{k+3} X^{\,2-3\beta/2}\bigr)       \tag{1}
$$
exceptional conductors at which some nonzero integer vector $(a,b,e_1,\ldots,e_k)$ of sup norm at most $H$ satisfies
$$
      a\ell_q(\pi_p)+b\ell_q(\bar\pi_p)+
                     \sum_{i=1}^k e_i\ell_q(\alpha_i)=0.               \tag{2}
$$
The statements hold simultaneously for either labeling of the two moving roots, and the same error bound applies if both choices of the place of $K$ above $q$ are required. In particular for $H=X^\delta$ with $(k+3)\delta<3\beta/2-1$ the exceptions have power-saving cardinality below $X$. This is applicable after the previous power-saving removals on [the positive-proportion family](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md) for $2/3<\beta<0.6759$. It is an exceptional-set bound on all ordinary pairs, and uses no assertion about how often the large factor $p$ splits in $K$ on that family.

Thus all the single-sided, cyclotomic and anticyclotomic order-$p$ Frobenius labels at an ordinary study prime are nonzero off this exceptional set, including
$$
       \ell_q(p)=\ell_q(\pi_p)+\ell_q(\bar\pi_p),\qquad
       \ell_q(\pi_p/\bar\pi_p)=\ell_q(\pi_p)-\ell_q(\bar\pi_p).
$$
Their ratio avoids every fraction whose numerator and denominator have size at most $H/2$ (with nonzero denominator), by (2). The labels lie in the same cyclic group, so the restriction on the size of the coefficients matters.

## Counting the cyclotomic failures

Modulo $q$ one has $p=-m^{-1}$, and $m$ is even for these two odd primes. The kernel of $\ell_q$ is the subgroup of order $m$. If $\ell_q(p)=0$ then $q$ divides $m^m-1$. Here $m\ge2$. Its logarithm is at most $m\log m$, so at most $O(m)$ primes $q\asymp X$ can divide it. Summing over $m\ll X^{1-\beta}$ proves the first assertion.

## A resultant with a quadratic having two real roots

Put $\gamma=\prod_i\alpha_i^{e_i}\in K^\times$. For ordinary $p$ the integer $t$ is nonzero: a trace-zero Eisenstein integer of prime norm would give $p=3s^2$ for a rational integer $s$, which is excluded. We have $|t|\ll\sqrt{X/m}$ by Hasse. After reduction at the chosen place over $q$, $y=\pi_p$ satisfies
$$
       m y^2-mt y-1=0,\qquad \bar\pi_p=-1/(my).
$$
Relation (2) forces $(\gamma y^a(-1/(my))^b)^m=1$. Clear the powers of $m,y$ and the fixed denominators in $\gamma$ to make this second equation a polynomial over $\mathcal O_K$ in $y$. More explicitly write $\gamma=C/D$ with integral products of powers of the fixed generators, and use the numerator after multiplying by $D^m m^{m\max(b,0)}y^{m\max(b-a,0)}$. The rational prime $q$ divides the absolute norm to $\mathbf Q$ of the resultant with $mY^2-mtY-1$, excluding primes dividing the fixed $\alpha_i$. If the second polynomial is constant, the resultant has its usual constant-polynomial meaning.

We check nonvanishing of this integer before estimating it. The roots $y,y'$ of the displayed quadratic in characteristic zero are nonzero, real, of product $-1/m$ and different absolute values since $t\ne0$. If some $e_i\ne0$, the number $\gamma/\bar\gamma$ has nonzero valuation at a place over that split prime, hence is not a root of unity. Since $y^a(y')^b$ is real, $\gamma y^a(y')^b$ cannot be a root of unity. Otherwise $\gamma=1$. For $a=b\ne0$ the absolute value is $m^{-a}\ne1$. If $a\ne b$ and the quadratic is irreducible over $\mathbf Q$, real root-of-unity status would mean $y^a(y')^b=\pm1$. Taking its conjugate and dividing gives $(y/y')^{a-b}=1$, impossible. In the reducible case both roots are rational. The same absolute-value equation would give $|y|=m^{b/(a-b)}$ and $|y'|=m^{-1-b/(a-b)}$. A nonnegative rational power of an integer which is rational is an integer. If either exponent is nonnegative, the other magnitude is a positive proper fraction equal to the reciprocal of $m$ times that integer, so the difference of magnitudes cannot be an integer. If both exponents are negative, their difference of magnitudes lies strictly between $-1$ and $1$. As the roots have opposite signs and integer nonzero trace, both cases are impossible. This proves nonvanishing also for negative exponents. The argument works unchanged for $\alpha_i$ replaced by their conjugates.

For fixed $m,t$ the logarithm of the absolute norm of the resultant is $O_{k,\alpha}((1+H)m\log(2X))$. Indeed its formula is the leading coefficient $m$ of the quadratic to the degree of the other polynomial times that polynomial evaluated at the two roots. Both $|y|$ and $|y|^{-1}$, and similarly for $y'$, are bounded by fixed powers of $X$, by $m\ll X$, $|t|\ll\sqrt X$ and $yy'=-1/m$. The coefficients due to fixed generators have logs $O_{k,\alpha}(Hm)$. Thus for each fixed vector, $m,t$ there are $O_{k,\alpha}((1+H)m)$ possible primes $q\asymp X$. The sum of $m$ over the admissible $(m,t)$ is
$$
       \ll \sum_{m\ll X^{1-\beta}}m\sqrt{X/m}
                         \ll X^{\,2-3\beta/2}.
$$
There are $O_k((1+H)^{k+2})$ coefficient vectors. This proves (1).

## The actual residue field and a classical additive trace coordinate

For surviving ordinary pairs, the relative Frobenius at the chosen study place in the degree-$p$ anticyclotomic ring class field at $q$ is a generator: the principal ideal $(\pi_p)$ has angular coordinate $\ell_q(\pi_p/\bar\pi_p)$. Each of the two one-sided order-$p$ ray coordinates is also nonzero. For inert $p$ the good CM Frobenius over $K$ is $-p$ and $\ell_q(-p)=\ell_q(p)$, so both one-sided order-$p$ readings are generators for all conductors outside the first exceptional set.

Take a primitive $q$th root $\xi$ in $\overline{\mathbf F}_p$. The explicit cyclotomic element
$$
          u=\ell_q(p)^{-1}\sum_{x\in\mathbf F_q^\times}\ell_q(x)\xi^x
$$
satisfies $u^p-u=1$, by changing variables $x\mapsto px$ and using $\sum_{x\ne0}\xi^x=-1$. Its Frobenius orbit has length exactly $p$, so it generates $\mathbf F_{p^p}$ over $\mathbf F_p$. On surviving ordinary pairs the angular unramified residue field at the study place is the same degree-$p$ extension. Thus $u$ can be used as the mod-$p$ testing coordinate whenever [the original additive trace comparison](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md) uses arithmetic Frobenius at the study place as generator. Any two Artin–Schreier coordinates with this normalization differ by an element of $\mathbf F_p$, which has no effect when paired with a trace-zero vector. This identifies the local coordinate through an actual cyclotomic sum across the short-conductor family.

For example the [additive spectrum of the fixed elliptic function on $E[q]$](2026-12-13-elliptic-addition-gives-an-integral-jacobi-transform-of-the-original-angular-coproduct-and-a-large-rank-for-the-translated-mixed-first-derivatives.md) has equally many nonzero frequencies in each of the $p$ two-sided multiplicative angular classes inside $(\mathbf F_q^\times)^2$ on the surviving ordinary pairs. If the Frobenius coordinates of $E[q]$ at the study place are $\lambda_1,\lambda_2$, raising its positive additive Fourier coefficient at $(s_1,s_2)$ to the $p$th power gives the coefficient at $(ps_1/\lambda_1,ps_2/\lambda_2)$. This uses the good reduction of the function over the degree-one study residue field. The angular logarithm shifts by the nonzero $\ell_q(\lambda_2/\lambda_1)$ and hence passes through all $p$ classes. The number of nonzero frequencies in each class is at least $(\lfloor(q^2-1)/D\rfloor-2q+1)/p$ by the cited rank estimate for the original function of fixed pole degree $D$. This abundance of additive frequencies does not by itself force the unshifted trace against $u$ to be nonzero.

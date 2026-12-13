# R3305 — The full distribution of one-prime symbol integers and a density series with unit residues at exactly the finite usual primary squares

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-distribution-of-one-prime-symbol-integers-and-a-density-series-with-unit-residues-at-exactly-the-finite-usual-primary-squares.md)。以下保留全部证明正文。

# The full distribution of one-prime symbol integers and a density series with unit residues at exactly the finite usual primary squares

Use the [two integers $m=m_q$ and $D_q=m_q/\gcd(m_q,H_q)$](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md) at the good rational primes $q$ split in $K=\mathbf Q(\sqrt{-3})$. Here $m_q$ is the retained part of the smaller invariant factor of $E(\mathbf F_q)$, $E:y^2=x^3+225$, and $H_q$ is one fixed ordinary integer formed from the even modular symbol at denominator $q$. All means and distributions below use the relative natural counting measure on these primes up to $X$ as $X\to\infty$. All $p$ are retained study primes. Put
$$
 C_p=(p-1)(p-\chi_K(p)),\qquad
 u_p=(1-p^{-1})(1-p^{-2}),\qquad
 t_p=\ell\Sha(E/\mathbf Q)[p^\infty]\in\mathbf Z_{\ge0}\cup\{\infty\}.
$$

**Distribution.** The pairs of nonnegative exponents $(A_p,V_p)=(v_p m_q,v_p D_q)$ converge jointly to the following independent-across-$p$ law, in total variation on the countable space of pairs of positive integers. For each $p$ sample
$$
 \Pr(A_p\ge j)=\frac1{C_p p^{2(j-1)}}\quad (j\ge1),\qquad
 \Pr(L_p=h)=(1-p^{-1})p^{-h},\quad
 \Pr(J_p=h)=(1-p^{-2})p^{-2h}\quad(h\ge0)
$$
independently, and take
$$
                           V_p=(A_p-t_p-2L_p-2J_p)_+.                 \tag{1}
$$
In particular for every $k\ge1$,
$$
 \Pr(V_p\ge k)=\frac{u_p\,p^{-2t_p-2(k-1)}}
                         {C_p(1-p^{-5})(1-p^{-6})},                  \tag{2}
$$
where an infinite length gives zero. This counts all powers of the true primary-length witness, without assuming $\Sha[p]=0$.

**A density series using no unknown weights.** For each $q$ form the following polynomial just from $m_q,D_q$:
$$
  F_q(z)=\sum_{p\mid D_q}
       \frac{C_p}{p^2(1-p^{-2})u_p}
                (1-z^2/p^5)(1-z^2/p^6)\,z^{v_p m_q-1}.
$$
Its coefficientwise mean $F$ exists. Equivalently the mean converges uniformly on every closed disk $|z|\le1$. It has meromorphic continuation to the whole plane with
$$
             F(z)=\sum_{p:\ t_p<\infty}\frac{(z/p^2)^{t_p}}{p^2-z}.   \tag{3}
$$
Every such prime gives a simple pole at $p^2$ of residue $-1$, independently of the length. In particular the original infinitude on this curve is equivalent to $F$ being nonrational. Even if nonzero finite groups have unbounded lengths, the unweighted count of distinct successful primes $\le Y$ is
$$
                   -\frac1{2\pi i}\int_{|z|=Y^2} F(z)\,dz             \tag{4}
$$
for nonintegral $Y>1$, with positive orientation. The coefficients after taking means have the particularly simple form
$$
                  [z^j]F=\sum_{p:\,t_p\le j} p^{-2j-2}.               \tag{5}
$$
Neither rational points nor any normalizing factors depending on the unknown lengths are needed to define the polynomials.

## Linear division and translations at all depths

The [single fully split prime calculation](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md) already proves residual independence and a uniform tail bound for eligibility at any $p$. We detail the higher division and point content needed for (1).

Over $K$, the retained linear images on torsion of any finite set of orders $p^{b_p}$ are jointly the product of $(\mathcal O_K/p^{b_p})^\times$. This is the CM open image assertion after removing finitely many primes. For this class-number-one curve one can also use the CM character directly: prescribe invertible generator residues modulo these orders, with generator $1$ modulo the fixed CM conductor; by the Chinese remainder theorem and primes in a ray class these give the desired Frobenius elements. Thus the linear probability of identity modulo $p^j$ is $1/(C_pp^{2(j-1)})$. It is the event $p^j\mid m_q$ by reduction of prime-to-$q$ torsion. The case $p=q$ does not contribute, since $m_0\mid q-1$.

Take the Kummer extension for the two fixed rational points $P,Q$ to all these orders over this division field. Its group of translations is the full product of $E[p^{b_p}]^2$. Here are the details. Modulo $p$ the restrictions of the two Kummer classes to the division kernel remain independent: on the simultaneous linear group over $\mathbf Q$ the scalar acting by $-1$ at $p$ and $1$ elsewhere is central and kills first cohomology with coefficients $E[p]$ by Sah's lemma. The rational module is absolutely irreducible with endomorphism ring $\mathbf F_p$, since the full Cartan and its conjugation act. Any proper stable submodule in two copies would therefore annihilate a nonzero rational combination. It follows that the image in the two translation coordinates surjects modulo $p$. The image at depth $b_p$ is an additive subgroup, so Nakayama gives surjectivity there too. Distinct primary parts of an abelian translation subgroup split by integer multiplication. This proves the joint assertion. It is uniform after fixing any permitted linear Frobenius in the finite group.

Conditional on $A_p=a>0$ use the linear division field to depth $a+1$. The two translations modulo $p^a$ are independent uniform vectors in $(\mathbf Z/p^a)^2$ even with the exact linear restriction. They are just the two reductions in the Kummer coordinates of $E(\mathbf F_q)/p^a$. The capped valuation at $a$ of their index is the capped determinant valuation. All these numerical events are invariant under conjugation, so finite Chebotarev applies to rational split primes with the probabilities calculated over $K$. An orientation over $q$ is immaterial.

Lift the two columns to independent Haar vectors in $\mathbf Z_p^2$. The minimum valuation in the first column has the law of $J_p$. Dividing by its content and making a unimodular change of coordinates takes this primitive column to the first basis vector. The second coordinate of the other column still has Haar law, with valuation $L_p$ independent of $J_p$. Hence the determinant valuation is $J_p+L_p$, and capping it at $a$ does not affect the positive part in (1). The single integer formula now proves (1) for each finite set of finite exponent conditions. Summing the generating functions of $L_p,J_p$ at $p^{-4}$ gives (2).

## Passage to counting measure and the series

For clarity, the tail estimate from the fully split prime calculation bounds also the **sum** of the eligibility probabilities, since its proof sums over individual primes. In its notation the number of pairs $(q,p)$ with $q\le X$, $p>Z$, $p\mid m_q$ is
$$
      \ll \frac{X}{\log X}\sum_{p>Z}p^{-2}+X^{3/4}.
$$
For $p\le X^{1/4}$ use the ray class Brun–Titchmarsh bound there and for larger $p$ count $\psi(\mathfrak q)=1+p\alpha$ of norm $\le X$. For any fixed finite list of study primes the probabilities of exponents beyond a given cutoff tend to zero as that cutoff increases, by the first formula of (1). Thus we can first restrict both integers to a finite box carrying arbitrarily large limiting mass and then apply the finite laws. This proves total variation convergence. The expected number of nonzero prime coordinates beyond $Z$ is also uniformly negligible in the limit. Since each summand of $F_q$ is bounded by an absolute constant for $|z|\le1$, the same finite-box proof gives uniform convergence of the means there.

For one $p$, conditional on $L_p+J_p=d$ and $t_p<\infty$, the term is present exactly for $A_p\ge t_p+2d+1$. Therefore
$$
 \mathbf E\left[1_{V_p>0}\,z^{A_p-1}\right]
       =\frac{1-p^{-2}}{C_p}\frac{(z/p^2)^{t_p}}{1-z/p^2}
                         \frac{u_p}{(1-z^2/p^5)(1-z^2/p^6)} .
$$
It vanishes for infinite length. The explicit polynomial weights cancel both point-index factors, giving (3). The right side converges normally off the indicated squares, since on any fixed compact set all sufficiently large $p$ contribute at most $2/p^2$. Thus there are no further singularities or cancellations of these residues. This proves (4), and expansion at zero gives (5). With finitely many successful primes the sum is rational; infinitely many poles exclude rationality. Positivity of a finite number of coefficients or occurrence of arbitrarily high powers of one prime alone cannot settle this condition.

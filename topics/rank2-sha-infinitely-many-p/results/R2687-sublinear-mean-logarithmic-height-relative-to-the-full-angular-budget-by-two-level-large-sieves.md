# R2687 — Sublinear mean logarithmic height relative to the full angular budget by two level large sieves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-sublinear-mean-logarithmic-height-relative-to-the-full-angular-budget-by-two-level-large-sieves.md)。以下保留全部证明正文。

# Sublinear mean logarithmic height relative to the full angular budget by two level large sieves

Use the actual norm-one lifts $W_q$ of [the complete angular product](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md), either for the original split direction table or for the coefficient-nine cubic table. In particular their reductions at the marked split prime are the full squared angular residues modulo $\mu_6$. If $\mathcal Q(X)$ is the set of good split primes in $[X,2X]$, then
$$
          \frac1{|\mathcal Q(X)|}\sum_{q\in\mathcal Q(X)}h(W_q)
                                =o(X\log X).                         \tag{1}
$$
The same result holds on any subfamily with positive lower relative density in these dyadic intervals, including a fixed positive-density Chebotarev or avoidance subfamily. Positivity of height gives $h(W_q)=o(q\log q)$ on a relative density-one set. Multiplying a lift by a power of exponent $O(\sqrt q)$ gives the corresponding mean $o(X^{3/2}\log X)$. These are bounds for the prescribed global lifts themselves.

The pointwise estimate of the preceding note saves the first half of the gross budget up to $O(q)$. To remove an arbitrary fixed proportion below one on average, the crucial feature is that both the input and output flags of its single-shell test are horizontal CM flags for **fixed global embeddings**. A general collection of moving flags is not required.

## Fourth moments at the two fixed-CM-type flag packets

Fix an exterior split prime $\ell$ and use the old definite level with the extra Iwahori condition at $\ell$. Use the inverse-stabilizer counting norm. The inputs of the line counts are the axes for $K$, and the outputs are the axes for $g^{-1}Kg$, where $g=1$ or $1+2j$ in the notation of the lift. At $\ell$ these tori are split and their unit groups fix their respective flags. The finite old markings supporting the source or target functions only translate these two packets at fixed old places. Global units in the stabilizer can conjugate the embeddings by one of a fixed finite set. Thus each point $x$ occurring in a source or in a target supported on boundedly many flags is on a CM packet of bounded conductor independent of $\ell$.

More explicitly use the full adelic quotient of the fixed torus by its rational points and the ambient center. For the marking at $x$, its compact stabilizer contains the maximal local units away from the old support, **including at $\ell$** since the edge is horizontal. At the old places it contains fixed sufficiently deep principal units. Hence the torus orbit factors through one of finitely many fixed ring class groups; we can take a common multiple of their conductors. Fourier inversion expresses point evaluation as a bounded sum of periods against a fixed finite set of ring class characters $\chi$. This is valid for every automorphic eigenrepresentation in the definite spectrum at the indicated levels.

Let $e$ range over a counting-orthonormal, pure-tensor Hecke basis of the cuspidal spectrum. With constants independent of $\ell$ and the listed markings,
$$
                       \sum_e |e(x)|^4\ll_\varepsilon
                                              \ell^{-1+\varepsilon}. \tag{2}
$$
First take representations new at $\ell$, with holomorphic Jacquet–Langlands newform $f$ of weight two and conductor $N_0\ell$ from finitely many $N_0$. The central character is trivial, because the definite tables and flags factor through the central quotient. At $\ell$ the representation is an unramified twist of Steinberg. The old local basis choices have uniformly bounded multiplicity. In fixed adelic Haar normalization the square of the norm of a counting-normalized vector is $\asymp1/(\ell+1)$: the refined local compact open has this index in the maximal one and the stabilizer weights are already included. The toric period formula, applied to the finite set of $\chi$, consequently gives
$$
        |e(x)|^2\ll_\varepsilon
           \ell^{-1+\varepsilon}
             \sum_\chi |L(1/2,f_K\otimes\chi)|.                    \tag{3}
$$
For the period identity and its local factors see [Cai, Shu and Tian, §2.1, Theorems 1.8–1.10](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). If an individual toric functional vanishes its contribution is zero. To check uniformity, the varying local integral at $\ell$ is over the split diagonal torus with the Iwahori newvector attached to a horizontal edge. Its unit-normalized matrix coefficient at a translation by $n$ edges has absolute value $\ell^{-|n|}$. The Iwahori double coset has volume $\ell^{|n|}$ in Iwahori units and its characteristic function acts on the Steinberg Iwahori line by a scalar of absolute value one (affine simple reflections act by $-1$, length-zero elements by units). The integral is therefore bounded by $1+2/(\ell-1)$. The local $L$-normalizations are bounded. At the fixed old primes $2,3,5$ the torus is compact modulo center; normalized matrix coefficients are bounded by one and temperedness bounds the fixed local normalizations. Spherical factors elsewhere are one. Finally $L(1,\operatorname{Ad} f)^{-1}\ll_\varepsilon\ell^\varepsilon$, equivalently the standard newform first-coefficient norm estimate. This verifies the scale in (3), including arbitrary fixed old markings.

For each fixed $\chi$ one has
$$
      \sum_{\substack{f\ {\rm new}\\{\rm level}\ N_0\ell}}
               |L(1/2,f_K\otimes\chi)|^2\ll_\varepsilon\ell^{1+\varepsilon}.
                                                                    \tag{4}
$$
Here automorphic induction gives a fixed degree-two theta form $g_\chi$, allowing the isobaric sum of two characters. The Rankin conductor is $O(\ell^2)$ with fixed infinity type. For clarity the weight-two holomorphic spectral large sieve and its dual have unweighted newform bound
$$
        \sum_f\left|\sum_{n\le L}a_n\lambda_f(n)\right|^2
              \ll_\varepsilon(\ell L)^\varepsilon(\ell+L)
                                                \sum_{n\le L}|a_n|^2 . \tag{5}
$$
This follows for arbitrary integral level from [Kıral and Young, §3.4, (3.27)–(3.28)](https://ems.press/content/serial-article-files/32518); the fixed conductor factors and old multiplicities are harmless. Use the newform normalization $\lambda_f(1)=1$. In the approximate functional equation for (4) both sums have length $\ll_\varepsilon\ell^{1+\varepsilon}$. Away from the level and the fixed conductor the Rankin Dirichlet series is the product of a fixed degree-one factor at $2s$ and $\sum_n\lambda_f(n)\lambda_{g_\chi}(n)n^{-s}$. The square-divisor sum at the center costs $O(\log\ell)$, using absolute values. The normalized theta coefficients satisfy $|\lambda_{g_\chi}(n)|\le d(n)$, including the isobaric case. Thus on every dyadic block the squared coefficient norm is $\ll_\varepsilon\ell^\varepsilon$. The finitely many old Euler factors and the factor at $\ell$ can be separated into prime-power sums with absolute central weights bounded by fixed products of convergent geometric-divisor sums (and uniformly so at $\ell$); this allows form-dependent local eigenvalues there at no cost by Cauchy–Schwarz or Minkowski. The remaining smooth cutoff and its dual are uniform within finitely many choices of conductor and archimedean data; a unit root number in front of the dual sum does not affect its norm. Dyadic subdivision or partial summation and (5) prove (4). Equations (3) and (4) give (2) on the new spectrum.

Representations old at $\ell$ come from finitely many fixed forms. Their two degeneracy vectors, normalized in the counting norm, are $O(\ell^{-1/2})$ pointwise: they are the two endpoint pullbacks from the fixed spherical set divided by $\sqrt{\ell+1}$. Their normalized Gram off-diagonal has absolute value $|a_\ell(f)|/(\ell+1)\le2\sqrt\ell/(\ell+1)$. Orthonormalizing preserves the uniform bound. This completes (2).

## A mean square for an individual first shell

For any of the finitely many old tables $w$, including its absolute value, let $E_\ell(q)$ be the weighted count with one input flag and one output flag minus $B(w)/(\ell+1)$, with the unit-averaging convention of the preceding note. Its normalized spectral expansion at primes $q$ away from the level is
$$
                  E_\ell(q)/\sqrt q=\sum_f c_f\lambda_f(q).
$$
There is no one-dimensional term: the subtraction averages to zero on each old fiber and the new flag stabilizer has full unit determinant. The source and the part of the target supported on finitely many flags are bounded linear combinations of point evaluations or point masses at the CM points considered in (2). The product of the corresponding eigenvector coefficients therefore has squared sum $O_\varepsilon(\ell^{-1+\varepsilon})$ by Cauchy–Schwarz and (2). The subtracted inflated target is orthogonal to every representation new at $\ell$. On the bounded-dimensional old space its individual inner products are $O(\ell^{-1/2})$ after division by $\ell+1$, while a point evaluation there is $O(\ell^{-1/2})$. Grouping boundedly many copies of the same $f$ thus gives
$$
                            \sum_f |c_f|^2\ll_\varepsilon\ell^{-1+\varepsilon}.
$$
Apply the dual of (5) at length $2X$, with any restriction to split primes in $[X,2X]$ imposed after taking squares. The fixed oldforms also satisfy the required bound directly by Deligne at the primes in this interval. For $\ell<X$ this gives
$$
       \frac1{|\mathcal Q(X)|}\sum_{q\in\mathcal Q(X)}
                       |E_\ell(q)|\ll_\varepsilon
                            X^{1/2+\varepsilon}\ell^{-1/2}.         \tag{6}
$$
We used Cauchy–Schwarz and $|\mathcal Q(X)|\asymp X/\log X$. Any fixed dependence of the old table on a residue of $\pi$ is treated by summing over its finitely many possibilities before the restriction, with the same bound. Removed axes add $O(1)$ per shell, which can be kept separately.

## Recovery of the leading height budget

Fix $0<\eta<1/2$ and put $Y=X^{1-\eta}$. By (6) the mean sum of first-shell errors at split primes up to $Y$, weighted by $\log\ell$, is
$$
        O_\varepsilon\bigl(X^{1/2+\varepsilon}\sqrt Y\,\log X+Y\log X\bigr)
                                                        =o_\eta(X)
$$
on taking $\varepsilon<\eta/4$. The looser displayed logarithms also cover deletion of the exceptional lines. All higher valuation shells together have pointwise total signed cost $O(X)$: they only occur at $\ell\le\sqrt{10X}$, and the uniform $O(\sqrt X)$ difference per shell of the preceding note gives $O(\sqrt X\,\pi(\sqrt{10X})\log X)$. Thus the genuine height on the small split primes up to $Y$ has mean $O_\eta(X)$.

For the *gross* budget $\frac12\sum_z |w_q(z)|(\log N(A)+\log N(B))$, apply (6) to $|w|$ at the four entries in the first shell. Their main terms recover
$$
      2B_q\sum_{\substack{\ell\le Y\\\ell\ {\rm split}}}
                         \frac{\log\ell}{\ell+1}
                  =B_q\log Y+O(B_q).
$$
All first-shell errors here have mean $o_\eta(X)$. The gross bound itself is $B_q\log X+O(X)$ throughout the dyadic interval; an upper bound suffices. Restoring the height of the explicit calibration at the two old axes costs $O(\log X)$. Since $B_q\ll X$, the mean of $h(W_q)/(X\log X)$ has limsup $\ll\eta$, with an absolute implied constant independent of $\eta$. Letting $\eta$ decrease to zero proves (1). The assertion about a density-one set follows by the usual diagonal choice of thresholds in Markov's inequality on dyadic intervals.

The exterior prime ideals in these height estimates concern divisors of the lifts in $K$. To prove the original infinitude one still needs unbounded prime support for the multiplicative **orders** after reduction. In particular (1) does not rule out reduction to a root of unity in every avoidance progression.

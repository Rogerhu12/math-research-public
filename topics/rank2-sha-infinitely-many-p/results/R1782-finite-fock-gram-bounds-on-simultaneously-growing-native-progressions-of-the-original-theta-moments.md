# R1782 — Finite Fock Gram bounds on simultaneously growing native progressions of the original theta moments

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md)。以下保留全部证明正文。

# Finite Fock Gram bounds on simultaneously growing native progressions of the original theta moments

Retain the original degree-90 section $C$, positive coefficients $a_n=n!|[z^n]C|^2/(2\tau)^n$, period lattice $\Lambda$, and Gaussian means $I_R(u)$ of [the angular second-moment calculation](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md). Fix $s$ independent old split-prime norm-one rotations $\beta_i=\alpha_i/\bar\alpha_i$ as in [the mixed-order CM difference calculation](../notes/2026-12-10-the-full-finite-place-cokernel-and-the-fock-energy-of-fixed-mixed-order-cm-differences.md). Write $\gamma_k=\prod_i\beta_i^{k_i}$, $k\in\mathbf Z^s$. There are constants $c,c_1,c_2>0$ such that for all sufficiently large $L$, every
$
    6\mid B,\qquad B\le\exp(c\sqrt{\log L}),\qquad b\equiv0\bmod6
$
and all complex coefficients $v_k$ supported on $\|k\|_\infty\le c\sqrt{\log L}$, one has
$
 c_1\frac L B\sum_k|v_k|^2
 \ \le\
 \sum_{\substack{L/2<n\le L\\ n\equiv b\bmod B}}
          a_n\left|\sum_k v_k\gamma_k^n\right|^2
 \ \le\ c_2\frac L B\sum_k|v_k|^2.                                  \tag{1}
$
The centers, generators and section are fixed. The bounds are simultaneous for growing strides, residue classes and families of rotations. Taking $v_0=1$, all other coefficients zero, and applying the angular second-moment estimate gives at least $\gg L/(B^2\log(2L))$ nonzero original Taylor coefficients in each such progression.

## Separating non-CM rotations at the finite radius

Use the normalization of the preceding calculation in which
$
            I_R(u)=(1-x)\sum_{n\ge0}a_n x^n u^n,\qquad
                     x=2\tau R^2/(1+2\tau R^2).
$
We will use $x=e^{-j/L}$ for finitely many fixed positive integers $j$, so that $R\asymp_j\sqrt L$. Choose $H=\exp(3c\sqrt{\log L})$. In this paragraph $c$ can be decreased depending only on the fixed data, including the degree $d=90$. For $\zeta^B=1,\ \zeta\notin\mu_6$ and $\|k\|_\infty\le2c\sqrt{\log L}$ one has
$
                         |I_R(\zeta\gamma_k)|\ll H^{-1}.               \tag{2}
$

To verify this use in the magnetic translation proof the set of lattice translations of length at most $H$, of cardinality $J\asymp H^2$. The Gaussian centers and positive factors after Cauchy–Schwarz are the same as there, with $H\ll R$. For every nonzero difference $\Delta$ of these translations and any $\lambda\in\Lambda$ within distance one of $d\zeta\gamma_k\Delta$, we claim
$
 |d\zeta\gamma_k\Delta-\lambda|\ \gg\
    \exp[-C(1+\log H+\|k\|_\infty)\log(2B)].                          \tag{3}
$
For unequal lattice norms $N\lambda\ne d^2N\Delta$, the radial distance alone is $\gg(1+H)^{-1}$, by integrality after the fixed rescaling of $\Lambda$. For equal norms put $\rho=\lambda/(d\gamma_k\Delta)\in K$, of complex absolute value one and logarithmic height $O(1+\log H+\|k\|_\infty)$. If $\rho$ is torsion, it is in $\mu_6$; its distance to the distinct $B$-th root $\zeta$ is $\gg 1/B$. Otherwise choose the integer $l$ nearest to $B\arg\rho/(2\pi)$. The nonzero linear form $B\log\rho-2l\log(-1)$, using the principal arguments, has absolute value at most $\pi$. The complex linear-forms estimate of Baker and Wüstholz in degree at most two bounds its logarithm below by $-C(1+h(\rho))\log(2B)$. One may use the same estimate in one logarithm when $l=0$. Since $|e^{it}-1|\gg |t|$ for $|t|\le\pi$, this bounds $|\rho^B-1|$ from below. On the unit circle $|\rho^B-1|\le B|\rho-\zeta|$, giving (3). The theorem used here is stated explicitly in G. Wüstholz, *One Century of Logarithmic Forms*, §5, pp. 5–6, including the modified heights and the dependence on the field degree. [Author's account](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf) · [Original theorem](https://doi.org/10.1515/crll.1993.442.19)

After decreasing $c$, the lower bound in (3) exceeds $L^{-1/8}$ for large $L$. Thus all non-diagonal Gaussian frequency sums in the magnetic argument are exponentially small in a positive power of $L$, uniformly over the indicated set. For frequencies at distance greater than one this follows just by summing the Gaussian on a translate of the fixed lattice. The diagonal contribution to $|I_R|^2$ is $O(1/J)$, proving (2).

For $\zeta\in\mu_6$ one has $I_R(\zeta\gamma_k)=I_R(\gamma_k)$. Its limiting value $t_k$ is the covariance of the actual CM rotations, whose spectral density is the positive continuous product of Poisson kernels in the mixed-order difference calculation. The product $g(\gamma_k z)\overline{g(z)}$, with $g=C\exp(-\tau|z|^2)$, is periodic on a sublattice of diameter $O(\exp(C\|k\|_\infty))$ and is uniformly bounded. Thus Gaussian averaging differs from $t_k$ by $O(\exp(C\|k\|_\infty)/R)$ uniformly in the stated range. For example this follows by translating the Gaussian within a fundamental parallelogram and bounding the integral of the absolute gradient. In particular there are fixed positive constants $a,A$ with
$
      a\sum|v_k|^2\le\sum_{k,k'}v_k\bar v_{k'}t_{k-k'}
                                     \le A\sum|v_k|^2.                 \tag{4}
$

## Keeping the original finite window and a single algebraic minor

Apply the roots of unity filter to (2) and the six CM values. For each of the finitely many $j$ and all $\|k\|_\infty\le2c\sqrt{\log L}$, this gives
$
 \frac B L\sum_{n\equiv b\bmod B} a_n e^{-jn/L}\gamma_k^n
                      =\frac6j\,t_k+O(e^{-c'\sqrt{\log L}})           \tag{5}
$
for a fixed $c'>0$, since $B/H\le e^{-2c\sqrt{\log L}}$. The error multiplied by the number of rotation indices remains $o(1)$.

To extract the original dyadic interval, use a fixed polynomial $P(y)$ with zero constant term which is at most the indicator of $e^{-1}\le y<e^{-1/2}$ on $[0,1]$, and $\int_0^1 P(y)\,dy/y>0$. For an explicit construction use a positive small multiple of
$
              y(y-e^{-1})(e^{-1/2}-y)\,[y(1-y)]^{2l}.
$
It is positive only inside the stated interval. For a fixed sufficiently large integer $l$, its integral against $dy/y$ is positive, since $y(1-y)$ has its unique strict maximum at $1/2$, where the other two factors after removing $y$ are positive. Scaling makes the polynomial at most one there. The fixed polynomial $e y$ majorizes the indicator. Nonnegativity of $a_n|\sum v_k\gamma_k^n|^2$, linearity of (5), and (4) now prove (1). The two endpoint choices in the dyadic interval agree with the minorant and majorant, including when $L$ is an integer.

In particular take $b=0$. The matrix with rows the $n$ in (1) and columns the rotation indices, with entries $c_n\gamma_k^n$, has full column rank over $K$. If $t$ columns are retained and $a_n$ are used as the row weights in the matrix with entries $\gamma_k^n$, its Gram determinant is at least $(c_1 L/B)^t$. Cauchy–Binet therefore selects a nonzero minor supported on $t$ distinct nonzero original coefficients, all with indices divisible by $B$. This applies simultaneously to any specified split or inert study primes for which $p-\chi_K(p)\mid B$, with $\chi_K$ the quadratic character of $K$.

There is a forced arithmetic factor in every such minor. With selected row indices $n_j=B r_j$, its algebraic determinant is
$
      \bigl(\prod_j c_{n_j}\bigr)
       \prod_{k<k'}(\gamma_{k'}^B-\gamma_k^B)\,
                                 S(\{\gamma_k^B\}),
$
up to permutation sign, where $S$ is the integer Schur polynomial for the strictly increasing exponents $r_j$. This follows by division of the alternant by the usual Vandermonde. Thus the column differences already contribute at every study prime dividing this simultaneous native stride, independently of its tangent. Formula (1) establishes complex nondegeneracy of original rows at an effective common window. It does not turn the forced Vandermonde into extra divisibility from a vanishing tangent or give an upper bound for the exterior prime divisors of the residual Schur factor.

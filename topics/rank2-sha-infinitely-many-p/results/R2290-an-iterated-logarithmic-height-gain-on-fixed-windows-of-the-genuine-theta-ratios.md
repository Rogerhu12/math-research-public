# R2290 — An iterated-logarithmic height gain on fixed windows of the genuine theta ratios

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-iterated-logarithmic-height-gain-on-fixed-windows-of-the-genuine-theta-ratios.md)。以下保留全部证明正文。

# An iterated-logarithmic height gain on fixed windows of the genuine theta ratios

Use the original ratios $q_n=c_n/v_n$ of $s_{225}$ and $a_{5625}/a_{5625}(0)$. Fix the step $H$ and one external retained inert prime $\ell$ as in the [adjacent denominator theorem](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md). In particular $H$ kills the inert tame order and is divisible by six and a fixed ordinary principal reference order. Put
$$
       R_n=q_{H(n+1)}/q_{Hn},\qquad D_n=\operatorname{den}(R_n),
               \qquad B_n=|\operatorname{num}(R_n)| .
$$
Write $\log^* X$ for the number of applications of the natural logarithm needed to bring $X$ to at most one, and $G(X)=2^{\log^*X/8}$. The fixed full-moment denominators and the Gaussian bound for the two physical theta sections give
$$
        h(q_{Hn})\ll_H n\log(2n).
 \tag{1}
$$
Here $h$ is the absolute logarithmic rational height. The same upper bound applies to the logarithms of absolute values of each individual full moment after clearing its fixed Hurwitz denominator. Both fixed numerator and reference moments are nonzero at these weights.

**Theorem.** For each $0<\epsilon<1$ there is $c_\epsilon>0$ such that at all sufficiently large $X$
$$
 \#\{1\le n\le X:h(R_n)<c_\epsilon G(X)\log X\}
                                   \ll_{H,\ell,\epsilon} X^\epsilon . \tag{2}
$$
Thus the same lower bound on projective height applies, with the same exceptions, to every fixed consecutive window of original ratios containing these two coordinates. For each fixed $0<\eta<1$,
$$
 \sum_{\eta X\le n\le X}\log D_n\gg_{\eta,H,\ell}X\log X\,G(X),
 \qquad
 \sum_{\eta X\le n\le X}\log B_n\gg_{\eta,H,\ell}X\log X\,G(X).       \tag{3}
$$
Both bounds persist after discarding the prime factors from any one fixed finite set of retained primes. The size of the threshold for (2) is not tabulated. The gain in (2)–(3) is prescribed as a function of $X$, improving the previous statement for every separate fixed multiple of $\log X$.

## A finite arithmetic witness of bounded tower depth

Fix an integer $D\ge2$ and $J=(D+1)^2$. We construct $J$ positive integer arguments $n_u\le M_D$ where the $J$ rational functions of the sampled data
$$
                      n^i R_n^j,\qquad 0\le i,j\le D
$$
have a nonzero evaluation determinant, with
$$
          \log^* M_D\le 2\lceil\log_2(D+1)\rceil+O_H(\log^*(2D)+1). \tag{4}
$$
Only the actual Gaussian bound and ordinary connected unit-moment formula are used to control the sizes of the witness arguments.

Choose split prime generators $\pi$ on the fixed old separating ray of the [ordinary Euler calculation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). For $q=\pi\bar\pi$, $\lambda_\pi=\bar\pi/\pi$, at the place above $\bar\pi$ we have $v_q(\lambda_\pi)=1$. The two old eigenvalues $A_1\ne A_2$ are fixed roots of unity. Write
$$
 m_\pi(v)=\frac{1-A_2v/\pi}{1-A_1v/\pi},\qquad
 Y_\pi(n)=\frac{m_\pi(\lambda_\pi^{H n})}
                 {m_\pi(\lambda_\pi^{H(n+1)})}.
$$
Thus $R_nY_\pi(n)$ is the ratio with both connected Euler factors removed. All the $Y_\pi(n)$ belong to one fixed number field $E$ and are finite and nonzero for $n\ge1$. Exclude the fixed primes of the section data and of $A_1-A_2$. For $Q\le q\le2Q$,
$$
        v_q(Y_\pi(n)-1)=Hn,\qquad h(Y_\pi(n))\ll_H(n+1)\log(2Q).   \tag{5}
$$
Indeed the first nontrivial term comes from the exponent $Hn$, while the second factor starts at the larger weight. The absolute height bound follows directly from the four algebraic factors, with $h(\pi),h(\lambda_\pi)\ll\log(2Q)$. Use at most one such generator for each rational $q$.

For any fixed $n\ge1$ and any possible value $y$, at most $O_H(1)$ distinct rational primes of this dyadic interval have $Y_\pi(n)=y$. In fact $y\ne1$, and each such place contributes at least $Hn\log Q/[E:\mathbf Q]$ to the height of $1/(y-1)$. Equation (5) bounds that height from above by $O_H((n+1)\log(2Q))$.

Set $b=\lceil\log_2(D+1)\rceil$. Choose $b$ distinct auxiliary norms in a single dyadic interval of size $Q\ll_H(D+2)^5$ such that, for each anchor $1\le n\le D+1$, the $2^b$ subset products of their $Y_\pi(n)$ are all distinct. At the next choice it suffices to avoid the quotients of the existing subset products at each anchor. At stage $j$ this forbids $O_H((D+1)4^{j-1})$ norms by (5). The prime ideal theorem in the fixed old ray gives $\gg_H Q/\log Q$ distinct rational prime norms on this range for large $Q$. This accommodates all stages, adjusting a fixed constant for small $D$.

At each of the $D+1$ different $n$, evaluate at the algebraic values
$$
                         R_n\prod_{\pi\in I}Y_\pi(n).
$$
There are at least $D+1$ distinct values at each anchor. A polynomial of bidegrees at most $(D,D)$ vanishing at them is identically zero, first in the second variable at each anchor and then in the first. Select $J$ rows giving an invertible algebraic evaluation matrix. The remaining task in (4) is to remove the auxiliary factors with quantitative control.

## Returning one complete batch of rows to positive weights

At an intermediate stage each row has the form $(n,W)$ with $n\le M$ and $W=R_n\prod_{\pi'\in I}Y_{\pi'}(n)$. Suppose the current evaluation determinant is nonzero. Fix one remaining $\pi$, and modify only the rows with $\pi\in I$. They can all at once be replaced by
$$
             \left(n',R_{n'}\prod_{\pi'\in I\setminus\{\pi\}}
                                                Y_{\pi'}(n')\right)
$$
while keeping the determinant nonzero and taking
$$
                 n'\le\exp((C_H(D+2)(M+2))^{C_H}).                  \tag{6}
$$
We detail the estimates because the number of passes, rather than the number of individual rows, gives the tower depth.

By (1), (5), and the determinant height inequality, the absolute heights of the entries, determinant and all cofactors are bounded by a fixed polynomial in $D+2,M+2$; $b=O(\log(2D))$ and $\log Q=O_H(\log(2D))$. The entries are in $E$. In particular their finite valuations and the valuation of the nonzero determinant are bounded in the required direction by another such polynomial, using the fixed field degree. It suffices to approximate all changed monomial entries at the place over $\bar\pi$ to more than a polynomial number of $q$-adic digits. The elementary determinant expansion gives this assertion even if some old entries have negative valuation.

Take $n'$ congruent to $n$ modulo $(q-1)q^w$ and large in the usual positive integers. For each $\pi'\ne\pi$, $\lambda_{\pi'}$ is a $q$-adic unit in the split completion, so its powers at $Hn',H(n'+1)$ agree with the corresponding old powers to at least $w$ digits. The losses on forming the fixed rational expressions $Y_{\pi'}$ are polynomially bounded by the heights of their individual nonzero old factors, each $O_H((M+1)\log(2Q))$. Multiplication of the at most $b$ factors costs at most a further polynomial number of digits.

At the current $\pi$ use the two actual unit moments for each of $Hn,H(n+1)$. On a frozen tame class such a moment changes by $O(q^w)$ on this progression: the bounded integral measure on the units is evaluated at two powers whose difference is divisible by $(q-1)q^w$. The integral formal-group period in the full-moment comparison is a unit and cancels in each ratio. Fixed old denominators have been excluded. The valuation of each of the four nonzero unit moments at the old index is bounded by a polynomial in $M+2,D+2$: at that integer the value is the full Hurwitz moment times a unit period power and an Euler unit, and its valuation is bounded by (1)'s individual integer estimate. Thus forming the two quotients has polynomially bounded loss. At the new positive weight the reinstated Euler factors differ from one by $O(q^{Hn'})$. We have therefore approximated $R_nY_\pi(n)$ by $R_{n'}$ to the required precision once $w$ and $n'$ exceed fixed polynomials in the old bounds. Take for example $n'=n+(q-1)q^w$ with sufficiently large polynomial $w$. This gives (6), simultaneously for the indicated rows. Every weight still belongs to the fixed nonvanishing $H$ progression.

Beginning with $M=D+1$ and doing this in $b$ passes gives (4). Explicitly, after putting a fixed polynomial in $D+2$ into the initial bound, each subsequent map in (6) is at most $M\mapsto\exp(\exp(M))$, after increasing that initial bound by a fixed constant. The final rows have no auxiliary factors.

## Overconvergence at the fixed external place

Write $f(z)=F_\ell(\exp(z\log u_\ell)-1)$, $g_0(z)=f(Hz)$, $g_1(z)=f(H(z+1))$. At every positive integer $n$ their values are exactly $q_{Hn}$ and $q_{H(n+1)}$, because the study prime is inert. Fix $1<R<\ell^{1-1/(\ell-1)}$ in an admissible value group. The two series have Gauss norms at most one on the disk of radius $R$: the exponentials converge and their differences from one have norm strictly below one there, and $F_\ell$ has integral coefficients.

Remove the common monic polynomial of their common zeros on the closed unit disk, counted with their minimum multiplicity; call it $Q_0$. Its existence follows by preparation of the two nonzero restricted analytic functions. Its roots are integral. The quotients $g_0',g_1'$ extend to the $R$-disk, since division by each of these linear factors preserves analytic extension there. Their Gauss norms on that larger disk are at most one by multiplicativity and monicity. They have no common zero on $\mathbf Z_\ell$, so by compactness $\min(v_\ell g_0'(x),v_\ell g_1'(x))$ is bounded above there by a fixed constant $c_\ell$. Primes on the $g_i'$ here indicate divided functions, not differentiation.

Use the $J$ series $z^i(g_0')^{D-j}(g_1')^j$. Their coefficients from degree $t$ have absolute values at most $R^{D-t}$, and the series are integral on the closed unit disk. Before removing $Q_0$, their evaluation determinant at the witness (4) is a nonzero rational number; (1) bounds its height by a fixed polynomial in $D+2,M_D+2$. Division by the common polynomial multiplies the determinant by $\prod_u Q_0(n_u)^{-D}$; all $Q_0(n_u)$ are nonzero and integral, so its valuation can only decrease. Let $V_D$ be a positive polynomial bound in $D+2,M_D+2$ for this valuation. For any linear combination with largest coefficient of absolute value one, the integral evaluation matrix and its adjugate show that some witness value has absolute value at least $\ell^{-V_D}$. By the coefficient bound and Strassmann's theorem the combination has at most
$$
                   Z_D=D+1+\lceil V_D\log\ell/\log R\rceil
$$
zeros in $\mathbf Z_\ell$. In particular $\log^* Z_D$ obeys (4) with a change in its $O_H(\log^*(2D)+1)$ term; fixed dependence on $\ell$ is allowed.

## Growing the degree in the global height count

Take $D=\lfloor G(X)\rfloor$ for sufficiently large $X$. Formula (4) implies $Z_D\le\log X$ eventually, since $2\log_2(D+1)\le(\log^* X)/4+O(1)$ and the remaining iterated logarithms are $o(\log^* X)$. Partition the integers up to $X$ by their residues modulo $\ell^a$ with $a=\lfloor(\epsilon/2)\log_\ell X\rfloor$. For $J$ points of one class the analytic monomial determinant has valuation at least $a\binom J2$ by expansion in powers of the differences from any one of the points. All Taylor coefficients after this translation are integral, and the contributing exponents must be pairwise distinct.

At a positive integer $n$, use the signed reduced numerator $b_n$ and positive denominator $d_n$ of $R_n$. The integral row of monomials $n^i d_n^{D-j}b_n^j$ differs from its analytic row by a scalar of valuation at least $-Dc_\ell$, since $(b_n,d_n)$ is primitive and $(g_1'(n),g_0'(n))$ is a projective representative with minimum valuation at most $c_\ell$. Thus the integral determinant has valuation at least $a\binom J2-DJc_\ell$. For points of height at most $(\epsilon D/16)\log X$ its absolute logarithm, if nonzero, is at most
$$
                   \log(J!)+JD(1+\epsilon D/16)\log X .
$$
The valuation lower bound times $\log\ell$ exceeds this for large $X$. It follows that all such points in the class lie on a nonzero linear combination of the displayed analytic monomials, unless there were already fewer than $J$ of them. Each class therefore contains at most $\max(J,Z_D)$ points of the indicated height. Summation gives (2). The exact telescoping of $\sum\log|R_n|$ at the two endpoints costs $O_H(X\log X)$ by (1). Applying the separate numerator and denominator inequalities from the adjacent denominator theorem gives (3).

Finally, at any fixed retained prime $p$, the contribution of its powers to either sum in (3) is $O_{p,H}(X\log X)$. On the finitely many occurring tame classes the ratio is meromorphic in the $p$-adic weight parameter, up to Euler factors of valuation zero in the ordinary case. In the inert case use the restricted Taylor quotients of the [carry-free table](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md). Both numerator and denominator of every occurring branch are nonzero analytic functions since the actual integer samples are nonzero. Preparation on finitely many residue disks bounds the valuation by a fixed constant plus the sum of distances to its finitely many zeros or poles, with multiplicities. For each root, among integers $n\le X$ the total of the distances truncated at $\lceil\log_p X\rceil$ is $O_p(X+\log X)$ by counting classes modulo $p^j$. Only a bounded number of integers can exceed that truncation, and each exceptional integer contributes at most $O_H(X\log X)$ by its actual rational height in (1). This proves the assertion for any fixed finite set. The estimate does not give a uniform cost for sets of primes growing with $X$.

The proof uses the physical theta height upper bound as input to quantify one fixed outer disk. It gives lower bounds on global projective height and true numerator and denominator growth. It does not supply the strict upper bound for the moving target-prime contribution in the [saturated gcd test](../notes/2026-12-12-saturated-adjacent-denominators-strong-exterior-congruences-and-an-optimal-depth-filter-on-original-weights.md) needed for infinitude of finite usual primary groups.

# R2451 — An integral CM Fourier reader of controlled canonical height and at most two global divisions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-integral-cm-fourier-reader-of-controlled-canonical-height-and-at-most-two-global-divisions.md)。以下保留全部证明正文。

# An integral CM Fourier reader of controlled canonical height and at most two global divisions

Fix $K=\mathbf Q(\sqrt{-3})$, its integers $\mathcal O_K=\mathbf Z[\omega]$ with $\omega^2+\omega+1=0$, and $E_1:y^2=x^3+1$. Consider the fixed [CM quotient of the marked modular Jacobian](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md) with its maps $f_i:X\to E_1$, $1\le i\le d$, normalized by $f_i(P_0)=0$. In a fixed old field $F\supset K$ the differential for the original curve $E:y^2=x^3+225$ is $\omega_C=\sum_i d_i f_i^*\omega_E$ with fixed $d_i\in F$. Take large ordinary primes $r$ on the strong split ray, split completely in $F$, and use the original ordinary embedding. Write $r=\alpha\bar\alpha$ with $\alpha$ generating the connected prime of $K$. The primitive conductor-$r$ points $P_a=P_{\zeta_r^a}$, $a\in\mathbf F_r^\times$, form the marked orbit over $F$. Put $e=r-1$, $\varpi=\zeta_r-1$ and $v_\varpi(r)=e$. The group $\Delta=(\mathbf Z/r)^\times$ acts by $\sigma_bP_a=P_{ba}$. In particular its orbit field $F_1$ is abelian over $F$, by the [ordinary CM character ratio](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md).

We construct a single point $Q_r\in E_1^d(F_1)$ whose global product canonical height satisfies
$$
                    \widehat h(Q_r)\ll r^2(\log r)^3.                 \tag{1}
$$
The constant is independent of $r$. For the original ordinary quaternionic Weierstrass degree $\lambda_r$ and the same fixed row $d=(d_i)$,
$$
 \begin{array}{ll}
 v_\varpi\bigl(\sum_i d_i\log_{\omega_E}Q_{r,i}\bigr)=e+1
                                                     &\text{if }\lambda_r=2,\\
 v_\varpi\bigl(\sum_i d_i\log_{\omega_E}Q_{r,i}\bigr)\ge e+7
                                                     &\text{if }\lambda_r>2 .
 \end{array}                                                         \tag{2}
$$
These alternatives apply to all $\Delta$-conjugates of $Q_r$. At every sufficiently large prime on this ray where the exact exponent-one tame Abel sum is nonzero, $Q_r$ has infinite order and
$$
                          Q_r\notin[\alpha^3]E_1^d(F^{\rm ab}).       \tag{3}
$$
More generally, if $Q_r\in[\beta]E_1^d(F^{\rm ab})$, then $|N_{K/\mathbf Q}\beta|\ll r^2(\log r)^3$. The nonvanishing required for (3) holds on this ray outside at most $O(\log\log x)$ split rational primes in $[x,2x]$ by [the shifted Abel theorem](../notes/2026-12-11-small-cm-derivatives-and-near-uniform-nonvanishing-of-the-original-shifted-abel-quotient.md). This nonvanishing concerns the value at a shifted weight. The two inequalities in (2) concern its original first digit.

## The integral weights and their character sums

Write $\bar\alpha=u+v\omega$ with $u,v\in\mathbf Z$. Both $u$ and $v$ are nonzero modulo $r$: otherwise the vanishing of the norm of $\bar\alpha$ modulo $r$ forces both to vanish, contrary to its norm $r$. For $a\in\mathbf F_r^\times$, take any rational integer representative $b$ of $a^{-1}$ and set
$$
 S(x)=\{x\}-\tfrac12,\qquad
 c_a=2\alpha\left(S(ub/r)+\omega S(vb/r)\right).
$$
These weights satisfy
$$
        c_a\in\mathcal O_K,\qquad c_a\equiv 2a^{-1}\pmod\alpha,
             \qquad |c_a|\le2\sqrt r,\qquad c_{-a}=-c_a.             \tag{4}
$$
Indeed the two unreduced linear terms sum to $2\alpha\bar\alpha b/r=2b$ and the remainder belongs to $\alpha\mathcal O_K$. Oddness uses $r\nmid ub,vb$. The fixed factor $2$ avoids half-integral lattice points.

For every complex character $\chi$ of $\Delta$ we have
$$
                  \left|\sum_a c_a\chi(a)\right|\ll r\log r .       \tag{5}
$$
The trivial character gives zero. For the others it suffices to control $\sum_{y\ne0} S(my/r)\chi^{-1}(y)$ for $m=u,v$. Complete the discrete function on $\mathbf F_r$ by giving it value zero at zero. With Fourier coefficients normalized by $1/r$, the mean is zero. For $1\le h<r$ the other Fourier coefficients in the case $m=1$ have magnitude $O(1/\min(h,r-h))$. Indeed differentiating the geometric polynomial at a nontrivial $r$th root gives the finite sum of $y\exp(-2\pi i h y/r)$, and removing the constant half on the nonzero residues adds at most $1/(2r)$. Changing $m$ permutes the frequencies. The sum of their absolute values is $O(\log r)$. Each nonzero additive frequency paired with a nontrivial multiplicative character has magnitude $\sqrt r$ by Gauss orthogonality. Multiplication by $2\alpha$ proves (5). The same estimate holds for the conjugate weights.

## One global point and its two readings

Set $U=(f_1(P_1),\ldots,f_d(P_1))$ and use actual CM endomorphisms to define
$$
                    Q_r=\sum_{a\in\Delta}[c_a]\sigma_a U .
$$
Write $J_a=\langle\log_J[P_a-P_0],\omega_C\rangle$. The single coordinate in (2) is exactly $\sum_a c_aJ_a$, since CM acts on invariant differentials through the fixed embedding. The [shifted ordinary Abel calculation, (7)–(9)](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md) gives $v_\varpi J_a=7$ at every primitive label. Its exact inverse Teichmüller weighted sum has valuation $e+1$ if the original unary derivative is a unit, and at least $2e+1$ otherwise. Its sign depends only on whether $a$ or $-a$ is used. That derivative is a unit precisely for $\lambda_r=2$ by the [paired native interpolation](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md). Replacing twice the exact weights by (4) changes the reading by an element of valuation at least $e+7$. This proves (2), including its assertion for conjugate points by permuting the labels and noting that the exact character sum changes by a unit.

For the height, take the real span modulo torsion of the $\Delta$-orbit of $U$ and its $\omega$ multiples in $E_1^d(F_1)$, with the product Néron–Tate inner product. This is a finite-dimensional Euclidean space. The operators $\sigma_a$ are commuting isometries preserving CM. On complexifying, they diagonalize simultaneously with $[\omega]$, which is an isometry of order three and satisfies its CM quadratic polynomial. The eigenvalues of $\sum[c_a]\sigma_a$ are among $\sum_a c_a\chi(a)$ and $\sum_a\bar c_a\chi(a)$. Therefore (5) bounds its operator norm by $O(r\log r)$. The [individual marked-point height estimate, (3)–(5)](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md) gives $\widehat h(U)\ll\log r$. Squaring the operator-norm estimate proves (1).

Finally, extend the CM coefficients in the span of the points to $\overline{\mathbf Q}$ and let $\eta$ be the tame character whose image is the positive Teichmüller character under the chosen embedding. The operator on its eigenspace for $\Delta$ is the algebraic scalar $\sum_a c_a\eta(a)$, with reduction $2e\ne0$ at the chosen prime. If the exact inverse-Teichmüller Abel sum is nonzero, some coordinate of the $\eta$-projection of $U$ is nonzero in this algebraic point space modulo torsion, since applying the original row of logarithms gives that sum up to a fixed nonzero factor. Thus $Q_r$ has a nontorsion coordinate. By [Baker–Silverman, Theorem 0.1](https://arxiv.org/abs/math/0312393) every nontorsion point of $E_1(F^{\rm ab})$ has canonical height bounded below by one fixed positive constant. If $Q_r=[\beta]R$ in $E_1^d(F^{\rm ab})$, the product canonical height of $R$ has that same lower bound, and multiplication by $\beta$ multiplies it by $|N\beta|$. This proves the norm bound and (3) since $N(\alpha^3)=r^3$.

Thus the true signed period admits a globally integral representative with a uniform bound on its global CM division depth on the indicated set. A large valuation of the one linear functional in (2) does not supply a global third division of $Q_r$. Showing that the first alternative in (2) occurs infinitely often remains open.
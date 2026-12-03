# R35 — No deep common direction in the two original consecutive squares

**Status: proved intermediate result.** This is a bound on the concatenation of the two true source matrices. It gives no upper bound on the separate determinants and no infinite set of primes of usual primary finiteness.

Use [R34, the paired-digit result](R34-paired-digits-and-actual-nonunit-lifts-on-all-even-boxes.md) with $N=p^h$ for any even $h\ge2$, and the exact original critical matrices $C_d$ of R27 on $0,\ldots,N-1$ in both indices. At every sufficiently large inert $p$ the actual horizontally concatenated matrix $[C_{137}\ C_{219}]$ has full row rank and all its Smith exponents (with $v_p(p)=1$) are at most
$$
                         h+\lambda+2/(p+1),\qquad\lambda=p/(p^2-1).    \tag{1}
$$
There are no extra target multipliers, columns, or exceptional directions for these two complete consecutive squares. In particular for any fixed $p$ the entire normalized joint cokernel length is $O_p(N\log N)$ on this subsequence. The proof retains the actual two quadratics and both one-carry rules of the original matrix.

Indeed the paired normalization $M'_d=(\xi (t')^2)^{-1}(D')^{-1}C_d(D')^{-1}$ and the common invertible source change in the paired-digit proof give two maps $Q'_d$ linear over its finite local coefficient ring $R$ of length $N/p^2$. Its target is free of rank $p^2$. After passing to the residue fiber the actual two maps act on $T=\kappa[x,y]/(x^p,y^p)$ by $Q'_d=Q_d+J_d$, with ordinary multiplication by the genuine quadratic $Q_d$, and $J_d$ of degree $1-p$ given by formula (5) of that proof. Thus it suffices by Nakayama to prove the two *fiber* maps jointly surjective.

The two original quadratic tangent polynomials are relatively prime over $\kappa$ by [R7](R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md). Therefore their products with the two-dimensional space of homogeneous linears span every cubic. In particular choose homogeneous linears $A_{137},A_{219}$ over the residue field satisfying
$$
                       \sum_d Q_d A_d=x^3 .
$$
This uses only the invertible quadratic resultant, and faithful residue extension does not affect ranks. For $a,t\in\{0,1\}$ form the actual two inputs
$$
                   v_d=x^{p+a-3}y^{t+1} A_d \in T .
$$
They are supported on horizontal digits $p-3,\ldots,p-1$ and on low $y$-degrees at most three, so no term is lost in creating the inputs. Their total ordinary-product image is $x^{p+a}y^{t+1}=0$ in $T$. No vertical carry in $Q'_dv_d$ is possible since the quadratic adds at most two to the $y$-digit. The horizontal one-carry from the actual paired rule is minus the $y$-derivative of the polynomial in the overflowed terms after division by $x^p$. The sum of these overflowed polynomials is *exactly* $x^a y^{t+1}$ by the displayed homogeneous identity in the ordinary polynomial ring. Hence
$$
                      \sum_d Q'_d v_d=-(t+1)x^a y^t                 \tag{2}
$$
in the full fiber target. This is the homogeneous specialization of the actual R10 two-source kernel construction, with the paired normalization and its computed sign.

Consequently $1,x,y,xy$ are in the joint image. The two original quadratics $Q_d=Q'_d(1)$, together with $xy$, span all of degree two by R7. Proceed by ascending total degree. For any monomial $m$ of degree $j\ge3$ its class in $T$ has a presentation $\sum Q_d P_d=m$ with $P_d$ homogeneous of degree $j-2$, since all cubics already belonged to the ordinary quadratic ideal. Then $\sum Q'_d P_d-m$ has degree $j-(p+1)$, and so belongs to the joint image by the previous degrees (or is zero). This proves the required surjectivity through every degree of $T$.

The two reduced full-box maps thus generate the full $R$-free target; in particular they have joint residual rank $N$ over $\kappa$. Lifting a unit minor gives an integral right inverse for $[M'_{137}\ M'_{219}]$. Restoring the common row $D'$, the two identical source $D'$ factors, and $\xi(t')^2$ costs at most $h+\lambda+2/(p+1)$, since $\max v(D'_{kk})=h/2$. This proves (1).

For arbitrary $N$ one can retain $N$ original rows and extend the source columns of both kernels to the least even power $p^h\ge N$, obtaining the same bound by projection. For the concatenation of the two positive-row R4 squares, each with its own first-independent column list and with no enlargement, replacing/deleting the $O_d(\sqrt N+1)$ different row/column indices on even-power boxes loses at most that many ranks at the threshold in (1). The remaining directions for those modified boxes, and those of each separate determinant, are not bounded in length by this argument. Two different individual high-length directions are compatible with the full consecutive joint surjectivity proved here.


The same bound (1) remains true for the concrete two complementary arrays formed by deleting their entire genuine matching parts $P_0H_d$. Indeed for matching primitive coefficients of total degree $<M$ write $(i,j)=(pa+b,a+pb)$ with $r=a+b<p-1$ as in [R33](R33-the-full-original-tame-projection-and-nine-primitive-coefficients.md). Then $w'(i)+w'(j)=(i+j)/M=r/(p-1)$, exactly the corresponding midpoint sum. R33 therefore gives uniform weighted valuation at least two on these primitive coefficients; the constant is zero. At total degree $n\ge M$, its bound at $\rho=1/(3(p-1))$ gives $n(1/(p+1)-\rho)>2$ in the paired weight. The actual exponential is bounded of weighted valuation at least zero in these coordinates, so the entire matching contribution divided by $\xi(t')^2$ on the $W'$ normalization still vanishes on reduction ($2-2/(p+1)>0$). The two full joint residual matrices and their right inverses are thus unchanged at the step used in (1). In particular the upper bound on full joint length requires no nonzero entry from the usual-arithmetic matching branch.

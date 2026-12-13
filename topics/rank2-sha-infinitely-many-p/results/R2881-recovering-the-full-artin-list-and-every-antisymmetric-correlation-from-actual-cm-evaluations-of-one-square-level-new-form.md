# R2881 — Recovering the full Artin list and every antisymmetric correlation from actual CM evaluations of one square-level new form

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-recovering-the-full-artin-list-and-every-antisymmetric-correlation-from-actual-cm-evaluations-of-one-square-level-new-form.md)。以下保留全部证明正文。

# Recovering the full Artin list and every antisymmetric correlation from actual CM evaluations of one square-level new form

Fix $2/3<\theta<0.6759$ and take the [retained short conductors](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md) with $q\asymp_\theta X$, $p=P^+(q-1)>X^\theta$. Use the original old data and the single weight-two form $F$ of [the nonzero cusp coefficient](../notes/2026-12-13-a-uniform-nonzero-cusp-coefficient-of-the-actual-square-level-new-form-for-the-first-angular-logarithm.md), new at $q^2$. Use the normalization with prefactor $1/q$, omitting any common fixed clearing. Work modulo a place over $p$ and put $\ell:\mathbf F_q^\times\to\mathbf F_p$ for the angular index at $q$. Fix a primitive cube root $\zeta$ in $\mathbf F_q$.

At the **same** marked old CM source, vary only the ordered pair of projective $q$ axes. Denote the evaluation by $F_{a,b}$ for distinct axes $a,b\in\mathbf P^1(\mathbf F_q)$, using the ratio coordinate $(x-a)/(x-b)$ for finite axes and $x$ for $(0,\infty)$. Scaling that coordinate does not matter. These are actual CM evaluations of the one form on full level, using changes of basis of determinant one if desired. In particular $F_{0,\infty}=3W$ is the original complete first-angle reading with its old normalization.

**Theorem.** Outside $O_\theta(X^{3(1-\theta)}/\log X)$ additional exceptions, evaluations with **both** axes finite and nonzero determine, by explicit linear operations,

* every entry $b_i$ of the full old Artin list on $D_q=\mathbf F_q^\times/\mu_3$, and
* every difference $T^q_j-T^q_{-j}$ of the complete undepleted Artin–Eisenstein correlation.

For the second assertion only the orbit sums
$$
                       H(t)=\sum_{a\ne0} F_{a,ta},\qquad
                       t\in\mathbf F_q^\times\setminus\{1\}
$$
are needed. In particular some actual evaluation away from the original axes is a unit at every remaining pair and either study place. No new comparison conductor and no change of the two old sections is needed. The estimate leaves $\gg_\theta X/\log X$ first conductors.

## A three-term exclusion at the order in question

Let $m=(q-1)/p$. For a positive integer $m$ consider the product of all **nonzero** complex numbers
$$
                           1+\xi+\eta,\qquad \xi^m=\eta^m=1 .
$$
It is a nonzero rational integer by Galois invariance and integrality and has absolute value at most $3^{m^2}$. For $q\equiv1\bmod m$ all $m$th roots are obtained in reduction at any place over $q$ with no collisions. A solution to $1+\xi+\eta=0$ in the order-$m$ subgroup that is not a reduction of a complex solution therefore forces $q$ to divide that integer. The complex solutions are just the two orderings of the two primitive cube roots, by absolute values. Summing the logarithmic bound for $m\ll_\theta X^{1-\theta}$ gives the stated exception count. This only needs $\theta>2/3$.

For any remaining $q$ and $a,b\ne0$ in different $\mu_3$ orbits the three values
$$
                            \ell(\zeta^j a-b)\qquad (j=0,1,2)               \tag{1}
$$
cannot all coincide. Otherwise $u=(\zeta a-b)/(a-b)$ and $v=(\zeta^2 a-b)/(a-b)$ belong to the kernel of $\ell$, of order $m$. Since $3\mid m$ we have $1+\zeta u+\zeta^2 v=0$ in the same subgroup. The only two possibilities are $u=v=1$ or $(u,v)=(\zeta,\zeta^2)$, forcing $a=0$ or $b=0$ respectively.

## An axis difference at the CM source

Use the two actual lists of quotient evaluations $G_x,E_x$ on all $q+1$ lines from the square-level construction, before the factor $1/q$. On the nonaxes the Eisenstein list already includes the sum over three unit ratios. It is invariant under $x\mapsto\zeta x$, also on $0,\infty$. Average the evaluation $F_{a,b}$ over simultaneous rotations of $a,b$ by these three units, calling the result $P_{a,b}$. By changing variables this replaces $G_x$ by the average over its three rotations, leaving $E_x$ unchanged. Division by three is harmless. Write $v_x$ for the column of the two resulting values, subtracting from each column the same mean over **all** $q+1$ lines. This subtraction does not change the determinant evaluations below, since $q+1$ is invertible and the sum of the indices over all off-axis coordinates is zero. Thus
$$
                       \sum_x v_x=0,\qquad v_{\zeta x}=v_x .
$$
For $x\ne0,\infty$ the first coordinate is $q b_{[x]}/3$ and the second is $q c_{[x]}$ minus the fixed mean. Indeed both Artin horizontal evaluations are multiples of the empty zero, and the sum on the descending lines is also zero. In particular
$$
             \sum_{x\in\mathbf F_q^\times} v_x=(0,C)^{\mathsf t},
                 \qquad C=3q\sum_{i\in D_q}c_i\ne0 .                       \tag{2}
$$
Here $q-1=0$ in the residue field, and the Eisenstein sum is a known unit by [regular deletion](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md).

Put $L_a=\sum_{x\in\mathbf F_q}\ell(x-a)v_x$, setting $\ell(0)=0$ in this expression. Then $L_{\zeta a}=L_a$. For distinct finite axes $a,b$, the logarithm of the ratio is the difference of the two individual logs, with the entries on the deleted axes erased. At infinity the coordinate is one. As $\ell(-1)=0$, the determinant formula becomes
$$
       q P_{a,b}=\det\left(-v_a-v_b,\
                           L_a-L_b+\ell(a-b)(v_a-v_b)\right).
$$
Consequently, whenever the two pairs are defined,
$$
        q(P_{a,b}-P_{\zeta a,b})=
             2\big(\ell(a-b)-\ell(\zeta a-b)\big)\det(v_a,v_b).           \tag{3}
$$
This equality uses only the actual old values, not a cusp expansion. It holds without the short-conductor size hypothesis.

## Inversion

For different unit orbits one of the cyclic choices in (3) has nonzero scalar by (1). Within an orbit the determinant is already zero. Hence all the determinants with $a,b$ finite nonzero are recovered. Summation in $b$ gives $C$ times the first coordinate of $v_a$, by (2). This yields every $b_{[a]}$. In particular the [nonzero projected correlation](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md) on the short family ensures that at least one of the evaluations used in these differences is nonzero. The same conclusion applies to each index with nonzero $b_i$, with at least one first axis in its orbit.

For the second assertion set $b=ta$ and sum (3) over $a\ne0$, assuming $t\notin\mu_3$. The rotation average in $P$ disappears in this sum. The constant subtracted in the second coordinate cancels since $a\mapsto ta$ permutes the list. With $T^q_j=q\sum_i b_i c_{i+j}$ one obtains
$$
 \begin{split}
       \sum_{a\ne0}\det(v_a,v_{ta}) &=q(T^q_{[t]}-T^q_{-[t]}),\\
       H(t)-H(t/\zeta)&=
             2\big(\ell(1-t)-\ell(\zeta-t)\big)
                                     (T^q_{[t]}-T^q_{-[t]}).               \tag{4}
 \end{split}
$$
At least one choice of representative of $[t]$ permits division, again by (1). The identity difference is zero. This proves the full antisymmetric recovery even though one never evaluates the original pair of axes. In particular, choosing a working representative $t_j$ for each nonzero $j\in D_q$,
$$
       W=\frac14\sum_{j\ne0}\ell(t_j)
               \frac{H(t_j)-H(t_j/\zeta)}
                    {\ell(1-t_j)-\ell(\zeta-t_j)} .                         \tag{5}
$$
The formula follows by pairing opposite labels in $W$.

The new source of nonzero evaluations is a change in the two lines excluded in the same marked torsion group. Equation (5) still requires noncancellation with its prescribed weights to obtain nonvanishing at the original CM axes.

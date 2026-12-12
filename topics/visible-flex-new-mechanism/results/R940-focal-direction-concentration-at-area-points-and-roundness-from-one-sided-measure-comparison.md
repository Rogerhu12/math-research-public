# Focal direction concentration at area points and roundness from one-sided measure comparison

**Proved.** Take the [superlacunary peak sphere](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md), including the wider frequency gaps of the [graph estimate](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md). Write $\mu_\pm$ for the base measures of the two focal signs and $\mu=\mu_++\mu_-$. On a connected open set $U$, if either sign is dominated as a measure by a fixed finite multiple of the other, then the entire patch lies on a single sphere of radius $R$. In particular on every nonspherical open patch **both** ratios are unbounded over subdisks, with the usual convention when a denominator is zero.

More precisely, at almost every **area** point $p$ in a smooth material chart, use $h=1/K_l$ along the subsequence of a fixed repeated coordinate direction with $|d_l\cdot N(p)|<.7$. Use a smooth nonnegative cutoff $\xi=1$ near $p$, supported in the chart, and put
$$
  w_h(y)=\xi(y)(1+|y-p|^2/h^2)^{-4},\qquad
  m_h=\int w_h\,d\mu .
$$
At such a point $m_h\ge c_p h^{13/4}$. Identify nearby vectors $a$ by constant chart components and renormalize to unit length in $G_p$, denoting the result by $\hat a$. Then
$$
       m_h^{-1}\int w_h(y)\,(kG_p+\epsilon B_p)(\hat a,\hat a)
                                     \,d\rho(y,a,\epsilon)\to0 .      \tag{1}
$$
Here $S=dX^{-1}dN$, $B=GS$. Thus every weak limit of the normalized angular probabilities is supported on the signed extremal directions of the **actual area jet**. This applies even when $\mu$ has zero area density there. If there is only one signed extremal line, the unoriented signed probabilities converge to that point mass.

## Proof

Take $p$ as in the [actual saturation proof](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) off the finite net and mirrors with the quadratic upper endpoint mass bound for diameter chords. Its bump test with the superlacunary weight gives $\mu(B(p,C h))\ge c h^{13/4}$, hence the bound for $m_h$. Replacing $\xi$ by any smaller fixed cutoff still equal to one near $p$ changes all integrals against finite measures of bounded integrands by $O_\xi(h^8)$. We may therefore suppose the support and its reflected copies avoid the net and mirrors and are disjoint.

Let $Z$ be the quadratic Taylor polynomial of $X$ at $p$. Test the balance with $w_h(Z-X)$, using mollification of the second term and strong calibration exactly as in the Taylor argument of the linked proof. There is **no** oscillatory test added in this step. On a disk about $p$ where $|Z-X|\le\beta r^2$, $|dZ-dX|\le\beta r$, $r=|y-p|$, take a cutoff supported inside the disk. In the part where $\xi=1$, the focal term in the limit is
$$
       -w_h(y)(kG_p+\epsilon B_p)(\hat a,\hat a)+O(\beta w_h(y)).
$$
Indeed $T[Z]+k$ at the center equals the negative deficit by the Gauss formula, and the coefficients of $T[Z]$ are continuous, so we can shrink the disk to ensure the required uniform tolerance. The differentiated cutoff terms use the two Taylor estimates and $|D^j w_h|\le C w_h/(r+h)^j$ for $j=1,2$. On the fixed outer transition the error is $O_\xi(h^8)$. These estimates are in the integrated sense under $\rho$.

The net and diameter terms are $O_p(h^4)$ by the endpoint mass estimate and dyadic summation. The series differential applied to the correction is bounded by
$$
    C\beta\left(h^4\sum_{i\le l}K_i^{3/4}
               +h^3\sum_{i>l}K_i^{-1/4}\right)+O_\xi(h^8)
                      \le C'\beta h^{13/4}+O_\xi(h^8).
$$
For this estimate the value and derivative integrals are bounded by $C\beta h^4$ and $C\beta h^3$ on the inner region, and use the summable first derivative estimate on the fixed transition. The leading constants can be kept independent of the final cutoff radius. Divide the balance by $m_h$, let $l$ tend to infinity and then $\beta$ to zero. The integrand in (1) is nonnegative. This proves (1).

Suppose $\mu_{-s}\le C\mu_s$ in $U$. The sign $s$ then has normalized mass at least $1/(1+C)$ with every one of the above cutoffs supported in $U$. Equation (1) forces $-s k$ to be an eigenvalue at almost every area point there. Apply the [fixed signed curvature theorem](./R940-one-fixed-signed-principal-curvature-forces-an-open-patch-of-the-charged-peak-to-be-round.md) on the entire connected patch. The same implication follows from domination on all small subdisks with the same constant, either by differentiation of measures or by averaging over shrinking balls. This proves the ratio assertion. In fact each nonspherical patch contains a positive-area set lacking each prescribed extremal sign. At almost every point lacking it the corresponding normalized sign mass tends to zero along the indicated scales.
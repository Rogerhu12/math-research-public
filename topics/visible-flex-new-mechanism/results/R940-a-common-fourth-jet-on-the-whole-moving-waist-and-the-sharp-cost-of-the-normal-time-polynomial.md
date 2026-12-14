# A common fourth metric jet on the whole moving waist and a sharp time degree for its normal curvature

**Proved.** Use the [prescribed moving oval and full sphere spaces](R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md). One can insert a common fourth metric jet for *every* angle and signed time, while retaining density on both complete caps under the appropriate jet conditions. We also determine the precise minimum degree for a scalar polynomial in time to reproduce a common Gaussian curvature nonzero at the first mirror to one relative ppm along the waist. It is **26**, despite degree 12 already giving below $2.5\cdot10^{-12}$ error in the waist metric. The curvature statement does not give a lower bound on the zeroth-order error of the metric on the sphere.

## Direct common jet

Write $a\in[-1,1]$ for time, $q$ for the angular label, $u=\pi/2-t$ for signed northward distance from the waist, and $N=(\cos A,\sin A)$, $T=(-\sin A,\cos A)$, $p=A_q/C$. Thus $\gamma_q=CT$, $N_q=CpT$, $T_q=-CpN$. Suppose $K(q)$ and $D(q)$ are arbitrary smooth functions invariant under the mirrors and axis exchange. To seek the common metric
$$
       du^2+C^2(1-K(q)u^2+D(q)u^4)\,dq^2+O(u^5)
$$
use the following actual positions near $u=0$.
$$
 \begin{aligned}
 n&=K/p,\qquad b=-n n_q/(24C),\\
 h&=\frac{C^2(D-K^2/4)-n_q^2/4-2C b_q}{2C^2 p},\qquad
 j=\frac{8nh-n^4/4}{10},\\
 X_h &= \gamma_a-\tfrac12 n u^2 N+u^4(hN+bT),\\
 X_3 &= u-\tfrac16 n^2u^3+j u^5 .
 \end{aligned}                                                             \tag{1}
$$
The subscript $h$ on $X$ denotes horizontal projection. Indeed the meridian squared speed has no quadratic term and its fourth coefficient is $10j+n^4/4-8nh$. The mixed entry is odd with linear term zero and cubic coefficient $4Cb+nn_q/6$. The angular squared speed has second coefficient $-C^2pn=-C^2 K$ and fourth coefficient
$$
          (n_q^2+C^2 K^2)/4+2C(Cph+b_q).
$$
These computations prove the assertion, uniformly over the compact angle and time ranges. At the waist the principal curvatures are $p,n$. For $|K|\le1$ they lie strictly within the focal budget $5$ with the sign of $n$ free, since $.32311<p<4.67369$ as verified below. The cylindrical support condition at radius $.2$ has strict slack there by the linked support proof. Hence by continuity these local inequalities persist on some common open neighborhood of the waist. No lower bound for its size is assumed.

For exact isometries in common normal geodesic coordinates to the waist, $X_{uu}$ is normal at the waist. The mixed second form vanishes by reflection there. Thus the coefficient $n=K/p$ in (1) is compulsory by the Gauss equation. A smooth common metric with the material reflections and the time-reversing symmetry of this family has invariant $K$ and $D$ in these coordinates.

## Retaining the entire sphere space

Splice (1) into the reference $B$ of (2) in the linked result, by a fixed smooth even cutoff in $u$ supported away from both poles and identically one on a neighborhood of zero. This prescription is for a position reference before solution. The cutoff can introduce metric error. To preserve (1) exactly, use the horizontal factor $\sigma^3\chi^6$ in that result's correction fields and replace every vertical factor $\chi^3$ by $\chi^7$, with $\sigma=\sin t$ and $\chi=\cos t$. These corrections vanish through the required waist orders, including the order-five horizontal derivative.

The resulting spaces are dense, for the uniform spatial $C^2$ norm, among $C^2$ families with the prescribed first conditions of the linked result and the same second jets at the waist as (1). In particular one may enforce the higher jets in the approximants while approximating in $C^2$. To see this, subtract the spliced field. The difference has zero waist two-jet. The polar height and Hessian are still matched by the vertical functions with factor $\chi^7$, which is nonzero at the poles. The remaining field may now be cut off near the waist as well as the poles with arbitrarily small $C^2$ error, *before* angular and time approximation. The compactly supported radial quotient argument in the linked proof applies with the higher powers unchanged. This proves the stated density on the entire domain. The procedure permits retaining the exact time functions in (1), or approximating them uniformly with spatial derivatives to the required accuracy and increasing the degrees. Those two choices give different finite time tests.

## The scalar polynomial cost

Fix $q$ with $K(q)\ne0$ and write $p=p_0+p_1a$. For scalar real polynomials $Q$ of degree at most $d$,
$$
       \inf_Q\max_{|a|\le1}
           \left|1-\frac{p(a)Q(a)}{K}\right|
        = \frac{1}{|T_{d+1}(-p_0/p_1)|}                                   \tag{2}
$$
when $p_1\ne0$. For $p_1=0$ the error is zero. The upper bound uses the explicit polynomial
$$
         Q=K\frac{1-T_{d+1}(a)/T_{d+1}(-p_0/p_1)}{p_0+p_1a}.
$$
Indeed the numerator vanishes at the denominator zero $a_*=-p_0/p_1$ outside the interval. For any strictly smaller error the residual difference from this Chebyshev residual has alternating signs at $d+2$ successive extrema in the interval. It would have at least $d+1$ roots there and a further root at $a_*$, impossible. The formula depends smoothly on $q$ including at $p_1=0$, by multiplying numerator and denominator of the reciprocal Chebyshev expression by $p_1^{d+1}$ and using positivity of $p$ on the interval. The polynomial on the right can be used without splitting at any zero of $p_1$. It also respects axis exchange, since $p_0$ is unchanged and $p_1$ changes sign.

For our waist, time degree 26 suffices simultaneously at all $q$ for relative error below $9.70\cdot10^{-7}$. At $q=0$, lower bounds for degrees $6,12,25$ respectively are $.046093$, $.0018221$ and $.000001660$. Thus degree 26 is necessary if $K(0)\ne0$. At $q=0$, $N=(1,0)$ independently of time. Here the angular first and second derivatives of the waist are **exact** even with the truncated exponential from the linked result of any degree at least one. This uses $O(0)=0$ in its notation, so the truncation keeps both value and first angular derivative of $e^{iA}$ there. The same lower bounds therefore apply to the actual curvature of a degree-$d$ time polynomial in positions having these axis jets and $X_u=e_3$ along the waist, since $n=-\partial_{uu}X_1$ is then a degree-$d$ polynomial at this point. The sufficiency bound concerns the scalar normal curvature, without asserting that fixed-degree positions realize the rest of the metric.

## Integer checks

The [waist script](../scripts/r940_signed_analytic_waist_for_full_position_approximation.js) now also encloses $.32311<p<4.67369$. To bound curvature extrema, it improves the earlier whole-cell turning enclosure as follows. At $a=1$ each extremum has $p_q=0$, including at either endpoint. The turning rate at that extremum differs from the cell midpoint value by at most $h^2\sum_j(2j)^2|b_j|/8$ for cell width $h$. The other endpoint in time follows by reflection, and intervening curvatures interpolate affinely.

Hence where $p_1\ne0$,
$$
      p_0/|p_1| \ge (4.67369+.32311)/(4.67369-.32311).
$$
For $x>1$, $T_m(x)=\cosh(m\operatorname{arcosh} x)$ increases in $x$. For the lower bounds at zero the exact ratio is $(1+\sum_{j\ {\rm even}} b_j)/\sum_{j\ {\rm odd}} b_j$. The script checks the needed reciprocals at these two rational arguments $r/s$ by the integer recursion for $s^mT_m(r/s)$, namely $B_0=1,B_1=r,B_{m+1}=2rB_m-s^2B_{m-1}$. All comparisons use integers.

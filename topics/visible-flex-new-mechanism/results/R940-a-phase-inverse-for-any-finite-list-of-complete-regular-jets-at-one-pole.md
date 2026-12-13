# A phase inverse for any finite list of complete regular jets at one pole

**Proved.** Take the observation setting of the [moving stress theorem](./R940-four-moving-stress-rows-have-a-common-polar-matrix-and-small-unscaled-errors-on-both-edges.md), with an arbitrary fixed finite number of rows. Thus the inner problem, true unequal positive anchor, two center constants, analytic exterior observation and compact strain identities are as there. Write $N=2b$ for a fixed nonnegative even integer. Prepare the radial germ as follows:
$$
 \begin{gathered}
  K=\Psi(r^2,r^\delta),\quad K_\delta=\partial_2\Psi(0,0)\ne0,\qquad
  \delta=\frac{10Q+1}{3Q},\\
      Q\in3\mathbb N,\qquad Q>10(N+20).
 \end{gathered}                                                         \tag{1}
$$
Here $\Psi$ is real analytic. Use an unequal positive polar matrix $A$ with the same $\mu$ and closed critical strip as before. Keep both mirror symmetries of the observation system and real phase covariance. Suppose the following rank conditions hold at the starting point.

1. The two singular principal coefficients have rank two, one even and one odd.
2. After their removal the regular observations give the full successive pairs of free coefficients at orders $0,2,\ldots,N$, with no remaining rows. Equivalently, on the subspace vanishing through the preceding orders there are two independent leading homogeneous Hessians at the next order, and the subspace after $N$ is zero. Use one even and one odd row at every grade.

There are then $2+2(b+1)$ rows. They have a moving right inverse at high phase frequencies in the sense of the [phase iteration](./R940-a-phase-Newton-theorem-for-four-moving-rows-of-different-polar-orders.md). Their even means are onto by radial meridian tests in an arbitrarily small punctured disk. With the remaining finitely many nonzero frequencies controlled, the nonlinear phase conclusion of that theorem holds. In particular the shape jets of orders two through $N$ need not be held fixed. This result imposes a finite-order condition only on the **initial** observations.

## Finite precision at the critical edges

We detail the changes of precision and exponent in the [polar expansion theorem](./R940-polar-expansions-uniform-on-the-closed-critical-strip-for-varying-metrics-and-codazzi-stresses.md). Put
$$
       D_*=N+2\delta,\qquad h=1/(3Q),\qquad T=D_*+2 .
$$
The grid has spacing $h$ and contains the integers and $\delta$. In lowest terms the denominator of $\delta$ is $3Q$, since $10Q+1$ is prime to $Q$ and is $1$ modulo three. In particular below $T+3$ the orders $2i+j\delta$ with nonnegative integers $i,j$ are distinct, and only those with $j=0$ are integral. This choice avoids all integer coincidences to the precision used here.

Replace both appearances of derivative count 40 and the radial vanishing weight 40 in (1) of the polar expansion theorem by $B_*=N+80$, including the angular power $j+B_*$. Shrink the chart exponent $\gamma$ first and increase the support exponent $P$ afterwards. The stronger norm is on the loads. Its cost on any of the scaled bump profiles below is still polynomial in the mode, since the number of derivatives is fixed. The basic inner estimates are unchanged. In fact $10/3<\delta<3.34$, so the first fractional shape term allows the same fixed $C^{3,1/4}$ regularity, and the metric correction begins at $2+\delta$ in Cartesian components. On scaled annuli every fixed derivative of a radial power has its same order. The original estimates through order three for the curvature and through order five for the metric follow by differentiation of the convergent radial series. In the shifted Cartesian variables the radial variable is unchanged and the known angular factors in these metric terms have finite bandwidth. The inverse of the frozen operator and all chart bounds use the same $A$. The load in the inner estimates is only decreased by using the stronger norm.

On the two closed edges the full shape and each regular row have the expansion in orders $2i+j\delta$ through $T$ with the coefficient bound (2) of the polar expansion theorem and remainder, after retaining terms through $T$, of order at least $T$ for the uses below. The singular rows have orders $-4,-2,\delta-4$ with remainder $O(r^{-1/3})$. We give the induction details for this extension.

* On real phases the regular expansion follows by the homogeneous inversion of the [two-column proof](./R940-two-independent-columns-at-every-regular-order-of-vanishing.md) continued through $T+1$ for the shape and $T$ for the variation. Products in the scaled equations add orders in the displayed list, as does the convergent reconstruction of the eliminated component. Each integral order in this range comes from polynomials and polynomial inversion is possible. At the other orders neither scalar has an integral kernel exponent. The frozen error argument raises the target by any increment less than two at noninteger cutoffs. Take cutoffs slightly above the last retained order in each expansion. The direct metric correction from additional loads has order $B_*$ with scaled derivatives and its curvature error order $B_*-2$. Both are above the chosen targets. At the singular orders the proof using the real $O(r^{-2})$ error is unchanged. The first correction has only the ordinary degree $-2$ term since that error excludes its logarithm. The fractional source next has degree $\delta-5$ and the subsequent source is at worst order $-1$. A remaining logarithmic bound at order zero is harmless. The same real principal error and the crude complex estimate $O(r^{-6})$ follow from the cutoff strain and annular distribution estimates of the moving stress theorem. They use the quadratic accuracy at the fixed center, half turn and the cited low regularity.
* In the complex chart use the scaled derivative improvement and the homogeneous inversion (6) of the polar expansion theorem. The scaled derivatives of the remainder are recovered from its equation at every step with the same fixed number of derivatives. Only the finite known terms are differentiated in the source defect. In particular an order increase does not require differentiating the exterior observations to a correspondingly increasing order. Finite products and homogeneous solutions still obey bounds $C(1+|k|)^M e^{-s_*|k|}$ in the unshifted angular series. For noninteger degrees the recurrence divides by numbers separated from zero by at least $h$ where nonzero divisors near the origin occur. The two tails have the same fixed power estimates as in (6) there. At integer degrees compatibility and any missing terms of the grid are determined by the real expansion followed by analytic continuation.
* For precision, replace the induction tolerance $1/20$ in (7)–(9) there by $h/8$. After subtracting the particular term at grid degree $d$, the scaled source has order at least $d+h$ up to the fixed losses $r^{-M\gamma}$. Indeed the known defect has this order by the grid, and the old remainder of order $d-h/8$ enters with at least one extra power in the scaled equation. Use $d+h-h/16$ for the exponent called $b$ in the Cauchy formula (8) there. Its distance from integer exponents is at least $h/16$. The Jacobian and radius losses in passing to the $W$ plane may be made smaller than $h/32$ in total, by (5) there and the bounded range of degrees. The subtracted Laurent kernel with the floor of this new exponent is integrable at both ends by the same two power inequalities. After returning to the original variable its bound is of order at least $d+h-h/8$. The holomorphic difference in that plane is bounded by a constant times $|W|^{d-h/4}$. Its only possible coefficient below the next grid point is the degree $d$ kernel for integral $d$. Extraction on a fixed image circle and the geometric remainder estimate thus give the next induction bound. The argument works also at negative degrees. The number of steps and polynomial losses is fixed before decreasing $\gamma$, so the losses can satisfy all these margins at once.
* Start the shape after its constant at $d=h$ and continue to $T+1$. Start all stresses at $-6$. Real identification removes the negative terms of the regular fields. Continue those through $T$, using the extra unit of background precision for the eliminated equation. For the singular fields continue over the grid from $\delta-4$ to $-1/3$ retaining zero coefficients after $\delta-4$. The scaled defect there has order zero up to the small losses, which suffices throughout this range. This gives the asserted two remainders, also after taking the radial projection and including the metric density. The operations are bounded and analytic on a smaller ball as in the expansion theorem, by the same contour formulas, linearity for each observed stress and the uniform bounds.


## Normalizing the successive pairs

First make the two principal singular coefficients fixed, in the same way as for the four moving observations, and subtract their contributions from all remaining rows. The proof there by a local displacement and cutoff applies to each linear combination, so the remaining rows are regular. At each following order $n=0,2,\ldots,N$ use two of the remaining rows to normalize the two leading tensors to
$$
        D^2\Re\zeta^{n+2},\qquad D^2\Im\zeta^{n+2}
$$
in the coordinates of the [first-column calculation](./R940-every-vanishing-order-of-a-regular-polar-stress-has-an-explicit-high-frequency-column.md). Subtract their coefficients from every row still to be treated. These are fixed real tensors used also as a basis after complexification. At this point in the induction there are no terms of order below $n$ on any remaining row. Indeed if all the free polynomial coefficients at preceding orders vanish, the recurrence gives zero particular terms up to and including degree $n$. This follows because the variation equations are homogeneous and each perturbation of the frozen principal equation gives strictly positive order gain. The real statement passes to the strip by analytic continuation. All pivots are nonsingular at the reference by hypothesis and stay so uniformly on a smaller ball. The resulting analytic multiplier $M$ respects reality, the two reflections and covariance in the same chart as (11) of the moving stress theorem, since the order projections and the fixed basis commute with these operations with the indicated parity on each coordinate.

For a normalized pair at order $n$ the two homogeneous radial coefficients of degrees
$$
                             n+\delta,\qquad n+2\delta                \tag{2}
$$
are independent of the load and phase. In fact only the fixed radial germ, $A$ and the leading tensors enter by the two-column proof. The extra loads have vanishing order above all these computations. Thus at angular index $2m$, $m>0$, this block $B_{n,m}$ has bounds
$$
     \|B_{n,m}\|\le C n_m^C\mu^m,\qquad
     \|B_{n,m}^{-1}\|\le C n_m^C\mu^{-m},\qquad n_m=1+m             \tag{3}
$$
for large $m$. At the same degrees all strictly higher pairs have zero coefficients, since their lowest possible degrees with the same fractional part exceed (2). Lower pairs have the first bound in (3) there by the expansion estimates.

The singular block $A_m$ uses $-4,\delta-4$. For clarity, the [singular pair argument](./R940-the-singular-polar-pair-separates-at-every-mode-including-a-radial-mean-test.md) remains valid in (1). Put $h_s=(\delta-2)/2$, $a=h_s+2$, so $2/3<h_s<0.67$. Its formulas (1) and (2) hold by substitution since all the recurrences apply at these noninteger exponents. In its notation $w_1=(a-1)/(a+1)<1/2$, $0<w_2=w_1(a-2)/(a+2)<1/12$, and $(-1)^j w_j>0$ for $j\ge2$. The same exact telescoping with $H_{i+1}/H_i=(i+h_s)/(i+4+h_s)$ gives
$$
 S_{\ell,m}\ge(1-w_1)B_\ell-(4+h_s)w_2/3>B_\ell/3.
$$
The upper bound by a constant times $B_\ell$ is unchanged. The product estimates in that proof now use $d=\delta-2$ and give (3) for $A_m$, with separation in fact at every $m>0$ and a nonzero even singular mean of degree $\delta-4$.

## Radial tests and weights

On $1<s<2$ take smooth real compactly supported weights dual to the powers in
$$
        \{-4,-2,\delta-4\}\ \cup\ \{2i+j\delta\le T:i,j\ge0\}
$$
with integer indices and measure $s\,ds$. The Gram matrix with any smooth bump positive on a subinterval is positive definite. Select the two singular degrees and (2) successively at each order. Use the tests of the moving stress theorem with these weights at $r/\ell$, $\ell=m^{-P}/3$, factor $e^{-2im\theta}/(2\pi\ell^2)$ on the meridian entry and the stipulated copies. The homogeneous matrix after removing $e^{2im\tau}$ has block diagonal
$$
 A_m\operatorname{diag}(\ell^{-4},\ell^{\delta-4}),\qquad
 B_{n,m}\operatorname{diag}(\ell^{n+\delta},\ell^{n+2\delta}).
$$
All blocks below the diagonal are zero. The regular blocks above the diagonal in the column group of $k$ are matrices satisfying the first bound in (3), times the **same** radial diagonal as $B_{k,m}$. In this display the singular rows retain only the three indicated negative powers. Their other terms are in the error. By the expansion estimates the errors on every input column on either closed edge, **before** removing the phase exponential, are
$$
          C\ell^{-1/3}\quad\text{and}\quad C\ell^T
$$
for singular and regular rows respectively. Indeed the interior angular change cancels in the homogeneous terms, and its loss for the error is at most $\exp(Cm\ell^\gamma)$ as in the four-row proof. Take $P\gamma\ge1$. All bounds hold with reversed signs for the opposite frequency as well, using conjugate profiles.

Use row weights $D_m$ equal to $1$ on the singular rows and $n_m^{a_n}$ on the respective regular pairs, where
$$
             a_{2i}/P=D_*+\tfrac12+\frac{i}{24(b+1)} .
$$
Choose $P$ sufficiently large and divisible to make all these exponents integers. Postmultiply by the inverse of the displayed block diagonal followed by $\mu^m D_m^{-1}$. Up to fixed powers of $n_m$ with exponents independent of $P$, the multipliers have sizes at most
$$
        C\ell^{4-\delta},\qquad C\ell^{a_n/P-n-2\delta}.
$$
Both are $O(\ell^{1/2})$ apart from these powers. Hence after using $D_m$ on the rows the singular errors gain at least $\ell^{1/6}$, while the regular errors gain at least $\ell^{T+1/2-D_*-1/2-1/24}$. For an upper block of regular rows $n<k$ the radial diagonal cancels exactly on the right against the inverse radial diagonal. Using $|e^{2im\tau}|\le\mu^{-m}$ the cost after row weighting is bounded by
$$
                       C n_m^{C+a_n-a_k}.
$$
These three bounds become small at high frequencies with one fixed large $P$. The diagonal term after row weighting is just $\mu^m e^{2im\tau} I$.

At the reference the outputs are pure frequencies by covariance. On the growing edge the matrix after removal of the unit oscillation is identity plus a small matrix. Postmultiply by its bounded inverse, fixed at the reference. This gives the exact normalized inverse there and uniform weighted edge bounds on the ball. It has polynomial input cost in every fixed load norm and respects the symmetries by the unique inversion on these profiles.

## Means and iteration

The even regular means on radial meridian profiles are independent. Their leading powers are $r^n$ with nonzero coefficients by the first-column calculation, using the unequal eigenvalues, and the even singular mean separates earlier by the preceding sign estimate. All these tests work in arbitrarily small punctured disks. For the nonlinear argument use the [phase Newton theorem](./R940-a-phase-Newton-theorem-for-four-moving-rows-of-different-polar-orders.md) with the above row exponents on the phase multipliers and $b+2$ mean coordinates. In its estimate (4) the quotient of the output weight at $k$ by the input-index weight on each row is at most $(1+|k-m|)^{a_N}$. Thus the same covariance differentiation gives (5) and (6) with the larger fixed derivative allowance. The finite nonzero controls in the hypothesis and the mean controls have bounded cost. Increasing the smoothing orders as there proves the nonlinear assertion.

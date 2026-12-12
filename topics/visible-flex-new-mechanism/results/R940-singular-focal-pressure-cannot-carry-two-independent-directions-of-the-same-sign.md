# Singular focal pressure cannot carry two independent directions of the same sign

**Proved.** In the notation of the [pressure blowups](./R940-the-three-pressure-blowups-and-the-normal-jet-on-their-entire-support-plane.md) off the mirrors and the observation net, let $\mu=\mu_{\rm ac}+\mu_{\rm s}$ relative to material area. Then for $\mu_{\rm s}$-almost every point either the conditional measure is on a **single line of one sign**, or it is on **two orthogonal lines with strictly opposite signs**. In particular any part carrying two independent lines of one sign has a density on the area set where the actual shape operator is a signed scalar of magnitude $k$. This last area set need not have interior.

The argument below includes the needed elliptic concentration argument. Constancy of all normalized tangents by itself would not justify eliminating the singular part.

## Localized equation

Write the balance with velocity $e f$ and reflected copies for a fixed unit vector $e$ close to the normal on the chart. The second-order tensor coefficient is $M(z)=(N(z)\cdot e)A_z$ in material coordinates. All other terms are integrals of $f$ and its first derivatives against finite measures. For the series this follows also from its bound in $W^{1,1}$ by extension on the product of the three $L^1$ spaces. Thus locally
$$
             \partial_{ij}(M^{ij}\mu)=\partial_i\alpha^i+\beta        \tag{1}
$$
for finite measures on compact subpatches. The boundedness of $M$ is local. We show that $M(p)$ cannot be definite at typical singular points.

Take a point of differentiation relative to $\mu$ of $M,\mu_{\rm s},|\alpha|,|\beta|$ where the relative density of $\mu_{\rm s}$ is one and the last two ratios are finite. At such points we may also take arbitrarily small $r$ with $\mu(B_{4r})\le 4^3\mu(B_r)$, balls centered at $p$. Indeed failure eventually would imply $\mu(B_r)\le C_p r^3$ for all small $r$ by iteration. Such points are null by restricting constants and radii to countably many bounds and covering a compact square by $O(r^{-2})$ squares. Work in the support, on such a sequence $r_j$.

Use coordinates $(z-p)/r_j$ and divide all measures by $\mu(B_{r_j})$. On the ball of radius four they are now bounded in total variation and the right hand measures in (1) acquire additional factors $r_j,r_j^2$. Write $\mu_j$ for the rescaled positive measure. Multiplication by a fixed smooth nonnegative cutoff $\chi$ supported in the ball of radius three and equal to one on the closed unit ball, followed by freezing $M$, gives
$$
 L u_j=\partial_{ij}E_j^{ij}+\partial_i F_j^i+H_j,\quad
 L=M(p):D^2,\quad u_j=\chi\mu_j .
$$
Here $\|E_j\|\to0$, $\|F_j\|+\|H_j\|\le C$, with a common compact support. Indeed $E_j=(M(p)-M(p+r_j\,\cdot))\chi\mu_j$, and derivatives of the cutoff enter only the lower orders by the product rule, placing at most one divergence outside a measure. The singular mass of $u_j$ is at least $1-o(1)$, since its absolutely continuous mass is $o(1)$ even on the ball of radius four.

## Elliptic compactness with a small error in the leading tensor

Suppose $M(p)$ definite. By a fixed linear change and sign take $L=\Delta$. Convolve the whole equation with smooth nonnegative probability bumps of sufficiently small radii depending on $j$. Denote the new quantities by the same letters. The positive smooth $u_j$ still put mass at least $1/2$ on open sets of area tending to zero in a fixed compact set. To arrange this, before mollifying choose a compact null set retaining at least $3/4$ of the unit singular mass and then a small open neighborhood. All the norm and support bounds persist.

Use $P(x)=\log|x|/(2\pi)$ and $\Delta P=\delta_0$, which follows by evaluating the flux about zero. Convolution gives
$$
 u_j=b_j+g_j,\quad
 b_j=\sum\partial_{ij}P*E_j^{ij},\qquad
 g_j=\sum\partial_i P*F_j^i+P*H_j .
$$
There is no harmonic summand since $P*\Delta u_j=u_j$ for compactly supported smooth functions. The $g_j$ are precompact in local $L^1$ by approximating the locally integrable kernels in $L^1$ on bounded sets by smooth kernels. Smooth convolutions on fixed compacts have uniform value and derivative bounds at each approximation scale. Also $b_j\to0$ as distributions by the small leading error.

For completeness $b_j\to0$ in measure as well. Each operator $T=\partial_{il}P*$ has $L^2$ bound one by the Fourier multiplier $\xi_i\xi_l/|\xi|^2$ (equivalently integrate by parts twice on the logarithmic potential to get $\|D^2v\|_2=\|\Delta v\|_2$, with boundary terms vanishing by decay of the derivatives). Away from zero its kernel and gradient are bounded by $C|x|^{-2}$ and $C|x|^{-3}$. For smooth integrable input $f$ of compact support take the maximal dyadic squares with mean $|f|>\lambda$. Their total area is at most $\|f\|_1/\lambda$ and the means at most $4\lambda$. Replacing $f$ on the squares by its averages gives a function with squared $L^2$ norm $\le4\lambda\|f\|_1$. Each removed difference $d_Q$ has zero mean and
$$
              \int_{(4Q)^c}|T d_Q|\le C\|d_Q\|_1 .
$$
Subtract the kernel at the center of $Q$ and integrate its gradient bound times the side length. Summing, using the $L^2$ bound on the averages and the area of the enlarged squares gives $|\{|Tf|>2\lambda\}|\le C\|f\|_1/\lambda$. Countably many squares follow by $L^2$ convergence of the partial sums. Apply this estimate to the finitely many components of $E_j$.

Pass to a subsequence of $g_j$ converging in local $L^1$. Since $u_j\ge0$, the negative parts $b_j^-$ are bounded by $|g_j|$, hence are locally uniformly integrable and converge to zero in local $L^1$. Distributional convergence now gives $b_j^+\to0$ in local $L^1$ by nonnegative cutoffs. Thus $u_j$ are locally uniformly integrable, contradicting the concentrated mass. This proves the claimed exclusion.

Finally conditional orthogonality in the blowup theorem means that two independent lines with one sign would make $M(p)$ definite, leaving exactly the two alternatives stated. At points of area differentiation, two independent tags of that sign force the whole normal derivative by the same calibration, giving the signed scalar assertion.
# Physical time scales and interpolation of spatial forms on the rolling quintic tori

## Changing the volume of the accepted ellipsoid movie inside one time interval

Use the integral coefficient array at accepted index zero of the [ellipsoid and material chart movie](R940-two-independently-shaped-physical-tori-keep-all-435-rolling-intervals-while-lowering-the-sampled-strain-on-one-conformal-metric.md). It has 19 spatial matrix knots and 436 physical surface knots. Write the selected charted world before multiplication by the positive matrix square root as $X_t$. On a matrix edge write $s\in[0,1]$ for its local time, $P(s)=(1-s)P_0+sP_1$, and $Y_s=P(s)^{1/2}X_t$. The saved material chart, the original 435-edge world clock and the fixed comparison metric all enter at their original argument $t$.

For any $r>0$ replace the matrix by $Q_r(s)=P(\theta_r(s))$, where $\theta_r(s)=rs/(1-s+rs)$. Neighboring edges may select their positive numbers independently. Every edge still takes values in the same convex set of matrices $I+\sum b_j(I+a_j a_j^T/|a_j|^2)$ with $b_j\ge0$. In particular, with $b=\sum b_j$, its smallest and largest eigenvalues satisfy $\lambda_{\min}\ge1+b$ and $\lambda_{\max}\le1+2b$. The affine image of a surface of reach $R$ therefore has reach at least $R\lambda_{\min}/\sqrt{\lambda_{\max}}\ge R$. This proves the rolling bound on each complete original time interval. The chart is the same positive degree-one chart, with Lipschitz constant of its displacement at most $10066320/268435456$. Both endpoint images, the initial diameter and the two original signed motion witnesses are the same for every choice of the 18 weights.

There is a literal volume change for this physical array. Its first nonzero spatial coefficient occurs at an interior knot. Its predecessor matrix is $I$ and the new knot matrix is $I+B$, where $B\succeq2^{-28}I$ by integrality and the definition of these nine forms. Use $r=2$ on this edge and $r=1$ elsewhere. At its midpoint the two physical matrices are $I+B/2$ and $I+2B/3$. The ratio of the two enclosed Euclidean volumes at this same marked time is at least
\[
\left(\frac{1+2h/3}{1+h/2}\right)^{3/2}>1+\frac{1}{4\,2^{28}+2},\qquad h=2^{-28}.
\]
The first world is the saved candidate and the second is a different complete family with the original endpoint evidence. The full strain of the second family against the prescribed static tensor remains to be priced.

## Sharp relative Gram distortion on an entire physical edge

At fixed $t$, every ambient nonzero vector $v$ lies in some tangent plane of $X_t$. Choose a support plane whose normal is perpendicular to $v$. As the material direction and material position vary, the extrema of the new squared length divided by the old squared length are therefore exactly the extreme generalized eigenvalues of $(Q_r(s),P(s))$. This uses closedness and immersion. It applies when the underlying charted surface changes at the same time.

Let $\lambda$ range over the generalized eigenvalues of $(P_1,P_0)$. After congruence by $P_0^{-1/2}$, both compared matrices are scalar functions of the same positive symmetric matrix. With $x=s/(1-s)$ their ratio on its $\lambda$-eigenspace is
\[
\frac{(1+x)(1+r\lambda x)}{(1+rx)(1+\lambda x)}.
\]
Its difference from one is $(r-1)(\lambda-1)x/[(1+rx)(1+\lambda x)]$. In the nonconstant case its sole interior extremum occurs at $x=(r\lambda)^{-1/2}$ and has value
\[
A(r,\lambda)=\left(\frac{1+\sqrt{r\lambda}}{\sqrt r+\sqrt\lambda}\right)^2.
\]
Consequently the exact minimum and maximum on the complete edge are the minimum and maximum of $1,A(r,\lambda_{\min}),A(r,\lambda_{\max})$. The result gives a two-sided sharp price for changing the physical clock on all materials, even if the old movie's own extrema against a third metric occur elsewhere.

For a fixed comparison tensor $g$ and a test error $e$, put $q_j(s,p,v)=\langle dX_t v,P_j dX_t v\rangle$. Typical upper inequalities on the complete edge are
\[
(1-s)(q_0-(1+e)g(v,v))+rs(q_1-(1+e)g(v,v))\le0.
\]
There is an analogous lower inequality with sign reversed and $1-e$. Each is affine in the single positive $r$, including when its slope vanishes. The exact simultaneous feasible set is their intersection with $r>0$. On any compact positive search interval it is closed and convex. Different edges require no common choice of $r$. The maximum of the separately minimized closed-edge errors gives the minimax error in this entire product family. At fixed $s,p$, the full directions can also be eliminated by the two diagonal entries and determinant of each signed $2\times2$ matrix. Continuous spatial coverage still has to be supplied for an asserted numerical bound.

## Positive scalar schedules on the two late curvature repairs

For either of the [two independently repaired rolling worlds](R940-two-independently-shaped-physical-tori-keep-all-435-rolling-intervals-while-lowering-the-sampled-strain-on-one-conformal-metric.md#completing-the-two-late-focal-intervals-in-two-different-physical-worlds), the time-dependent physical scale has the form $\rho(t)\sqrt{m z(t)}$. The old late correction $\rho$ is piecewise linear, takes value one outside the four late knots and has its actual constant core on knots 430 through 432. The new positive squared scale $z$ is piecewise linear on all 435 original edges, and $m>0$ is a single optional constant. Each relative Gram matrix is multiplied by $m z(t)\rho(t)^2$. The common target stays fixed.

A directed lower extreme $L$ here means an **upper** bound on the smallest Rayleigh quotient, and a directed upper extreme $U$ means a **lower** bound on the largest. If $U>L>0$, the lower bound $(U-L)/(U+L)$ holds after **every** positive constant spatial rescaling of the original physical family. Taking both rays at a single time gives the same lower bound for all positive time-dependent spatial scales. Rays at distinct material sites are allowed at that time. The [whole-spectrum verifier](../scripts/r940_enclose_a_diameter_constrained_physical_torus_clock_and_price_exact_fixed_and_freely_scaled_whole_spectrum_rays.py) retains the directed denominators, the true log factor, the two directions and their times. It checks $m z(0)D_{\rm cap}^2$ against the squared diameter used in the independent fixed-target curvature proof. The sampled spectrum and any fully covered error window are separate outputs. Its inputs are the selected scale array and the original integer physical controls for the same matrix or harmonic repair.

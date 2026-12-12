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

## Allowing the inverse spatial matrix and the true initial diameter to vary together

Let $Q_t$ denote the positive squared spatial matrix. The physical world is $Q_t^{1/2}X_t$. Write $A_t=Q_t^{-1}$, let $R_t$ be an available rolling lower bound for the underlying $X_t$, and let $z=X_0(p)-X_0(q)$ range through all actual initial chords. For this particular candidate its new diameter satisfies $D^2=\sup_z z^TA_0^{-1}z$. The following are convex constraints in the complete initial and later inverse matrices, including the shared unknown positive scalar $s$:
\[
 A_0\succeq szz^T\quad(\text{each initial chord}),\qquad
 a_tI\preceq A_t\preceq h_tI,\qquad
 \begin{pmatrix}(10R_t)^2 a_t&h_t\\h_t&s\end{pmatrix}\succeq0 .
\]
Indeed the first inequality is equivalent to $s z^T A_0^{-1}z\le1$. The last gives $h_t^2\le(10R_t)^2a_t s$. Feasibility is therefore **equivalent to the complete affine transfer estimate**
\[
 R_t\frac{\sqrt{\lambda_{\min}(A_t)}}{\lambda_{\max}(A_t)}
 \ \ge\ D/10\qquad(\text{every }t).
\]
For the reverse implication use $s=D^{-2}$ and the actual extreme eigenvalues at each time. The underlying surface might have additional reach beyond that supplied by affine transfer. On an interval with one certified $R_t$ lower bound, linear interpolation of the inverse matrices, $a$ and $h$ preserves the displayed constraints. Initial and terminal signed material motions still require their own witnesses when their matrices change.

Given a finite outer convex hull $V$ for the initial surface positions, it suffices to check $A_0\succeq szz^T$ on all vertex differences of $V$. The matrix $zz^T$ is Loewner-convex in $z$. Separate Bézier convex hulls for both material cells can be used for a tighter initial diameter price. A single violated chord can be added as a cut in the construction stage. A final assertion about the entire diameter requires an outer bound on the unchecked pairs.

At a material point use the three-by-two tangent matrix $T$ of the underlying actual chart and fixed metric comparison matrices $0<L\preceq U$. The upper bound $T^TA^{-1}T\preceq U$ is exactly $A\succeq T U^{-1}T^T$. For a lower constraint, choose a three-by-two $Z$ with $Z^TT=I$. The condition $Z^TA Z\preceq L^{-1}$ suffices, and **existence** of such a $Z$ is necessary and sufficient for $T^TA^{-1}T\succeq L$. To see this, write $Z=Z_*+D$ with $Z_*=A^{-1}T(T^TA^{-1}T)^{-1}$. Then $D^TT=0$ and
\[
 Z^TA Z=(T^TA^{-1}T)^{-1}+D^T A D.
\]
All possible $Z$ have the form $T(T^TT)^{-1}+n b^T$, with $n$ a unit normal and $b\in\mathbb R^2$. Thus only two local normal components have to be updated to make this bound exact at a trial matrix. For fixed $Z$ the entire lower and upper bounds are affine matrix inequalities. The same formulas hold with $A=N/d$ for a positive scalar denominator by multiplying the two material windows by $d$. For a fixed diameter the affine range $aI\preceq N\preceq hI$ and $h^2\le (10R/D)^2 a d$ preserve the complete affine transfer estimate.

The harmonic interpolation between the two positive endpoint matrices, $Q_H(s)=((1-s)P_0^{-1}+sP_1^{-1})^{-1}$, gives a second explicit whole movie on the saved chart. On the first nonzero matrix edge the midpoint volume is strictly smaller than the arithmetic movie's, the signed endpoint witnesses stay the same, and the rolling bound follows above with $D$ unchanged. At every material and time $Q_H(s)\preceq P(s)$; compare the two by congruence using $P_0$. Across the entire moving edge, the exact smallest ratio of squared lengths is $\min_{\lambda}4\lambda/(1+\lambda)^2$, at $s=1/2$ when $\lambda\ne1$, and the largest ratio is one. These ratios compare the two physical movies to one another.

The [homogeneous spatial fit](../scripts/r940_release_positive_homogeneous_spatial_matrices_and_their_physical_clock_on_the_retained_ellipsoid_torus.py) uses the direct spatial matrix and a positive time denominator. At fixed error $e$, a whitened material direction $y$ contributes the signed affine rows
\[
 \pm y^TCy+[\pm(|y|^2-1)-e]d\le0,\qquad Q=I+C/d.
\]
It retains the endpoint matrices and uses exact integer semidefinite tests on the quantized time knots. Its independent check evaluates both eigenvalues from the literal new matrices. The inverse-matrix diameter formulation above additionally permits the initial physical matrix to move and requires the resulting endpoint witnesses to be repriced.

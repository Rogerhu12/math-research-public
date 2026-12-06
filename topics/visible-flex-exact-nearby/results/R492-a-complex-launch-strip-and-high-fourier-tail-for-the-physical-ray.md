# R492. A verified complex launch strip for both physical characteristic feet on the corrected threefold scalar annulus

## Proposition

Use the same 848-node scalar as [R490](R490-a-uniform-optical-chart-on-the-entire-848-node-R487-scalar-annulus.md), the exact R487 rotational metric at $\eta=0$, and its complete real control interval $|\lambda|\le0.000103$. Use physical angular coordinates of period $L=2\pi/3$. On the principal negative annulus let $F_{+,\lambda}$ denote the lifted positive characteristic from the first turning circle to the second. Its normalization here agrees with the lower-going formula displayed below. It extends holomorphically to $|\operatorname{Im}\theta|<0.00032$, has degree one on the quotient, and at the second circle satisfies
$$
 |\operatorname{Im} F_{+,\lambda}(\theta)|<0.01093,\qquad
 |F_{+,\lambda}(\theta)-\theta|<2.797.
$$
Reflection gives the same bounds for $F_{-,\lambda}(\theta)=-F_{+,\lambda}(-\theta)$. The scalar may be taken with the times of R490 or with the exact dyadic times in [R489](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md). The interval check allows each time to move by $5\cdot10^{-13}$ and each of the three input jet coefficients, independently, by $2^{-49}$.

Write $H(z)=z+\sum_{j=1}^{64} h_j\sin(3jz)$ using the base coefficients in the [physical one-label record](../notes/2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.json). Its real derivative is strictly larger than $.8629$. For any real $\alpha$ with $|\alpha|L/2\le.687$ define the genuine complex defect
$$
 E_\alpha(z)=\tfrac12[H(F_{+,\lambda}(z))+H(F_{+,\lambda}(-z))]-\alpha L/2 .
$$
It is even, periodic and bounded by $3.524$ on the certified launch strip. In its complex Fourier series $\sum_{j\in\mathbb Z} a_j e^{3ijz}$, the sum of absolute coefficients for $|j|>65536$ is less than $3.49\cdot10^{-24}$. On the half-width strip the exponentially weighted sum for $|j|>131072$ is less than $6.98\cdot10^{-24}$. These bounds are uniform in the entire control interval. The finite Fourier coefficients in the retained blocks still require evaluation for a small analytic defect. This proposition supplies neither an effective inverse to the entire central Jacobi problem nor an exact scalar solution.

## Complex flow in the material angle

Write $p=v_T$, $q=v_\theta$, $W=w_\lambda^2$, $u=(\log w_\lambda)_T$, $k=-u_T$, and
$$
 C=v_{\theta\theta}+up-W,\qquad
 M=v_{T\theta}-uq,\qquad D=2Wv-p^2-q^2 .
$$
Use the analytic branch of $\sqrt D$ positive on the real axis. The exact physical speed in real conformal time is $c=(-M+\sqrt{-k}\sqrt D)/C$. The coefficient $\sqrt{-k}$ is real and continuous up to the turning circles. Only the angular variable is extended. In particular no derivative of $\sqrt{-k}$ or holomorphic extension in time is used.

Here is the signed growth inequality used on a radial slab. For every real-coefficient analytic scalar $f$, write $f_R=\operatorname{Re}f(x+iy)$, $f_I=\operatorname{Im}f(x+iy)/y$, extending continuously across $y=0$. Then $f_I=\int_0^1\operatorname{Re}f'(x+isy)\,ds$. If $D_R>0$, write
$$
 d_R=\sqrt{(|D|+D_R)/2},\quad d_I=D_I/(2d_R),\quad
 X_R=\sqrt{-k}\,d_R-M_R,\quad X_I=\sqrt{-k}\,d_I-M_I.
$$
The quantity needed to bound imaginary growth is exactly
$$
 \frac{\operatorname{Im}c}{y}
 =\frac{X_I-X_R C_I/C_R}{C_R[1+y^2(C_I/C_R)^2]} .
$$
This quotient avoids bounding the imaginary part and then dividing an absolute error by a small $y$. The computational slabs cover the negative interval with total length less than $1.56257$, allowing the two end slabs to extend past the corresponding root. Bounds on their negative portions suffice. The two roots of R487 stay outside the support of this $\lambda$ column.

In a slab of length $d$ take a proposed width $r$, bound the displayed quotient by $A\ge0$ throughout $|y|\le r$, and check $s e^{Ad}\le r$ for its entering width $s$. Gronwall's inequality up to the first putative exit proves that all initial points in that strip survive the entire slab and exit with $|y|\le s e^{Ad}$. Local analytic dependence in this argument follows directly by Picard iteration in a slightly smaller angular disk. The denominator bounds give local angular Lipschitz continuity uniformly in time, including at the two roots. The compact real angular quotient and the successive slab enclosures cover the entire time interval. Periodicity and uniqueness give the degree-one lift.

## Interval computation

The [executable certificate](../notes/2026-12-06-e68bc6c3-amplitude-R492-complex-optical-foot-certificate.mjs) uses the R493 128-bit enclosures for $w^2,u,k$ on the entire real $\lambda$ interval, the published scalar reader, and the exact dyadic physical clock. The [receipt](../notes/2026-12-06-e68bc6c3-amplitude-R492-complex-optical-foot-receipt.json) records a V8 execution on the public input coefficients. The active region covers 369 consecutive radial polynomials. Each angular period has 512 intervals, and every complex point above one such interval is included.

For each mode the slab uses the Bernstein hull of its quintic value and the independent quartic Bernstein hull for its radial derivative. For example, if the two nodal jets are $(v,p,a)$ and $(V,P,A)$ at distance $d$, the middle quartic control is $5(V-v)/d-2(P+p)+d(A-a)/4$. Therefore small coefficients never depend on a difference between two rounded large Bernstein values. The control ranges include all the input changes stated above.

For each angular midpoint $x$, derivative order needed, and radial slab, Taylor-expand the complex angular polynomial through degree seven. The whole disk radius $b$ covers $|\operatorname{Re}(z-x)|\le L/1024$ and $|\operatorname{Im}z|\le r$. The linear real factor is bounded by $[-L/1024,L/1024]$, and the real quadratic factor by $[-r^2/2,(L/1024)^2/2]$. Higher real factors use $b^\ell/\ell!$. The remainder for one trigonometric term, after any angular derivative is taken, is at most its coefficient magnitude times $e^{3jr}(3jb)^8/8!$. This follows from Taylor's integral remainder on the straight segment to $z$. No material mode beyond those in the input has been discarded. The same enclosure for the next angular derivative gives the bound on $f_I$.

In the remaining signed arithmetic the elementary interval operations pad endpoints by $2^{-47}(|x|+10^{-290})$. Sines and cosines of reduced grid arguments are enclosed by a Taylor sum with error $10^{-27}$ followed by three doublings, and the midpoint error is explicitly tested against $2\cdot10^{-10}$. The signed trigonometric sums include a $10^{-9}$ coefficient allowance in addition to the full Bernstein uncertainty. This covers the grid trigonometry and the fewer than 140 floating products/additions for each signed sum. Exponentials are enclosed by a 23rd-order expansion after division by 32, followed by squaring. Candidate square roots are checked by squaring their endpoints. The cap of $2\cdot10^{-28}$ in the reduced exponential dominates the Lagrange error for the admitted arguments.

For the growing strip the computation obtained $\sum dA<3.531$, $-C_R>.5179$, $D_R>.6357$ and $|c|<1.789$ throughout the used tubes. The exiting imaginary height was less than $.0109270$. The real time length times the speed bound proves the displacement bound in the proposition. The label coefficient sum on that output strip is less than $.041428$, and $\sum 3j|h_j|<.1371$. Subtract the identity from each degree-one label before bounding its periodic part. This yields the uniform defect bound. Shifting the complex Fourier contour gives $|a_j|\le3.524e^{-.00096|j|}$, and summing the two geometric tails gives the quoted numbers. The checker uses the actual accumulated bounds before rounding them for the statement.

## How the missing finite defect enters

For every $\lambda$, the odd function $H_{\rm in}(x)=[H(F_+(x))-H(F_+(-x))]/2$ is a degree-one increasing real label. Indeed $H'>0$ and the real characteristic flow has positive derivative. Its exact residual in the positive equation $H(F_+(x))=H_{\rm in}(x)+\alpha L/2$ is precisely $E_\alpha$ above; reflection supplies the other equation. R493 separately singles out a parameter at which the actual rotation is $\alpha_{589}$. One may use a translated pair $F_+ +b,F_- -b$ in a posteriori conjugacy estimates. Its return is $F_-^{-1}\circ R_{2b}\circ F_+$. If a constructed conjugacy had the same irrational rotation as the untranslated return, then $b=0$: conjugating the untranslated return by its increasing circle conjugacy turns any strict ordering on this compact circle into a uniform strict inequality with the rigid rotation, and iteration separates the rotation numbers. Thus translation supplies a nonzero parameter column without a complex extension of the physical metric control. Quantifying the small retained defect and the resulting conjugacy norms requires further estimates on this same scalar. For the general quantitative single-conjugation framework see [Figueras, Haro and Luque, §3](https://arxiv.org/abs/1806.05517).

## First uniform real bound on the retained part

On the same parameter box the actual $E_{\alpha_{589}}$ satisfies $-.02320<E_{\alpha_{589}}(x)<.02278$ for every real $x$. The [two-sided checker](../notes/2026-12-06-e68bc6c3-amplitude-R492-uniform-real-label-defect.mjs) propagated the 128 equally spaced dyadic inputs in both directions of the enclosure order, with the whole control interval at every step. Each signed verification took 1678 accepted time steps. If $x_i\le x\le x_{i+1}$, the sum of the two increasing maps $H(F_+(x))+H(F_+(-x))$ is bounded below by the two certified lower endpoints at $x_i,-x_{i+1}$ and above by the upper endpoints at $x_{i+1},-x_i$, with the proper lift shift. The gridpoint bound is tighter and applies only at those inputs. The three-lines theorem now gives $\|E_{\alpha_{589}}\|_{|\operatorname{Im}z|\le.00016}<.286$. This preliminary all-parameter estimate is larger than the error observed in a fitted label at a selected control. The [short run record](../notes/2026-12-06-e68bc6c3-amplitude-R492-uniform-real-label-receipt.json) distinguishes both bounds.

## An infinite-dimensional neighborhood at a fixed metric

Fix any one of the metrics covered above, with its actual roots and its same $k$. On each certified complex tube suppose another real analytic angular field gives $\widetilde C,\widetilde M,\widetilde D$ satisfying
$$
 \max\{|\widetilde C-C|,\ |\widetilde M-M|,\ \max(1,\sqrt{-k})|\widetilde D-D|\}\le d,\qquad 0\le d\le10^{-5}.
$$
No angular truncation of these perturbations is required. Then both perturbed feet extend to the launch strip
$$
 |\operatorname{Im}\theta|<0.000159\,e^{-65000d}
$$
and their exiting imaginary parts have magnitude less than $.005464$. Thus $d=10^{-6}$ allows a width larger than $.0001489$ and $d=10^{-5}$ a width larger than $.0000829$.

Indeed, the two principal square roots of $\widetilde D,D$ have sum with real part at least $2\sqrt{.6357-d}$. Subtraction of the two speed quotients therefore gives
$$
 |\widetilde c-c|
 \le \frac{(1+1.789+1/(2\sqrt{.6357-d}))d}{.5179-d}
 <6.61d .
$$
The last strict inequality applies for $d>0$; the speeds coincide at $d=0$. In a certified slab, let $R_i$ be its proposed tube width and $s_i$ the admitted reference width. On the half tube the Cauchy derivative estimate yields $|(\widetilde c-c)'|\le 13.22d/R_i$. The speed difference is real on the real axis, so this bounds its imaginary part divided by the current imaginary height. Every $R_i$ exceeds $.00032$ and the sum of the slab lengths is less than $1.56257$. The accumulated additional exponent is therefore less than $65000d$ for $d>0$. Starting with the displayed width, the first-exit argument on successive tubes keeps the imaginary height below half the accepted reference bound $s_i$ at every endpoint and below $R_i/2$ during the slab. This also proves the claimed terminal width. For a different metric or moving turning times, the corresponding speed and time-domain changes require their own bounds.

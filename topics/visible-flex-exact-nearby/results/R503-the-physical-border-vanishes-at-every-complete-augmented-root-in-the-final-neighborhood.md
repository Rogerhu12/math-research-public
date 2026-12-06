# R503. The physical border vanishes at every complete augmented root in the final threefold neighborhood

Consider the second augmented equation of [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md), on the final threefold sphere with the real normalized scalar and metric jet bounds of that result at radius $\epsilon\le10^{-5}$ about $v_c+c$, $|c|\le10^{-8}$. Include the actual poles: allow the same regular metric germs and the additional weighted physical trace of at most $4\cdot10^{-8}$ at each cut from [R494](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md), with the cap solution selected by its full Dirichlet data. Assume a closed augmented root with both complete transmission conditions and $|\kappa|\le10^{-4}$. **Then $\kappa=0$.** In particular this scalar border introduces no new complete solutions on this neighborhood.

The integral proof below also prices the absolute, unsquared pairing in the normalization $d\mu=dA_\gamma/(2\pi)$. With the notation of [R502](R502-a-uniform-threefold-axial-field-and-two-energy-tests-for-the-physical-border.md), it gives
$$
 \left|\int e^j Z\,\operatorname{div}_\gamma X\,d\mu\right|>2.2611 .
$$
The concluding implication is applied to a complete augmented root, where the curvature and uniformizing estimates of R502 hold. This does not establish the existence of a zero, or the matching after implantation of the fixed open grip.

## Exact reference, true metric and physical tolerances

The final material scalar has degree seven in radial time, rising to degree nine on the central two-moment correction, and 96 angular modes. It is the balanced scalar with state SHA-256 *27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203* and material-time SHA-256 *86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8*. Its two metric parameters are precisely the binary64 values $4.061398403453756\,10^{-6}$ and $6.581255954053919\,10^{-7}$ in the order $(\eta,\lambda)$. To integrate over the whole solution neighborhood, use the already rigorously priced transfer to the single [R489 reference](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md). Its [848-node reader and seven source parts](../notes/2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs) were published at commit *7ec1490a90ab066971c31d3157945d885777a135*; reader blob *c9f0353c3c384dbe9a3e7c7b15205a2b08822c7b*. The [dyadic radial clock](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json) is blob *67e40c9419cebe69cb1ae46f61e500275150f963*. Every value, time derivative and time acceleration coefficient is in the physical $\cos(3j\theta)$ coordinate, $0\le j\le128$. Write $\bar v$ for the quintic Hermite interpolant of these data and $w_*$ for its R487 reference metric radius.

On the common physical clock R494 proves
$$
 |v_c-\bar v|<.000014254,\qquad
 \frac{|(v_c-\bar v)_\tau|}{w_c}<.000096762,\qquad
 \frac{|(v_c-\bar v)_\theta|}{w_c}<.000013190.
$$
The exact clock translation costs less than $10^{-8}$ in the previously priced normalized jets. The metric discrepancy satisfies $|\log(w_c/w_*)|<.00000568$. At a neighboring root write $V=2v$, $P=v_\tau/w$, $A=v_\theta/w$. Combining the R501 scalar and metric ball (including $c$) and rounding out gives the following boxes used independently on each cell:
$$
 .9999799\le w/w_*\le1.0000201,\qquad
 |v-\bar v|\le.0000401,\quad
 |P-\bar v_\tau/w|\le.0001301,\quad
 |A-\bar v_\theta/w|\le.0000401.
$$
For the first-derivative bounds the reference approximation is divided by the same unknown $w$, which ranges over its whole certified box. The factor $w_c/w\le e^{10^{-5}}$ is included before adding the true perturbation. Also $W=V-P^2-A^2>.63144$ throughout this ball by the full-real $W_c>.63157593$ and the $|\delta W|<.0001201$ [physical profile estimate](../notes/2026-12-06-e68bc6c3-amplitude-green-bulk-and-effective-profile.md). 

## Integrating angular values, density and energy jointly

Write $H_0$ for the specified positive compact-kernel convolution of the frozen piecewise linear [harmonic coordinate](../notes/2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json), blob *06884e98284f039250d88d3af7ae484ebe5567e4*. Here the mode count is 24, $h_0=5.436612632223241$ is the fixed binary64 value, and $F_0=\tanh(H_0-h_0)$. In the original material coordinates $\gamma=(g-dr^2)/r^2$ with $r^2=V$. Thus its density over $d\tau\,d\theta/(2\pi)$ and the quadratic energy density in those same coordinates are
$$
 \omega=\frac{w^2\sqrt W}{V^{3/2}},\qquad
 e(F_0)=\frac{(1-F_0^2)^2}{\sqrt{VW}}
 \big[V((H_0)_\tau^2+(H_0)_\theta^2)
       -(A(H_0)_\tau-P(H_0)_\theta)^2\big].
$$
The minus-square is the exact cofactor contraction; the same formulas apply to the nearby variable metric and scalar.

There are 847 closed radial intervals. On each use the six Bernstein value coefficients from the value/first/second jets at both ends; their first differences times $5/\Delta$ give the five controls for the physical time derivative. Split each fundamental $\theta\in[0,\pi/3]$ into 24 closed intervals. For $j<32$ the verified trigonometric ranges over the entire interval multiply each Bernstein ordinate; for $32\le j\le128$ add the complete norm of the remaining ordinates, with the factor $3j$ for an angular derivative. Taking the hull of all resulting Bernstein controls includes the full radial interval. The radius ranges use R489's true support-metric range function (source blob *bb513b3c054861d7c5d078fc589df174dc7dec5e*). In the northern region this function uses the true inverse square root of $.4175+.5825\cosh(2s)+.75\sinh(2s)$, with its joined metric normalization. The reflection and threefold rotation give all six equivalent sectors, so the normalized weight per angular interval in a radial panel is exactly $\Delta/24$. Each of the 20,328 closed cells uses the full boxes above, regardless of any correlations across cells.

For $H_0$ the observer encloses the raw mean minus/plus the sum of all 24 angular amplitudes on each endpoint row touched by expanding the time interval by $.002001$. This includes the entire kernel support, rounding at the material clock and the raw linear interpolants. For $(H_0)_\tau$ take the corresponding hull of the complete mean slopes minus/plus nonconstant slope sums. Bound $(H_0)_\theta$ by the maximum of the complete sums $\sum 3j|H_j|$ on those same rows. Positivity and unit integral of the kernel preserve all three hulls. The outer raw extension has unit mean slope and zero angular modes. The directed hyperbolic tangent uses the 160-bit exponential at the two endpoints. The sums use the outward binary64 arithmetic of the R489 interval kernel, including all products, angular tails, square roots, and additions. The only change to that earlier module is exposing its existing primitives for reuse.

## Complete cap terms and final inequality

On the two R484 caps in the indicated trace ball, $|\mu_{\rm Beltrami}|<.000204$ gives the conformal energy tensor norm at most $(1+.000204)/(1-.000204)<1.00041$. The total omitted $\gamma$-area, normalized by $2\pi$, is below $.000052$ by the [closed cap area bound](../notes/2026-12-06-e68bc6c3-amplitude-green-closed-area-and-killing-pairing.md). Consequently adding the two caps widens the integral of $F_0$ by at most $.000052$ and can only improve the lower bound for its squared integral. The [polar support proof](../notes/2026-12-06-e68bc6c3-R487-low-schur-true-green-polar-support.md) supplies the tensor bound on complete caps.

The exact continued $C^9$ profile still includes the adjacent P1 segment within one smoothing radius of a cut. The observer checks that the two endpoint row hulls on either side of the actual adjacent segment satisfy $|H-h_0|>5.35$, the entire raw slope there has magnitude $<1.01$, and its angular derivative has magnitude $<.001$. Up to distance $.002$ on the outer side of either cut we may therefore use $|H_0-h_0|>5.34$, $|(H_0)_\tau|<1.01$, $|(H_0)_\theta|<.001$. Beyond that collar the profile is affine of unit outward absolute slope and is moving away from its center. Each collar and infinite tail together have energy at most
$$
 1.00041\cdot16e^{-4(5.34)}
       \big[.002(1.01^2+.001^2)+1/4\big] .
$$
The positivity and symmetry of the kernel imply exact affine continuation past the smoothing support. Both caps contribute less than $.000001$ in total. Thus this estimate includes exactly the continued profile used in the augmented equation.

The complete [interval observer](../notes/2026-12-06-e68bc6c3-amplitude-d3-physical-profile-variance.mjs) and its [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-d3-physical-profile-variance-receipt.json) give
$$
 1.9102551<\int d\mu<2.0900936,\quad
 -.083057<\int F_0\,d\mu<.084604,\quad
 \int F_0^2d\mu>.60184146,\quad
 {\cal D}_\gamma(F_0)<1.64342564 .
$$
Subtract the square of the complete first moment divided by the complete area. The variance exceeds $.59809448$, and the same interval arithmetic gives
$$
 6e^{-.001314}\operatorname{Var}_\gamma(F_0)-{\cal D}_\gamma(F_0)>1.94040436 .
$$
Here even replacing the exponential by $.99868$ suffices. R502 yields $|\int F_0Y\,d\mu_R|\ge\sqrt{1.94040/6}$ for the true axial round coordinate. Its total profile/cut/measure error is less than $.0065$ after division by $a_0$, where $a_0>1.99947$. Hence the stated pairing bound $1.99947(2\sqrt{1.94040/6}-.0065)>2.2611$. The Kazdan–Warner identity on the closed metric forces $\kappa=0$.

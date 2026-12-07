# R575. Twenty-five complete material meridians at the matched two-phase solution

At one and the same [R571 physical solution](../notes/2026-12-07-e68bc6c3-R571-fixed-width-nonlinear-double-lock.md), the full material compression of the type-fixed ambient Gauss derivative to $j=0,\ldots,24$ is bijective, with inverse norm **less than 64921.163**. Each of its 25 coefficients ranges over the whole meridional $H^1$. The actual field has $C^2$ matching at both original polar cuts of width $2^{-15}$, satisfies the sixteen projected nonlinear radial equations and both material gauges, and has physical rotation $\alpha_{1693}$ and second phase $7/10$. The additional nonlinear residual in modes $16$ and above is still present.

The angular measure is $d\theta/(2\pi)$ and the physical modes are $\cos(3j\theta)$. Use the material $H^1$ norm and its dual, with Euclidean inputs $(16\dot\eta,\dot\kappa)$ and the two R565 normalized gauge outputs. The ambient field varies independently of the collar construction. Both actual cap maps include arbitrary intermediate angular modes and their means before compression. At this field their raw and natural conormal derivatives agree because the full slopes match. The R501 output is reanchored here, uses the [actual cutoff](../notes/2026-12-07-e68bc6c3-R571-ambient-material-head.md), and keeps the auxiliary column frozen at R497 and the true northern homothety column. The operator is bordered and need not be self-adjoint.

Use $A$ for this operator and $A_0$ for the R570 type-fixed reference. A first [global comparison](../notes/2026-12-07-e68bc6c3-R571-twenty-five-mode-complement.md) gave $\|A-A_0\|<.00013240766$ and a complementary inverse below 6643.638 away from at most one singular pair. The following index count settles that remaining scalar as part of the full operator. The associated nominal P1 singular value $.000082045452$ was computed separately and does not enter the proof. [Original signed elements](R570-twenty-five-material-modes-and-the-complete-nine-mode-schur-complement-at-the-four-mode-lock.md) · [New directed assembly and congruence](../notes/2026-12-07-e68bc6c3-R571-material25-local-inertia.py) · [Run and numerical receipt](../notes/2026-12-07-e68bc6c3-R575-matched-material-inverse-receipt.json)

## Elementwise comparison

Use the 19,601 elements of the original physical clock. On each element let $d,s,a,v$ be upper bounds on the absolute changes in $D,S,G,2kJ$ from the 577-row comparison above. Take maxima over every intersecting group, including both the ambient and crossing enclosures at a shell boundary. In the first and last elements include the matched patch bounds before taking maxima. For all $t$ outside the two fixed-width layers these are the coefficients of the complete corrected field comparison. Inside the layers also bound the geometric potential change by
\[
 2(.019)^2(3)(.157)[(1-.000026931/3.46)^{-3/2}-1]<4.00\,10^{-9}.
\]
Interior radial density and its angular derivatives need no truncation beyond the actual 25 test modes. The two cap comparison forms accommodate their full traces separately.

Define elementwise constants $k_r=d+s+m,\ k_a=a+s+m,\ k_v=v+m$ with $m=.000002055$. The quadratic form $\Gamma$ is the integral of $k_r|u_\tau|^2+k_a|u_\theta|^2+k_v|u|^2$. The common allowance includes the actual residual-potential fee $.000000863353$, the separate reference cutoff switch $10^{-8}$, the conservative reference primitive allowance $.000001177$ and the extra geometric patch value above. For the original symmetric cap model include $.000027687$ times the two squared cut $H^{1/2}$ norms. Together with the original cap enclosure this bounds the actual symmetric field form from both sides; the final operator has exact matched slopes. The finite amplitude column and the gauge rows retain their original orientations.

Put $h$ equal to the element length, $q=h/3.14$, $D_0=.0919088$, $\omega_j^2=1+9j^2$, $f_j=9j^2 k_a+k_v$. Model the signed forms by subtracting and adding $\Gamma$ *before* eliminating the zero-node fields on each element. The Schur form is the minimum over the affine fiber of zero-node extensions, up to the same sign convention on both comparisons. Thus the two Schur forms enclose the true one. The lower zero-node coercivity of either comparison in derivative norm is
\[
 D'=D_0-k_r-q^2 f_{24}>.0917
\]
on every element. Endpoint trace forms have no zero-node part.

For an affine mode with midpoint $u$ and slope $p$, the new direct bounds on the squared normalized slope and midpoint are $k_r+h^2 f_j/12$ and $f_j/\omega_j^2$. The cross term of its constant slope with the derivative of a zero-node function vanishes identically. By Poincaré the squared new coupling to the zero-node derivative unit ball is bounded by $q^2 f_j^2$ times its element $L^2$ norm squared. In the normalized variables these added weights are $v_d=q^2 f_j^2 h^2/12$, $v_v=q^2 f_j^2/\omega_j^2$. For either old signed Gram weight $b_i$ in the R570 lower Schur correction use instead
\[
 (1+t)D_0 b_i/D' + (1+1/t)v_i/D',
\]
with $t=.001$ on the two end elements and $.00010$ elsewhere. This is Cauchy–Schwarz on the exact original and new zero-node actions, retaining the original off-diagonal signed moments. The upper comparison drops the nonnegative Schur correction. Every direct bound and every altered signed band entry is assembled with the original 128-bit outward arithmetic. The comparison allows the actual latitude-varying perturbations on each entire element without needing their values at any node.

The true zero-node coercivity is also above $.0917$ directly from the whole field bound and $H^2=1+5185/(4549.86)^2$. The norm of the true zero-node solution to a unit affine field is at most $(.337062D_0+.000102064 H^2)/.0917<.3390$. Use $.34$. The two true reduced input columns are therefore bounded against the nominal columns by their individual old direct errors plus $.34$ times their old zero-node errors, with the nominal assembly width and the north homothety included as in R570. For the scaled amplitude add $1.342(.00008435)$ for the new complete column on the affine test and its zero-node lift. This bounds the two reduced differences by $.000193$ and $.000087$. The ratios, gauge rows and polar location are unchanged by this estimate. The cutoff field correction is inside $\Gamma$, not in the auxiliary column.

## Integer count and infinite radial reconstruction

The two outward bounds on the reduced physical input columns are $.000187867400$ and $.000085417037$. In the comparison arrows use the rounded $.000193,.000087$, with Young parameter $2^{-19}$. At shift $182\,2^{-22}$ the complete two real band congruences have 240 and 489811 negative pivots. Their four-dimensional border has one negative pivot. The count of **490052** is precisely $19602(25)+2$. The signed assembly, normalized reconstructed band entries, complete border rows and four-dimensional Schur residual cost less than $.0000259962045770$. The R570 extended-precision algorithm encloses every such entry, then applies a row-sum bound in the nodal mass. Its 64-significand-bit, noncontracted product audit and the common lower mass eigenvalue $>.00003203295$ apply unchanged to the new signed entries. Opposite pairing of the true singular dilation gives a true nodal gap $>.0000173959768195$. Five other tested shifts either had an extra negative pivot or a larger posterior than their shift. Their outcomes are in the same run.

Retain the $4.283\,10^{-8}$ radial parameter allowance once more. For the derivative-orthogonal decomposition into affine nodes and zero-node meridians use the [R565 reconstruction](R565-sixteen-material-modes-at-both-projected-rotation-locks.md). The zero-node forcing from both parameters costs at most
\[
 \sqrt{(.003389252/16+.00008435\,H)^2+(.000090317)^2}
       +H(4.283\,10^{-8}),\qquad
 s=\sqrt{5185}/4549.86,\quad H=\sqrt{1+s^2}.
\]
Upon dividing by $.0917$ it is below $\beta=.0035$. With $\alpha=.34$ as above, let $L(r)=\sqrt{1+H^2 r^2+2sr}$. The inverse radius from the two solution lifts and the independent zero-node solve satisfies
\[
 {L(\alpha)L(\sqrt{\alpha^2+\beta^2})\over
 .0000173959768195-4.283\,10^{-8}}+{H^2\over.0917}
 <64921.163 .
\]
The finite-step dilation supplies all nodes and both border variables. The positive zero-node inverse and the reconstruction supply every remaining meridional function.

Finally, decompose into the sixteen-mode field plus the two border variables, and the additional nine meridians $16,\ldots,24$. The first diagonal block is invertible at this same field by R571. The inverse of the resulting nine-mode Schur complement is exactly the orthogonal nine-mode compression of $A^{-1}$. Its norm is therefore also **below 64921.163**. This leaves the material frequencies above 24, their feedback across the retained field and the phase rows to be treated in the full problem.

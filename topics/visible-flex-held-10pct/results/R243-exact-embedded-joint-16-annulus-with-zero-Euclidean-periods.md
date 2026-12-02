# R243. An exact embedded positive-curvature annulus with both joint-16 angular traces and zero Euclidean periods

**Proved.** On the fixed marked metric 8cbc474e (original exterior c9ab1417) there is a $C^2$ embedded isometry of the entire annulus $a=9/500\le r\le b=1283/5000$, crossing all thirteen original macro windows that meet this interval. Its outer vertical Dirichlet trace has the 97 actual joint-16 words through frequency 192. All nonconstant coefficients of its inner trace are those of the actual joint-16 regular polar port. One scalar inner translation is free. The horizontal angular rotation is exactly one turn and both planar translations close. The proof finds the translation by strict opposite signs for actual continuous original subsolutions, not by identifying a numerical tolerance with zero.

The prescribed outer trace here is the finite physical trace obtained by transporting joint-16's own changed rim. Equality of its radial slope to a continued outer sheet, and equality of the resulting inner radial slope to the polar core, remain to be solved. The annulus uses neither the 5b22 boundary nor its finite field. It is one component of the closed-surface problem.

## New physical input and finite trial

Read the R242 signed control `parameters/keep-joint-polar-edge/joint-16.json` (SHA-256 ecd18c35cfc2ca7716a2a1756e7f919221bac42041e9382547195ea28894d15d), the 9ce5681d base raw and original metric packet acbedf77. Apply every signed change and check each final vertical word. Use the changed curve's own arclength and transport, with 1024 angular nodes, 224 shape modes, RK4 step at most .000035 to $b$, retaining 97 height and radial cosine words. The inner data use all six joint-16 polar controls. The concatenated outer height and slope words have SHA-256 9a056191c89e1046e28203eb60cd13b39966a81eaf213bac671a799761959178.

Divide each consecutive pair of the physical endpoints and original support endpoints into $\lceil10^6\Delta r/775\rceil$ equal material intervals. This gives 313 cells and 314 nodes. Use 256 angles in a material half-period. Each radial derivative in the physical Newton rows is differentiated from the five-point nonuniform cardinal interpolant. The three-point angular-average preconditioner uses the actual adjacent radii. The converged maximum unscaled original nodal residual was $2.805789454940477\cdot10^{-13}$. The sampled minimum concavity statistic was $.027656202185898912$ and the minimum vertical determinant $.9937783989736644$. The resulting physical end slope gaps against the two prescribed neighboring fields were $2.01911\cdot10^{-7}$ and $2.50423\cdot10^{-6}$; these values belong to this finite trial.

The relative nodal height array, in radial-major binary64 little-endian order, has SHA-256 b959ca6bbd2c63997c7ca86bfaee06aa000a756c434746f31c088967abdfd5d6. Retain the real cosine modes $0,2,\ldots,192$. At the ends impose the actual nonconstant height words as independent coefficients, without reconstructing them from the collocation grid. At every knot obtain the first and second radial coefficient derivatives from seven neighboring nodes. Interpret the three resulting binary64 arrays as exact dyadics, use the exact rational grid, and take the unique physical-radius quintic sharing these two derivatives at either end of each cell. The resulting $C^2$ trial has 314 by 3 by 97 words, SHA-256 04fd544ed92b1c2016991e381716fa369d67da5c5d00f62f12bf43f17bd8037b. The ordered rational-pair grid has SHA-256 0d923d08dc744d784075b2c2d9978706c7b838bdafcf2480104b6a554cffa7e0 under the source's compact JSON/newline convention. Negate the vertical height to work on the convex branch and denote it by $U$. Its constant vertical origin is immaterial to the following derivatives. Restore the original sign and origin at the end.

## Whole-cell residual and a radial strict subsolution

Use $E=1+w^2,\ p=rww',\ Q=p/(Er^2)=EK$, and abbreviate
$$ s=U_r,\quad A_0=U_{rr},\quad T=U_\theta,\quad H=U_{\theta\theta},
       \quad C_0=U_{r\theta},\quad D=1-s^2/E-T^2/r^2.$$
As in R240, $F_U=E(\det_g\nabla^2 U-KD)$. Direct expansion gives the signed polynomial
$$
 N=Er^4F_U=Er^2 A_0H+r^3 A_0s-prsH
    -E(r C_0-T)^2-pr^2+pT^2 .
$$
Put $B_n=(EH+rs)/r^2$ and $J_n=(r^2A_0-pH)/r^2$. For a radial perturbation $\phi$, with $y=\phi'$ and $d=y'$, the exact equation is
$$ E F_{U+\phi}=EF_U+(y/r)J_n+d(B_n+y/r). $$
In particular $B_n+y/r$ is $E$ times its tangential Hessian eigenvalue. The two quadratic terms in $y$ in $F$ cancel.

Here is how the finite computation controls the **continuous** functions. In a cell $T_c=(r-l)/(h-l)$, write the quintic in radial powers. Its coefficients are interval operations on the exact two knot radii and six dyadic jets of each harmonic. Scalar operations and trigonometric construction use outward integers with scale $2^{240}$. On a fixed support, $w$ has degree at most 11, so $E,p$ have degree at most 22. The radial degrees of $N,r^2B_n,r^2J_n$ are at most 32; in doubled material angle their trigonometric degrees are at most 192. This includes every product harmonic.

For every cell evaluate these three signed quantities on 1024 equally spaced nodes of the doubled angle and 129 Chebyshev–Lobatto nodes in the cell; reflection halves the angular work. For a trigonometric polynomial of degree $m$, $\|P''\|_\infty\le m^2\|P\|_\infty$ by Bernstein's inequality. At a maximum of $|P|$ the signed derivative vanishes. Hence sampling at $n$ equally spaced nodes bounds its full norm by the sampled maximum divided by $1-(m\pi/n)^2/2$. The substitution $T_c=(1-\cos\tau)/2$ gives the same result for a radial polynomial of degree $d$, with $2\cdot128$ full-circle nodes. The approximate Chebyshev node displacement in $T_c$ is at most $2\cdot10^{-15}$; the ordinary interval Markov inequality costs at most $4\cdot10^{-15}d^2$ times its full norm. The product of the two resulting factors is below 1.5 even for the conservative $d=40,m=192$. Apply this rule directly to $N$, and to each of $r^2B_n,r^2J_n$ after subtracting the midpoint of its sampled extremal values. This proves signed full-cell enclosures as well as an absolute residual bound.

For precision, all cosine/sine grid representatives come from the outward half-angle/double-angle recurrence and have checked absolute error at most $10^{-15}$. Conversion of each exact radial power/Fourier coefficient to a representative checks error $\le10^{-15}|c|+2^{-166}$. Each complete angular sum contains at most 97 terms, followed by at most five radial Horner multiplications. With binary64 unit roundoff $2^{-53}$, their combined absolute error is bounded by $10^{-11}$ times the sum of all absolute representatives for that field on the cell, plus $10^{-44}$; this includes trigonometric rounding and the coefficient conversions. For example the ordinary $k$-operation summation/product factor is bounded by $k2^{-53}/(1-k2^{-53})$ at $k<220$. The verifier sums absolute coefficients with a $1+10^{-10}$ guard. At each radial sample the true signed $r,E,p$ are evaluated with the same integer intervals before obtaining representatives. The source propagates $(M,e)$ for each last scalar operation, with $M$ bounding representative magnitudes and $e$ absolute error. Multiplication adds $M_1e_2+M_2e_1+e_1e_2+10^{-15}M_1M_2$, addition adds $e_1+e_2+10^{-15}(M_1+M_2)$, and both positive bounds are rounded upwards with the explicit guard. These operations match the signed polynomial factors. The maximum resulting evaluation error for $N/l^4$ is below $8.44\cdot10^{-12}$.

On all 313 complete cells the maximum upper bound for $|E F_U|$ is $4.792817\cdot10^{-5}$, the smallest lower bound for $B_n$ is $.15263962$, and the maximum upper bound on $\max(J_n,0)$ is $.56783847$. Bounds for each actual cell are retained separately.

Start $y(b)=-2\cdot10^{-7}$ and proceed inwards. On a cell $[l,h]$ select a constant positive $d$ in units $10^{-12}$ and set $y(l)=y(h)-d(h-l)$. If $L_B,H_J,M_F$ are the just-certified cell bounds, put $v=y(l)/l$. Require
$$
 L_B+v>0,\qquad vH_J+d(L_B+v)-M_F\ge10^{-7}.
$$
The source increases $d$ until both inequalities are verified by directed integers and records all 313 slopes. Since $v\le y(r)/r<0$ throughout the cell, they prove the original strict determinant inequality on each side of every knot. The least certified values of the tangential and determinant guards are respectively $.15263863$ and $1.0074009\cdot10^{-7}$. The inner slope lies between $-.000137760$ and $-.000137758$. The trial gradient before adding $y$ is less than $.0806580$, by direct bilateral absolute sums for each cell's quintic first derivatives.

Extend $y$ linearly just past both ends and mollify it with a sufficiently narrow positive even kernel. It stays unchanged near the endpoints. At each knot both limiting $d$ values satisfy the strict inequality, so every convex combination satisfies it there. The old continuous $y,B_n,J_n,F_U$, compactness of the angular circle, and finitely many knots imply the mollification preserves strictness on the entire annulus. It also preserves positive tangential Hessian. Choose $\phi(b)=0$. The unsmoothed $\phi(a)$ is about $2.48615\cdot10^{-6}$; the smoothing change in this value may be made arbitrarily small.

## Opposite original rotations and an embedded isometry

Set $k(b)=0,\ k'=w>0$ and $t_+=-y(a)/w(a)<.018923$. For $0\le t\le t_+$ the barriers $V_t=U+\phi+t k$ are strictly convex and $F_{V_t}>0$. At $t=0$ this follows from the tangential and determinant guards and $D>0$. For increasing $t$ use the positive mixed-determinant bound from R240 and $|\nabla k|<.071$; the mixed coefficient is positive since $|\nabla V_0|,|\nabla k|<.1$. All these barriers have gradient less than $.082140$ by the complete coefficient bounds, $|y(a)|$ and $.071t_+$.

For each $t$ apply R240's positive Monge–Ampère Dirichlet theorem with this actual subsolution and its boundary heights. The same endpoint collars, $C^{2,1}$ fixed physical profile, uniform strictly positive determinant, geodesic exit, and smooth approximation argument give one convex $C^{3,\alpha}$ exact $v_t$ with $|\nabla v_t|_g<.082140$. Interior comparison gives $v_t\ge V_t$. At the outer end $(v_t)_r\le(V_t)_r$ and at the inner end the opposite inequality holds. The true mean rotation $1+\sigma_t=\langle\Omega(v_t)\rangle$ is independent of radius. For fixed boundary height it increases with convex radial slope, since
$$
 \partial_s\Omega=\frac{s+E(U_\theta/r)_\theta}{(ED)^{3/2}}>0
$$
along the segment between the two convex boundary slopes.

The two endpoint checks use the actual quintic traces, independently of the interior residual computation. For $\tau=U_\theta/r,\ \tau'=\partial_\theta\tau$ and the indicated constant addition to $s$, integrate $\Omega=(1+s\tau'/(1-\tau^2))/\sqrt{ED}$ on the whole circle. If $S=\|s\|_1^2/E+\|\tau\|_1^2$ and $T_0=\|\tau\|_1^2$ in the bilateral angular Wiener norm, the omitted binomial and geometric sums beyond power eight are bounded by $S^9/(1-S)$ and $T_0^9/(1-T_0)$. In multiplying use the full norms of the other factors. The retained product has degree at most $(4\cdot8+2)96<4096$ in doubled angle. Its exact integral equals its 4096-node trapezoidal mean. The source evaluates the untruncated function at these nodes with directed intervals, adds twice the product truncation error for its integral and mean, and subtracts one. It obtains
$$
 \begin{split}
 -1.22863604\cdot10^{-8}&<
 \langle\Omega(V_0)(b)\rangle-1<-1.22863583\cdot10^{-8},\\
 1.3095878\cdot10^{-9}&<
 \langle\Omega(V_{t_+})(a)\rangle-1<1.3095900\cdot10^{-9}.
 \end{split}
$$
Indeed the first slope is $U_r(b)-2\cdot10^{-7}$; the second is exactly $U_r(a)$. Hence $\sigma_0<0<\sigma_{t_+}$. The common estimates of R240 give continuity by compactness and uniqueness, also on the two boundary circles. The outer trace is fixed and the inner height decreases strictly with $t$; R240's exact positive cofactor energy, or its boundary Hopf argument, gives strict increase. There is exactly one $t$ in this bracket for which $\sigma_t=0$.

At this parameter write $v=v_t$. The original horizontal metric $g-dv^2$ is flat and positive definite. Radial uniqueness of its developing frame leaves just its angular holonomy. The actual data and solution are even and $\pi$-periodic; a half-period of the horizontal frame turns by $\pi$, so the two half-period tangent integrals cancel. The horizontal development $Y$ is single-valued, as is the exact immersion $(Y,v)$. The isometry induced by a half-period on the connected developing plane is $Y\mapsto -Y+2c$ for one **constant** center $c$.

For global embedding one can check star-shapedness from the same estimates. Put $\eta=.083^2$, so $|\tau|^2+s^2/E<\eta$. Convexity implies $s+E\tau'>0$, of mean $\langle s\rangle>0$ bounded by $\sqrt{E\eta}$. The exact identity
$$ \Omega=\frac{\sqrt D}{\sqrt E(1-\tau^2)}
  +\frac{s(s+E\tau')}{E^{3/2}(1-\tau^2)\sqrt D}$$
gives $\langle|\Omega-1|\rangle<.015$ using $1<E<1.005$, $D>1-\eta$. In detail the first factor's departure from one is at most $\max(1-\sqrt{(1-\eta)/1.005},1/(1-\eta)-1)$ and the absolute mean of the second is at most $\eta/(1-\eta)^{3/2}$. The even $\pi$-periodic derivative $\Omega-1$ has zero mean; its primitive from zero vanishes also at $\pi/2$ and is bounded in magnitude by $\pi\langle|\Omega-1|\rangle/4$. Choose the polar phase at each radius accordingly. The horizontal angular tangent $Y_\theta/r$ differs from the matching unit circular tangent by less than $.0154$, including $1-\sqrt{1-\eta}$. Integrating over a half-circle and using the same $c$ shows $|(Y-c)/r-e_r|<.0242$. Thus $\det(Y-c,Y_\theta)/r^2>.959$ and each circle is star-shaped of winding one. The horizontal radial Jacobian has the positive orientation and magnitude $r\sqrt{ED}$. At fixed projected polar angle the projected radius therefore increases strictly with $r$. This proves global embedding.

## Bounds on both actual normal derivatives

Write $v$ for the exact zero-period solution in the convex height convention. Its boundary heights are $U(b,\theta)$ and $U(a,\theta)+m_*$. The scalar $m_*$ and the entire Neumann traces obey
$
 -1.639\,10^{-7}<m_*<2.487\,10^{-6},\qquad
 |v_r(a,\theta)-U_r(a,\theta)|<1.37760\,10^{-4},
$
$
 -1.3088\,10^{-5}<v_r(b,\theta)-U_r(b,\theta)<2.0863\,10^{-6}.
$
Restoring the physical sign, the supremum distances from the prescribed polar-core and transported-rim slopes are respectively less than $1.380\,10^{-4}$ and $1.776\,10^{-5}$.

Here is the comparison on the full material annulus. Write the earlier backward correction as $\phi_N$, with $\phi_N(b)=0$, $y_N=\phi_N'<0$, $d_N=y_N'>0$. On every cell the full signed calculation also gives $J_n>.07735773$. To see the additional lower bound, take the constant radial and angular coefficient of $U_{rr}$, and subtract the sum of absolute values of every other coefficient in the local unit radial coordinate. Subtract the interval upper bound of $|p|\sum|H_{ij}|/l^2$ on the same original polynomial branch, where $l$ is the left radius. This encloses $J_n=U_{rr}-pH/r^2$ over all angles and radii. The resulting minimum lower endpoint is $.0773577339744\ldots$. The calculation encloses each converted dyadic coefficient with $10^{-15}$ relative plus $10^{-44}$ absolute radius. The directed coefficient conversion test in the original verifier implies that enclosure.

Construct two forward corrections $\phi_j(b)=0$, with initial slopes $y_0(a)=0$, $y_1(a)=.000011$ and nonnegative increasing slopes. On each cell $[l,h]$ take the first accepted positive $d=y_j'$ from the recurrence in the source. For $F_{\max}$ and $B_{\min}$ from the original continuous certificate it enforces
$
 d\big(B_{\min}-(y_j(l)+d(h-l))/l\big)-F_{\max}\ \ge 10^{-7}.
$
Since $J_n>0$, both $U+\phi_j$ and $U-\phi_j$ have strictly positive tangential Hessian. The first has $EF>0$ and the second $EF<0$, by the exact signed radial correction formula. The endpoint slopes and quantities $A_j=-\phi_j(a)=\int_a^b y_j\,dr$ are
$
\begin{array}{c|cc}
j &y_j(b)&A_j\\ \hline
0&2.0861781928\,10^{-6}&1.6380427831\,10^{-7}\\
1&1.3087188938\,10^{-5}&2.7885387863\,10^{-6}.
\end{array}
$
These are rounded outward when used in the bounds above. Constant-curvature pieces can be smoothed at the finitely many interior joins, keeping the endpoint slopes unchanged and the areas within $10^{-11}$. Indeed join in disjoint small neighborhoods using convex interpolation of the two neighboring $d$ values; the residual and corrected tangential Hessian at the join are affine in $d$ with strict common margins. Local symmetric mollification of the continuous piecewise linear $y$ leaves it unchanged outside those neighborhoods. The same observation applies to the backward barriers.

The relative height $-A_0$ lies in the original existence interval. In fact its upper endpoint is $\phi_N(a)<2.487\,10^{-6}$, and the interval length is at least $|y_N(a)|(b-a)>3.28\,10^{-5}$, since $w$ increases. At $m=-A_0$ compare with $U+\phi_0$. The solution has inner slope at least $U_r(a,\theta)$, so its true angular rotation is positive by the signed inner computation. The original backward comparison gives negative rotation at $m=\phi_N(a)$. Strict monotonicity places $m_*$ between these heights.

For the inner slope additionally use $U-\phi_N$ as a strict supersolution. Its signed increment equals minus the subsolution increment plus $2d_Ny_N/r<0$. Translate $U\pm\phi_N$ by constants to touch the exact inner height. Their outer heights have the required order because $-\phi_N(a)<m_*<\phi_N(a)$. The inner one-sided derivative inequalities therefore enclose $v_r$ between $U_r+y_N(a)$ and $U_r-y_N(a)$. For the outer slope compare with $U+\phi_0$ from below and $U-\phi_1$ from above, with their unaltered common outer height. Their inner heights enclose $m_*$ by the two area bounds. These comparisons only use the supersolution inequality at a contact where the Hessian dominates the positive solution Hessian. Taking outer one-sided derivatives proves the two signed bounds. Finally, the sums of absolute differences of the actual dyadic cosine slope coefficients between $U$ and the neighboring physical ports are less than $2.081171\,10^{-7}$ and $4.670406\,10^{-6}$ in the common sign convention. Adding them gives the stated physical bounds.

## Reproduction

In `scripts/resume_980f70e5/`, run the following commands with Node. The large witness and receipt are generated outside the repository.

```sh
node joint_positive_height.cjs parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json parameters/keep-joint-polar-edge/joint-16.json WITNESS.json
node joint_positive_annulus_guard.cjs WITNESS.json parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json CERTIFICATE.json
node joint_positive_ports.cjs WITNESS.json parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json CERTIFICATE.json PORTS.json
```

The first command generates the new nonlinear field and finite defining words. The second checks their SHA-256 identities, all 313 radial cells, both true boundary rotations, all barrier slopes and the common gradient bound. The theorem concerns these joint-16 physical boundary heights and its one free relative vertical translation. The last command checks the two Neumann comparisons, the actual 21-word polar port, and the complete original cell certificate. Its physical bounds permit a nonzero slope gap. The full closed family and its reach require additional work. The reported defining hashes were reproduced in the hosted V8 evaluation. Node.js v24.22.3 on the recovered x86 host generated different last bits in the transported edge. The strict word checks distinguish those outputs.

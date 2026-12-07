# Actual first Newton Hessians on the complete cut-to-cut radial interval

Let $z,\delta\eta,\delta\kappa$ be the actual smooth-state Newton correction at either negative-quintic comparison field $v_b-q_m+\Gamma a_m$, in the finite physical angular space $E_m$, $m=3,7$, with every radial degree of freedom, the full R484 endpoint graphs, the R539 primitive boundary rows, and the two prescribed material gauges. Use the corresponding R540 control values, metric $w_b e^\Gamma$, and zero additional $\eta,\nu,\kappa$. The exterior column is frozen at the positive-quintic R540 input. The two phase values were proved for that input. The linear estimates here use the negative-quintic field. See the [physical source sign and shooting coordinates](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md).

On the **entire annulus between the original polar cuts**, each of the three actual orthonormal Hessian components of $z$ is bounded by $9.0080\,10^{-6}$ for $m=3$ and $5.5330\,10^{-5}$ for $m=7$. The three normalized metric increments from the actual $\delta\eta$ are bounded by $3.52849\,10^{-7}$ and $6.93393\,10^{-7}$, respectively. These are strong bounds for this particular linear solution, including its actually nonzero polar source; they do not assert a solution of the remaining nonlinear weak equations. The polar graphs enter through their complete physical outputs, while the displayed strong field bounds stop at the two cuts.

## Continuous middle coefficients

Use the common interval $[2.39,8.919690529955187]$ in the original material time, overlapping both [exterior collar estimates](2026-12-07-e68bc6c3-R539-outer-polar-strong-recovery.md). Its 96 groups comprise 12345 closed physical time intervals. The [metric evaluator](r508_physical_material_integral/middle-radial-green-metric.mjs) gives $w,u,k$, the physical log-amplitude $g$ and its derivatives $g',g''$ from the true R487 oracle. The [balanced field evaluator](r508_physical_material_integral/middle_radial_green_coefficients.py) retains the selected degree-96 meridional trial. In the interior of the balancing window the two acceleration polynomials in its normalized coordinate $x$ are $x^3(1-x)^3$ and $(2x-1)x^3(1-x)^3$. These are integrated once and twice from the southern endpoint to obtain, respectively, the actual slope and value additions. Beyond the window the exact affine and constant tails are retained. The calculation uses all angular Fourier coefficients on 256 closed angular boxes with their physical Möbius derivatives. It includes the true $q_m$ componentwise enclosures, the two selected moderate shells and both original physical controls, with the sign-symmetric uncertainties enclosing the whole smaller rectangles.

For $v$ the base field of the derivative, put $p=v_\tau$, $a=v_\theta$, $(X,M,C)=(B_{ss},B_{s\theta},B_{\theta\theta})$, $B=\nabla^2v-g$, $J=W^{-3/2}, V=2K+3F/W$. At each fixed meridian the smallest eigenvalue of the projected radial coefficient $P_m(-CJ)$ is at least $D=\inf_\theta(-CJ)$. Direct differentiation of $w^2FJ$ gives, before dividing by $D$, the absolute strong coefficients of $z_{\theta\theta}$, $z_{\tau\theta}$, $z_\tau,z_\theta,z$:
$$
 |JX|,\quad 2|JM|,\quad |J(u(X-C)+Vp)|,\quad
 |J(2uM+Va)|,\quad w^2|JV|.
$$
In the receipt their angular maxima divided by the same meridian's $D$ are denoted $b_x,b_m,b_t,b_a,w^2b_v$. The complete pure metric column divided by $w^2$ is
$$
 \mathcal A=
 J\left\{\frac{Wg''+[p(X-C)+2aM]g'}{w^2}
   +g[-2(X+C)-4Kv+F(-2-3(2v-W)/W)]\right\}.
$$
The projected inverse costs $1/D$ in $L^2_\theta$ without commuting the projection with any reciprocal. The frozen external column in the same normalization has magnitude below $11$ by R536/R517 ($v_b>.315$, $\sqrt{W_b}<2.105$, $|Z_{\rm KW}|\le2$ and the frozen-weight ratio at the present nearby field). Thus write $b_\eta=\sup_\theta|\mathcal A|/D$, $b_\kappa=11/D$.

Off the compact support the density can be obtained from the strict original $|F_b|\le1.885\,10^{-9}$ and the determinant identity after adding $q_m$. With $\epsilon_H=1.006\,10^{-9}$ for each of the three changes of Hessian, the upper numerator for $|FJ|$ there is
$$
 J_{\max}\,1.885\,10^{-9}+
  (\|CJ\|_\infty+\|XJ\|_\infty+2\|MJ\|_\infty)\epsilon_H
  +2J_{\max}\epsilon_H^2+J_{\max}|K|_{\max}|\Delta W| .
$$
This expression uses the final $X,M,C$ in the cofactor and the quadratic term with the corresponding reverse expansion. Here $|\Delta W|$ is bounded by $2(2.849424\,10^{-12})+2(1.514)(2.047814\,10^{-11})+2(.514)(2.436719\,10^{-12})+10^{-20}$. On the compact union use its [true projected strong prices](2026-12-07-e68bc6c3-R540-first-order-physical-foot.md) $5.59948\,10^{-9},5.52433\,10^{-9}$. Denote the resulting upper for $\|P_m FJ\|_{L^2_\theta}$ by $f_0$. Crossing groups take the larger of the two prices.

## A local meridional slope from the actual energy and strong equation

All interval estimates below are for the actual smooth linear field. Let $n=3m$, and use its [measured true product-norm bound](2026-12-07-e68bc6c3-R539-signed-first-projection.md), $E=2.259053\,10^{-9},4.439324\,10^{-9}$. Write $I=[a,b]$ for a union of consecutive coefficient groups. From the strong equation, orthogonal physical projection and $\|\partial_\theta h\|_2\le n\|h\|_2$ on $E_m$, one obtains
$$
 \|z_{\tau\tau}\|_{L^2(I\times\mathbb S^1)}
 \le E \left[
  \|w^2 b_v\|_\infty^2+
  \|n b_x+b_a\|_\infty^2+\|n b_m+b_t\|_\infty^2+
  \|w^2 b_\eta/16\|_{L^2(I)}^2+\|w^2 b_\kappa\|_{L^2(I)}^2
 \right]^{1/2}+
 \|w^2 f_0/D\|_{L^2(I)}=:A_I .
$$
Indeed $E^2$ bounds the sum of the three squared material field norms and both squared parameter coordinates. Only the true strong source, not an arbitrary weak distribution, enters this estimate. There is no point source at the primal amplitude anchor; the two gauge evaluations constrain the field itself.

Put $P(t)=\|z_\tau(t)\|_{L^2_\theta}$. On $I$ both of the following hold:
$$
 P(t)^2\le E^2/(b-a)+2EA_I,\qquad
 P(t)\le E/\sqrt{b-a}+
 \frac{\sqrt{(t-a)^3+(b-t)^3}}{\sqrt3\,(b-a)}A_I .
$$
The first inequality integrates the derivative of $\|z_\tau\|_2^2$ starting at a point of at most the mean square. The second subtracts the vector average of $z_\tau$ and uses the exact triangular integral kernel. Its squared norm is $[(t-a)^3+(b-t)^3]/[3(b-a)^2]$. The maximum of the cubic sum over any covered group occurs at an endpoint. Evaluate these inequalities on every containing union and keep the smallest upper bound for that group.

For each nonzero angular harmonic of frequency $k$ the minimum full cylinder energy with prescribed interior value is at least $k[\tanh(kt)+\tanh(k(L-t))]|z_k(t)|^2$ with its corresponding angular mass. In this middle interval both distances exceed $2.389$. Hence $\||D_\theta|^{1/2}z^\circ(t)\|_2<.707108E$. This supplies the mixed norms $\|z_\theta\|_2\le.707108\sqrt n\,E$, $\|z_{\theta\theta}\|_2\le.707108n^{3/2}E$; the mean is retained in $\|z\|_2\le1.000008E$. Insert these and the checked $P(t)$ into the same pointwise strong equation to bound $\|z_{\tau\tau}\|_2$. For angular maxima use $\sqrt{2m+1}$ on the whole field, $\sqrt{2\sum k^2}P(t)$ on $z_{\tau\theta}$, and $.707108E\sqrt{2\sum k^3}$ on $z_{\theta\theta}$. The three physical Hessian components have numerators $z_{\tau\tau}-uz_\tau$, $z_{\tau\theta}-uz_\theta$, $z_{\theta\theta}+uz_\tau$ and denominator $w^2$.

| $m$ | $\sup\lvert z\rvert$ | $\sup\lvert z_\tau/w\rvert$ | $\sup\lvert z_\theta/w\rvert$ | meridional Hessian | mixed Hessian | circular Hessian |
|---:|---:|---:|---:|---:|---:|---:|
|3|$5.977\,10^{-9}$|$1.541\,10^{-7}$|$4.843\,10^{-8}$|$9.0080\,10^{-6}$|$4.5534\,10^{-6}$|$2.5025\,10^{-6}$|
|7|$1.720\,10^{-8}$|$5.987\,10^{-7}$|$2.056\,10^{-7}$|$3.7550\,10^{-5}$|$4.0223\,10^{-5}$|$1.9451\,10^{-5}$|

The [directed scalar evaluator](2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs) calculates the radial windows from the [actual coefficient receipt](2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json); its [result](2026-12-07-e68bc6c3-R539-middle-radial-jet-receipt.json) includes the locations of all maxima. Joining the two previously measured polar collars gives the whole-annulus estimates above. For the physical amplitude multiply $E/16$ by $2499.092$ from the [actual three metric jet bounds](2026-12-07-e68bc6c3-R487-particular-metric-and-tangential-jets.md).

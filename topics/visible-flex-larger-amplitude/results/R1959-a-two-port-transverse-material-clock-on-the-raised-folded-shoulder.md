# A two-port transverse material clock on the raised folded shoulder

**Status.** The construction below produces the true closed material labels on both open collars. It gives a sufficient quantitative whole-shoulder metric test when the stated error bounds hold. It uses the raised polar disk and the stationary four-turn belt of R1951.

Let $P(u,q)$ be a spatially $C^2$ immersed annulus, in a preliminary smooth periodic chart with the two actual collar images and both physical jets already present. Assume $P_q$ is nonzero and all coordinate curves are embedded. Define
$$
 v=|P_q|,\quad T=P_q/v,\quad e=P_u\cdot T,\quad
 W=P_u-eT,\quad a=-e/v,\quad \boldsymbol\kappa=T_q/v .
$$
Starting from the actual constant-speed material angle $Q$ on the belt, solve
$$
 X_u=a(u,X),\qquad X(0,Q)=X_0(Q),\qquad
 J_u=a_q(u,X)J,\qquad J(0,Q)=X_0'(Q)>0 .
$$
The orientation-preserving flow of a periodic $C^1$ scalar vector field exists on the whole compact strip and gives $J=X_Q>0$. In the new chart its two position derivatives are $W$ and $JvT$. With $A=|W|$ and $R=Jv$ the metric is exactly $A^2du^2+R^2dQ^2$. Evaluating every Eulerian field along this actual flow gives the signed accumulation law
$$
 \partial_u\log R=a_q+(v_u+av_q)/v=-\boldsymbol\kappa\cdot W .
$$
It involves no division by latitude curvature. In particular localized contributions of opposite sign can cancel between two latitudes; the relevant error is their integral along the material trajectory. If $r(u)$ is the physical latitude length divided by $2\pi$, then
$$
 I(u,Q)=\log\!\frac{R(u,Q)}{r(u)}
 =\int_0^u\left[-\boldsymbol\kappa\cdot W-\frac{r'}r\right](s,X(s,Q))\,ds,
$$
where the second integrand depends on $s$ alone and the ratio at $u=0$ is one.

The true inner disk angle reached by the trajectory is an orientation-preserving degree-one circle map $\sigma(Q)$. It is constant along each characteristic throughout the **open** genuine disk collar, since disk polar rays are perpendicular to its circles. The same statement holds for the original label in the open belt collar. Put $\delta=\langle\sigma(Q)-Q\rangle_Q$ on any lift and $d(Q)=\sigma(Q)-Q-\delta$. Take a smooth nondecreasing $w(u)$ equal to zero and one on neighborhoods of the outer and inner mouths respectively. Use the final material angle
$$
 V=Q+w(u)d(Q),\qquad S=V_Q=(1-w)+w\sigma'(Q)>0 .
$$
This is a genuine material parametrization for every radius. It gives the required action on both collars; at the disk only the fixed angular origin $\delta$ changes, which commutes with the entire sliding circle. Re-register the chart on the disk by this same constant across its open collar. Since $\sigma$ is one fixed terminal map and $w$ is constant on the collars, the registration preserves the true spatial two-jet gluing, including flat parts. For a time family at the stated spatial regularity choose all lift origins continuously. On the stationary reference the material movie is obtained simply by translating this one $V$ chart. The original physical regularity must be used when differentiating the flow twice; for the constructions here the charts have at least $C^3$ before the receiver markers are attached.

At fixed $(u,V)$ write all quantities at the inverse $Q$. The actual three entries are
$$
 g_{VV}=\frac{R^2}{S^2},\qquad g_{uV}=-g_{VV}w'd,\qquad
 g_{uu}=A^2+g_{VV}(w'd)^2 .
$$
Thus the cross term caused by matching both ends is explicitly accounted for in the physical metric. Rotation of the completed annulus would preserve a common metric once the actual coefficient defects vanish.

## One uniform sufficient estimate

Take any positive radial speed $\alpha(u)$ agreeing with the genuine transverse speed on both hard collars. Suppose throughout the same annulus that
$$
 |A^2/\alpha^2-1|\le\epsilon,\qquad |I|\le\eta .
$$
At the inner mouth $R=r(1)\sigma'$, since its true prescribed angular speed is the constant $r(1)$. Hence $e^{-\eta}\le\sigma'\le e^\eta$. Put $b=e^\eta-1$. The periodic zero-mean $d$ has $|d'|\le b$ and $|d|\le\pi b/2$: integrate the Lipschitz estimate from that point against uniform circular measure, whose mean shortest distance to it is $\pi/2$. It follows that $e^{-\eta}\le S\le e^\eta$ and $e^{-4\eta}\le g_{VV}/r^2\le e^{4\eta}$. With $C=\sup r|w'|/\alpha$ the full physical metric relative to $\alpha^2du^2+r^2dV^2$ therefore satisfies
$$
 \left|\frac{g_{VV}}{r^2}-1\right|\le e^{4\eta}-1,\qquad
 \frac{|g_{uV}|}{\alpha r}\le e^{4\eta}C\pi b/2,\qquad
 \left|\frac{g_{uu}}{\alpha^2}-1\right|
 \le\epsilon+e^{4\eta}(C\pi b/2)^2 .
$$
On a chosen open transfer interval $(u_0,u_1)$ the infimum of $C$ for this smooth collar-preserving adjustment is exactly
$$
 \left(\int_{u_0}^{u_1}\alpha/r\,du\right)^{-1}.
$$
The lower bound integrates $w'\le C\alpha/r$; the reverse bound uses smooth interior cutoffs tending to one, normalizing $w'$ proportional to the cutoff times $\alpha/r$. This gives an explicit relative registration cost even with a freely chosen collar angle. The bounds require the actual physical $I$ and $A$, rather than a formal flat transport or just a terminal clock.

## Original budgets on the actual two raised mouths

Run 48775442193 used the [two-port transverse solver](../../../.github/workflows/larger-6b811939-folded-disk-two-port-orthogonal-flow.yml). The workflow restores the prior physical functions at fixed revisions, verifies their original bytes, and supplies the complete 9603-byte $\mathtt{orthogonal\_transport.py}$ and environment. It uses an actual two-dimensional star geometry. The radial control is bounded above through its physical logarithmic radius. Four smooth latitude deformations are supported strictly between the hard mouth elevations and preserve monotonicity in the world elevation before any discretization: the normalized polynomial bump has derivative bounded by $12/13$, and its multiplier has absolute value below one. The two true hard collars remain unchanged. World curvature and support are measured on the resulting positions. The geometry, transport, terminal clock and center-of-angle correction were computed at both coarse and independent fine resolutions.

For each radial step, the angular derivative used in the variational flow is the derivative of the same periodic cubic velocity interpolant. Each RK stage transports both the position and this derivative. At arrival the folded disk clock is independently reconstructed from the actual horizontal azimuth property of its boundary. The separate Cartesian derivative check interpolates the physical position in the registered angle and differentiates in both material coordinates. Its sampling error is visible when compared with the transported formula, particularly in the thin angular layers. The displayed sampled curvature and directed ratio do not certify continuous upper bounds.

| Word and job | Iterations | Final minimum transport/registration derivatives | Fine maximum of the three formula defects | Final independent Cartesian defects | Final maximum curvature / ordered ratio at $.985$ |
| --- | --- | --- | --- | --- | --- |
| balanced, 149950008257 | 40 and 40 | $.3001,\ .3177$ | $3.2205,\ .4654,\ 1.4968$ | $3.4066,\ .4319,\ .8070$ | $6.4060,\ 4.0693$ |
| curvature, 149950008603 | 48 and 48 | $.2192,\ .2192$ | $3.2125,\ .4869,\ 2.2298$ | $3.4070,\ .4669,\ 1.0566$ | $5.7970,\ 3.8706$ |

Neither word met the target. Final sampled support stayed positive at $1.0613$ and $1.4678$ respectively, and the sampled maximum radii were $4.9103$ and $4.9200$. Final centered arrival shifts had suprema $.17494$ and $.23350$ radians. Both first stages also finished; their independent maximum physical defects were $3.4067$ and $3.4071$. The weak variation of the meridional maximum under these controls motivates testing the freedom to change the radial material coordinate on the same actual geometry.

| Job | Output | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 149950008257 | ortho.json | 2359 | d3d812494dc74583d0cbeca6398eb0b58952d798008de2011a583a0f7d243b07 |
| 149950008257 | ortho.npz | 949 | ca8dd5c86465a36ac15eea7528b0d8777b5c4d0010c347d445f1256d6b2f9e7a |
| 149950008603 | ortho.json | 2365 | 76e7694e69766650fe39b77468f21aa196923f7e825448b0308ba66fb13d2ab4 |
| 149950008603 | ortho.npz | 1359 | 532bcef23780ccdc7a44d4e74e908301bf8bbba40e96097d985543af635b8d52 |

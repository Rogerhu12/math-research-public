# One static saddle shoulder with an exact latitude metric and a fixed flat receiver

**Status: proved** for the closure, marked displacement and one exact metric entry. Three fixed optimization budgets for the remaining two entries have returned.

The upper hard disk is $F_1$ of [R1723](R1723-quarter-staggered-saddle-caps-on-closed-embedded-trial-spheres.md), centered at the origin, with $R=.6$. Its height is $(x^2-y^2)/2$. The outer cuff is the horizontal circle of radius $B$ at height $-H$. The lower face is its flat disk. The shoulder turns around the outside of the body and approaches this circle going radially inward. Take a single static upper surface $F$. At time $\theta$ replace it by $R_{-\theta}F(s,q+\theta)$, where $R_{-\theta}$ rotates about the vertical axis. Keep the lower face fixed. An exactly rotational shoulder metric would give the entire fixed-metric movie over $[0,\pi/2]$.

## Seven marks and one pole

The four upper hard-rim axis marks have equal horizontal coordinates at both endpoints and heights that change from $d$ to $-d$, where $d=\pm h$, $h=R^2/2$. Their cross-covariance after centering is $\operatorname{diag}(A_1(R)^2/2,A_1(R)^2/2,-h^2)$. Here $A_1(R)>1/2$, so the absolute value of the third entry is the smallest. The proper orthogonal Procrustes maximum is attained by the identity. The minimum root mean square displacement over proper Euclidean motions is $2h=.36$.

The upper pole and the three equally spaced lower rim marks are fixed at both endpoints. Give the pole weight $1/2$ and each rim mark weight $1/6$. Their centered covariance is $\operatorname{diag}(B^2/4,B^2/4,H^2/4)$. For any improper orthogonal matrix the trace pairing with this covariance is at most its trace minus twice its smallest eigenvalue. Optimizing translations by centering therefore gives root mean square displacement at least $\min(B,H)$. In all the physical words below $B,H>.36$. Together the eight marks have exact full Euclidean maximal-displacement quotient $.36$, since the identity attains this upper bound on the same marks. The gate would hold at $D_0\le1.8$.

A nonaxis receiver can be specified without another moving disk. In the interior of the flat lower face put three disjoint small smooth downward dimples, with different circular footprints and noncollinear centers. For example use smooth bumps that are real analytic and nonconstant inside each footprint and flat to all orders on its boundary. Their amplitudes can be arbitrarily small. The body outside the dimples retains its eight marks. The shoulder described below is real analytic in its open parameter annulus and has strictly negative curvature next to the hard saddle seam by continuity. It contains no open planar piece. Hence the remaining lower flat component identifies its plane and its three distinct holes from either image. A congruence must fix their three centers. Reflection in the plane fails to preserve the downward dimple germs along these holes. The remaining congruence is the identity, whereas the saddle germ at the upper pole reverses its quadratic height at a quarter-turn. For the initial body and every rotated upper body the new dimples are embedded when sufficiently small, by the uniform positive separation of the interior subdisks from the other sheet. They are stationary throughout the motion.

## An embedded surface with two free scalar functions

Write $(\rho,v,z)$ for cylindrical world coordinates. In each vertical azimuthal half-plane, take polar coordinates about $(c,-d)=(.50,-.36)$:
$$
 \rho=c+W\sin\beta,\qquad z=-d+W\cos\beta .
$$
For each azimuth $v$, the upper rim fixes $(W,\beta)$; its two meridional derivatives are those obtained by extending the actual hard disk with material radius $R+v_{\rm in}s$. At the lower rim take the jet of the plane with radius $B-v_{\rm out}(s-1)$ and height $-H$. The shoulder uses $0\le s\le1$ with $\beta_s>0$ and $.035<W<.82$ throughout. Its angle varies from the upper endpoint to the representative of the lower angle near $\pi$. On each ray from $(c,-d)$ it therefore has a single point.

The angular intervals occupied by the two hard pieces are disjoint from the open shoulder. For the lower flat disk this follows from $z=-H<-d$. For the upper disk let $r$ be its material radius and $z(\rho,v)$ its physical height graph. Write $s_R=\sqrt{1-2R^2}=\sqrt{7}/5$. The horizontal map is a diffeomorphism onto a convex disk as in R1723 and $|z_\rho|\le r/s_R$. Along any ray $|u|\le R$ gives $|A_1(u)|\ge(1+s_R)|u|/2$, by concavity of the horizontal derivative. Thus $.76r\le\rho\le r$ and
$$
 |\rho-c|\,r\le \max\{c^2/(4\cdot .76),(R-c)R\}<.083 .
$$
Consequently $z+d-(\rho-c)z_\rho\ge d-h-.083/s_R>0$. This is exactly the positive numerator of $\partial_\rho\beta$ on the upper graph. The two joins are regular because the prescribed derivative continues the hard radial coordinate at nonzero speed.

Here are details for the finite representation in the [literal producer](../scripts/r1727/static_saddle.py). Set $N=64$ and write $\beta_s$ in its degree-$N$ Bernstein basis. At $s=0$ its first two coefficients are $\beta_s$ and $\beta_s+\beta_{ss}/N$. At $s=1$ the last two, in reverse order, are $\beta_s$ and $\beta_s-\beta_{ss}/N$. The integral is the sum of all coefficients divided by $N+1$. Distribute the remaining positive mass by a normalized exponential of the free longitudinal and angular coefficients. This enforces both endpoint angles and both two-jets. For the radial coordinate use a degree-32 Bernstein polynomial for $\log[(W-.035)/(.82-W)]$. The first and last three coefficients fix its actual two-jets, leaving the interior free.

To check positivity at every physical azimuth, the hard rim has $\rho>.50$: integrating $\sqrt{1-2u^2}\ge1-2u^2/(1+s_R)$ gives $\rho\ge R[1-2R^2/(3(1+s_R))]>.50$. There $\rho\le.60$, $Z=z+d\ge.18$ and $P=\rho-c$ satisfies $0<P\le.10$. For the inverse horizontal map one has
$$
 r_\rho\ge \rho/R>.83,\quad 0\le r_{\rho\rho}\le1/(R s_R^4),\quad
 |z_\rho|\le R/s_R,\quad |z_{\rho\rho}|\le s_R^{-4}.
$$
Indeed if $x=A_1^{-1}(\rho\cos v)$, then $(x^2/2)_{\rho\rho}=\cos^2v/(1-2x^2)^2$, and similarly for $y$. Differentiating $r$ gives the first two bounds by Cauchy–Schwarz and $xx_{\rho\rho}+yy_{\rho\rho}\ge0$. With $W^2=P^2+Z^2$,
$$
 \beta_r=\rho_r(Z-Pz_\rho)/W^2,\qquad
 \frac{\beta_{rr}}{\beta_r}
 =-\frac{r_{\rho\rho}}{r_\rho^2}
 -\frac{Pz_{\rho\rho}\rho_r}{Z-Pz_\rho}
 -\frac{2W_\rho\rho_r}{W}.
$$
The numerator $Z-Pz_\rho>.066$ is positive. The displayed bounds give $|\beta_{rr}/\beta_r|<77$, using $|W_\rho|\le\sqrt{1+(R/s_R)^2}$. Since $v_{\rm in}\le.72$, the first two upper coefficients are positive and together less than $24$. At the bottom $|\beta_{ss}/\beta_s|\le2v_{\rm out}/(H-d)<6$, and the bottom two contribute less than $7$. The angular increment is greater than $2.5$ since $\beta(0)<\arctan(.1/.18)$ and $|\beta(1)-\pi|\le.03/.27$. This leaves strictly positive mass because $(N+1)2.5>31$. Further, $\rho>.50-.82(.03/.27)>0$ on the entire angular interval. The upper and lower pieces are themselves separated by height. These estimates give an embedded $C^2$ sphere for every finite interior coefficient vector in all three words.

## The actual material clock

Let $C(s,v)$ be the Cartesian shoulder, $h=|C_v|$, $L(s)=(2\pi)^{-1}\int h\,dv$, and let the material angle be
$$
 q=L(s)^{-1}\int_0^v h(s,\xi)\,d\xi .
$$
It is strictly increasing since $h\ge\rho>0$. The material $g_{qq}=L^2$ is exactly independent of $q$. For $T=C_v/h$ and $v_s=-Lq_s/h$ at fixed material $q$ (on the right $q_s$ is taken at fixed $v$), the other entries are
$$
 E=|C_s+C_vv_s|^2,\qquad F=L(C_s+C_vv_s)\cdot T.
$$
On the upper seam the true angular arclength is the original material angle, and on the lower circle it is the world azimuth. The endpoint jets were matched as smooth functions of $v$, including their tangential derivatives. Consequently the arclength reparametrization also matches the hard two-jets, including its second $s$ derivative. The upper motion with the inverse ambient rotation therefore gives a closed strong-spatial-$C^2$ family for every coefficient vector. Compactness and the uniform local quadratic normal-chord bound give positive reach over the whole movie. The sought quantitative reach and the two remaining fixed metric entries still require proof.

## Original full budgets

Run 48697898327 used trigger cd1f8cdad9f995a084506ff728c9b5eb5285e99d. The three stages used $33\times48$, $49\times80$, $65\times128$ material/physical sampling, longitudinal/azimuthal orders $(4,3),(7,5),(11,8)$, and maximum iterations 230, 470, 650. The initial stage in the three words converged after 153, 157 and 168 iterations respectively; each remaining stage reached its cap. The final check used $129\times384$ samples and 17 material phases. Integrals and derivatives in the numerical evaluation approximate the exact arclength formulas above.

| word $(H,B,v_{\rm in},v_{\rm out})$ | job | final relative Gram defect | sampled maximum principal curvature | sampled $2\max|F+(0,0,.26)|$ on shoulder |
|---|---:|---:|---:|---:|
| low $(.77,.47,.68,.78)$ | 149689728281 | .508830 | 8.78224 | 2.08820 |
| short $(.63,.48,.64,.73)$ | 149689728610 | .622949 | 9.83030 | 2.08865 |
| wide $(.70,.51,.72,.76)$ | 149689728734 | .529974 | 9.69274 | 2.09346 |

| word | JSON SHA-256 | NPZ SHA-256 |
|---|---|---|
| low | 986f5737c3c9f804142c22bb4bc12ff49b345fc1a252e0203e7ed49d2c85dde3 | e0f4224f75aa30f1ad332be0c5c0a8664dbdc06d9916e4995ce62aca21564498 |
| short | ce6157c346b1804aa5a5f35b1901521cbef14aa558ab089937fb156c80455557 | 854aca95a47b4a670432b9c5c7010daba4eaab6ecab42ef5115627624b02ca5f |
| wide | d36cfc399bcc3a5e83ee370c5c801acf8dd0ba963318a20f9b8bdedff0905649 | 2d001902913be874474e06ac7b2de3300cf14067f4ec1457d1999fdc537c8e92 |

The fits miss the required metric accuracy. Their sampled centered radii also exceed the target radius budget and their sampled curvatures miss the guard. A centered-radius diagnostic alone does not determine the true diameter. The lower-face marker is an independent analytic modification on the otherwise stationary plane and plays no role in these calculations.

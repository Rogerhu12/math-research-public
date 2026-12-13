# Two characteristics change the pole degrees of the same thick four-mirror waist to three and six

**Proved.** Modify the [constant negative waist](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) in its strong sector. On the original upper rim at $l=.332$ the centered north pole of the [closed four-mirror motion](R940-equal-meridian-lengths-on-all-four-mirrors-of-a-thick-sphere-with-the-exact-negative-waist.md) has the two winding numbers
$$
 \deg G=-1,\qquad \deg F=2.
$$
On the new rim they are
$$
 \deg G=3,\qquad \deg F=6.
$$
The numbers persist on the actual positive collar. The new waist admits the same physical closure with four equal meridians, fixed area form and total mean curvature, $D<2.908$, reach at least $.291$, marked displacement $>.882$ for both signs and positive unmarked displacement. The **same** candidate pole can now be nonumbilic with the two required local degrees $3,2$ and the mirror signs of the rim. It has a whole open neighborhood of exact rotational metric. The angular clock and the proper pole are used in both tests.

This removes a degree obstruction for a radial continuation. It does not establish all the translated-value and joint area restrictions, or provide the common metric in the remaining open sectors. The fixed shapes of the physical closures are not claimed to be radially isometric caps.

## Clock and projections

Use $E,D,N$ and $k,m$ of the waist result, $J=\cosh(dl)$ up to $L=.332$, and the positive continuations beyond. The angular field of period $2\pi$ and its rotation are
$$
 c=2\mathcal L/\pi,\qquad B=cJ E,\qquad
 \omega=c[J(kD-mE)-J'N].
$$
Indeed $dB=\omega\times dX$ by the Fermi equations. Use the pole $P=(0,0,1.3162)$, normal $e_3$, of the physical closure. Set
$$
 t^P=B-\omega\times(X-P),\qquad G=(t^P_x,t^P_y),\qquad F=(\omega_z-1,t^P_z).
$$
These are the [two degree tests on a common positive radial disk](R940-a-common-pole-of-a-supported-positive-radial-disk-obeys-two-projection-degrees-and-an-upper-bound-on-its-meridian-length.md). The displayed field is computed from the exact band alone. Around a nonumbilic pole of a positive radial cap the local degrees are $3,2$. The horizontal normal and horizontal radius have positive dot product on the rim by the weighted support estimate. The supported positive-disk tests thus apply to a proposed positive radial extension with this pole under the regularity hypotheses there.

On the original quarter from the weak to the strong mirror the following are verified with [the two-projection script](../scripts/r940_check_two_pole_projections_on_the_negative_waist_before_and_after_two_characteristics_meet.js), run with no arguments in V8 on the $8192$-column quarter grid of the waist proof.
$$
 \begin{aligned}
 &G_y=0\ \Longrightarrow\ G_x>.23,\qquad F_x=0\ \Longrightarrow\ F_y<-.50,\\
 &|G|_\infty>.21,\qquad |F|_\infty>.41 .
 \end{aligned}
$$
The initial and final $G$ are on the positive horizontal and negative vertical rays. The initial and final $F$ are on the negative and positive horizontal rays. The calculation uses the same retained nodes and boxes as the waist proof, adding radius $.00038$ in $X$ (node error $.00012$ plus mesh distance at most $h/2$), the proven $\mathcal L$ interval and $1.04800<J<1.04808$, $.2917<J'<.2918$. Every endpoint of an interval operation is enlarged by $10^{-10}$. Hence the quarter increments in continuous argument are $-\pi/2,\pi$, respectively. Under either vertical mirror reflection $R$, $B$ maps to $-RB$, $\omega$ to $R\omega$ and $t^P$ to $-Rt^P$. Thus each reflected traversal has the same argument increment with its proper orientation. This proves the first pair of degrees. It already excludes a positive radial disk at the indicated pole for the original analytic approximations sufficiently close to the given data.

## Where two small changes in the central geodesic arrive

Write $\xi=x-y,\ \zeta=x+y$. Let $y_*$ be the auxiliary time reaching $l=L$ in the strong region where both characteristics are in the constant portion and the solution is independent of $x$. The strong rotation model of the four-mirror proof gives
$$
 .344<y_*<.347,\qquad
 b_*=(d\tan(b/2))^{-1},\qquad
 \sin\gamma=b_*d\sinh(dL),\qquad
 d\tan a_*=\cos\gamma/(b_* J).
$$
Here $a_*=\alpha/2$ at this level. For the time bounds integrate $dl/\sin a$ and use $a_*\le a\le b/2$. Throughout this region $\eta=\psi=0$ on the original solution.

Set
$$
 \xi_0=2.13,\qquad \zeta_0=\xi_0+2y_*,\qquad Q=2.6 .
$$
To localize all visits to the changed characteristics, the same script additionally bounds $y<.35$ on all old nodes with $x+y>2.12$ and computed $W<\sinh(dL)+.001$ in the first quarter. Therefore points on or below the true level with $x+y\ge2.125$ have $y<.351$. This uses $|\delta W|<.00032$ near the level, or the coarser global nodal error plus $d\cosh(1.27d)h/2$ away from it. Consequently $x-y>1.423$ there. The statement persists with slight losses on an open enlargement of the compact strip. Thus any visit on or below the rim to either of the two changed inputs near $\xi_0,2Q-\zeta_0$ or their reflections takes place strictly inside the initial strong domain of dependence, with both characteristic arguments in $(1.351,2Q-1.351)$.

Choose nonnegative smooth functions $p,q$ of height $1.65$ as follows. Use flat-ended smooth monotone steps for each change.
* $p$ rises on $[-2,-1]$, stays constant through $1$, then falls on $[1,2]$.
* $q$ rises on $[-8,-6]$, stays constant through $-.2$, then falls on $[-.2,.2]$.

They vanish outside the indicated supports. For small $\epsilon>0$ and $z$ near $\zeta_0$, subtract
$$
 p((x-\xi_0)/\epsilon)+q((2Q-x-z)/\epsilon)
$$
on the first quarter from the initial data $f$ of the waist construction, reflecting evenly. Adjust $b$ by $O(\epsilon)$ to retain the exact turn $\pi/2$. This is possible continuously by strict monotonicity with turn derivative bounded away from zero there. The arclength period computed from the new initial data is then used for the clock throughout the motion.

We give the estimates justifying the narrow changes. Denote the two reflected subtractions together by $v(x)$. From the half-cone formulas, uniformly for bounded time up to the end of the old verification,
$$
 \begin{aligned}
 \alpha_{\epsilon}&=\alpha-\tfrac12(v(\xi)+v(\zeta))+O(\epsilon),\\
 \eta_{\epsilon}&=\eta+\tfrac14(v(\xi)-v(\zeta))+O(\epsilon).
 \end{aligned}
$$
Indeed the total width in a time slice of the two characteristic strips is $O(\epsilon)$. In the wave integral bound the sine difference by the absolute difference of its inputs, using this width for the free part. The remaining sup norm on the two half-cones satisfies a Volterra inequality with forcing $O(\epsilon)$ and bounded kernel, so it is $O(\epsilon)$ by Gronwall. The initial planar tangent and position also change by $O(\epsilon)$ since their integrands are bounded and the changes localized. Along any vertical $x$-line the strips have total length $O(\epsilon)$. In the rotated frame equations of the waist proof this gives uniform $O(\epsilon)$ changes of $U,V_0,N,X,W,A,B_{\rm int}$ by the same integral estimate. Here $A,B_{\rm int}$ are the two intrinsic gradient components. In particular the Fermi frame $E,D$ changes uniformly little even where the individual principal directions change substantially.

Outside the strips the original strict shape and coordinate inequalities persist. Inside them up to the slightly enlarged level we have $a_\epsilon>.44$, $a_\epsilon<1.30$ and $|\nu_\epsilon|<.42$, using $y<.352$ and $\alpha\ge b-d^2(.352)^2/2$ for the unmodified strong model. These bounds give regularity, $W_y>0$ and $\|S\|<3.38$ there. The new level exists as a graph, uniformly close to the old one and defining the same type of exact Fermi metric. Only this enlarged strip needs to be regular. The wave and rotated-frame integral equations themselves can be used on the entire rectangle.

Choose $z$ so that $W_\epsilon(\xi_0,z)=\sinh(dL)$ in characteristic variables. The old left side is strictly increasing in $z$ near $\zeta_0$ with equality at $\zeta_0$, so uniform convergence and continuity give this exact choice and $z\to\zeta_0$. Along the new level near the collision
$$
 \frac{d\zeta}{d\xi}=\frac{\sin(a_\epsilon-\nu_\epsilon)}{\sin(a_\epsilon+\nu_\epsilon)} .
$$
In fact $2W_\xi=-d\sqrt{1+W^2}\sin(a-\nu)$ and $2W_\zeta=d\sqrt{1+W^2}\sin(a+\nu)$. At the collision these two angles $a_\epsilon-\nu_\epsilon,a_\epsilon+\nu_\epsilon$ differ uniformly little from $a_*-p/2,a_*-q/2$ respectively, using the reflected $q$ input at $\zeta$. Their sines give $.40<d\zeta/d\xi<2.4$ throughout the two overlapping changes. The same holds immediately before and after them. Because $z$ is centered at $\xi_0$, the rise of $q$ is completed before the rise of $p$, and the fall of $q$ occurs wholly during the plateau of $p$. In the $(p,q)$ rectangle this gives the circuit
$$
 (0,0)\ \to\ (0,1.65)\ \to\ (1.65,1.65)\ \to\ (1.65,0)\ \to\ (0,0).
$$
There are just two further individual visits on the quarter rim. They are $\zeta$ near $\xi_0$ and $\zeta$ near $2Q-z$. Each varies the second input alone and retraces it. To count the visits, in the entire relevant region the original level is $y=y_*$ and the new $\xi,\zeta$ are both strictly increasing along the level by the same angle bounds. On the quarter $\xi$ cannot reach $2Q-z$ and $\zeta$ cannot reach $2Q-\xi_0$ there. The localization above excludes other visits.

## Support survives all changes of the two controls

Freeze the strong frame at a limiting visit. Let $p_1,p_2$ be the two instantaneous subtractions in the $\xi,\zeta$ inputs. Set
$$
 a=a_*-(p_1+p_2)/4,\quad \nu=(p_1-p_2)/4,\quad
 U_1=\cot(a_* - p_1/2),\quad U_2=\cot(a_* - p_2/2).
$$
The limiting entries of the second form are
$$
 k=\frac{2d}{U_1+U_2},\qquad m=d\frac{U_1-U_2}{U_1+U_2}.
$$
These follow from the two rotated principal curvatures in the waist proof. In particular $k>.45$, $|m|/k<.88$ on the whole rectangle. Also $k+|m|<3.14$. Indeed $k\le d\tan a$ and $|m|\le d|\nu|/(\sin a\cos a)$. For $a\ge\pi/4$ this last bound is at most $d\sec^2 a\,(a_*-a)$, and convexity of tangent suffices. For smaller $a$ use $a>.456$ and $|\nu|\le.413$ directly.

Consequently for **any** two control values in one limiting frame
$$
 N_s^{(1)}\cdot Y_s^{(2)}=k_1(1-rk_2)-r m_1m_2
 \ \ge\ k_1(1-3.14r)>0 .
$$
This also bounds the near-diagonal integrals when derivatives of the shape operator become large. To see uniform support, suppose there were failed pairs along a sequence tending to zero width. Distinct limiting points are excluded by the old strict support and uniform convergence of positions and normals. For pairs coalescing, every point between the two converges to the same limiting frame, with either the old shape or one of the above controls if the limit is a visit. The integrand bound and the triangular support calculation of the waist result exclude this case as well. Azimuth is still increasing since in the strong frame $kD_z-mE_z=k\cos\gamma>0$. The radius and weighted support inequalities persist by uniform convergence. Thus the analytic approximation, short continuation through $K=0$, and support construction still apply, including the two strict opposite length signs in the mirror comparison. At the passage to positive curvature the bound $k-r(k^2+m^2)\ge k(1-3.14r)$ in the changed regions gives ample room for the final $.001/k$ correction.

## Two winding increments in one collision

For a limiting visit at $x$, put $\delta=d\sin(b/2)(Q-x)$,
$e=(\cos\delta,-\sin\delta,0)$ and $e_\perp=(\sin\delta,\cos\delta,0)$. The frame and position are
$$
 E=e_\perp,\quad D=\sin\gamma\,e+\cos\gamma\,e_3,\quad
 N=\cos\gamma\,e-\sin\gamma\,e_3,\quad
 X=(b_x-b_*)e_x+b_*J e+(z_s-r\sin\gamma)e_3 .
$$
Here $z_s$ is the strong inward center height. At the collision $x=\xi_0+y_*$, so $.108<\delta<.115$. At the individual visits $x=\xi_0-y_*$ and $x=2Q-\zeta_0-y_*$ the ranges are $(.72,.75)$ and $(.49,.53)$, respectively.

In the frozen frame, multiplying either $G$ or $F$ by $U_1+U_2$ gives an **affine** function of the two cotangents. Each side therefore traverses the directions of a straight segment between the endpoint vectors up to positive rescaling. This permits an exact corner test. The script uses
$$
 \begin{gathered}
 .2970<\cot a_*<.2973,\qquad
 2.032<\cot(a_*-.825)<2.036,\qquad .3035<b_*<.3038,\\
 .0885<\sin\gamma<.0887,\qquad .9960<\cos\gamma<.9962,\qquad
 .3313<z_s-r\sin\gamma<.3317 .
 \end{gathered}
$$
These follow by substitution in the strong rotation formula and endpoint bounds, using $\cot a_*=d b_*J/\cos\gamma$. The lower bounds from the four successive two-dimensional cross products of the **unscaled** endpoint vectors are
$$
 \begin{array}{c|rrrr}
 G &2.89&.478&.363&2.109\\
 F &2.37&.505&.487&2.254
 \end{array}
$$
For the two individual visits both cross products from the unchanged corner to the changed corner exceed $2$. Hence the latter paths avoid zero and retrace, while each full four-sided path avoids zero and makes exactly one positive turn. Indeed each of the four argument increments lies in $(0,\pi)$, so their sum is $2\pi$.

This limiting calculation controls genuine nonzero widths. Off shrinking neighborhoods of the visits both curves converge uniformly to the old ones. Within a visit they differ uniformly little from the frozen curves evaluated at their actual instantaneous controls, whose order was proved above. Compact avoidance of zero permits straight-line homotopy on these pieces, closing the small endpoint differences by short arcs. Thus the new quarter increments have each increased by $2\pi$, giving $3,6$ over the full oriented boundary. Fix a sufficiently small positive width **before** analytic approximation and continuation. Those operations and the subsequent small change of the central geodesic preserve the degrees by uniform closeness of the two fields. At a new positive ring the formulas depend on $k,m,J,J'$ and the frame, which are close although the radial shape entry has changed. All these conclusions hold also with an angular shift of the material labels.

## Matching the nonumbilic pole and the mirror signs

Keeping a rotational **image** near the pole would force local constancy of the rotation field of a rotational metric there. The following replacement supplies a different actual pole with a rotational metric. Work inside the north spherical patch of the four-mirror construction before the integral corrections. Give a graph $Z(x,y)$ near its center the analytic Cauchy data
$$
 Z(x,0)=1.3162-R+\sqrt{R^2-x^2},\qquad Z_y(x,0)=0,\qquad
 R=r+\tau,\quad \tau>0
$$
and solve
$$
 Z_{yy}=\frac{Z_{xy}^2+r^{-2}(1+Z_x^2+Z_y^2)^2}{Z_{xx}}.
$$
The equation is solved for the highest transverse derivative with analytic right side near the spherical data and $Z_{xx}\ne0$. The Cauchy–Kovalevskaya theorem gives a solution analytic in $(x,y,\tau)$ near zero, treating $\tau$ as an extra independent variable. Reflection in both axes follows by uniqueness. At $\tau=0$ it is the spherical patch and for small positive $\tau$ the two outward principal curvatures at the pole are $1/R,R/r^2$. Its Gauss curvature is exactly $1/r^2$. Hence a small geodesic polar disk has metric $ds^2+r^2\sin^2(s/r)d\theta^2$ by the radial Jacobi equation, with the two mirror types at right angles. The cap is strictly positive nearby. Restore this patch by a smooth cutoff on a fixed smaller neighborhood using normal coordinates for the support sphere. The perturbation tends to zero in every fixed smooth norm as $\tau\to0$. In particular the diameter, reach tests and two strict length signs persist. Retain an open piece of the old spherical region outside it for the area and total mean curvature corrections. The pole and its new neighborhood are held fixed throughout the motion. The collar and area parametrization argument of the four-mirror construction uses only the intrinsic polar metric there and still applies.

For the signs, let $s$ increase outward from the pole on a mirror, $a$ be its normal curvature at the pole and $b_\perp$ the transverse curvature. Write $e_\rho$ for its horizontal outward unit vector and $e_\theta=e_3\times e_\rho$. On this mirror $m=0$, $E=e_\theta$ and $D$ points toward the pole. Since $cJ=s+O(s^3)$, $cJ'=-1+O(s^2)$, the horizontal part of $\omega$ is $(a-b_\perp)s e_\rho+O(s^2)$. The derivative of $\omega$ is tangent, so
$$
 \omega_z-1=-\tfrac12 a(a-b_\perp)s^2+O(s^3).
$$
From $dt^P=-d\omega\times(X-P)$ and
$X-P=s e_\rho-\tfrac12 as^2e_3+O(s^3)$ one gets
$$
 G=\tfrac16 a(a-b_\perp)s^3 e_\theta+O(s^4).
$$
Thus $G\cdot E$ is positive on the weak mirror and negative on the strong one near the pole, with the reverse signs for $\omega_z-1$, exactly as on the actual rim. The local degrees are $3,2$ by the nonumbilic pole theorem. The physical cap and its boundary are parts of the same smooth thick motion. A radial solution would still have to continue these local fields through the intervening region with the full metric, including the other degrees and area identities.

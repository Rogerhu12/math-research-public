# R346 — An exact strong two-arm mother beyond the circular characteristic interval

**Status: proved, for the specified bordered family.** This is a new fixed geometric input, separate from the decreasing-$\mu$ numerical sleeve in R343. It does not yet supply the required closed surface.

Keep the true R327 material curve, central half-height $.350$, both complete original arms, the actual hold and phase $0\le\eta\le1.035$. Replace each outer collar by the exact periodic Cauchy solution for
$$
 g=dx^2+f(x)^2du^2,\qquad 0\le x\le .42,
$$
where $a=.11$, $Y=.31$, $f_a=1+10a^4$, $p_a=40a^3$, $\mu_0^2=120a^2/f_a$, and
$$
 f(x)=1+10x^4\quad(x\le a),\qquad
 f(a+y)=f_a\cosh(\mu_0y)+(p_a/\mu_0)\sinh(\mu_0y)\quad(0\le y\le Y).
$$
The resulting family is $C^2$, isometric to one fixed metric, embedded, and has complete two-sided reach at least $.115$, including its two true outer boundary normal cones. Its tight initial diameter is at most $3.759$. Consequently
$$
 \frac{\operatorname{reach}}D>.03059,\quad
 \frac{\delta_{\rm hold}}D>.20573,\quad
 \frac{\delta_{\rm E}}D>.06079,\quad
 \frac{\operatorname{diam}H}D>.38828.
$$
Here the Euclidean quotient includes reflections. Every outlet point differs from the circular comparison state: both actual Riemann variables are strictly below $Q_c=f/\sqrt{.617^2-f'^2}$ there.

## Exact existence, compatibility and pointwise geometry

The [exact-continuation proof](../notes/2026-11-29-3f95-strong-exact-monotone-mu-coast.md) gives the full construction from the original R327 data. In this new input $\mu=\sqrt{f''/f}$ increases on the quartic and is constant afterwards. Thus R328's cooperative equations, weighted first-derivative estimate, second-derivative continuation, degenerate-inlet regularization and periodic Gauss–Weingarten compatibility apply. The exact physical two-jets match at $x=0$ and $x=a$. No finite Fourier field is identified with this exact solution.

With $k_0=.61699$, both characteristic variables obey
$$
 .2177\le w_\pm\le\frac f{\sqrt{k_0^2-f'^2}}<3.243307,
 \quad f<1.088936909457,\quad f'<.517638156336.
$$
The arithmetic/harmonic-mean comparison of the two shape eigenvalues gives
$$
 \lambda_+<4.592,\qquad -\lambda_-<
 \frac{f''}{\sqrt{k_0^2-f'^2}}<4.702396068590.
$$
Hence both collars have $|\kappa_i|<4.703$; the retained mother has $|\kappa_i|<8.65$.

Let $T_0,N_0$ be the initial horizontal tangent and outward normal. The integrated frame bounds give
$$
 X_{x,z}>.54,\quad |\nu_z|<.839,\quad
 |\nu\cdot T_0|<.375,\quad \nu\cdot N_0>.394,\quad
 |X_{xy}-\gamma|<.14416.
$$
The actual convex R327 curve satisfies $h_\gamma>.854$, $|h_\gamma'|<.440$, $|\gamma|<1.18$. These follow from its six true symmetry-axis support distances and $h''=\rho-h$, not from a fitted circle. They imply $X_{xy}\cdot\nu_{xy}>.027$ and $\det(X_{xy},(X_u/f)_{xy})>.256$. The map $(x,u)\mapsto(z,\arg X_{xy})$ is therefore globally one-to-one. The new points lie strictly outside the central/arm height slab. This proves embedding of the actual bordered union in every phase.

In the initial coordinates, the new points have norm $<1.534$ and arm-to-new distance $<3.663$. R340's entire retained-arm diameter bound and unchanged Hausdorff witnesses therefore give $D\le3.759$, $\operatorname{diam}H>1.45957$, $\delta_{\rm hold}>.7733594$ and $\delta_{\rm E}\ge(4.2160538-3.759)/2$. All statements concern the same complete bordered image.

## Nonlocal reach, including the real arms and rims

Here is the short-chord argument; all scalar details and boundary cases appear in the [full-reach proof](../notes/2026-11-29-3f95-strong-exact-monotone-mu-full-reach.md).

For two points in one outer collar with spatial chord $\delta<.230$, the bare-curve chord is at most $d\le\delta_h+.28832<.51832$. The height deficit satisfies $0\le c+x-z<.05253$. For the bare arc of smaller normal turn, write its length as $s$ and half-turn as $\alpha$. The convex support bounds first give $s<.75$. Since $\kappa_\gamma\ge k_0$ and a period of length $2\pi/3$ has the same total turn, its excess curvature on an interval shorter than a period is $<.804$. Thus $2\alpha<.617s+.804$.

Projecting the bare arc onto its middle-normal tangent and using $\kappa_\gamma\le K_0=4.592$ yields
$$
 d\ge J(s,\alpha):=s\cos\alpha+
       \frac{2(\sin\alpha-\alpha\cos\alpha)}{K_0}.
$$
If $s\ge.60$, then $\alpha<.636$ and $J(s,\alpha)\ge J(.60,.636)>.518546716264$, a contradiction. Now $\alpha<.590$ and $J(s,\alpha)/s>.878927048324>1/1.14$. Therefore $s\le1.14d$. A straight material trial path has length at most
$$
 1.089(1.14)(.230)+
 \sqrt{.05253^2+[1.089(1.14)(.28832)]^2}<.648<\pi/4.703.
$$
Extend the intrinsic collar below zero by $f=1$ and beyond its outer edge by a positive increasing continuation. A minimizing geodesic cannot exit and return through either edge: its radial equation is $x''=ff'u'^2$, which is zero below the inlet and nonnegative beyond the outlet. R331's short-geodesic ball inequality consequently applies to both actual endpoints, including outward conormals at the true rim, with radius $.115$.

For a central-to-collar chord shorter than $.230$, its collar endpoint must have $x<.235$, since $x-(c+x-z)>.230$ at $.235$ and $X_{x,z}>0$. On this shallow part, the horizontal displacement is $<.032$, height deficit $<.00411$, and $f<1.020$. Combining the original central displacement $<.01975$ with the small bare-arc estimate $s\le1.10d$ and central metric norm $<1.095$ gives a path of length
$$
 1.095\left[1.10(.230)+
 \sqrt{.00411^2+(1.10\cdot.05175)^2}\right]<.340<\pi/8.65.
$$
The same intrinsic extension excludes a geodesic escaping either outer boundary. R331 gives the ordered radius-$.115$ ball inequality. Central pairs retain R331's inequalities; opposite collars are separated vertically by at least $.700$; chords of length at least $.230$ satisfy the required ball inequality directly.

Finally restore the two actual unchanged arms. Both open radius-$.115$ tangent balls at their points lie in $|z|<.348$, whereas all new exterior points satisfy $|z|\ge.350$. Old arm–arm and arm–central cases retain their original proof. A new collar point cannot be a second nearest point in an arm-side ball. For two retained mother points the mother inequality already excludes a double nearest point. These cases exhaust all pairs and prove the complete nonlocal reach bound, uniformly in phase.

## Genuine exit from the constant circular state

The [strict-signal proof](../notes/2026-11-29-3f95-strong-exact-monotone-mu-strict-signal.md) checks from the actual original coefficients that $\kappa_\gamma=.617$ exactly on the constant arcs of length $1.580$, and is strictly larger elsewhere. Let $e_\pm=Q_c-w_\pm\ge0$, $a_0=f'/f$ and $d=\mu'/(2\mu)\ge0$. Subtracting the circular equation gives
$$
 D_\pm e_\pm=
 [d+a_0(1+\mu^2w_\pm^2)]e_\mp+
 [-d+a_0Q_c\mu^2(Q_c+w_\pm)]e_\pm .
$$
On every closed subinterval of $x>0$ the coupling is strictly positive. If one outlet deficit vanished, the integrating-factor formula backward on its actual characteristic would force both deficits to vanish there. Switching to the other characteristic at any intermediate radius forces equality on a second backward leg. In this equality set the speeds are precisely the circular speeds. Varying the switch therefore fills an inlet interval of length $2T$, where
$$
 T=\int_0^{a+Y}\frac{\mu}{\sqrt{.617^2-f'^2}}\,dx
 \in[.834960690498,.835136454934].
$$
This exceeds the longest inlet equality interval, a contradiction. The argument is made first above any positive radius and then uses the continuous inlet trace, so it does not assume integrability of $d$ at zero. Compactness gives a positive outlet deficit, without a claimed numerical lower bound.

## Reproduction and remaining closure

From the topic directory:
~~~
node scripts/3f95_strong_monotone_mu_budget.cjs /tmp/r327-monotone-coast.json
node scripts/3f95_strong_monotone_mu_tube.cjs /tmp/r327-monotone-tube.json
~~~
The source SHA-256 values are respectively
`b26a361aba5f562f39479f3ad219b73ad502b6a1d0d8e28bdb523a0fdac249b5` and
`96cc21bd5dc7dd688d53ff93007e797ffbbd5baa645429537039c41016cc6795`.
The actual directed receipts have SHA-256
`ef6b299ebea31f34f1c55e416bf50118d43bbcd1cb01ca85d702ad9ef75f83ab` and
`6f84c03474fee67ea85a62465fdb336257c3225fdba1d6b2d13f900c18d11e2c`.
The scripts use integer intervals at scale $2^{-90}$ and explicit Taylor remainders.

Both outer rims still need genuine $C^2$ caps with one common metric, their own size and nonlocal bounds, and a fixed-problem refinement. The circular-state exclusion supplies no prescribed cap trace. No R343 finite field or old bridge inherits the exact-solution assertions above.

Astra-visible-flex-3f95e8ce-20261129; 2026-11-29.

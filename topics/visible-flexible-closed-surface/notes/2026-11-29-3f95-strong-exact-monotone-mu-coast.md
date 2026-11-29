# An exact R327 continuation across the constant-arc characteristic distance

Use the genuine R327 noncircular unit-speed curve, the central half-height $.350$, both genuine arms and the original phase interval $0\le\eta\le1.035$. Give the two new collars physical width $.42$. Their original quartic lasts until $a=.11$ and a new portion has length $Y=.31$. Throughout each collar there is an exact periodic $C^2$ isometric immersion of the single metric $dx^2+f(x)^2du^2$, with $|\kappa_i|<4.703$. The two true collars embed, attach to the complete original central belt and arms with matching two-jets, and give an all-phase embedded bordered family. The constant-circle characteristic travel exceeds $.83496$, greater than the true material constant half-width $.790$. The two outer boundary curves are free. The claims here concern the exact reconstructed solution; they provide neither an M15 attachment nor a global reach estimate for the resulting bordered union.

## Exact shape and continuation

Set $f=1+10x^4$ up to $a$, $f_a=1+10a^4$, $p_a=40a^3$ and $\mu_0=\sqrt{120a^2/f_a}$. For $0\le y=x-a\le Y$ set
$$
 f=f_a\cosh(\mu_0y)+(p_a/\mu_0)\sinh(\mu_0y).
$$
Thus $f,f',f''$ match. The nonnegative $\mu=\sqrt{f''/f}$ increases on the quartic and equals $\mu_0$ on the entire extension. This is a separate geometric input from the R343 exponential sleeve. Its inlet is the exact R327 curve and its exact initial Gauss–Codazzi data.

Write $\rho=1/\kappa_\gamma$ and $k_0=.61699$. R327 gives $.2177<\rho<1/k_0$ and bounds its first two derivatives. R328's two characteristic variables $w_\pm=n^{-1}\pm m/(n\mu)$ have the common inlet $\rho(u)$. Equation (1) there is cooperative because $d=\mu'/(2\mu)\ge0$, piecewise in $x>0$. Consequently $\min w_\pm\ge.2177$. With $M=\max_{u,\pm}w_\pm$ the scalar estimate $M'\le(f'/f)M(1+\mu^2M^2)$ gives
$$
 M(x)\le f(x)/\sqrt{k_0^2-f'(x)^2}.
$$
The denominator stays positive through the physical exit. Indeed the accompanying directed computation gives
$$
 1.088936909456<f(a+Y)<1.088936909457,\quad
 .517638156335<f'(a+Y)<.517638156336,\quad M<3.243307.
$$
From R328 (3) the first angular derivatives of the $w_\pm$ stay bounded after weighting by their positive sum. Their second angular derivatives obey a linear absolute-value inequality with bounded coefficients away from $x=0$. R328 §2's positive-$\mu$ regularization handles the original degenerate inlet with the R327 $C^2$ periodic data. One may apply it first on $[0,a]$, where the strict upper barrier leaves a margin for $\mu+\epsilon$, and then restart at $a$ on the constant-$\mu$ segment. At the internal knot the physical $n,m$ match, and the original Codazzi equations give matching radial derivatives since $f,f',f''$ and the angular traces agree. The Gauss equation gives the same continuous $l=(m^2-\mu^2)/n$. R328 §3's skew frame transport and its periodic angular compatibility give a single position field. At zero its physical two-jets are the true original cylinder jets, including $X_{xx}=X_{xu}=0$. Reflection produces the lower collar and rigid rotation after angular translation gives the same isometric family at each phase.

As in R333, $\det S=-\mu^2$ and $\mathrm{tr}\,S=Q^{-1}-\mu^2 H$ where $Q,H$ are the arithmetic and harmonic means of $w_+,w_-$. Comparing the two roots shows $\lambda_+\le1/\min\rho<4.592$ and $-\lambda_-\le\mu^2 M$. The latter is bounded by the increasing $f''/\sqrt{k_0^2-f'^2}$, which is $<4.702396068590$ at the exit. These estimates use monotonic $\mu$ of this new profile. The new $\mu'$ jumps at $a$ but the position field remains $C^2$ as shown above.

## The material characteristic budget

For the circular comparison datum $\kappa=.617$ on the true constant segment, each characteristic accumulates $\int \mu/\sqrt{.617^2-f'^2}\,dx$. The directed script works with integer intervals scaled by $2^{90}$. It encloses square roots via exact integer square roots, integrates the monotone density by left/right endpoint rectangles on 4096 equal cells of each piece, and propagates $f,f'$ on the constant-$\mu$ part by the exact hyperbolic addition formulas. For each step $0<\mu_0\,\Delta y<.001$, the positive tails after the terms through degree ten of cosh and eleven of sinh are each below $2(.001)^{12}/12!<2^{-90}$. It adds one integer unit outward. Decimal output rounds away from the enclosed values. The results are

| part | enclosed angular travel |
|---|---|
| $[0,.11]$ quartic | [.107461732649, .107514338743] |
| $.31$ constant-$\mu$ extension | [.727498957849, .727622116191] |
| total | [.834960690498, .835136454934] |

The two comparison characteristics from the two original constant-arc endpoints therefore meet before the exit. The exact noncircular existence above follows from the a priori bounds on the complete periodic solution, independently of this circular travel comparison.

## Exact immersion is an embedding and fits the two-arm diameter budget

Let $e_1=X_x$, $e_2=X_u/f$, $\nu=-e_1\times e_2$ outward. Write $T_0,N_0$ for the original horizontal unit tangent and outward normal. As in R333, $|l|\le f''/\sqrt{k_0^2-f'^2}$. Integrating shows that the angle of $e_1$ from vertical is at most $\arcsin(f'/k_0)$. Hence
$$
 (e_1)_z>.54,\quad |\nu_z|\le f'/k_0<.839,\quad
 |X_{xy}-\gamma|\le(f-1)/k_0<.14416.
$$
The total turn of $e_2$ from $T_0$ is bounded by
$$
 I=\frac{3.243307-.2177}{3.243307+.2177}
 \left(\frac{\sqrt{120}\,a^2}{2}+\mu_0Y\right)<.38424.
$$
Indeed $|(e_2)_x|=|m|\le\mu(M-.2177)/(M+.2177)$. Thus $|\nu\cdot T_0|\le\sin I<.375$ and $\nu\cdot N_0>\sqrt{1-.375^2-.839^2}>.394$ by continuity from the inlet.

For completeness sharpen the horizontal support bounds of the bare original curve. Its six symmetry-axis support distances alternate between $A\in(.90260957,.90281224)$ and $B\in(1.10079036,1.10093873)$. The intersection of these six supporting half-planes has equivalent successive vertices with squared norm $A^2+[(B-A/2)/\sin(\pi/3)]^2<1.18^2$. Consecutive bounding lines do form its vertices since $A/2<B<2A$. The convex hull of the six axis points contains the regular hexagon with vertices of radius $.90260957$ and hence contains the disk of radius $.781$. For $h(v)=\gamma\cdot N_0$ in normal angle $v$, $h'=\gamma\cdot T_0$ and $h''=\rho-h$. These bounds and $.2177<\rho<1/.61699$ give $|h''|<.964$. On $0\le v\le v_0=.617(.790)=.48743$, the exact circle gives $h=1/.617+(A-1/.617)\cos v$ and $|h'|<.34$. On $[v_0,U]$, $U=\pi/3$, symmetry gives $h'(U)=0$. Thus
$$
 |h'|\le\min\{.34+.964(v-v_0),.964(U-v)\}<.440,
 \qquad h\ge B-.440(U-v_0)>.854 .
$$
The earlier circle has $h\ge A$. The two inequalities extend over the whole circle by symmetry.

Project into the $N_0,T_0$ frame. For every material pair $(x,u)$,
$$
 X_{xy}\cdot\nu_{xy}>.854(.394)-.440(.375)-.14416>.027,\qquad
 \det(X_{xy},(e_2)_{xy})>.854-1.18(.38424)-.14416>.256 .
$$
At a fixed $x$ the second inequality gives strictly increasing azimuth as $u$ runs once round the material circle; the winding number is one by continuity from $x=0$. At fixed azimuth the sign of the height derivative is that of $X_{xy}\cdot\nu_{xy}$, by the $(z,\arg X_{xy})$ Jacobian. Its positivity gives global injectivity on the collar. The horizontal inequality controls axial projection and does not establish the three-dimensional support bound on $X\cdot\nu$ used by the R336 radial-offset proof of reach. Each point with $x>0$ has $z>.350$; the original upper belt ends at $.350$ and the arm/shoulder surfaces remain in the lower slab. Reflection proves the same on the lower side. Uniformity under the original phase is immediate.

In the tight phase initial coordinates, $|X_{xy}|<1.325$, $|z|\le.770001$, $|X|<1.534$ and $\sqrt{(2.197+|X_{xy}|)^2+(.233+|z|)^2}<3.663$. Thus these two exact new collars preserve the strong R340 size tests: neither arm-to-new nor new-to-new distance can control a diameter larger than 3.759, and the original persistent material hold and Hausdorff witnesses are still separated from the new points. On the bordered union one has $D\le3.759$, $\mathrm{diam}(H)>1.45957$, $\delta_{\rm hold}>.7733594$ and $\delta_E\ge(4.2160538-3.759)/2$. An eventual cap must pay its own size, two-jet compatibility, and nonlocal reach.

From the topic directory run `node scripts/3f95_strong_monotone_mu_budget.cjs /tmp/r327-monotone-coast.json`. The source SHA-256 is `b26a361aba5f562f39479f3ad219b73ad502b6a1d0d8e28bdb523a0fdac249b5` and the newline-terminated JSON receipt is `ef6b299ebea31f34f1c55e416bf50118d43bbcd1cb01ca85d702ad9ef75f83ab`. Astra-visible-flex-3f95e8ce-20261129.

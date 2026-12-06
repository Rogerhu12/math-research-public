# R464. A longer gripped negative shoulder with oblique displacement above $0.3434$

There is a fixed embedded $C^2$ rotational-metric disk $F$ with an exactly horizontal open polar patch, a positive radial core outside its grip transition, and a full outer annulus of negative Gaussian curvature. Write $S=F(M)$ and let $R$ rotate by $\pi/4$ around its vertical axis. At the same choice of all parameters,
$$
 d_H(S,RS)>.3434,\qquad \sup_S\max_i|\kappa_i|<4.78.
$$
Normalize the mean height at the original unit cut to zero. With $O=(0,0,2.55)$ and the normal pointing upward on the core,
$$
 \sup_S|F-O|<3.35,\qquad \inf_S[-N\cdot(F-O)]>.37.
$$
The outer material radius belongs to $(1.8799,1.8801)$. On its full negative shoulder $Q=w\,II(V,V)>.179$, $U_z>.789$, $N_z>.422$ and $|V_z|<.237$. Thus this one genuine lower disk fits the diameter envelope $6.70$, the curvature and radial support budgets for a $0.201$ normal layer, and the $0.335$ displacement budget. Completing the surface still requires a compatible upper part and a witness for the complete image.

## The physical input and characteristic strip

Use the zero-boundary-perturbation donor of [R460](R460-a-genuine-smaller-amplitude-polar-donor-and-all-harmonic-dirichlet-ball.md). In $g=ds^2+w^2d\theta^2$, set $ds=w\,d\tau$, $u=w_s$, $U=F_s$, $V=F_\theta/w$, $N=U\times V$, $P=w\,II(U,V)$ and $S_2=w\,II(U,U)$. The initial circle has $w=1$, $u=1/\sqrt{3.4}$. With $\phi=4\theta$ and the exact R460 period root $a_0$,
$$
 z_b=.01892\cos\phi,\quad
 U_z=u(a_0+.10406\cos\phi),\quad V_z=-.07568\sin\phi,\quad
 n=(1-U_z^2-V_z^2)^{1/2},
$$
$$
 Q=\frac{(V_z)_\theta+uU_z}{n},\qquad
 P=\frac{(U_z)_\theta-uV_z}{n}.
$$
These are exact functions. The root enclosure of R460 and the source's $3\,10^{-11}$ input cushion cover the decimal center $1.566911390669948371$. In particular the input encloses the actual values and derivatives of $U_z$ used above.

Take $\kappa_0=.14$, $T=.141232064418$, $q_0=\sqrt{1-u_0^2}$, $x_0=u_0/q_0$, $y_0=\kappa_0/q_0^2$. On the fixed strip $0\le\chi\le T$, put
$$
 x=x_0\cos\chi+y_0\sin\chi,\quad y=y_0\cos\chi-x_0\sin\chi,\quad
 q_r=(1+x^2)^{-1/2},\quad c=yq_r,\quad
 w=y_0/y,\quad u=xq_r,\quad \kappa=cq_r,\quad d\chi=c\,d\tau.
$$
Here $u_\tau=\kappa^2$ and $K=-\kappa^2/w^2$. At $\chi=0$ initialize $\alpha=\arctan((P+\kappa_0)/(Qc_0))$, $\beta=\arctan((P-\kappa_0)/(Qc_0))$. The full two-family integral system and physical frame transports are those derived in [R450](R450-a-genuine-sign-changing-angular-curvature-band-on-the-gripped-disk.md). In particular, with $d=\sin(\alpha-\beta)$, the recovered physical curvatures are
$$
 Q=\frac{2q_r\cos\alpha\cos\beta}{d},\qquad
 P=\frac{\kappa\sin(\alpha+\beta)}{d},\qquad
 S_2=\frac{2q_r c^2\sin\alpha\sin\beta}{d}.
$$
They solve the complete Gauss and Codazzi equations with the genuine incoming frame and position period. The characteristic change of variables retains the physical angle, including the reflection axes.

The [observer](../notes/2026-12-06-e68bc6c3-amplitude-large-regular-negative-shoulder.mjs) checks the R436 dyadic twiddle source digest, evaluates the explicit donor on 32768 closed material angle cells and selects 4096 physical-label intervals by cumulative nominal $Q$. Groups of four determine 1024 characteristic intervals. The nominal weighting only selects the mesh. Every initial bound includes the entire selected interval. The scalar and frame enclosures, guarded rectangle arithmetic, two-sided frame intersections, positive label densities, and mirror-axis binning are the [R456](R456-a-gripped-macroscopic-negative-shoulder-with-positive-angular-curvature.md) observer with the new actual data, endpoint and curvature scale. All trigonometric evaluations within the characteristic rectangles use Taylor enclosures with their domain guard. On the compact strip the computed full fields satisfy
$$
 d>.0770761,\quad .1792522<Q<8.924050,\quad
 \max|\kappa_i|<4.769958,\quad
 U_z>.78925759,\quad |V_z|<.23667583,\quad N_z>.42281315 .
$$
The level-192 outer stair has both $\chi$ lower bounds above $.14168357>T$. The positive characteristic Jacobian, cylinder degree one and entrance boundary give full material-angle coverage. Direct endpoint interval evaluation gives $1.87999998<w(T)<1.88000002$. The integer-node mesh digest is
~~~text
bca6043f7146490504ea6f591d4d77657ea897834b22916754068a6c548f3952
~~~
The [receipt](../notes/2026-12-06-e68bc6c3-amplitude-large-regular-negative-shoulder-receipt.json) records the raw field, frame, endpoint and axis enclosures.

## Two entire-image supports

The incoming horizontal quarter-frame yaw derivative is $(uN_z+QU_z)/(1-V_z^2)$. Integrating the true tangent over $0\le\theta\le\pi/4$ with the R456 half-sector symmetry and R460's exact period gives the two starting radii $R_X\in(.9747526,.9748685)$ and $R_Y\in(1.0176777,1.0177303)$. On each mirror meridian $P=0$ and $U=\cos\gamma\,e_\rho+\sin\gamma\,e_z$. Thus
$$
 \gamma_\chi=-\kappa^2/(Qc),\qquad
 R_\chi=(w/c)\cos\gamma,\qquad z_\chi=(w/c)\sin\gamma .
$$
The complete axis cells intersecting each of 160 physical $\chi$-bins bound these three integrals. The observer also evaluates $R-.4z$ directly and verifies that its derivative is positive throughout both axes.

| True limiting outer quantity | Narrow axis | Wide axis |
|---|---:|---:|
| $R$ | $(1.69242,1.70592)$ | $(1.99252,2.00146)$ |
| $z$ | $(1.43532,1.45141)$ | $(1.23873,1.24994)$ |
| $R-.4z$ | $(1.11673,1.12693)$ | $(1.49687,1.50164)$ |

For the horizontal mirror direction $e_h$ use $e=(.4e_h+e_z)/\sqrt{1.16}$. Every projected parallel on the shoulder has positive signed turning since
$$
 (V\times V_\theta)\cdot e=(uN+QU)\cdot e>0.
$$
Indeed $u,Q>0$ and $N_z,U_z>.4/\sqrt{1.16}$. Rotation of the projection normal from vertical to $e$ retains positive turning, so its turning number is one. The projected parallel is strictly convex, and reflection identifies its positive axial point as its support point for $e_h-.4e_z$. Along each meridian the support increases to the terminal value. The positive donor is a graph with $N_z>.409$ throughout by R460, so $F\cdot(e_h-.4e_z)$ has no interior maximum there. The interval integration gives the difference between the two unit-direction supports of the entire limiting disk in $(.34348626,.35736636)$. Rotation through $\pi/4$ takes one support direction to the other, so the whole-image Hausdorff distance is at least this difference.

## Fixed smooth join, grip and the center bound

At the incoming cut $Q>.30$. Join the original curvature to the negative-annulus curvature by the short radially smooth, angularly analytic connector of R436 and R456. Its Cauchy solution tends to the nominal input as the layer width tends to zero. At fixed $Q,P$, $S_2=(P^2+w^2K)/Q$ is affine in the control. Convexity of the matrix norm bounds the curvature along the switch by the larger endpoint norm with a vanishing perturbation. Use R460's insertion of the R435 fixed open horizontal grip. The actual exterior traces converge to the nominal traces, the core and sleeve can have absolute shape below $2.24$, and the inner rescaled gradients tend to zero. Continuous dependence of the compact characteristic rectangle system, its positive Jacobian and the strictly exterior stair carry the above strict conclusions to one fixed joined and gripped disk. The starting $w,u$ of the true outer hyperboloid are taken at the actual connector exit. The horizontal projected parallels are strictly convex. Positive $N_z$ gives positive normal speed of these projected curves in the outward material direction, hence they are nested and the full disk is embedded.

For the limiting negative annulus write $t=V_h/|V_h|$ and let $m$ be its horizontal outward unit normal. Write $X_h=h_m m+l t$. By convexity and the fourfold rotations of $X_h$, one has $h_m>0$ and $|l|\le h_m$. Orientation and orthogonality give
$$
 -N_h\cdot X_h=(U_z h_m+N_z V_z l)/|V_h|\ge0.
$$
Throughout the shoulder $w_s=u\ge 1/\sqrt{3.4}>.542$, so its meridional length is less than $.881/.542$ and $z<1.65$. Thus $-N\cdot(F-O)>.422(.90)>.37$. On the original positive graph the height is convex and its horizontal gradient vanishes at the pole. Consequently $X_h\cdot\nabla z\ge0$, $z\le.01892$ and $N_z>.409$. This yields a strictly larger support margin. On the rescaled inner grip pieces $X_h=O(\rho)$, the slope is $O(\rho)$ and $N_z\to1$. On exterior compacts convergence and the short connector preserve the strict center bound.

On the positive core, a quarter-circle arc at material radius $w\le1$ has length $\pi w/2$, while its chord between quarter-rotated points is at least $\sqrt2\,|X_h|$. Therefore $|X_h|<1.112$. R460 gives $z>-.600$ after choosing the fixed perturbation sufficiently small. These two bounds imply $|F-O|<3.35$. Allow initial shoulder height $>-.021$ after the short join. If a shoulder point has $z<.35$, its meridional distance from the unit cut is at most $.371/.789$ up to a vanishing transition error, so $|X_h|<1.584$. Its vertical distance to $O$ is $<2.572$. If $z\ge.35$, horizontal convexity and the narrow mirror radii $<1.707$ bound both Cartesian horizontal components by $1.707$. The narrow radii increase outward by the same axial integrals. The vertical distance is now at most $2.20$, giving $|F-O|<3.27$. All strict bounds persist with one choice of connector and grip parameters.

## A local witness under further extension

The actual point $Y=(R_Y,0,z_Y)$ on the rotated terminal circle already witnesses the support difference against the complete disk. It also gives a local ball for subsequent shoulders. Fold a terminal point by the dihedral symmetries into $0\le y\le x$. This preserves its height and can only decrease its horizontal distance to $Y$. Strict horizontal convexity makes the tangent yaw run from $\pi/2$ to $3\pi/4$ on this sector. Thus $x\le R_X$, $dy/d\theta\ge w\sqrt{1-.237^2}/\sqrt2$ and
$$
 z\ge z_X-Ly,\qquad L=\frac{.237\sqrt2}{\sqrt{1-.237^2}}<.346 .
$$
For the limiting disk set $d_0=R_Y-R_X$ and $a_0=z_X-z_Y$. The independent $z$-intervals and the directly integrated axial supports give
$$
 a_0>.18538,\qquad d_0+.4a_0>.36994.
$$
Let $d$ and $a$ denote the starting point's horizontal distance from $Y$ and signed height above $Y$. On any outgoing unit-speed meridian segment with $U_z\ge c=.77$, its endpoint has distance from $Y$ at least $c d+s_0 a$, where $s_0=\sqrt{1-c^2}$. Indeed, projection on the unit vector with outward horizontal component of length $c$ and vertical component $s_0$ starts at this value and is nondecreasing. With $B=\sqrt{c^2-s_0^2L^2}$, the elementary inequality $c\sqrt{d_0^2+y^2}-s_0 L y\ge B d_0$ gives
$$
 c d+s_0 a\ \ge\ B(d_0+.4a_0)+(s_0-.4B)a_0>.3365 .
$$
This leaves distance $>.336$ on one fixed gripped and smoothly joined disk and on outgoing segments meeting the stated slope condition. All individual points at height $z\ge1.586$ have distance $>.335$ from its selected $Y$ because $z_Y<1.2501$. Therefore a subsequent completion also preserves the witness ball of radius $.335$ if every added point either lies at that height or is reached along one of the stated segments. This criterion only uses the true incoming disk and the geometry of the proposed added region.

The closed matching equations and the exclusion of the witness ball by the actual remaining part concern the same completed surface.

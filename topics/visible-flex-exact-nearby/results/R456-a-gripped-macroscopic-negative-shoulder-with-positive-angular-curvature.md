# R456. A gripped macroscopic negative shoulder with positive angular curvature and a certified oblique displacement

Use the seven fixed boundary coefficients from [R454](R454-the-complete-pointwise-cauchy-port-of-the-selected-seven-harmonic-positive-filling.md). One sufficiently small fixed grip insertion yields an embedded rotational-metric disk with an exactly horizontal open polar patch and an outer negative-curvature annulus of positive width. Its whole-image Hausdorff distance from its vertical rotation by \(\pi/4\) exceeds \(.3026\). Throughout the new full negative annulus,
\[
 w\,II(V,V)>.164,\quad k_*<4.01,\quad U_z>.781,\quad N_z>.395,\quad |V_z|<.249 .
\]
Its outer material radius lies between \(1.6698\) and \(1.6701\). The terminal circle is noncharacteristic for the radial Codazzi equations. The complete disk has absolute principal curvature below \(5.553\). The R448 closed shoulder matching problem remains to be solved. A further extension can change support or introduce new pairs for reach.

## Incoming true data and the finite metric

Write \(g=ds^2+w^2d\theta^2,\ U=F_s,V=F_\theta/w,N=U\times V,\ ds=w\,d\tau,\ u=w_s,\ Q=wII(V,V),P=wII(U,V),S=wII(U,U)\). The nominal true R454 positive disk ends at \(w=1,\ u=1/\sqrt{3.4}\). Choose heights relative to the mean \(h(1)\) of the original cut. In \(\phi=4\theta\) the boundary height is \(z_b=.022\cos\phi+\sum h_j\cos(j\phi)\), with the seven specified R454 rational \(h_j\). Its certified reference normal derivative is
\[
 \widetilde U_z=u\Big(a_0+.121\cos\phi+\sum_{j=0}^{37}d_j\cos(j\phi)\Big).
\]
The strong-port receipt gives the 38 centers with errors \(<2.03\,10^{-20}\), and the true \(U_z\) differs from this function by \(<2.501\,10^{-14}\). Set \(V_z=(z_b)_\theta\) and \(n=(1-U_z^2-V_z^2)^{1/2}>0\). R454 bounds the actual \(Q,P\) relative to the smooth reference expressions
\[
 \widetilde Q=((z_b)_{\theta\theta}+u\widetilde U_z)/\widetilde n,\qquad
 \widetilde P=((\widetilde U_z)_\theta-uV_z)/\widetilde n
\]
by \(4.01\,10^{-13}\) and \(2.55\,10^{-5}\), respectively. Here \(\widetilde n=(1-\widetilde U_z^2-V_z^2)^{1/2}\). These are pointwise physical angular inputs. The calculation never differentiates the true \(P\) error.

Use the hyperboloid metric and characteristic coordinates of [R450](R450-a-genuine-sign-changing-angular-curvature-band-on-the-gripped-disk.md), now with
\[
 \kappa_0=.18,\quad q_0=\sqrt{1-u_0^2},\quad x_0=u_0/q_0,\quad y_0=\kappa_0/q_0^2,\quad T=.1544.
\]
For \(0\le\chi\le T\), set \(x=x_0\cos\chi+y_0\sin\chi,\ y=y_0\cos\chi-x_0\sin\chi,\ q_r=(1+x^2)^{-1/2},\ c=yq_r,\ u=xq_r,\ w=y_0/y,\ \kappa=cq_r,\ d\chi=c\,d\tau\). Thus \(u_\tau=\kappa^2,\ K=-\kappa^2/w^2<0\). Direct endpoint substitution gives \(1.6699<w(T)<1.6700\). An incoming thin layer matching the original positive curvature is inserted below.

At \(\chi=0\), \(A=(P+\kappa_0)/Q,\ B=(P-\kappa_0)/Q\); \(A>B\) is verified on each input cell. In the characteristic system of R450 use \(\alpha=\arctan(A/c_0)\), \(\beta=\arctan(B/c_0)\). Its semilinear equations, angular reconstruction and inverse formulas
\[
 Q=2q_r\cos\alpha\cos\beta/\sin(\alpha-\beta),\quad
 P=\kappa\sin(\alpha+\beta)/\sin(\alpha-\beta),\quad
 S=2q_r c^2\sin\alpha\sin\beta/\sin(\alpha-\beta)
\]
apply with these new physical data. The vertical frame evolves along both characteristic families by the two skew systems in R450. Its initial vertical components are enclosed independently of the two characteristic angles. Integration from the true incoming frame preserves its angular monodromy, position period, material clock and dihedral symmetries.

## Whole cells, coverage and the two mirror axes

The [complete observer](../notes/2026-12-06-e68bc6c3-amplitude-seven-harmonic-negative-shoulder.mjs) reads the frozen real R454 port receipt and the R436 dyadic trigonometric kernel, checking both source digests. On 32768 closed fine angular intervals, use their midpoint twiddles from the 65536-point R436 table. Converting the dyadic unit twiddles to binary64 changes each by less than \(2\,10^{-15}\). The half angular width in \(\phi\) is \(\pi/32768\). For example the angular variation of \(U_z\) of the reference series on one fine cell is bounded by this width times \(u(.121+\sum j|d_j|)\); the bounds on \((\widetilde U_z)_\theta,V_z,(z_b)_{\theta\theta}\) use the corresponding absolute derivative sums. The explicit additive cushions in the source exceed the finite-sum, coefficient, twiddle and root-constant roundoff errors. The \(Q,P\) intervals are separately enlarged by \(5\,10^{-13},2.551\,10^{-5}\), in addition to the arithmetic enlargement. The intake frame includes the true \(U_z\) error. Its 1024 starting-angle boxes are unions of the fine cells on both sides of their physical angular centers.

The chosen nonuniform physical nodes are integer multiples of \(\pi/(2\cdot32768)\). 4096 such nodes are selected by the cumulative nominal \(Q\); the observer merges consecutive groups of four and retains all angles within each group. The enclosed \(A,B\) are converted to the two sine/cosine pairs and original-label densities exactly as in R450. The entire-cell semilinear integral tests and both Cartesian-frame transports of R450 are applied on the new 1024-label mesh. Scalar operations use the same guarded outward binary64 enlargement and checked square roots as the R450 frame observer. The field and frame source are evaluated on every full rectangle. The largest unguarded squaring in the trace-to-curvature expression is covered by its explicit \(10^{-11}\) enclosure (the trace is bounded by the same guarded square-root argument below \(4096\) after squaring). Bounds on \(|\chi|\) for all Taylor evaluations are checked. Where \(\chi\le T\), the physical-coordinate Jacobian has strictly positive magnitude, since both densities remain positive and \(\sin(\alpha-\beta)>.0857\). The outer stair at level 214 has \(\chi>.1546519\) on both sets of edges. Equivariance, boundary degree one and the common sign of the local degree therefore give exactly one preimage for every material point up to \(T\). R450 supplies the continuation argument and the reconstructed periodic immersion. The resulting nominal whole-field enclosures are
\[
 .1644227<Q<6.63010,\quad k_*<4.00638,\quad
 U_z>.7819725,\quad N_z>.3960831,\quad |V_z|<.247788.
\]
Here \(k_*=(|Q+S|+\sqrt{(Q+S)^2+4\kappa^2})/(2w)\). These bounds include the nonzero R454 errors.

The axial computation uses physical labels. Reflection about the meridian \(\theta_*\in\{0,\pi/4\}\) sends \((\xi,\eta)\) to \((2\theta_*-\eta,2\theta_*-\xi)\) modulo simultaneous translation by \(\pi/2\). This follows by reflecting the original initial labels, interchanging the two families in their unique characteristic solution, and using the physical one-sheet property. Thus every preimage of that physical axis has \(\xi+\eta=2\theta_*\pmod\pi\). The converse along the matching label component follows by the same reflection. The verifier takes all strips of cells intersecting these straight lines, including endpoints, and assigns their entire \(Q\)-enclosures to every intersecting one of 160 physical \(\chi\) bins. The conservative extra neighboring bins account for division roundoff. Independently, \(P=0\) holds on both axes by reflection.

For the actual initial axial radii integrate the projected unit tangent yaw \(Y\) from the narrow to the wide axis,
\[
 Y_\theta=(uN_z+QU_z)/(1-V_z^2),\quad Y(0)=\pi/2,\quad
 (X_\theta,Y^h_\theta)=\sqrt{1-V_z^2}\,(\cos Y,\sin Y).
\]
The incoming exact period and symmetry put the endpoint on the diagonal ray; hence \(R_X=\Delta Y^h-\Delta X,\ R_Y=\sqrt2\,\Delta Y^h\). The 16384 incoming material segments from \(0\) to \(\pi/4\) use the full yaw interval on each one and Taylor-enclosed trigonometric functions on \(|Y-\pi/2|<.81\). This gives \(R_X\in(.9695439,.9696782)\), \(R_Y\in(1.0201149,1.0201758)\).

On a physical mirror axis write \(F_s=\cos\gamma\,e_\rho+\sin\gamma\,e_z\). Its exact forward equations are
\[
 \gamma_\chi=-\kappa^2/(Qc),\qquad R_\chi=(w/c)\cos\gamma,\qquad
 z_\chi=(w/c)\sin\gamma .
\]
The true positive initial \(\cos\gamma\) increases while \(\sin\gamma>0\). Propagating the sine and cosine together by direct interval integrals gives the following final enclosures. The scalar \(R-.4z\) is integrated directly as well. Its derivative is positive on both entire axes, as verified in every bin.

| True limiting axial quantity | Narrow meridian | Wide meridian |
|---|---:|---:|
| \(R(T)\) | \([1.50234,1.51554]\) | \([1.76867,1.77436]\) |
| \(z(T)-h(1)\) | \([1.09776,1.11017]\) | \([.92262,.92951]\) |
| \(R(T)-.4(z(T)-h(1))\) | \([1.06125,1.07347]\) | \([1.39947,1.40271]\) |

## The exact oblique support and the fixed true donor

For an arbitrary basic horizontal direction \(e_h\), project each parallel to the plane perpendicular to \(e=(.4e_h+e_z)/\sqrt{1.16}\). Its signed turning numerator is
\[
 (V\times V_\theta)\cdot e=(uN+QU)\cdot e .
\]
Both terms are positive on the whole negative annulus because \(u,Q>0\) and \(N_z,U_z>.4/\sqrt{1.16}\). The angular tangent does not project to zero there. Each projected closed curve has turning number one: deform the plane normal continuously from vertical to \(e\) while retaining positive turning and nonvanishing tangent. In the horizontal plane the incoming embedded rim is strictly convex and the turning number persists over the annulus. Hence every tilted projected parallel is strictly convex. For \(e_h\) along a mirror axis, \(F\cdot(e_h-.4e_z)\) has stationary points at the positive and negative mirror points, whose two distinct horizontal coordinates and equal height identify the positive one as the maximum. The strict axial monotonicity places the largest value over the annulus at its final rim.

On the positive cap, \(N_z\) takes its minimum on the outer rim. Indeed \(N_z^2=1-|\nabla_g z|^2\) and the positive definite \(\mathrm{Hess}_g z\) excludes a nonzero interior maximum of the gradient norm. The true rim bounds give \(N_z>.3960\). Small gripped-hole insertions keep \(N_z>.394\): on compact exterior sets the positive solution converges, the rescaled inner pieces have slope \(O(\rho)\), and the innermost transition satisfies the R435 graph bounds. Equivalently, inside the remaining positive domain the same gradient maximum principle applies with the small inner circle included in the boundary. No interior point of this cap can maximize \(F\cdot(e_h-.4e_z)\), since its normal would have vertical component of absolute value \(.4/\sqrt{1.16}<.372\). This argument also passes the thin transition. Thus the support of the complete gripped disk in each of the two specified oblique directions is attained on its terminal meridian. Their unit-direction difference in the limiting exact construction satisfies
\[
 .30269428<\frac{(R_Y-.4z_Y)-(R_X-.4z_X)}{\sqrt{1.16}}<.31702968 .
\]

To match the original positive metric jet, change the radial curvature through a sufficiently short angular analytic connector of the type used in R436. Here \(Q>.38\) at the incoming circle, so the regular radial Codazzi system applies throughout a small layer; the metric control traverses the interval between its old and new curvature and the full \(Q,P\) and frame traces tend to the specified R454 incoming ones as the width tends to zero. At fixed \(Q,P\), \(S=(P^2+k)/Q\) is affine in \(k\), hence the operator norm of the shape matrix on this interval is bounded by the larger of its two endpoint norms. The old R454 rim lies below \(2.216\) and the negative-side matrix lies within the new whole-field bound. The short true connector keeps its norm below \(4.01\). Start the new hyperboloid at its own true \(w,u\) and match its initial \(k\). R435/R444/R454 provide sufficiently small fixed true grip data. Continuity of the regular two-family integral system on the compact labeled strip, the positive Jacobian and the strict outer coverage leave all the reported weakened inequalities valid simultaneously. The old positive fill has the strict R449 bound \(5.553\); on the gripped core and sleeve the R435 rescaling and its controlled principal curvatures preserve this bound. The embedded graph follows from positive \(N_z\), strictly convex horizontal parallels and outward projected radial motion, joined to the old embedded cap. The exact rotational metric and its horizontal polar disk therefore coexist on the selected embedded donor. Using the two rotated support directions gives the asserted whole-image Hausdorff lower bound.

The [machine-readable receipt](../notes/2026-12-06-e68bc6c3-amplitude-seven-harmonic-negative-shoulder-receipt.json) records all raw bounds and the physical mesh digest. Running the single source from the topic notes directory reproduces the computation.

~~~sh
node 2026-12-06-e68bc6c3-amplitude-seven-harmonic-negative-shoulder.mjs
~~~

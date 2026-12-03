# One common positive clock matches the position moments of both physical mirror meridians

The [long negative shoulder obstruction](R938-the-true-compact-mirror-waist-cannot-reach-its-small-spindle-with-the-original-long-negative-turn.md) uses the position, tangent and remaining length of a true long-axis meridian. Here the first curvature sign change, the radial metric and both true axis shapes can be chosen together. After choosing the angles, all meridian positions and the material radius are integrals **linear in one positive scalar density**. Subject to a finite dimensional nonsingularity test there is an explicit exact simultaneous correction of these moments. This construction prescribes two mirror meridians and their Gauss equations. A surface between them still has to satisfy the full Gauss and Codazzi equations, and the global reach of such a surface has to be checked.

## True mirror data and one new waist

Use cylindrical material $dt^2+p(t)^2du^2$ and the unit meridian direction towards the upper pole. At the positive long- and short-axis points write $(r_j,z_j)$ in their respective outward-horizontal and upward planes. Then $T_j=(\sin\theta_j,\cos\theta_j)$, $N_j=(-\cos\theta_j,\sin\theta_j)$ and the mixed second form vanishes. Orient $N=T\times e$ where $e=X_u/p$. The axis Gauss equations are
\[
r'_j=\sin\theta_j,\quad z'_j=\cos\theta_j,\quad n_j=-\theta'_j,\qquad \ell_j n_j=-p''/p.
\tag{1}
\]
The angular curves at both ends are genuinely registered. On the left take the smoothed near-stadium of perimeter $2\pi$, with high curvature $1/R$, low curvature $b$, even smoothing supported in $[-\epsilon,\epsilon]$, and waist half-height $.01$. Set $R=.31,b=.21,\epsilon=.04$. The high half-sector is $s_H=\pi(1-b)/(2(1/R-b))$, the complementary low tangent-turn angle is $\delta=b(\pi/2-s_H)$. The two raw half-widths are $A_0=R+(1/b-R)\sin\delta$ and $B_0=R+(1/b-R)(1-\cos\delta)$. Integrating the difference between one angular kink and its convolution gives at most $(1/R-b)\epsilon^2/2$ for each true width, by the [integrated even-kernel estimate](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md). Thus
\[
 A-B\ge (1/b-R)(\sin\delta+\cos\delta-1)-(1/R-b)\epsilon^2>.93=3R.
\]
For elementary margins, $0.243<\delta<0.244$, $1/b-R>4.45$, $1/R-b<3.02$, and the lower bound $4.45(.243-.244^3/6-.244^2/2)-3.02(.04)^2>.932$. A closed realization containing the high cylindrical sector has reach at most $R$. Hence reach at least $D/10$ would imply $D\le3.10$. The change of the distance between a pair of opposite fixed labels at a quarter-period phase shift is $2(A-B)$. For every translation and every orthogonal map the larger displacement of this pair is at least $A-B>.3D$. This is conditional on the sought thick realization. Small physical perturbations for marking the unlabelled image require their own strict margins.

The right data are the two **actual** axis positions, unit tangents and shapes of the registered $\sigma=.19$ spindle end on its exterior flat boundary. The [positive cap and its flat continuation](R938-the-actual-small-spindle-closes-the-entire-positive-ramp-and-outer-flat-annulus.md) fix a whole surface patch. The numerical data in this experiment are from the three resolved circles in official run 47023562656, with the physical outer file at 256 azimuths having SHA256 95945586be660eec4e4ec7cd258a2ae3e4d96d88915df8f0e53119ced66caac9. Its radius, slope, planes and tangents are fixed throughout a design. A common translation changes both heights by $H-1.17$. A shift of its intrinsic radial origin changes its displayed $t$ values. Neither operation changes its own geometry.

## The variable metric and the exact axis equations

Use $x\in[0,1]$ on the part being designed. Choose $\beta(x)\in(-\pi/2,\pi/2)$, two positive gains $g_j(x)$ and a positive density $\lambda(x)$. At the left end prescribe the actual $t_C,p_C,r_{j,C},z_{j,C},\theta_{j,C}$. Put
\[
 t=t_C+\int_0^x\lambda,\quad p=p_C+\int_0^x\lambda\sin\beta,\quad
 \theta_j=\theta_{j,C}+\int_0^x g_j\beta_x,\quad
 (r_j,z_j)=(r_{j,C},z_{j,C})+\int_0^x\lambda(\sin\theta_j,\cos\theta_j).
\]
Assume $p>0$. Then
\[
 p_t=\sin\beta,\quad \ell_j=\frac{\cos\beta}{p g_j},\quad
 m_j=0,\quad n_j=-\frac{g_j\beta_x}{\lambda},\quad
 \ell_j n_j=-\frac{\cos\beta\,\beta_x}{p\lambda}=-p_{tt}/p .
\tag{2}
\]
These are the curvatures in the actual arclength variables, including through the zeroes of $\beta_x$. Conversely any positive-$\ell_j$ mirror axis of such an immersion has (2) with $g_j=\cos\beta/(p\ell_j)$, by (1). If $\beta$ is constant on an open interval, (2) gives its necessary axis Gauss system there and imposes no additional off-axis Codazzi condition.

On a natural constant-$k_j$ sector of a negative inlet with $v=p_t$, one has $\theta_j=\arcsin(v/k_j)$, $\ell_j=\sqrt{k_j^2-v^2}/p$, $r_j=r_j(0)+(p-1)/k_j$ and $z_j=.01+\int\sqrt{1-(v/k_j)^2}\,dt$. Use these actual sector data wherever the incident fronts have left the axis untouched. The integral upper bound for an incident characteristic penetrating the constant sector is $\int\sqrt{p_{tt}/p}/\sqrt{k_j^2-v^2}\,dt$ on the increasing-slope inlet, from the two constant-sector characteristic speeds. It must be smaller than the smoothed sector half-width to use the original axis data there. The same formulas separately prescribe exact local rotational sectors by direct revolution, with this coverage issue retained when referring to a full nonround inlet. 

At a flat end $B$, the gain is $\cos\beta_B/(p_B\ell_{j,B})$. Angles at both ends are fixed by the moment $\int g_j\beta_x=\theta_{j,B}-\theta_{j,C}$. If $\beta_x$ and its first two derivatives vanish at both ends, $p$ joins the corresponding constant-slope material through four derivatives there whenever the adjoining jets agree. The physical axis $X,X_t,X_{tt}$ and angular derivatives satisfy the clamped identity
\[
 X_u=pe,\qquad X_{tt}=nN,\quad X_{tu}=p_t e,\quad X_{uu}=-pp_tT+p^2\ell N .
\]
Therefore matching the positions, tangent angles, $p,p_t,\ell$ and the zero end values of $n$ matches the two spatial jets on these labelled axis points. Two points do not constitute a matched boundary circle.

For a chord parametrization that differentiates the spatial axis two-jets twice in $t$, the gained shape can also match its actual first two radial derivatives at the flat boundary. On that flat set $a=p\ell$ along the mirror. Codazzi gives $a_t=m_u$ and $(m_u)_t=n_{uu}/p-2p_t m_u/p$. Since $n=m^2/\ell$ and $m=0$ at the mirror, $n_{uu}=2m_u^2/\ell$. Therefore $g=\cos\beta/a$ satisfies $g_t=-(\cos\beta)m_u/a^2$ and $g_{tt}=-2p_tg_t/p$. The incoming constant-$k_j$ sectors have $g_t=g_{tt}=0$ at the flat-topped negative outlet. On the other side the complete physical flat gives $m_u$ at the two axis points. Fix $\lambda(1)=1.25,\ \lambda_x(1)=0$ and use the resulting $g_x,g_{xx}$ as true end jets, with a smooth cutoff in $x$. This preserves the linear clock formulation. The numerical implementation reads $m_u$ from the resolved full periodic end and retains this numerical scope.

## A finite constructive test for all six moments

For given $\beta,g_1,g_2$ let
\[
 V(x)=(1,\sin\beta,\sin\theta_1,\cos\theta_1,\sin\theta_2,\cos\theta_2).
\]
The six prescribed quantities $(t_B-t_C,p_B-p_C,r_{1,B}-r_{1,C},z_{1,B}-z_{1,C},r_{2,B}-r_{2,C},z_{2,B}-z_{2,C})$ form one vector $b_*$. Exactly the one system $\int V\lambda=b_*$ remains for these positions, duration and radius. When duration may be selected, retain its first component as a recorded output. A shared end height contributes the same affine term to the two vertical components.

The curvature bounds at a chosen $k_*>0$ have explicit form
\[
 \lambda\ge |\beta_x|\max(1,g_1,g_2)/k_*,
 \qquad
 p_C+\int_0^x\lambda\sin\beta\ \ge\
 \frac{\cos\beta}{k_*}\max(1,1/g_1,1/g_2).
\tag{3}
\]
The factor $1$ includes the usual rotational reference. These inequalities are linear in the remaining density. Each station's axial Cartesian positions are affine as well. In particular a prescribed origin-centered ball gives convex constraints on them. These tests describe these sections and the reference. They make no claim about the largest curvature at intervening azimuths.

Here is a finite exact correction. For a proposed positive smooth $\lambda_0$, pick six smooth bumps $f_i$ with interior support and set $M_{ji}=\int V_j f_i$. If $M$ is invertible, set $c=M^{-1}(b_*-\int V\lambda_0)$ and $\lambda=\lambda_0+\sum c_if_i$. All six physical equations hold exactly. For instance one can use $\|\lambda-\lambda_0\|_\infty\le \|\sum|f_i|\|_\infty\,\|M^{-1}\|_\infty\,\|b_*-\int V\lambda_0\|_\infty$. This same bound controls every partial displacement and radius error on the unit interval; its $\sqrt2$ multiple bounds a two-coordinate displacement error. Thus known strict margins in (3), in positivity and in enclosing-ball checks pass to the exact construction when their explicit perturbation costs fit. A directed application requires enclosures for the actual polar end as well as these integrals; mesh agreement by itself does not furnish them.

Loss of moment rank is not forced by specifying both gains' traces and the true outgoing angles. On any open interval where $\beta$ is strictly decreasing, free gains can contain a smaller interval with $g_1=2,g_2=3$. The six functions there are constant, $\sin\beta$, the sine and cosine of $2\beta+d_1$, and the sine and cosine of $3\beta+d_2$. They are linearly independent by uniqueness for a finite trigonometric polynomial. Consequently six value vectors span and smooth unit-mass bumps sufficiently close to these six points give invertible $M$. To see that the two angle moments can be retained, start with positive gains satisfying them. Replace each on a sufficiently small compact subinterval by the indicated constant on a still smaller interval using a smooth cutoff. The resulting moment error tends to zero with the support length. Correct it on a disjoint compact negative-slope interval by a fixed smooth bump of nonzero $\int f\beta_x$; positivity persists. Further, interpolate from the original pair to this modified pair. At the six independent points the determinant is real analytic in the interpolation parameter, since the new $\theta_j$ are affine in it and the entries are trigonometric. It is nonzero at the modified pair, hence nonzero for arbitrarily small positive parameters. Endpoint gains and angle moments hold along the interpolation. This is local density of the full-rank condition in any fixed finite smooth norm. Its inverse may nevertheless be poorly conditioned, and prescribed terminal positions need not lie in the positive-clock cone.

## Checks in the transverse and meridional directions

At station $t$ the physical quarter-latitude has length $L=\pi p/2$, displacement $d=(-r_1,r_2,z_2-z_1)$, starting tangent $(0,1,0)$ and final tangent $(-1,0,0)$. If the normal curvature has absolute value at most $k_*$, this space curve's curvature is at most $k=\sqrt{k_*^2+(p_t/p)^2}$ by the intrinsic parallel's geodesic curvature. For every unit $w$, put $a,b$ equal to its angles from the two end tangents. The integrated two-sided tangent bound is
\[
 w\cdot d\le\int_0^L\cos\max(0,a-ks,b-k(L-s))\,ds .
\tag{4}
\]
Necessarily $kL\ge\pi/2$. Under this condition $|a-b|\le kL$. The integral equals $L-(a+b-\sin a-\sin b)/k$ when $a+b\le kL$, and $(\sin a+\sin b-2\sin((a+b-kL)/2))/k$ otherwise. This follows by integrating the two linear cones, which are disjoint or meet respectively. The same bound along a unit meridian uses $k=k_*$ and its actual clamped endpoint tangents. On a monotone meridian turn from $a$ down to $b$ with $|\theta'|\le k_*$, its time-displacement measure contains Lebesgue angle measure $d\theta/k_*$ on $[b,a]$. Indeed $\int f(\theta)\,dt\ge\int f(\theta)|\theta'|\,dt/k_*=\int_b^a f(y)\,dy/k_*$ for all continuous nonnegative $f$. The compulsory (duration,horizontal,vertical) moment therefore equals $((a-b)/k_*,(\cos b-\cos a)/k_*,(\sin a-\sin b)/k_*)$ before the remaining nonnegative measure. Formula (4) includes the earlier diagonal long-axis test and checks whether two independently feasible meridians fit on the same transverse latitude. Passing finitely many directional checks does not prove the complete family (4).

The accompanying one-material experiment uses a true negative inlet which is exactly quartic in $p$ near the waist and ends with vanishing $p_{tt},p_{ttt},p_{tttt}$. In the designed middle it uses three smooth angular pieces with consecutive $\beta$ values $\beta_C,-.62,-.62+\omega,-\pi/2+.18$. The sign of the single middle excursion is free. All stage switches have vanishing first three angular derivatives. The program saves the gain and clock coefficients, the two physical traces and their spatial two-jets, the negative-front coverage, the material $t$ coordinate of the fixed positive end, and the full restored outer-ring labels. The last refinement holds coefficients fixed. The remaining full closed-surface problem is to realize the intervening azimuths, match the entire clamped rings and control the resulting physical reach.

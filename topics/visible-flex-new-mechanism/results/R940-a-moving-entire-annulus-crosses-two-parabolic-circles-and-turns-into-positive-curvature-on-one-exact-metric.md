# A moving entire annulus crosses two parabolic circles and turns into positive curvature on one exact metric

**Proved.** There is an exactly isometric $C^2$ motion on $|l|\le .310$, $u\bmod 2\pi$, with one metric $dl^2+J(l)^2du^2$. Both ends pass from negative curvature through a simple parabolic circle to a **whole** collar of curvature $+1/4$ on $.304\le |l|\le .310$. The derivative of the orbit radius in the outgoing direction is already negative at each end. All the following bounds hold for this same annulus.

* Diameter $<2.800$ throughout the motion. Both opposite-center comparisons hold at $.292$. Even as a compact subset with its two free edges, its reach is at least $.284$.
* On $.99\le t\le.995$ the material displacement after registration, with either sign of the orthogonal matrix, is $>.858$. The image differs up to isometry from its initial image throughout this interval. In any closed continuation only finitely many such times can lose the unmarked witness. Thus a future continuation keeping initial diameter below $2.84$ and reach at least $.284$ would have both required motions at one time.
* This leaves two positive cap problems. The material targets, spatial Cauchy data and second forms on both rims are determined by the construction. The result does not supply the two remaining disks.

This changes the starting waist in the [mass-coordinate shoulder method](R940-the-open-chiral-shoulder-reaches-a-transverse-parabolic-port-with-a-single-scalar-matching-condition-for-the-positive-disk.md). Here the waist itself changes shape with time. Its analytic angular data admit direct continuation into positive curvature. No exactly circular open arc or protected seat is needed for the witnesses.

## Actual waist and the common metric

The time range is $0\le t\le .995$. With $b=.34$ and $M=\prod_{j=1}^{14}(2j-1)/(2j)$ set
$$
 P_t(x)=b+\frac{1-b}{M}\big((1-t)\cos^{28}x+t\sin^{28}x\big).
$$
Integrate $\Gamma'_t=P_t(x)(\cos x,\sin x,0)$, choosing the origin by central symmetry. This gives a strictly convex plane curve, perimeter $2\pi$, with material arclength $u$ measured from $x=0$. It closes by half-turn symmetry. With $e_3$ the vertical vector, prescribe
$$
 X(0,u)=\Gamma_t(x),\qquad X_l(0,u)=e_3.
$$
The normal convention is $N=T\times V$ with $T=X_u/J,\ V=X_l$, so $N$ is outward and the signed shape operator is $dN$. At zero, $T=(\cos x,\sin x,0)$, $N=(\sin x,-\cos x,0)$.

For $l\ge0$ use $J''=-KJ,\ J(0)=1,\ J'(0)=0$, and extend evenly. The following prescription uses $S(v)=10v^3-15v^4+6v^5$ for all steps. By a step from $a$ to $b$ on an interval we mean $a+(b-a)S(v)$ in the increasing affine coordinate $v\in[0,1]$.

| Range of $l$ | $K$ |
|---|---|
| $[0,.300]$ | $-(3+(1-(l/.300)^2)^3)/1600$ |
| $[.300,.304]$ | Step from $-3/1600$ to $1/4$ |
| $[.304,.310]$ | $1/4$ |
| $[.310,.311]$ | Step from $1/4$ to zero |
| $[.311,.325]$ | Zero |

Only the first three rows belong to the retained annulus. The extension supplies room to prove the rolling statement at the edges. Beyond $.310$ the prescription can be changed in seeking a cap.

Write $h=J'/J$. Since the mean of the step is $1/2$, integration gives $\int_0^{.325}|K|<.00288$. The equation $h'=-K-h^2$, first using $|h|\le.003$ as a bootstrap, gives $|h|<.0029$ and $|h|<.00076$ through $.300$. In particular
$$
 \int |h|<.00031,\quad .9996<J<1.0004,\quad J'(.310)<-.0012.
$$
For the last inequality use the signed integral of $K$ through $.310$, bounded below by $-.300(.0025)+.004(.25-.001875)/2+.006(.25)>.00124$.

## Angular mass and a strip estimate through the change of type

In the frame $(T,V)$ let
$$
 S_X=\begin{pmatrix} k&m\\m&n\end{pmatrix},\qquad
 k=1/p,\quad m=q/p,\quad n=Kp+q^2/p .
$$
This enforces the Gauss equation. The two Codazzi equations at fixed $u$ are
$$
 k_l=m_u/J+h(n-k),\qquad m_l=n_u/J-2hm .
$$
In an angular coordinate $x$ of period $2\pi$ let $\langle\,\cdot\,\rangle$ denote its mean. Set $Z=q^2+Kp^2$ and solve
$$
 \begin{aligned}
 p_l+B p_x&=-q_x/A+h p(1-Z),\\
 q_l+B q_x&= K p_x/A-h q(1+Z),\\
 A'&=h A\langle Z\rangle,\qquad B_x=h(Z-\langle Z\rangle),\qquad\langle B\rangle=0
 \end{aligned}
$$
from $p=P_t,\ q=0,\ A=1$. Parity in $x$ is even for $p$ and odd for $q,B$. Once $p,A>0$, use
$$
 u_x=A p/J,\qquad u_l=-(A p B+q)/J,\qquad u(l,0)=0.
$$
The first two derivatives are compatible by the equations, the period stays $2\pi$ and the two Codazzi equations follow by substitution. This uses a variable mass period $2\pi A$ and a fixed material label $u$.

Take $D=.05$ through $.300$ and $.50$ thereafter, so $|K|\le D^2$. Put $Y=(p,q/D)$, and use the sums for $j=0,1,2$
$$
 W_j=\sum_{\nu\in\mathbb Z}|\nu|^j e^{\rho|\nu|}\,|\widehat Y_\nu|_2,\qquad
 \rho=.032-\int_0^l (D/.999+9|h|).
$$
Here the zeroth power at zero is one. We have $\rho>.00168$. The sole jump of $D$ can only decrease the norms. On a finite Fourier truncation retain the exact products projected back onto the retained modes, with $B,A$ evaluated from the unprojected quadratic. Work under
$$
 W_0\le6,\qquad W_1\le26,\qquad W_2\le190,\qquad .999\le A\le1.001 .
$$
The scalar sums $Z_j$ of the same type for $Z$ satisfy
$$
 Z_0\le D^2 W_0^2\le9,\quad Z_1\le2D^2 W_0W_1\le78,\quad
 Z_2\le2D^2(W_0 W_2+W_1^2)\le908.
$$
This follows by convolution and the Euclidean norm of the diagonal quadratic form with entries $K,D^2$. The bound on $|\log A|$ is at most
$$
 36\big(.300(.00076)(.05)^2+.025(.0029)(.5)^2\big)<.000674.
$$
Write $B_j$ for the corresponding scalar sums of $B$. Then $B_0,B_1\le |h| Z_0,\ B_2\le |h|Z_1$. On a Fourier mode the two off-diagonal derivatives have combined operator norm at most $D|\nu|/A$. This and the leading $B_0 W_{j+1}$ from transport are absorbed by the derivative of $\rho$. For the remaining terms take upper derivatives. The product rule for convolution gives
$$
 \begin{aligned}
 W_0'&\le |h|(1+Z_0) W_0\le60|h|,\\
 W_1'&\le B_1 W_1+|h|((1+Z_0)W_1+Z_1W_0)\le962|h|,\\
 W_2'&\le2B_1 W_2+B_2 W_1+|h|((1+Z_0)W_2+2Z_1W_1+Z_2W_0)\le16852|h|.
 \end{aligned}
$$
Initially the sums are below $5.418,23.028,162.640$. For reproduction, the positive frequencies $2i$ have absolute coefficients bounded by $(1-b)\prod_{j=1}^i (15-j)/(14+j)$ up to $i=14$ and zero above it. The mean is one. The exponentials here have arguments below one and can be bounded by their degree-16 positive Taylor sums with tail at most $2/17!$. Thus all three bootstraps and the mass bound close strictly. These estimates are independent of truncation and of the entire time parameter.

For clarity about existence, the finite equations are ordinary differential equations on each of the two $D$ intervals, with the physical $p,q$ unchanged at the switch. The estimates give compactness in any smaller positive angular strip by the exponentially summable tails and the equations for time in $l$. Extraction and convergence of products give a classical solution. Uniqueness in a narrower strip follows by the same zeroth-norm estimate for differences. More explicitly, on a common short interval start below half the available strip radius and decrease it at rate $2$ to absorb the two differentiated differences. The remaining transport term is bounded by the norm of the drift difference times the bounded first sum of the second solution. The drift difference, the two quadratic differences and the mass right side are Lipschitz in the zeroth sum and $|A_1-A_2|$ there. The derivative multiplied by $1/A_1-1/A_2$ uses the bounded first sum as well. Gronwall proves equality. Restarting on finitely many such intervals proves uniqueness throughout. The same compactness and uniqueness give continuous dependence on $t$, including all fixed angular derivatives, with the required $l$ derivatives from the equations.

## Returning to real angles

Integrate along $x'=B$. The real sup of $|q|$ is bounded by $.00288(26/.999)e^{.0031}<.076$ and is below $.020$ through $.300$. For the differentiated second equation take a coefficient $19|h|$ on $|q_x|$ and the source $190|K|/.999+78|h||q|$. This gives
$$
 |q_x|\le (.00288(190/.999)+.00031(.076)78)e^{19(.00031)}<.56.
$$
On the first interval the same estimate gives $|q_x|<.48 l$ for $l>0$, using $Z_1\le .78$, $|h|<.00076$, $|K|\le .0025$. Hence the integral of $|q_x|/A$ costs less than
$$
 L=(.48(.300)^2/2+.56(.025))/.999 .
$$
The bounds $.34e^{-.0031}-L$ and $(.34+.66/M+L)e^{.0031}$ now give
$$
 .303<p<4.82 .
$$
All decimal comparisons here can use the same positive Taylor bound, with reciprocal for negative exponent. In particular the absolute entries satisfy $k<1/.303$, $|m|<.076/.303$, $|n|<1.225$. The largest eigenvalue of the matrix of these bounds is below $3.35$.

The Gauss and Codazzi equations integrate the physical frame on the universal cover from the actual waist. For example in material meridian direction
$$
 T_l=-mN,\quad V_l=-nN,\quad N_l=mT+nV,\quad X_l=V.
$$
In the mass circle direction one has
$$
 T_x=-Ahp V-A N,\quad V_x=Ahp T-AqN,\quad N_x=A T+AqV,\quad X_x=A p T .
$$
The initial angular frame and position are periodic, hence so are the meridian solutions. Reflect in the waist plane for negative $l$. The mixed derivative vanishes at zero and $X_{ll}$ there is horizontal, so the gluing is $C^2$. The original metric and $C^2$ continuity in $t$ follow on the entire annulus.

## Quantitative rolling through both positive rims

Write subscripts $z$ for vertical components and a subscript $H$ for horizontal projections. On either meridian from the waist we have
$$
 \int |m|\le I_m=(.300(.020)+.025(.076))/.303,
$$
$$
 \int |n|\le I_n=4.82(.00288)+(.300(.020)^2+.025(.076)^2)/.303 .
$$
From the frame equations, $\sup|N_z|\le I_n/(1-I_m^2)<.015$, $\sup|T_z|\le I_m I_n/(1-I_m^2)<.0004$. Thus $V_z>.99987$ and $|V_H|<.017$.

For $|r|\le R_*=.292$ consider $X_r=X+rN$. Its differential is $I+r S_X$ and preserves orientation. At fixed $u$,
$$
 (X_r)_{z,l}=V_z(1+r n)+r m T_z>.64 .
$$
Consequently the extended annulus has entire horizontal sections at every $|z|\le.320$ on every such offset. This follows at the two ends from $.325(.99987)-.292(.015)>.320$. All offset centers of the retained part lie inside $|z|<.315$.

The horizontal sections have positive plane curvature with normal along $N_H$. Indeed a unit horizontal tangent $Y$ in the common tangent plane has components $(V_z,-T_z)/\sqrt{V_z^2+T_z^2}$. Its offset normal curvature is
$$
 \frac{\langle Y,S_XY\rangle+r K}{\det(I+rS_X)}.
$$
The numerator exceeds $.13$ by $k>1/4.82$, the bounds on $|m|,|n|$ and $|K|\le1/4$. Positive signed curvature, regularity and winding one imply an embedded strictly convex plane curve. The winding is one by continuity in $r,z$ from the original waist. This gives an embedding for $r=0$ throughout the retained annulus.

Let $F(r,\alpha,z)$ be the support of this convex section in horizontal direction of angle $\alpha$. All three variables are regular through the indicated ranges. Differentiating in $r$ at fixed angle and height gives
$$
 F_r=1/|N_H|=\sqrt{1+F_z^2},\qquad F_z=-N_z/|N_H|.
$$
The first identity uses the normal component one of the derivative of the offset position. In comparing any two centers of signs $+,-$, take the supporting direction of the plus center. If the height difference is at least $2R_*$ the conclusion is immediate. Otherwise linearly interpolate the two heights in $r$ from $-R_*$ to $R_*$ with slope $v$. The outward horizontal coordinate at the plus center exceeds that of the minus center by at least
$$
 \int_{-R_*}^{R_*}\big(\sqrt{1+F_z^2}+vF_z\big)\,dr
 \ \ge\ 2R_*\sqrt{1-v^2}.
$$
Combining with the vertical difference proves both comparisons. This argument holds at the retained edges because the offset sections used for interpolation lie within the extended annulus.

### The conormals at the free edges

The comparisons imply the ordinary normal inequalities
$|N_p\cdot (X_q-X_p)|\le |X_q-X_p|^2/(2R_*)$
by subtracting the other radius in the triangle inequality. At the top edge take also the outward conormal $V_p$. Write $\Delta=X_q-X_p$, $d=|\Delta|$ and $a=.310-l_q$. We claim
$$
 V_p\cdot\Delta\le .12d^2 .
$$
For $d\ge.15$ use $z_q-z_p\le .310(1-.99987)$ and $|V_H|<.017$. For $d<.15$ let $q'$ be the point with the angular material coordinate of $q$ on the top edge. Then $a<.151$ from $V_z>.99987$ and the same top height spread. The horizontal chord from $p$ to $q'$ has length $d_H\le d+.017a$.

The top edge projected horizontally is strictly convex with curvature below $3.32$. In fact its spatial arclength tangent $T$ has derivative $-h V-kN$, $|T_z|<.0004$, and the numerator of the signed horizontal curvature is $kV_z-hN_z$. Its winding follows by varying $l$ from zero. On the arc of smaller projected turning $\beta\le\pi$, projection on the middle tangent gives $d_H\ge (2/3.32)\sin(\beta/2)$ by integrating in turning angle. Hence $\beta<.52$ and the spatial arc length is at most $1.05d_H$ by the same projection. Along this arc the absolute scalar product of the spatial curvature vector with $V_p$ is bounded by
$$
 .0029+(1/.303)(.017+.015)<.113.
$$
The first derivative in that direction starts at zero. Along the meridian from $q'$ to $q$, $V_p\cdot V>.9994$. Thus
$$
 V_p\cdot\Delta \le (.113/2)(1.05)^2(d+.017a)^2-.9994a \le .12d^2 .
$$
The other edge follows by reflection. At any nearest foot of a point outside the annulus the unit displacement lies in the normal line or the cone spanned by the two-sided normal and nonnegative outward conormal. In each case its scalar product with $\Delta$ is at most
$\sqrt{1/(2R_*)^2+.12^2}\,d^2<d^2/(2(.284))$
for $d>0$. If two distinct feet had the same distance below $.284$, expanding their equal squared distances would contradict this inequality. This proves the claimed reach including the boundary.

## Actual diameter and witnesses

At zero time the two waist half-chords along its axes are
$$
 a_0=b+\frac{1-b}{M}\prod_{j=1}^{14}\frac{2j}{2j+1},
 \qquad a_1=b+\frac{1-b}{29M}.
$$
They are respectively in $(1.35900,1.35901)$ and $(.49228,.49229)$. The radius is at most $a_0$. In the first quadrant of tangent angles the two coordinates of the curve are $\int_0^x P_0(v)\cos v\,dv$ and $-\int_x^{\pi/2}P_0(v)\sin v\,dv$. Monotonicity of $P_0$ makes the scalar product of this position with the tangent nonnegative, so its radius increases to $a_0$. The other quadrants follow by reflection. The other endpoint profile, using $\sin^{28}$ alone, is the same curve after a quarter rotation and shift of tangent angle. At each time the actual position in tangent angle is the convex combination of these two curves, with the same centering. Hence the whole annulus has horizontal radius at most
$$
 a_0+.325\sqrt{1-(.99987)^2}<1.365,\qquad
 2\sqrt{1.365^2+.310^2}<2.800.
$$
The two opposite labels $u=\pi/2,3\pi/2$ correspond to these same $x$ values at all times since each quadrant has length $\pi/2$. Their half-chord changes by $t(a_0-a_1)>.858$ for $t\ge .99$. This gives the registration bound by the triangle inequality, including reflections.

The waist is distinguished in the retained annulus by the unique minimum value of $K$. Its changing curvature radius has maximum $b+(1-b)\max(1-t,t)/M$ because the two angular powers sum to at most one. Thus no terminal annulus here is congruent to the initial one. In a closed continuation one can use the [area packing argument](R940-an-area-packing-rule-for-unmarked-motion-with-arbitrarily-thin-screw-data.md) in the following form. For every exceptional terminal $t$ map the whole open strip $.10<l<.20$ onto the fixed initial image by a congruence of the entire closed surfaces. If two such images overlap, $K$ is strictly increasing with $l$ on this strip, so $l$ agrees and $u$ agrees up to sign and translation locally by the first form. The normal signs match since $k>0$. At one interior latitude the shape data therefore agree on an angular interval after this registration. They agree on the entire circle by angular analyticity and the regular analytic inverse for $u$. Propagate to zero by uniqueness of the hyperbolic Cauchy problem for the two Codazzi equations, where $K<0$ and $k>0$ on this compact strip down to zero. Indeed the flux derivatives in $(k,m)$ have eigenvalues $(m\pm\sqrt{-K})/(Jk)$, giving smooth distinct characteristic families and the usual sup-norm uniqueness along them for a difference with bounded lower-order coefficients. Thus the two waist curvature ranges would agree, forcing equal times. The open images for distinct exceptional times are therefore disjoint, each with the same positive area. The initial closed surface can contain only finitely many of them.

## Reproduction

The [Node program](../scripts/r940_cross_two_parabolic_circles_and_two_positive_collars_on_one_large_moving_analytic_waist.js) has no package dependencies. With no arguments it reports the scalar comparisons in the proof. Those comparisons use the displayed elementary inequalities and finite sums. The following extra calculation is **numerical evidence** on the open annulus. It is independent of the proof of existence. Run in the topic directory.

~~~sh
sourcefile=scripts/r940_cross_two_parabolic_circles_and_two_positive_collars_on_one_large_moving_analytic_waist.js
node "$sourcefile"
for phase in 0 .5 .995
do
  node "$sourcefile" 256 4 "$phase" 128 31 4 "annulus-$phase.obj"
done
~~~

The arguments after the file name are angular mass cells $n$, divisor $j$ of the radial step $.001$, phase, material angle count, radial count per side, angular integration refinement and optional mesh path. The implementation integrates the mass system by Fourier differentiation and fourth-order Runge–Kutta, transports the full spatial frame around the actual circles, and inverts arclength before comparing positions. The OBJ has two open edges and a common material grid.

For $(n,j)=(64,1),(128,2),(256,4),(512,8)$ at these same three phases and output grids, the maximum change of corresponding vertex positions from one refinement to the next was below $3.31\,10^{-7},2.14\,10^{-8},1.28\,10^{-9}$. The maximum angular closure residual, including the transported frame, was below $2.58\,10^{-8},1.61\,10^{-9},1.01\,10^{-10},6.31\,10^{-12}$. At the last level $J(.310)\simeq1.00010150301$, $J'(.310)\simeq-.001348222805$. These are position and closure diagnostics. The exact Gram equality on this region comes from the construction, and no metric estimate on either missing cap is asserted.

# R1231. A reciprocal paraboloid cap carried through the complete turn to the nonlinear weld of a flat waist

The cap is the actual Cartesian immersion in R956. The new collar metric carries it from its positive-curvature disk to an entire geodesic exit. Its width and the full length of the ensuing flat waist stay fixed during the phase. We identify the two full scalar functions required to fit an opposite copy of the cap. On one and the same chosen metric we solve the first angular mode and the entire second-order fitting condition. This gives a smooth closed reference, a genuine small bending of its complete one-ended cap, and matching through second order for two caps. Exact fitting for nonzero amplitudes and the large material ratio remain open.

## The disk and the actual turn

Use units in which the initial disk radius is $r_0=1/2$. Write $\epsilon>0$ for its small fixed preload and $\xi=\log a$ for the bending parameter. In the coordinates $(X,Z)$ the true position is
$$
 C_a=\left(\int_0^X\sqrt{1+(1-a^2)\epsilon^2x^2}\,dx,\
 \frac{\epsilon}{2}(aX^2+a^{-1}Z^2),\
 \int_0^Z\sqrt{1+(1-a^{-2})\epsilon^2z^2}\,dz\right).
$$
Its entire fixed metric is $(1+\epsilon^2r^2)dr^2+r^2d\theta^2$. Its intrinsic rim has unsigned geodesic curvature $1/(r_0\sqrt{1+\epsilon^2r_0^2})$. In particular it cannot be sewn directly to a geodesic rim of R1228. More generally $r^2/2$ has positive definite intrinsic Hessian on this entire disk: its two eigenvalues in the meridional and angular unit directions are $(1+\epsilon^2r^2)^{-2}$ and $(1+\epsilon^2r^2)^{-1}$. This disk contains no closed geodesic that could replace its rim in a direct attachment.

Starting at that actual circle, define a new rotational reference by true meridional arclength $w$, radius $H$, height $z$, $H'=\cos\phi,\ z'=\sin\phi$. The initial angle is $\phi_i=\arctan(\epsilon r_0)$. First reduce the angle to $\phi_d=\delta\phi_i$ with $\delta$ in a compact interval about $2/5$ contained in $(0,1)$. Continue at that constant angle until $H=R=1$. Increase the angle to $\pi/2$, then attach a true straight cylinder of length $L=37/20$ and radius $f=H_{\rm exit}$. Cap and turn on the far side are copies. The clock and $f$ are part of the metric design, fixed after choosing $\delta$ once.

Here is one choice of regular transitions, making the limiting estimates below unambiguous. Set the core radius of curvature of each turn equal to $\rho_*=.43$. In an arclength interval of width $\epsilon^2$ at the first join blend the continued paraboloid meridian curvature to $-1/\rho_*$ by a fixed smooth monotone cutoff flat at both ends. Follow the constant negative curvature by a final blend of width $\epsilon^2$ to zero. Choose the constant part's length by its angle integral so the final angle is exactly $\phi_d$. On the rising turn use the same width to blend from zero to $1/\rho_*$ and then from $1/\rho_*$ back to zero, and choose its constant part to reach exactly $\pi/2$. The angular costs of the blends are $O(\epsilon^2)$ and the constant parts have positive lengths for sufficiently small $\epsilon$, uniformly over the indicated compact set. The first turn changes $H$ by $O(\epsilon)$; the constant shelf to $H=1$ has positive length. The full metric on the cap and turn is $dw^2+H(w)^2d\theta^2$, with the original polar disk at its center. All coefficients agree to every order at the actual joins. On the turn $H,H^{-1}$ and $C^{-1}$ have finite bounds for each fixed $\epsilon>0$, where $C=\sin\phi/H$ is the reference angular normal curvature. At the pole use the original Cartesian disk.

The closed *reference* obtained by reflection through the middle transverse plane of the cylinder is embedded. All its signed normal offsets of absolute size at most $.405$ have regular embedded profiles: on a cap the radial derivative is $(1-\sigma\phi')\cos\phi$ and the height derivative is $(1-\sigma\phi')\sin\phi$, in a consistent sign convention. Here $|\phi'|\le1/.43$ and $0<\phi<\pi/2$ in the open cap away from the pole and terminal cylinder. Its meridional parallel has nonzero speed there, radius strictly increasing, and its cutoff latitude joins the vertical cylinder in actual position and tangent. At the paraboloid pole regularity and regularity of these offsets follow directly from the Cartesian graph. The other cap is the reflected profile at the far end of the cylinder; the cap height ranges and the open cylinder range are disjoint along each signed offset. Thus every signed offset is regularly embedded. Equivalently, starting from the embedded zero offset the signed normal map is injective up to this radius: a first collision of equal signed distance would violate the preceding profile argument, and first loss of closest-point uniqueness on a common side has equal signed distance. This reference result pays neither the diameter and normal chords of a new finite nonaxisymmetric solution nor a large-amplitude estimate.

## An actual complete disk and collar at each small phase

Use the normal orientation with positive reference angular curvature; let $T=F_\theta/H$, $X=F_w$, $c=II(T,T), b=II(T,X), d=II(X,X)$. The equations are
$$
 c_w=b_\theta/H+(H'/H)(d-c),\qquad
 b_w=d_\theta/H-2H'b/H,\qquad d=(K+b^2)/c,\quad K=-H''/H .
$$
The data at $r_0$ are the actual disk and its full frame, with $X$ the outward radial unit vector. The reference has $c=C>0,\ b=0,\ d=D_{\rm ref}=\phi'$. For each fixed small $\epsilon$ a genuine neighborhood of $a=1$ continues through the *whole* turn as a closed-circle isometric field. We give the analytic control because local Cauchy existence at the first circle would not suffice for this assertion.

Use the norm $\sum_m e^{s|m|}|\widehat U_m|$ on each of the two differences from reference, summing the component norms. On a fixed small ball where $\|c-C\|<\min C/2$, the reciprocal $1/c$ is its convergent geometric series. The differentiated nonlinearities have total norm at most $A_1\||\partial_\theta|U\|+A_0\|U\|$ for finite constants uniform in $w$ on the entire specified compact turn. This follows by differentiating the rational expression for $d$ once, using the algebra estimate; there is no constant angular forcing at the reference. Take $s(w)=s_{\rm in}-(A_1+1)w$ with $s_{\rm in}>(A_1+1)w_{\rm end}+2$. For symmetric Fourier cutoffs the derivative of the weighted norm gives contraction of the one-derivative term and $\|U(w)\|\le e^{A_0w}\|U(0)\|$. Its smallness prevents exit from the original ball. Truncated systems are finite ODEs. Their $w$-derivatives on a smaller strip are uniformly bounded; subsequences of all the Fourier coefficients converge and the exponential tails give convergence on each smaller strip. The limit solves the equations in full, with positive remaining width. Uniqueness and analytic parameter dependence follow by the same estimate comparing solutions on slightly smaller strips (the background angular derivative there is uniformly bounded), or by uniform convergence of the holomorphic approximants on a smaller parameter disk. Smooth $w$-dependence of the prescribed coefficients suffices. No analyticity across a flat cutoff in $w$ has been used.

The explicit disk data are small perturbations on any *prescribed finite* initial complex angular strip by taking $|\xi|$ sufficiently small after choosing that strip. The same continuation holds with a small controlled disk Dirichlet perturbation described below. Gauss–Weingarten reconstruction from the actual closed disk values and frame along the entire starting circle preserves its full period, since radial evolution is periodic in $\theta$ and the flat connection transports both angular identities. The cap-side second derivatives agree by Gauss and the common first metric jets. Continue a small positive distance into the exact cylinder metric if necessary. This construction uses the same $H$ at every such phase and gives strong spatial $C^2$ dependence. It does not bound the permitted phase away from zero uniformly when $\epsilon$ decreases.

## Exact spatial welding test, including positions

Let $s=f\theta$ be arclength on the geodesic exit, let $\Gamma$ denote its actual position, and take the frame $T=\Gamma_s$, $N=\Gamma_{ss}/c$, $X=F_w$. Here $c>0$ and $T_s=cN$, $X_s=bN$. Set $p=-b/c$, $J=X+pT$. Then $J_s=p_sT$. The exact flat continuation in ruled coordinates is $G(w,s)=\Gamma(s)+wJ(s)$ and its developed material arclength is $s+wp(s)$. In these latter angular and meridional coordinates the metric is exactly $d\ell^2+dw^2$ so long as $1+wp_s>0$. These immersions match both jets on the true flat collar: the Gauss equation gives $d=b^2/c$ there and uniqueness of the noncharacteristic flat Cauchy problem, equivalently of the ruling description, supplies the same field. For the entire fixed $0\le w\le L$, positivity and immersion hold at sufficiently small input amplitude since $p=0$ at reference.

To match an oppositely placed copy of the same cap with a quarter material deck shift, set
$$
 \mu(s)=s+Lp(s)-\pi f/2,\qquad v(s)=s+Lp(s)/2.
$$
The arclength functions are continued periodically on the universal cover. The exact criteria are
$$
 p(\mu(s))=-p(s),\qquad c(\mu(s))\mu'(s)=c(s).
$$
Indeed a congruent opposite cap has $T(s)=O T(\mu(s)),\ N(s)=O N(\mu(s)),\ X(s)=-O X(\mu(s))$ under the same orthogonal map. Differentiating yields the criteria, also at zeros of $p$. Conversely, if the two criteria hold, the two displayed frames obey the same first-order system because $N_s=-cT-bX$. A single orthogonal map at one point therefore identifies them everywhere. The derivative of $\Gamma(s)+LJ(s)-O\Gamma(\mu(s))$ vanishes everywhere. Its value is the single needed translation. Both endpoint normals and the actual angular and mixed second forms then match; on the flat collars the last second form follows from Gauss. Thus position, frame and both jets along the full physical rims are included. This criterion concerns one physical cap and a congruent opposite copy. It does not solve for an independent second cap.

In midpoint arclength $v$, the first criterion makes $v(\mu)=v-\pi f/2$. Equivalently $p(s(v))$ is quarter-odd and $c(s(v))/v'(s(v))$ is quarter-even. Conversely assume these two transformation rules and the increasing clocks. Since $s=v-Lp/2$, they give the displayed criteria. The first allows only frequencies $m=4j+2$, the second only $m=4j$ in the angle $v/f$. For a nonconstant $p$ of least period $\pi f$, a free deck angle near the quarter would not supply an extra continuous parameter: replacing $\pi f/2$ by $e$ gives $\mu^2(s)=s-2e$, hence $2e$ is a period of $p$.

## The whole meridional transfer of actual disk data

For an infinitesimal bending of a rotational reference, a real Fourier mode $m\ge2$ having the disk symmetries has world variation
$$
 A(w)\cos(m\theta)e_z+B(w)\sin(m\theta)T-mB(w)\cos(m\theta)n_r ,
$$
with $T$ the horizontal unit tangent and $n_r$ the horizontal radial unit. The last component is exactly the angular Gram equation. The other two Gram equations are
$$
 \sin\phi\, A'=m\cos\phi\,B',\qquad
 H B'=m\sin\phi\,A-(m^2-1)\cos\phi\,B .
$$
Write $y=B/H$ and $D=A-m\cot\phi\, B$, distinct from the diameter. Then
$$
 y'=m\sin\phi\,D/H^2,\qquad D'=mH\phi' y/\sin^2\phi.       \tag{1}
$$
On the original paraboloid $\tan\phi=\epsilon r$. In the variable $r$, $(y\pm\epsilon D)_r=\pm(m/r)(y\pm\epsilon D)$. Regularity at the actual disk center removes the singular branch. Every nonrigid mode therefore exits in the real line $y=\epsilon D$, of size proportional to $r^m$. For the given $C_{\exp\xi}$ disk the linear mode is $m=2$, $A=\epsilon r^2/2$ and $B=\epsilon^2r^3/6$. Thus $D=\epsilon r^2/6$ at its boundary and is strictly nonzero. These are actual Cartesian derivatives, not inferred amplitudes.

At the geodesic exit the normal is $-n_r$. Differentiating the position and the meridional tangent gives the $m$ coefficients of $\delta c$ and $\delta b$ as $-m(m^2-1)B/f^2$ and $-m(m^2-1)A/f^2$, with cosine and sine parities, respectively. Taking the linear part of the midpoint density criterion gives $c_2+(L/f)b_2=0$, exactly $B+(L/f)A=0$. A turn with $\phi'\ge0$, $\phi>0$, could not do this: both components in (1) start positive and stay positive. The descending turn is essential.

Here is the full singular-end estimate for the new turn. Normalize the disk input to $D_i=1$, $y_i=\epsilon$, so $A_i=1+m$. On the short descent $H=r_0+O(\epsilon)$ and $\sin\phi$ is between two positive constants times $\epsilon$. Uniformly for $\delta$ in the chosen compact interval and fixed $m$, $D=O(1)$ and $y=\epsilon+O(\epsilon^2)$. For example the two integral equations give $\sup|y-y_i|\le C\epsilon^2\sup|D|$ and $\sup|D|\le 1+C\sup|y|/\epsilon$; substitution closes for small $\epsilon$. Splitting off $r_0 y_i$ in the second equation and integrating $d(-\cot\phi)$ over the sign-changing initial blend as well gives
$$
 D_d=1+m-m/\delta+o(1).
$$
The total variation of $\cot\phi$ is $O(1/\epsilon)$, including the initial blend. The actual ending radius differs from $r_0$ by $O(\epsilon)$.

On the constant-angle shelf $D$ is constant, and $\Delta y=m\tan\phi_d\,D_d (1/H_d-1/R)$. With $\nu=r_0/R=1/2$ this gives at its far end
$$
 y_R/\epsilon=1+[m(m+1)\delta-m^2](1-\nu)+o(1).
$$
On the ensuing positive turn a finite amount of $D$ is accumulated already near its small initial angle. The true limiting entry for the positive quarter, whose limiting $y$ at angle zero is zero, is
$$
 D_{\rm e}=1+m-m/\delta+
       \frac{m}{\delta\nu}\{1+[m(m+1)\delta-m^2](1-\nu)\}
 =(m+1)\left[1+m^2-\frac{m(m-1)}{\delta}\right].           \tag{2}
$$
To justify the entry rather than simply count the integral of a large coefficient, first take the rising blend of width $\epsilon^2$. The corrections there are $O(\epsilon^2)$ in angle and $o(1)$ in $D$, with $y_R=O(\epsilon)$. In the constant-curvature part use $\phi$ as independent variable and split $H y=R y_R+(H-R)y_R+H(y-y_R)$. On $[\phi_d,\sigma]$, the main integral for $D$ is $mR y_R(\cot\phi_d-\cot\sigma)$. The second term has size $O(\epsilon|\log\epsilon|)+o(1)$, since $H-R=O(\phi-\phi_d+\epsilon^2)$. The first equation of (1) gives $|y-y_R|\le C\phi^2\sup|D|+o(\epsilon^2)$ after the blend. Its cost in the second integral is at most $C\sigma\sup |D|+o(1)$. Taking $\sigma$ small first bounds $D$ uniformly, and then taking $\epsilon\to0$, $\sigma\to0$ gives (2). This also establishes the regular limiting initial problem at $\phi=0$: $|y|\le C\phi^2$, $D=D_{\rm e}+O(\phi)$. The same estimates for differences give existence and uniqueness there by successive integration on a sufficiently small interval. Ordinary continuous dependence covers the remainder of the actual positive quarter, including the negligible exit blend at $\pi/2$. All bounds for a fixed $m$ are uniform on the compact interval in $\delta$. No uniform high-frequency limit is used.

For $m=2$ the factor (2) changes sign strictly at $2/5$. On the limiting increasing quarter system (1) a starting pair $(0,1)$ reaches positive values of both components. Hence the actual endpoint $B+(L/f)A$ changes sign between any two fixed sufficiently close values on opposite sides of $2/5$, for all sufficiently small $\epsilon$. The coefficients and the actual endpoint depend continuously on the design. By the intermediate value theorem a true $\delta_\epsilon$ works. We may choose such roots tending to $2/5$ by the uniform convergence and the isolated limiting zero. The output vector at each such finite root is nonzero: the two-dimensional transfer at fixed positive $\epsilon$ is invertible and the reciprocal disk supplied a nonzero input. Now choose one sufficiently small positive $\epsilon$ and its root, and fix this entire metric. None of its functions is varied during subsequent fitting.

## The second-order weld on that same metric

Let $\beta=L/(2f)$. The disk is equivariant under $\xi\mapsto-\xi$ with a physical and material quarter rotation, as well as the two vertical mirrors. Use these same symmetries in the cap boundary control below. Then
$$
 p=\xi P_2\sin2\theta+\xi^2 P_4\sin4\theta+O(\xi^3),\qquad
 c=C+\xi c_2\cos2\theta+\xi^2(c_{02}+c_4\cos4\theta)+O(\xi^3).
$$
In the midpoint angle $\theta+\beta p$ the forbidden sine-four coefficient is $P_4-\beta P_2^2$; the second-order density contains only its permitted constant and cosine-four components. Indeed the square of a two-mode contains no other harmonics, and no higher frequency is present at this order in the disk or its prescribed control. Thus this is the whole remaining weld at this order. At the exit let $b_j$ now denote the **second-form** sine coefficient. Since $p=-b/c$, after $c_2+2\beta b_2=0$ the missing equation is
$$
 C b_4+2\beta b_2^2=0.                                     \tag{3}
$$

For explicit computation, $D_{\rm ref}=\phi'$ and the true quadratic source in $d$ is
$$ J=\frac{D_{\rm ref} c_2^2}{2C^2}-\frac{b_2^2}{2C}.$$
The coefficient system for $j=2,4$ is
$$
 \begin{split}
 c_j'&=j b_j/H-(H'/H)(1+D_{\rm ref}/C)c_j+
              {\bf1}_{j=4}(H'/H)J,\\
 b_j'&=jD_{\rm ref}c_j/(HC)-2H'b_j/H-{\bf1}_{j=4}\,4J/H .
 \end{split}
$$
For the unmodified reciprocal disk put $k=\epsilon^2 r_0^2$, $g=1+k$. Its starting values are
$$
 C=\epsilon/\sqrt g,\qquad c_2=-Cg,\quad b_2=-\epsilon,
 \quad c_4=-Ckg/2,\quad b_4=-\epsilon k/2 .
$$
For example if $\mu=\log(ah_a'/f_a')$ on the boundary, then $\mu=g\xi+kg\cos(2\theta)\xi^2+O(\xi^3)$, $c=C(\cosh\mu-\cos(2\theta)\sinh\mu)$, and $b=-(\epsilon/g)\sinh\mu\sin(2\theta)$. This computation retains the disk's mixed first form in its Cartesian coordinates.

Prescribe an additional disk control $\eta\xi^2\cos4\theta$ in the actual radial-potential Dirichlet datum $|F-O|^2/2$ on $r=r_0$, with $O$ on the axis sufficiently far below the disk. The strict convexity, positive support, and positive translation Jacobi function assumptions of R1107 hold on this small complete cap, both at its reference and for nearby phases. Its local elliptic inverse gives a real disk isometry for the new boundary values of the *same* paraboloid metric. Fix its rigid position at the pole and a tangent axis by equivariance; a rigid term has modes at most one in the linear response at reference and cannot supply the four-mode datum. Thus the new order-two change is a nonzero regular $m=4$ response, hence lies on the line $y=\epsilon D$ already proved. To preserve the desired angular analyticity, apply the analytic implicit inversion to its complexified elliptic equation in Hölder spaces. The linear inverse complexifies, the rotational reference is unchanged, and small disk data with complex angular shift $\zeta$ remain in this one inverse neighborhood uniformly for any finite $|\operatorname{Im}\zeta|\le s_{\rm in}+1$ by first taking $|\xi|$ small. Equivariance for real shifts and holomorphic dependence then extend the disk boundary jets to that full angular strip. This argument avoids assuming that arbitrary analytic disk data automatically have an arbitrarily wide strip.

For $m=4$, (2) is $-65$ at the limiting design $2/5$. The complete positive-quarter transfer therefore gives a nonzero $A$ at the actual terminal circle for all sufficiently small fixed $\epsilon$ and the above $m=2$ root. Its actual linear output in $b_4$ is $-4(16-1)A/f^2\ne0$. Equation (3) is consequently affine with a nonzero coefficient in the *physical embedding* control $\eta$ at order two. Choose its unique finite value. The permitted interval in $\xi$ can be reduced after this choice. The cap, its complete turn, and the developed flat continuation are exact at every sufficiently small phase; their full opposite-cap welding condition holds through order two on the one fixed metric. In particular the two displayed trace functions have residual $O(\xi^3)$ in every fixed finite angular norm. The previously tuned metric parameter $\delta_\epsilon$ has stayed fixed.

The higher-mode limits in (2) are for each fixed mode. They do not give a uniform nonlinear inverse. The next reduced two-mode at cubic order is also unpaid. The upper world position is not claimed to close at nonzero amplitude to all orders. The original R956 large height change, the distinct R1228 macro annulus, and the unquantified small-phase domain here do not supply the material-displacement and thickness requirements for a complete new isometric movie.

## Sources and review scope

The initial Cartesian disk is the one in [R956](R956-dual-paraboloidal-levels-give-four-periodic-exact-collars-and-a-closed-characteristic-upper-shoulder.md) (complete Git blob `b9224aa50d676ef4268648f8582b57329cd3b002`, 22464 B). The entire Dirichlet-disk construction used for the actual four-mode control is [R1107](R1107-a-radial-elliptic-disk-solves-the-entire-rounded-cup-and-its-marked-spatial-return-is-one-boundary-function.md) (complete Git blob `4e3e044e5037a2fae5cb6833df4752d6b10b2982`, 28822 B); its positive conjugating Jacobi field and full spatial reconstruction have been checked against this cap. The new complete turn, physical frame weld, fixed-mode singular-end estimates and quadratic correction are proved above.

This analytic result uses no numerical execution or shortened preflight. The complete 20391-byte child draft `41421f88ca8597c2d3c567c413848d368c0a5e6b` is preserved unchanged in the publication control. Root read the entire proof and the complete R1107 dependency, checked the physical mode and weld coefficients, and added only this source/review record. The unproved cubic scalar, uniform nonlinear return, fixed nonzero amplitude and full completion criteria remain open.

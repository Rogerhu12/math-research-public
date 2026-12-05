# A compact finite-order waist input with an unchanged circular grip

This note gives an actual alternative waist for the full-function control argument. It is the frozen seven-angle waist of the [independent R392 supplement](2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md) plus the explicitly specified function below. Its radial metric is unchanged: $H=.32$, $c=2/3-.0000993993685275221$. The addition is not silently part of the original frozen numerical candidate. No complete positive mixed-row matching or full inverse is claimed here.

## Exact input and its material clock

Use true normal angle $\phi$, represented in $[-\pi/2,\pi/2]$ and extended with period $\pi$. Set
$
 b=13/20,\qquad d=1/20,\qquad \epsilon=10^{-5},\qquad
 f(u)=\begin{cases}u^7(1-u)^9,&0\le u\le1,\\0,&\text{otherwise}.\end{cases}
$
On the positive support $[b,b+d]$ define
$
 g(\phi)={\epsilon\over240}
          f''((\phi-b)/d),
$
put $g(-\phi)=g(\phi)$, and set $g=0$ elsewhere in the represented period. Define $\rho_{\rm new}=\rho_{\rm frozen}+g$.

The Leibniz formula gives
$
 |f''|\le 7\cdot6+2\cdot7\cdot9+9\cdot8=240,
$
$
 |f'''|\le 7\cdot6\cdot5+
 3\cdot7\cdot6\cdot9+3\cdot7\cdot9\cdot8+9\cdot8\cdot7=3360 .
$
Consequently $\|g\|_\infty\le\epsilon$ and
$\|g_\phi\|_\infty\le14\epsilon/d=.0028$.
The supports and all their translates are disjoint.

Each support has zero integral. In the positive support its primitive is exactly
$
 \int_b^\phi g(t)\,dt
   ={\epsilon d\over240}f'((\phi-b)/d),
$
and this primitive vanishes at both endpoints. Thus the full normal-angle mean of $\rho$, its total material circumference $2\pi$, and the physical clock $\theta(\phi)=\int_0^\phi\rho$ outside the two supports are unchanged. In particular the two new starting fold labels have exactly their old material coordinates. Half-turn symmetry also annihilates both first Fourier moments, so the positive radius still determines a genuinely closed strictly convex plane curve.

At $\phi=b$, $g$ is $C^4$ and its fifth derivative has the nonzero one-sided jump
$
 {7!\epsilon\over240d^5}=21\epsilon d^{-5}.
$
At $b+d$, its first possible derivative jump is of order seven. The even reflection has the corresponding paired jumps. Thus the outer ends are two orders smoother than the selected leading folds. This is a statement about the actual waist; transport of their orders through the degenerate waist and the positive turn is a separate calculation.

## The certified angular box remains valid

For the frozen input the rigorous bounds are
$
 \rho_{\rm frozen}>.7339565,\qquad
 2\|(\rho_{\rm frozen})_\phi\|_\infty<5.996.
$
The new lower bound exceeds $.7339465>.733$, and its gradient obeys
$
 2\|(\rho_{\rm new})_\phi\|_\infty
 <5.996+28\epsilon/d=6.0016<6.47 .
$

There is also a strict margin below $1.15$ on the support of the addition. The exact seven coefficients have absolute sum less than $.058$. Therefore on $.65\le\phi\le.70$, the inverse normal relabelling has $.592<r<.758$. The entire exponential-convolution window lies inside $(.570,.780)$, on the decreasing side of the unsmoothed triangle after $\pi/6$. Its derivative magnitude is
$(\sqrt3/f_p)(2|\cos3r|)^{-2/3}>1$, by $f_p<71/80$, $\sqrt3>17/10$, and $2^{-2/3}>3/5$. Since $\pi/6<.524$, the smoothed normalized triangular value there is less than $.954$. The actual transformed mean is positive, so
$
 \rho_{\rm frozen}
 =1.15-.15\,{1-f_{\rm smooth}\over1-m}
 <1.15-.15(.046)=1.14310
$
on this support. Adding $g$ still leaves it below $1.15$. On the complement $g=0$. Thus the same complete box
$
             .733\le\rho_{\rm new}\le1.15,\qquad
             2\|(\rho_{\rm new})_\phi\|_\infty\le6.47
$
used by the frozen complete negative proof is valid. The circular region around zero is unchanged, since even its rough endpoint bound
$\pi/6-.022+.058<.56$ lies below the new support.

For the [R394](../results/R394-negative-relative-entropy-controls-the-original-quarter-turn.md) normalized initial entropy, the prior exact upper bound is
$
 {508715066970\over49541015220000}<.0103.
$
The change of half the normal-angle variance is at most
$\epsilon\|\rho_{\rm frozen}-1\|_\infty+\epsilon^2/2
 \le .267\epsilon+\epsilon^2/2$.
It remains strictly below $.0104$. Hence the same radial boxes and initial entropy constant give the same genuine full-root quarter-turn bound $V_*<1.171064$. This reuses the proved inequalities with their actual hypotheses; it does not reuse a numerical field for a different waist.

For finite regularity, one may approximate $g$ by even positive mollification on sufficiently small neighborhoods of its supports. This preserves its zero mean and keeps the supports away from the grip. The strict boxes and the finite $C^{4,\alpha}$ norms, for every fixed $\alpha<1$, are uniform. The strict-negative characteristic estimates apply at each finite order. Up to the simple root, the full R392 bounds give $|v|$ bounded away from zero, uniformly bounded $u_\theta$, $|v_\theta|\le C/n$, and $|v_s|\le C(1+1/n)$, where $n=\sqrt{-K}$ is comparable to the square root of the remaining distance. At a latitude a distance $\delta$ before the root, combine its angular Lipschitz bound $C/\sqrt\delta$ with the radial error $C\sqrt\delta$; taking $\delta=|\Delta\theta|$ gives a uniform root Hölder modulus of exponent $1/2$. The same frame equations give a $C^2$ convergent subsequence of genuine negative developments. Its waist is the specified new curve, and all position and frame periods persist. In particular this produces an actual finite-regularity negative body through the original root. The full curvature, horizontal-quotient, drift and injection tests depend on the same angular box and remain valid, with the initial support adjustment charged next.

## Full support error and the retained geometric margins

For $\pi$-periodic functions the inverse of $1+\partial_\phi^2$ has Green kernel
$
 G(\phi)=\tfrac12\sin|\phi|,\qquad |\phi|\le\pi/2 .
$
Its derivative jumps by one at zero, its periodic endpoint jets match, and
$\int|G|=\int|G'|=1$. If $P$ is the centered planar support, then
$
 \|\Delta P\|_\infty\le\epsilon,\qquad
 \|\Delta P'\|_\infty\le\epsilon.
$
On the unchanged circular arc, $\Delta P''+\Delta P=0$. Even symmetry gives $\Delta P'(0)=0$, so its circle-center displacement is at most $\epsilon$. The whole-image two-support lower bound therefore loses at most $4\epsilon$, including the rotation of that center.

The negative radial estimates and root heights are unchanged. For clarity, the initial support perturbation lowers the old polar-angle determinant by at most $(1+.184)\epsilon$, and lowers its height Jacobian by at most $1.32\epsilon$. The old positive floors $.55$ and $.23$ therefore still give strict injection; those two decimal floors themselves are not asserted unchanged. The certified horizontal root interval merely widens to
$[1.036-\epsilon,1.250+\epsilon]$, and a root radius still exceeds $1.151-\epsilon$. In the [R395](../results/R395-spherical-pole-positive-cap-with-complete-finite-budget.md) enclosing-sphere comparison, widening the root interval decreases the root-distance lower bound by at most $\epsilon$. The pole-height increase from decreasing the largest guaranteed root radius is at most $\epsilon$, since
$2(1.151)^2<1.690^2$. Thus the entire focal sum decreases by at most $2\epsilon=.00002$. Its previously proved excess over $1.690$ exceeds $.00024$, so the same $D\le4.182$ follows whenever the new root is completely matched by the same positive metric. The meridian clock, selected regular pole, cofactor bound and length of that positive metric are unchanged, because the radial data $a_*,a_s$ are unchanged.

Under that genuine full matching, the original $h=.650,\alpha=.880$ support lower bound becomes greater than
$.21061-4\epsilon=.21057>.05(4.182)$. The fixed circular grip and its diameter $>.838529$ are unchanged. The same complete negative curvature bounds and matched positive bound $<7.33$ permit the same signed normal-layer tube. No positive matching has been supplied by choosing $g$.

## Two model calculations needed before using the control argument

For the frozen degenerate waist model $Y_{ss}+n^2sY=0$, $Y(0)=1,Y_s(0)=0$, put $z=|n|^{2/3}s$. Its exact solution is
$
 {\,\sqrt3\,\mathrm{Ai}(-z)+\mathrm{Bi}(-z)\over
                 2\sqrt3\,\mathrm{Ai}(0)} .
$
The standard Airy initial values and negative-axis expansions, [NIST DLMF 9.2](https://dlmf.nist.gov/9.2) and [9.7, formulas 9 and 11](https://dlmf.nist.gov/9.7), give the leading term
$
 {3^{1/6}\Gamma(2/3)\over\sqrt\pi}\,
 |n|^{-1/6}s^{-1/4}
 \cos\!\left({2\over3}|n|s^{3/2}-{\pi\over12}\right).
$
In particular an integer derivative jump of the waist should not simply be assigned the same integer order after this passage.

For the positive frozen model, the decaying solution is proportional to
$\mathrm{Ai}(|n|^{2/3}s)$, so its Dirichlet-to-Neumann multiplier has order $2/3$, with nonzero coefficient $-\mathrm{Ai}'(0)/\mathrm{Ai}(0)$. The change $z=2s^{3/2}/3$ gives
$U_{zz}+(3z)^{-1}U_z+U_{\theta\theta}=0$; it is the exponent-$1/3$ weighted extension in the sense of [Caffarelli--Silvestre, 2007, original paper](https://arxiv.org/abs/math/0608640). These model identities identify the fractional orders that must be charged. They are not a variable-coefficient finite-amplitude parametrix, a low-frequency inverse, or a nonlinear zero of the physical mixed row.


## Interior regularity and the four stationary marks for this finite-order input

The actual addition $g$ belongs to $W^{5,\infty}$. Its derivatives through order four are continuous at all joining points, and its fifth weak derivative is the bounded piecewise polynomial fifth derivative. Thus there is no atomic part at this order. Since $\theta_\phi=\rho\ge.733$, the inverse material clock is $W^{6,\infty}$ (differentiate $\phi_\theta=1/(\rho\circ\phi)$ successively). Consequently $v_0(\theta)=-\rho(\phi(\theta))$ is $H^5$ on the material circle. The corresponding norms for the smooth mollifications above are uniform, by the same calculation and the common positive denominator.

Here is a finite-order estimate in the physical angle. Use $s\ge0$ from the waist, $n=\sqrt{-K}$, $b=a_s/a$ and $T=nv$. The two R392 transport rows give the symmetric system
$
 \partial_s\binom{u}{T}
 ={1\over a}\begin{pmatrix}u&-T\\-T&u\end{pmatrix}
          \partial_\theta\binom{u}{T}
 +\binom{-bu(1+u^2-T^2)}{bT(1-u^2+T^2)+(n_s/n)T}.
$
Set $W=(u,T-nv_0)$. Differentiating the lift cancels exactly the term $n_s v_0$. Its angular derivative $n(v_0)_\theta$ is uniformly bounded in $H^4$. Let $E=\|W\|_{H^4}$ be the norm itself. With the R392 waist bounds it obeys
$
 D^+ E\le (1/(2s)+C)E+C .
$
Indeed the angular matrix is symmetric. Integration by parts costs its bounded angular derivative. For the order-four commutator the standard differentiated product estimate is bounded by a constant times $\|Y_\theta\|_\infty\|W\|_{H^4}+\|Y\|_{H^4}\|W_\theta\|_\infty$, where $Y=(u,T)$. Here $\|Y\|_{H^4}\le E+C$, while both displayed angular Lipschitz norms are uniformly bounded by the R392 $G/n$ waist rectangle and the known lift. The polynomial sources and the lifted angular transport cost at most $C(1+E)$, using the same zeroth and first derivative bounds and the fixed uniform $H^5$ bound for $v_0$. The only singular term acts on the second component of $W$, with $n_s/n\le 1/(2s)+C$ since $n=\sqrt{s}\,d(s)$ for smooth $d>0$. For each genuine smooth approximating development the unshifted root data and the finite-order estimate in [R379](../results/R379-a-genuine-nonlinear-full-circle-mixed-shoulder-with-exact-period.md) give $u=O(s)$ and $v-v_0=O(s)$ in each fixed angular order, with constants at this step allowed to depend on that smooth input. The bounds hold in physical angle: the R379 gauge map satisfies $\Theta_s=-u/a$ on its moving labels with $\Theta(0)=\mathrm{id}$; its smooth finite-order change from the identity is $O(s)$. Thus $E(\eta)/\sqrt\eta\to0$ for each such solution. Integrate the displayed norm inequality from $\eta$ using the factor $(s/r)^{1/2}\exp(C(s-r))$ and then send $\eta\downarrow0$ on that solution. This gives $E(s)\le2Cs\exp(Cs)$ with constants uniform in the mollifier and uses R392 only on the actual developments.

Choose any one strictly positive latitude in this common interval. Both unscaled fields have bounded $H^4$ there, since $n>0$. On every compact subinterval of the open negative belt, $n$ is bounded away from zero and the uniform R392 gradient estimates control the angular Lipschitz norms. The differentiated symmetric system now gives $D^+\|(u,T)\|_{H^4}\le C(1+\|(u,T)\|_{H^4})$; the constants on that interval need only be finite. Therefore in the finite-order limit $(u,T)$ is locally bounded in $H^4$. Its first time derivative is locally bounded in $H^3$ by the equation. It is thus continuous in $H^3$, and the equation then gives a continuous first time derivative in $H^2$ and a continuous second time derivative in $H^1$. One-dimensional Sobolev embedding yields joint continuity of all derivatives through total order two. The Gauss formulas $C=1/v,\ M=u/v,\ A=(u^2-T^2)/v$ and the Gauss--Weingarten equations give a locally $C^4$ immersion at every strict negative point. This conclusion requires no bound for fourth derivatives at either seam.

Now assume a complete match to the positive metric of R395 on this very donor. The positive interior is smooth: in strictly positive compact patches the limiting convex graph equation is locally uniformly elliptic, and the smooth metric and the elliptic Gauss--Codazzi interior estimates bootstrap the immersion. The regular positive pole is an interior point. On the open straight cylinder the waist curve already has more than four derivatives, and the common circular grip patch is smooth. At both root circles the one-sided derivatives of intrinsic curvature differ in the common meridian direction (the original frozen radial value is $<6.68$ and the R395 positive value is $6.7$). At both cylinder ends the identically zero cylinder curvature meets the simple negative-side zero. A locally $C^3$ image would have $C^1$ Gaussian curvature, which would give equal derivatives along this same $C^2$ meridian. Thus every point on each of those four complete circles fails local $C^3$. All failures of local $C^4$ of the unmarked surface are nonisolated on the four seams. In particular the angular derivative jumps installed in this waist do not create isolated non-$C^4$ points of the negative interior.

The four distinct isolated $3+\gamma$ normal-graph germs of [R385](../results/R385-straight-cylinder-insertion-preserves-reach-and-reduces-the-finite-amplitude-target.md) may therefore be installed on four affinely independent stationary centers of the circular cylinder patch, leaving the diameter witnesses untouched. The four exponent labels force any ambient congruence of the endpoint images, reflections included, to fix those centers. The complete held lower bound rules out the resulting identity, and compactness of the orthogonal group with bounded translations gives $\delta_E>0$. Choose the four nonzero perturbations sufficiently small in $C^2$ and $C^0$ to preserve the strict R395 whole-family tube, diameter, grip and held margins. The modifications have the same material jets at every phase. This pays the conditional marking step for this particular finite-order waist. The full positive matching on it is still open.


## A sharper elementary input box for the unchanged finite-order addition

The same exact addition already defined above satisfies much smaller low-order bounds; no input parameter is changed. Write the Bernstein basis of degree $16$ as
$$
 B_{i,16}(u)={16\choose i}u^i(1-u)^{16-i}.
$$
Then $f=B_{7,16}/11440$. The coefficients of its second derivative in the degree-$14$ Bernstein basis are $16\cdot15$ times the second forward differences of the coefficient vector with its sole nonzero entry $1/11440$. Their largest absolute value is $480/11440=6/143$. The corresponding third derivative has largest coefficient $3\cdot16\cdot15\cdot14/11440=126/143$. Since each Bernstein basis is nonnegative and sums to one on $[0,1]$,
$$
 \|f''\|_\infty\le6/143,\qquad
 \|f'''\|_\infty\le126/143 .
$$
The zero extension, reflection and disjoint translates preserve these two bounds. Thus, for the original $d=1/20$,
$$
 \|g\|_\infty\le\epsilon/5720,\qquad
 \|g_\phi\|_\infty\le21\epsilon/286.                              \tag{B1}
$$
For $\epsilon=10^{-5}$ the first number is below $1.749\,10^{-9}$ and twice the second is below $1.468532\,10^{-6}$.

The more precise frozen input certificate gives
$\rho_{\rm frozen}>.73395651$ and
$2\|(\rho_{\rm frozen})_\phi\|_\infty<5.99585174$.
Consequently this same finite-order waist satisfies
$$
 \rho_{\rm new}>.73395650>.7339,\qquad
 2\|(\rho_{\rm new})_\phi\|_\infty<5.99585321<6.                  \tag{B2}
$$
Its existing strict upper bound $\rho_{\rm new}\le1.15$, exact material-clock cancellation, entropy bound and derivative-jump labels remain the ones proved above. The old coarser bounds remain valid; (B1)--(B2) supply a sharper input when a subsequent argument uses the smaller gradient box $6$.

For completeness the $\pi$-periodic support equation $(1+\partial_\phi^2)P=\rho$ has Green kernel $\tfrac12\sin|\phi|$ on $[-\pi/2,\pi/2]$, whose absolute integral and whose first derivative's absolute integral are both one. In the same centered convention,
$$
       \|\delta P\|_\infty,\ \|\delta P_\phi\|_\infty
                           \le\|g\|_\infty\le\epsilon/5720 .
$$
In particular the inherited strict support bounds
$\min P>.9346468$, $\max P<1.0653532$ and $P(\pi/2)>1.0495769$
still imply, for this finite-order addition,
$$
             \min P>.9346,\qquad \max P<1.0654,\qquad
                         P(\pi/2)>1.0495.                     \tag{B3}
$$
These statements concern the new waist itself. A later radial metric change or complete positive matching still requires its own argument on that same input.

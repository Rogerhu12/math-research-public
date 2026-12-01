# A closed Cartesian position from a rotation-valued differential on the marked sphere

Let $\gamma$ be the unit round metric on the marked sphere, with a chosen orientation. Let $X:S^2\to\mathbb R^3$ be a $C^2$ immersion, and fix $g=X^*e$. Write $m$ and $M$ for the minimum and maximum singular values of $dX$, over all points, measured from $\gamma$ to the Euclidean metric. Thus $0<m\le M$. The round coordinate system need not uniformize $g$. Suppose $R:S^2\to SO(3)$ is $C^2$. For the vector-valued one-form and its vector-valued curl set

$$
 A=R\,dX,\qquad f=*_\gamma dA=*_\gamma(dR\wedge dX).
$$

All derivatives of Cartesian components use the fixed Euclidean connection. The identity for $f$ makes it $C^1$ even when the original immersion has only two derivatives.

## 1. Exact recovery and sharp directional kernel integral

The integral of $f$ is zero by Stokes. Use $\Delta=\operatorname{div}\nabla$. Solve $\Delta\phi=f$ with mean zero, component by component. Then $A-*d\phi$ is closed, since $d*d\phi=(\Delta\phi)dA_\gamma$. On $S^2$ it has a single-valued primitive $Y$, unique up to translation. Equivalently, $\Delta Y=\operatorname{div}A$ and $dY$ is the exact part of $A$. A marked value fixes the translation. Since $f\in C^1$, the Poisson equation gives $\phi\in C^{2,\alpha}$ for each $0<\alpha<1$. Consequently $dY=A-*d\phi$ is $C^1$ and $Y$ is $C^2$. For a path continuous in the $C^2$ norms of $X,R$, these primitives are continuous in $C^2$ if their marked values vary continuously. A continuous path of rotations starting at the identity starts the position path at $X$ with the matching translation.

For any unit vector $v\in T_x S^2$, the absolute derivative of the round scalar Green kernel at $x$ has integral exactly one. In polar coordinates $(\theta,\varphi)$ about $x$, azimuth measured from $v$, the derivative has magnitude $|\cos\varphi|\cot(\theta/2)/(4\pi)$. Indeed the Green kernel for this Laplacian, up to a constant, is $\log(1-\cos\theta)/(4\pi)$, with unit logarithmic mass at the pole and constant negative Laplacian away from the pole. The azimuth integral is 4 and $\int_0^\pi\cot(\theta/2)\sin\theta\,d\theta=\pi$. Testing the Cartesian response against every unit Euclidean covector therefore gives

$$
 \|d\Delta^{-1} f\|_{\infty,\mathrm{op}}\le\|f\|_{\infty}.
$$

There is also a second-derivative bound with the same constant. At $x$ and for unit $v$, let $K(y)=(x\times v)\times y$. This round Killing field has $K(x)=v$, $\nabla^\gamma K(x)=0$ and $\sup|K|\le1$. Isometry invariance gives $\Delta(K\phi)=Kf$ in distributions; the zero-mean constant of $K\phi$ is immaterial. Apply the first-derivative estimate to $K\phi$ at $x$. For every other unit tangent vector $w$, $d(K\phi)(w)=\nabla_\gamma^2\phi(w,v)$ at that point. Hence

$$
 \|\nabla_\gamma d\Delta^{-1} f\|_{\infty,\mathrm{bil}}\le\|df\|_{\infty,\mathrm{op}}.
$$

The star is parallel. Thus $\|dY-A\|_\infty\le b_0$ and $\|\nabla^\gamma(dY-A)\|_\infty\le b_1$ with $b_0=\|f\|_\infty$ and $b_1=\|df\|_\infty$. These estimates also prove the asserted continuous dependence by taking differences. More generally, for any actual $C^2$ spatial trial $Z$ let $r=\operatorname{div}_\gamma(dZ-A)$. Hodge decomposition gives $dZ-A=d\Delta^{-1}r-*d\Delta^{-1} f$. The same estimates apply with $b_0=\|r\|_\infty+\|f\|_\infty$ and, when $r$ is $C^1$, $b_1=\|dr\|_\infty+\|df\|_\infty$. Continuous $r$ suffices for the first estimate by approximation or the integrable Green derivative. No estimate for $b_1$ in terms of only continuous $r$ is used.

For exact $f=0$ this reduces to integration of the prescribed isometric differential. In quaternion notation $R$ lifts globally to a unit quaternion on the simply connected sphere. The one-form is the unit-norm specialization of the classical spin transformation. Kamberov, Pedit and Pinkall derive the integrability condition in [Bonnet pairs and isothermic surfaces, §2](https://arxiv.org/abs/dg-ga/9610006). Crane, Pinkall and Schröder use the computational spin formulation in [Spin Transformations of Discrete Surfaces](https://www.cs.cmu.edu/~kmcrane/Projects/SpinTransformations/report.pdf). The estimates above concern the single true primitive after the coexact error has been removed.

## 2. Metric, curvature and two-sided reach of the recovered position

Write $Z=Y$ for the exact projection, or take the general actual trial just described. For $\epsilon=b_0/m<1$ one has

$$
 (1-\epsilon)^2g\ \preceq Z^*e\ \preceq (1+\epsilon)^2g.
$$

This follows by applying the operator estimate to each unit tangent vector and using $|A v|=|dX(v)|\ge m$. In particular the relative Gram error is at most $2\epsilon+\epsilon^2$.

Take the oriented normal $n_A=R n_X$, and let $n_Z$ have the induced orientation. The straight interpolation of $A$ to $dZ$ has rank two everywhere. The norm of the row $n_Z\cdot A$ is at most $b_0$. Project onto the tangent plane of $A$ to get $\sin\angle(n_Z,n_A)\le\epsilon$. Along the straight interpolation the corresponding bound is at most $\epsilon$, so the angle stays below $\pi/2$. Therefore $|n_Z-n_A|\le\nu=2\sin(\tfrac12\arcsin\epsilon)$. For $\gamma$-unit $v$ set
$$
 K_A=\sup_{x,v}\frac{|n_A\cdot(\nabla^\gamma_v A)(v)|}{|A v|^2},
 \qquad
 L_A=\sup_{x,v}\frac{|(\nabla^\gamma_v A)(v)|}{|A v|^2}.
$$
Use the source round connection in this formula even when $A$ has nonzero curl. In the physical second form of $Z$ its tangent Christoffel term disappears upon taking the normal component. The actual absolute principal curvatures therefore obey
$$
 \max|\kappa_Z|\le\frac{K_A+\nu L_A+b_1/m^2}{(1-\epsilon)^2}.
$$

Here is one complete sufficient test for a requested radius $\tau>0$. Assume the last upper bound is at most $1/\tau$, or establish that curvature bound directly on $Z$. For distinct $p,q$ take a shortest round great-circle arc of length $\ell$, choosing either one at antipodes, and put $c=\int_p^q A$ on it. If $(M+b_0)\ell>\pi\tau/2$, impose
$$
 \big(\max\{0,|c|-b_0\ell\}\big)^2>
 2\tau\big(|n_A(p)\cdot c|+\nu |c|+b_0\ell\big).
$$
Require this for every indicated ordered pair. Since $|Z(q)-Z(p)-c|\le b_0\ell$, it implies the two open tangent-ball inequalities and excludes self-contact for these pairs.

For the remaining pairs the intrinsic length $L$ of a shortest geodesic of $Z^*e$ between the two labels is at most $(M+b_0)\ell\le\pi\tau/2$. A minimizer exists on the compact sphere. Its arclength tangent in space has speed at most $1/\tau$ by the curvature bound. At $C^2$ immersion regularity the induced metric is $C^1$. The first variation of a minimizing constant-speed curve gives the weak Euler–Lagrange equation, hence a $C^1$ momentum and a $C^2$ geodesic, so this curvature estimate applies. Integrating tangent scalar products at pairs of arclength parameters gives $|Z(q)-Z(p)|^2\ge2\tau^2(1-\cos(L/\tau))>0$. Integrating the initial-normal projection gives $|n_Z(p)\cdot(Z(q)-Z(p))|\le\tau(1-\cos(L/\tau))$. This proves injectivity and both ordered open tangent-ball inequalities, including arbitrarily close pairs. If a point at distance $a<\tau$ had two nearest labels, its vector from the first label would be $\pm a n_Z(p)$. Equality of distances to the two labels would then violate the tangent-ball inequalities. Thus $\operatorname{reach}(Z(S^2))\ge\tau$.

## 3. Time, labelled displacement and physical spatial recovery

Uniform bounds above apply with the same fixed $g$ at every time. To use $\tau=.1D$, take a genuine upper bound for the phase-zero diameter or use its exact value. A sampled initial diameter is only a lower bound. The material positions used in either rigid component are values of $Z$ at the two times and the same marked labels, including the translation permitted by the task. For instance choose a single basepoint and integrate $A$ along shortest round arcs to a finite label set at time $s$. Replacing the resulting proxies by their actual $Z_s$ values after centering at the marked basepoint perturbs each position by at most $\pi b_0(s)$. For any one signed five-label functional with unit total variation and zero mass, the norm of its Cartesian moment changes by at most the same quantity. A lower bound using both its endpoint moments loses at most $\pi(b_0(s)+b_0(0))$. Direct O(3) alignment bounds on the label set have the same additive stability by the triangle inequality. A constant ambient rotation is an exact test with $f=0$ and gives zero aligned motion. Unlabelled noncongruence and the diameter denominator require their own physical estimates.

An implementation can keep a smooth rotation-valued field and solve three linear positional Poisson problems at each phase, or choose actual Cartesian fields and optimize the two vector residuals jointly. At $R=I$, a spatial variation $B(v)=\omega\times dX(v)$ has curl $*(d\omega\times\wedge\,dX)$, meaning $d\omega(e_1)\times dX(e_2)-d\omega(e_2)\times dX(e_1)$ in an oriented orthonormal frame. At general $R$, use $\delta A=\omega\times(RdX)$ and the product rule, including $\omega\times dA$. This retains the full three-dimensional physical rotations. Finite residuals on sampled cells and a weak positional solve produce trials. The stated global conclusions require the indicated actual suprema or the complete pair bounds.

## 4. A quantitative bound for a single latitude control

For exact $C^2$ isometric endpoints the relative rotation satisfies $\operatorname{rank}dR=\operatorname{rank}(S_Y-S_X)$. The previously proved compact straight-line ruling theorem shows that everywhere rank at most one forces a proper rigid motion. Its proof already works for $C^1$ relative rotations and continuous second forms. See the section on interpolation in [the fixed-sphere mean-curvature result](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). The following estimate also treats a rotation-valued one-form with nonzero curl.

For a single round-latitude control there is an explicit residual bound. If $R=\Gamma(s)$ with $s=x_3$ on the marked unit sphere, let $[\omega(s)]_\times=\Gamma^\top\Gamma'(s)$. At each $-1<s<1$ choose a maximum on the latitude circle of the scalar $X\cdot\omega(s)$, where this argument is needed only if $\omega(s)\ne0$. The tangent of the immersed circle is perpendicular to $\omega(s)$ there. Evaluating $*d(RdX)$ in the radial/latitude orthonormal frame gives
$$
 m\sqrt{1-s^2}\,|\omega(s)|\le \|*d(RdX)\|_\infty.
$$
So the total rotation arclength between the poles is at most $\pi\|*d(RdX)\|_\infty/m$. This explains the need for two-material-coordinate rotation fields in the small-curl construction.

## 5. Finite rotation fields tested by signed material moments

Let $\mu=\sum_i w_i\delta_{p_i}$ with $\sum_i w_i=0$ on the marked unit sphere. Let $G(x,p)=(4\pi)^{-1}\log(1-x\cdot p)$ up to a constant, let $\psi=\sum_i w_i G(\cdot,p_i)$ and let $Y$ be the exact-part primitive from §1. Its vector moment is
$$
 M_Y=\sum_iw_iY(p_i)=-\int_{S^2}A(\nabla^\gamma\psi)\,dA_\gamma .
$$
Indeed $\Delta\psi=\mu$ distributionally. One integration by parts gives the right-hand side first with $dY$. The coexact difference is orthogonal to every exact differential. This still holds for these poles: replace each point mass by a smooth approximate identity; the corresponding Green gradients converge in $L^1$ since the singularity is integrable. The other side converges by continuity of $Y$. The formula applies componentwise and fixes the translation exactly. It is linear in the **entire finite rotation field** $R(x)$, through $A=R\,dX$. For a left variation $\delta R=[b]_\times R$ and a fixed Euclidean unit vector $u$ its signed differential is
$$
 u\cdot\delta M_Y=-\int b\cdot\big(A(\nabla^\gamma\psi)\times u\big)\,dA_\gamma .
$$
This load can select actual finite rotations at points remote from the anchors. For any actual $Z$ with residual row $r$ in §1, $Z-Y$ after removing a constant has gradient bounded by $\|r\|_\infty$. The round diameter is $\pi$, so $|M_Z-M_Y|\le\pi\|r\|_\infty\sum_i|w_i|$. Use both endpoint errors if both physical maps are approximate recoveries.

There is a direct desingularization for each pole. Identify $T_xS^2$ with $x^\perp\subset\mathbb R^3$, let $\Pi_p$ project to $T_pS^2$ and set $\widehat A_x=A(x)\Pi_x$. Subtract from $A$ the differential of $Z_p(x)=A(p)\Pi_p x$ when integrating against the single $G(\cdot,p)$. Both $Z_p(p)$ and the spherical mean of $Z_p$ are zero. The resulting single-pole moment $Y(p)-\operatorname{mean}Y$ is the spherical mean of
$$
 J(p,x)=\frac{\widehat A_x p+(p\cdot x)\widehat A_p x}{1-p\cdot x},
 \qquad x\ne p .
$$
To verify the sign and the factor, set $c=p\cdot x$, $\theta=\arccos c$. The outward radial vector at $x$ is $(cx-p)/\sin\theta$ and the initial tangent at $p$ is $(x-cp)/\sin\theta$. The latter is transported to the former. The projection of the former onto $T_pS^2$ equals $c$ times the initial tangent. Now multiply $-(A-dZ_p)(\partial_\theta)$ by $\cot(\theta/2)$ to obtain the displayed expression. At the antipode the numerator vanishes. As $x$ approaches $p$ along initial unit direction $e$, the limit is $-2(\nabla_e^\gamma A)(e)$. Its azimuthal mean equals $-\operatorname{div}_\gamma A(p)$. This gives a natural value for the diagonal of a finite angular quadrature; the resulting quadrature remains a numerical approximation.

For a rigorous treatment of the part omitted inside a true round cap of angular radius $\delta\le\pi$, put $L=\|\nabla^\gamma A\|_{\infty,\mathrm{bil}}$ and $M_A=\|A\|_{\infty,\mathrm{op}}$ on that cap including its center. Along the radial geodesic the norm of $(A-dZ_p)(\partial_\theta)$ is at most $L\theta+M_A(1-\cos\theta)$. Thus the entire omitted vector integral in length units is bounded by
$$
 \tfrac12\int_0^\delta (1+\cos\theta)
       \big(L\theta+M_A(1-\cos\theta)\big)\,d\theta
 \le \tfrac12 L\delta^2+\tfrac16 M_A\delta^3 .
$$
For a signed set of poles add the bounds with coefficients $|w_i|$. The single-pole cap estimates apply independently and do not require disjoint caps. Away from the poles the denominators are bounded below by $1-\cos\delta$. Directed integration on cells and certified cap bounds can therefore test a true continuous rotation field. An angular grid or a sampled maximum of $L$ alone does not confer that conclusion.

For unit total variation, $\max\{0,|M_{Y_t}|-|M_{Y_0}|\}$ is a lower bound for the two-component rigid material displacement at that time. This follows by testing $\sum_i w_i(Y_t(p_i)-QY_0(p_i)-a)$ for each $Q\in O(3)$ and translation $a$. A zero initial moment permits use of $u\cdot M_{Y_t}$ for any fixed unit vector $u$. For moving endpoints the initial norm remains in the bound. The five-label theorem supplies a necessary small moment for a macroscopic motion; attaining that small moment is only a direction for the fit. Obtaining the required amplitude by one such moment would require the full $0.3D$ at the actual endpoints.

# An exact height and registration square at a fixed metric on the physical 142-link motion

**Proved.** For the original [40-span sphere](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) let $h$ be any one smooth comparison metric with relative spectral error below 79 ppm on the movie. Such a metric exists by the cited bound. On each complete closed half-sphere, use the radial height field $V=F-C$ for the corresponding [certified axial center](./R940-two-certified-star-centers-and-one-isometric-waist-on-the-complete-macroscopic-142-link-motion.md#complete-physical-support-certificate). A material registration determined by this one height removes every first derivative of the height from the **linear** metric change. At finite height all slope dependence in the metric difference is one positive rank-one square. For a proposed strict one ppm comparison, both matrix signs separately have such a square, each with coefficient greater than $.309^2$ throughout this input. The possible slopes then have an exact test by a scalar quadratic maximum over a disk.

This is a reduction for a prescribed physical change and registration. The test at a single material point does not produce a global height, and an updated physical surface needs new focal and injectivity bounds. No one ppm movie or convergence assertion follows here.

## Material direction at an arbitrary reference metric

Let $F$ be a $C^2$ immersion on a closed surface $M$ and let $V$ be a $C^2$ ambient vector field along it. Time parameters continuous in $C^2$ may be carried throughout. The smooth metric $h$ is fixed independently of $G=dF^\top dF$. Write
$$
 a(X)=V\cdot dF(X),\qquad e=h^{-1}a,\qquad q^2=|V|^2-|e|_h^2 .
$$
Work on a region where $q^2>0$ and take its positive square root. Only $C^1$ regularity of $e,q$ is needed. For a **constant** parameter $s$ define
$$
 F_s=F+sV,\qquad G_s=dF_s^\top dF_s,\qquad
 \Phi_s(p)=\exp^h_p(s e(p)),\qquad H_s=\Phi_s^*h .
$$
Given a spatial $C^2$ height $u$, let $Y(p)=F_{u(p)}(p)$ and $\Psi(p)=\Phi_{u(p)}(p)$. The material position is $Y\circ\Psi^{-1}$ whenever the registration is a diffeomorphism. Its metric comparison to $h$ is therefore exactly the comparison of $dY^\top dY$ to $\Psi^*h$ at the **old** material point. For diskwise choices of $C$ one can use $u$ supported in the disk interiors with a common untouched neighborhood of the seam. The same convention fixes any required material marks and mirror arcs. On untouched sets the registration is the identity.

For a covector $\alpha$ write $\alpha^2=\alpha\otimes\alpha$. Then
$$
 dY^\top dY-\Psi^*h
 =\left[G_s-H_s-s^2(dq)^2\right]_{s=u}+d(uq)^2 .                 \tag{1}
$$
Indeed, the velocity $\dot\Phi_s$ along each geodesic is parallel, with squared speed $|e|_h^2$. The torsion-free variational equation yields
$$
 \partial_s h(d\Phi_s(X),\dot\Phi_s)
 =\tfrac12 X(|e|_h^2),\qquad
 h(d\Phi_s(X),\dot\Phi_s)=a(X)+\tfrac s2 X(|e|_h^2).
$$
The physical cross coefficient is $V\cdot dF_s(X)=a(X)+sX(|V|^2)/2$. Subtract after applying the chain rule for $s=u(p)$. Evaluated on $X,X$, the extra terms are $uX(q^2)X(u)+q^2X(u)^2$, which gives (1).

In particular the derivative of the left side under $u=\tau f$ at $\tau=0$ equals
$$
 -2 f\,V\cdot \nabla_h^2 F .                                      \tag{2}
$$
To see this, $H'_0=\mathcal L_e h=\nabla a+(\nabla a)^\top$. Differentiating $a$ cancels the terms in $dV$ from $G'_0$. This calculation concerns the pulled-back difference on the old domain, even if its initial value $G-h$ is nonzero. For $V=F-C$ it gives
$$
 e=\nabla_h(|F-C|^2/2),\qquad
 G_s=(1+s)^2G,\qquad
 -2 V\cdot\nabla_h^2 F=2G-2\nabla_h^2(|F-C|^2/2).
$$

## Both true signs and the admissible slopes

One must still compare the difference in (1) against the moving denominator $\Psi^*h$. Fix $0<\epsilon<1$ and $\lambda_\pm=1\pm\epsilon$. For either $\lambda$, set
$$
 Q_\lambda=|V|^2-\lambda |e|_h^2,\qquad
 b_\lambda=(1-\lambda)a+\tfrac s2 dQ_\lambda,\qquad
 K_\lambda=G_s-\lambda H_s-b_\lambda^2/Q_\lambda .
$$
Assume $Q_+>0$, using signs as subscripts for the corresponding $\lambda$. The same calculation before completing the square gives exactly
$$
 dY^\top dY-\lambda\Psi^*h
 =K_\lambda+Q_\lambda(du+b_\lambda/Q_\lambda)^2,\qquad s=u(p).    \tag{3}
$$
In particular the signs differ in the cross coefficient even at $s=0$.

At a prescribed point and height use an $h$-orthonormal frame. Let $A=-K_+$ and $B=K_-$. A slope making the upper comparison strict exists exactly if $A$ is positive definite. In that case the entire set of such slopes is
$$
 du=-b_+/Q_++A^{1/2}z/\sqrt{Q_+},\qquad |z|<1 .
$$
With this substitution put
$$
 v(z)=\sqrt{Q_-}\left(b_-/Q_- - b_+/Q_+ + A^{1/2}z/\sqrt{Q_+}\right).
$$
There is a slope satisfying both strict comparisons if and only if in addition
$$
 \lambda_{\max}(B)>0,\qquad
 \max_{|z|\le 1}\big\{\det B+v(z)^\top \operatorname{adj}(B)v(z)\big\}>0. \tag{4}
$$
Indeed a rank-one positive increment cannot make a nonpositive two-dimensional form positive definite. If $B$ has a positive direction, it remains positive there after the increment, so strict positivity is equivalent to the determinant being positive. The determinant is exactly the displayed quadratic. A positive maximum on the closed disk gives a positive value in the open disk by continuity. This argument also covers singular $B$. Conditions (3) and (4) are pointwise. A field of individually permitted slopes must still be the differential of the chosen height.

## Registration and differentiability

Here is a sufficient test for a global registration. Write $D=\|\nabla^h e\|$, let $\kappa$ bound $|K_h|$ along the geodesic from $0$ to $s$, and put $r=|s|\,|e|_h\sqrt\kappa$. After parallel transport to the starting fiber,
$$
 d\Phi_s=I+s\nabla^h e+R_s,\qquad
 \|R_s\|\le \cosh r-1+|s|D\left(\frac{\sinh r}r-1\right)=:\rho_s .
$$
The quotient has value one at zero. For a unit starting vector $X$, the Jacobi field has initial data $X,\nabla_X e$ and acceleration bounded in the parallel frame by $\kappa |e|_h^2$ times its norm. Iterating the twice-integrated equation bounds the terms after the two initial terms by the indicated even and odd exponential series. In dimension two its component parallel to $e\ne0$ is affine, and the perpendicular component satisfies the scalar Jacobi equation with coefficient $|e|_h^2 K_h(\Phi_s)$. Thus evaluating $H_s$ needs only these scalar equations along the fixed rays.

Since $\dot\Phi_s$ transports $e$, the quantity
$$
 |u|D+\rho_u+|e|_h|du|_h
$$
bounds the operator difference of $d\Psi$ from the identity in the transported frame. A strict bound below one makes $\Psi$ a local diffeomorphism. A closed connected oriented domain gives a covering of degree one by the homotopy $\Phi_{\tau u(p)}(p)$, hence a global diffeomorphism. Alternatively, if (3) gives the strict upper bound everywhere, then $\Psi^*h$ is already positive definite and the same covering argument applies.

When $e$ is only $C^1$, a strict comparison on a compact space-time domain allows one to replace $ue$ by spatially smooth tangent fields continuous in spatial $C^2$ and uniformly close in $C^1$. Use a finite chart partition and a common sufficiently small mollifier, preserving a slightly smaller untouched neighborhood, and average over any given finite symmetry group acting isometrically on $h$ and preserving the field. Exponentiation preserves the strict comparisons and the degree argument. Composing with the smooth inverses makes the material positions continuous in spatial $C^2$ without changing their images. No exact equality at zero margin is asserted after this approximation. The physical height itself was assumed $C^2$ throughout. For example, prescribing only $uq$ smooth when $q$ is merely $C^1$ need not meet that assumption.

## Coefficient on every time link of the actual sphere

Use the **original** uncalibrated 40-span positions. The upper center is $C=(0,0,.70)$, and the lower center is its horizontal reflection. On either half the support $b=V\cdot N$ exceeds $.31$ by the full time certificate above. The [interval radius estimate for the three-scale positions](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md) gives $|F|<1.573421\,e^{.0000332}<1.574$ on undoing the calibration. Thus $|V|<2.274$. The bound $G\preceq(1+79\cdot10^{-6})h$ gives
$$
 |e|_h^2\le (1+79\cdot10^{-6})\,a^\top G^{-1}a
 =(1+79\cdot10^{-6})(|V|^2-b^2).
$$
Consequently at $\epsilon=10^{-6}$, for **both signs** and all positions,
$$
 Q_\lambda\ \ge\
 b^2-\big[(1+10^{-6})(1+79\cdot10^{-6})-1\big]|V|^2
 >.095686>.309^2 .
$$
In particular (1) also has $q>.309$ everywhere on its respective disk. The estimate requires no derivative bound on the chosen comparison. Those derivatives do enter the registration and the constant-height terms of (3). The same argument with $\epsilon=79\cdot10^{-6}$ gives $Q_\lambda>.308^2$ for continuing from the current error. No such coefficient is inferred from equal areas alone or from a support bound without a comparison to $G$.


## The finite coordinate update, including the area correction

The [five-pose calculation](../scripts/r940_a_compensated_axial_height_and_the_same_fixed_hermite_target_with_real_material_retests.py) uses an additional physical field, a finite coordinate sum in place of the exponential, and a final scalar area adjustment. The complete finite inequalities still have a one-square test. The formulas also give a pointwise test at **zero tolerance** on simple branches, for which the open-disk criterion would be inappropriate.

Let $P(p,s)$ be any ambient position family and $Z(p,s)$ any material coordinate family. Fix their other parameters. Write $D$ for differentiation in $p$ at fixed $s$, and a dot for differentiation in $s$. Define
$$
 \begin{split}
 J_\lambda&=(DP)^\top DP-\lambda (DZ)^\top h(Z)\,DZ,\\
 b_\lambda&=(DP)^\top\dot P-\lambda(DZ)^\top h(Z)\dot Z,\\
 Q_\lambda&=|\dot P|^2-\lambda h(Z)(\dot Z,\dot Z),\qquad
 K_\lambda=J_\lambda-b_\lambda^2/Q_\lambda .
 \end{split}
$$
At $s=u(p)$ set $Y=P(p,u(p))$, $\Psi=Z(p,u(p))$. Where $Q_\lambda>0$,
$$
 dY^\top dY-\lambda\Psi^*h
 =K_\lambda+Q_\lambda(du+b_\lambda/Q_\lambda)^2 .                   \tag{5}
$$
This follows directly by expanding the chain rule, so the two-sign disk test (4) works with these entries as well.

For example, write $P=H_\tau(F+wW+sV)$, $Z=\psi_0+s e$ in one chart, where $H_\tau$ is the final ambient adjustment, $w$ is a second scalar field and $\psi_0$ the independent material map. Then $\dot P=DH_\tau V$, $DP=DH_\tau(dF+d(wW)+s\,dV)$ at the indicated argument. Use $\dot Z=e$, $DZ=d\psi_0+s\,de$. Here $\tau$ is the one scalar computed for the entire updated surface, held spatially constant. A per-point choice of $\tau$ would require additional derivatives. With $w=0$, $\psi_0$ the identity and $\tau=0$ corresponding to $H_0=I$, the radial choice $e=h^{-1}(V\cdot dF)$ again gives (2) for variation of the height alone. Formula (5) remains exact for nonzero $w,\tau$ and a changed $\psi_0$ even when that linear cancellation no longer holds at the new base. For the numerical comparison interpolant and the altered physical maps positivity of $Q_\lambda$ has to be checked afresh.

For exact equality take $\lambda=1$, write $Q,b,K$ without subscripts and let $D_0(p,s)=\det K(p,s)$ in local coordinates. Suppose $D_0$ is $C^1$ and $Q>0$ on the region in question. At a simple zero $D_0=0$ with $\partial_s D_0\ne0$, use the unique nearby root $s=s(p)$ supplied by the implicit function theorem. This branch is exactly isometric as a registered first form if and only if everywhere on it
$$
 K+Q\left(\frac bQ-\frac{d_p D_0}{\partial_s D_0}\right)^2=0 .        \tag{6}
$$
Indeed (5) implies $\det K=0$ by rank, and on a simple branch $ds=-d_pD_0/\partial_sD_0$. Substitution gives the converse too. The quotient is coordinate invariant on this zero set since multiplying a determinant by a nonzero frame factor multiplies both derivatives by the same factor there. The test removes the slope unknown entirely on such a branch. It does not handle multiple roots or replace the required $C^2$ regularity, registration and physical embedding checks.

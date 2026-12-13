# Quadratic scalar energy correction on the fixed 142-piece sphere, preserving every image and the axis marks

**Proved.** Use the [142-piece motion](R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md) with the [106 ppm estimate](R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) and its actual middle surface $X$ as reference. There are $C^2$ maps $G_t:X\to Y_t$, continuous in $C^2$, of degree one onto the **same** true physical surfaces, the identity at the middle, preserving all the original axis marks. Write $A_t=|Y_t|$, $A_*=|X|$, $\lambda_t=A_t/A_*$ and $e(G)=\tfrac12|dG|^2$ with the Hilbert-Schmidt norm in the source metric. Uniformly over the whole movie,
$$
               \frac1{A_t}\int_X(e(G_t)-\lambda_t)_+\,dA_X
                               <1.473\cdot 10^{-6}.                   \tag{1}
$$
If $A_t\le24$ throughout, the bound improves to $.625\cdot10^{-6}$, and for $A_t\le23.35$ it improves to $.599\cdot10^{-6}$. These last two statements use the indicated additional area hypotheses. A bound on a reference area may also be used with the relative area factors in Section 6.

There is a sufficient condition for these very maps to be **embeddings**. Let $J_t$ be the positive area ratio of the published registration $F_t:X\to Y_t$, and $R=.298773$. It suffices to check the coarse derivative bound
$$
 R\, {\rm Lip}_{Y_t}\big(\lambda_t/(J_t\circ F_t^{-1})-1\big)
                                   \le \exp(1500)                      \tag{2}
$$
in the intrinsic target distance. Under (2) the original simultaneous marked and unmarked inequalities still hold for the corrected embeddings. The proof of (1) does not need (2).

The test in (1) is an **integrated scalar** cost. Equivalently, it measures the integrated positive trace excess after rescaling each pose to the area of the middle, with the integral divided by $A_*$. No rescaling is applied to the physical movie here. Total area changes must still be accounted for in any common metric test. Nor does (1) give a pointwise Gram estimate.

## 1. The intrinsic correction

We first give the estimates for a smooth input at an arbitrary pose. Scale lengths by $1/R$ so the reach of the target $Y$ is at least one. Write $A$ for its area in these units. Assume $A\le450$, the surface is a sphere with the three coordinate reflections, the registration respects them, and
$$
           (1-\epsilon)g\le F^*e_{\rm Eucl}\le(1+\epsilon)g,
                      \qquad 0<\epsilon\le .000106 .
$$
The central inversion acts freely and reverses orientation on $Y$. Indeed it preserves the bounded side and takes outward normals to outward normals, which also prevents a fixed point. Use $\lambda=A/|X|$, suppress the time index, and set
$$
     f=\lambda/(J\circ F^{-1})-1,\quad
     d=\frac{2\epsilon}{1-\epsilon},\quad
     \Delta_Y u=f,\qquad \int_Y u=0,\qquad V=\nabla_Y u .
$$
Here $\Delta_Y$ is divergence of gradient. The mean of $f$ vanishes by change of variables. Its range has length at most $d$, since $1-\epsilon\le J,\lambda\le1+\epsilon$ and $\lambda/(1-\epsilon)-\lambda/(1+\epsilon)\le d$.

We use the mean-zero solution of the scalar Poisson equation. To recall the analytic facts needed here, minimizing $\int(\tfrac12|\nabla u|^2+fu)$ with zero mean gives the unique weak solution by the Poincaré inequality and strict convexity. Interior difference quotients in charts give the usual higher derivative estimates for smooth data. In the first step, testing the divergence equation with the backward difference of a squared cutoff times the forward difference of $u$ bounds the localized $L^2$ norm of the difference of its gradient. Terms from the coefficients and cutoff are bounded by a constant times $(\|u\|_{H^1}+\|f\|_{2})$ times this norm plus the square of that data bound, using the first coefficient derivatives and ellipticity. Iterate on the differentiated equation in smaller charts. Finite covers and Sobolev embedding give smoothness, and the same estimates on differences give continuity in smooth families using the fixed parameter manifold. The mean normalization fixes the constants. By uniqueness $u$ is invariant under all the symmetries. In particular $V$ vanishes at the axis intercepts, where invariance under the two reflections fixing the axis leaves no nonzero tangent vector.

We will use the correction
$$
                    \Phi(y)=\exp_y V(y),\qquad G=\Phi\circ F .        \tag{3}
$$
It has degree one by the homotopy scaling $V$ to zero, preserves the symmetries and fixes the indicated marks. We need quantitative estimates that do not charge derivatives of $f$ in (1).

## 2. A perimeter bound for the symmetric level sets

Every regular level of $u$ consists of disjoint circles in pairs under central inversion. A single invariant circle would carry a fixed-point-free orientation-reversing action, impossible on a circle. To see the reversal, its transverse direction of increasing $u$ is preserved by this orientation-reversing surface action.

For a regular superlevel of area $a$ and total perimeter $P<4\pi$, we claim
$$
                            \min(a,A-a)\le P .                       \tag{4}
$$
Each level component has length $p<2\pi$ by the pairing. We give a filling of area at most $p$ on $Y$.

First the injectivity radius of $Y$ is at least $\pi$. The principal rates have absolute value at most one by reach. Since $K\le1$, the radial Jacobi coefficient $j$ with initial values $0,1$ satisfies $(j'\sin r-j\cos r)'=(1-K)j\sin r\ge0$ up to a first zero before $\pi$, excluding such a zero. If there were two geodesic segments between the same points with lengths below $\pi$, minimize the larger length of such a pair over all endpoints. This minimum exists by compactness, local injectivity at zero and absence of conjugacy below $\pi$, which prevents the two initial vectors from merging. Moving the terminal point and continuing both branches by local inversion shows by first variation that their lengths agree and terminal directions are opposite. Otherwise one can shorten the longer, or shorten both in the equal case. The same holds at the initial point. This gives a closed geodesic of length below $2\pi$, impossible by periodic Wirtinger applied to its ambient unit tangent of mean zero and turning speed at most one.

Take opposite arclength points $p_1,p_2$ of the loop and the midpoint $c$ of their shortest segment. Every loop point $z$ has $d(z,p_1)+d(z,p_2)\le p/2<\pi$. The segment stays at distance below $\pi$ from $z$ by the two endpoint bounds and the triangle inequality. On the corresponding radial disk about $z$, the Jacobi comparison above gives $j'/j\ge\cot r$, so
$$
              {\rm Hess}\cos d(z,\cdot)\le -\cos d(z,\cdot)\,g_Y .
$$
Along the segment the cosine at $c$ is at least the sum of its endpoint values divided by $2\cos(d(p_1,p_2)/2)$. This follows by integrating the differential inequality from the midpoint toward the ends with the sine kernel. The sum is positive, so $d(z,c)<\pi/2$ on the loop.

Cone to $c$ along shortest radial geodesics. At distance $r$ along a ray ending at $\rho$, $j(r)/j(\rho)\le\sin r/\sin\rho$. Thus each unit of boundary length costs at most $\int_0^\rho \sin r\,dr/\sin\rho=\tan(\rho/2)\le1$ in the cone area. The estimate extends at the cone point by continuity or by taking a limit away from it. This proves the filling bound. On a sphere a disk spanning a simple circle covers at least one of its two sides up to the area estimate, by the degree jump across the circle. More explicitly, subtract the small-side disk with the appropriate orientation from the cone, obtaining a cycle of integer degree on the sphere. The signed degrees of the cone on the two sides differ by one. Thus the cone area is at least the smaller area. The symmetric difference of the chosen smaller sides for all the level circles is the superlevel or its complement up to the boundary. This proves (4).

## 3. Integral estimates with explicit constants

Set
$$
       B=\frac4{(1-\epsilon)^2}\left(1+\frac{A^2}{48(4\pi)^2}\right),
        \qquad Q=\sqrt{B+4.01}.
$$
We claim
$$
      \int_Y |V|^2\le A\epsilon^2 B,\qquad
      \int_Y |\nabla V|^2\le A\epsilon^2 Q^2 .                       \tag{5}
$$
For a regular level $s$ let $a(s)=|\{u>s\}|$ and $H(s)=-\int_{u>s} f=\int_{u=s}|\nabla u|$. If $-\alpha\le f\le\beta$ with $\alpha+\beta\le d$, then $H\le\min(\alpha a,\beta(A-a))$. By Cauchy-Schwarz $P^2\le H(-a')$. When $P<4\pi$, (4) gives $H/P\le d$. Hence on nonempty regular levels
$$
             H\le\left(d^2+\frac{\min(\alpha a,\beta(A-a))^2}{(4\pi)^2}\right)
                           (-a').
$$
Integrate using coarea on the left and monotonicity of $a$ on the right, bounding the integral in the area variable by that over $[0,A]$. Critical values have measure zero by smoothness. The integral of the squared minimum over that interval is $A^3\alpha^2\beta^2/(3(\alpha+\beta)^2)\le A^3d^2/48$, with zero understood for zero data. This proves the first inequality. For the second use integration by parts and commute the two derivatives of the gradient to obtain
$$
                 \int|\nabla^2u|^2=\int f^2-\int K|V|^2 .
$$
Now $K\ge-1$ and $d^2\le4.01\epsilon^2$ give (5).

## 4. Supremum estimates on one tangent chart

The estimates needed for (3) are
$$
             \|V\|_\infty<.04,\qquad
             \|\nabla V\|_{{\rm op},\infty}<.5
                     \quad\text{if } {\rm Lip}_Y f\le\exp(1500).    \tag{6}
$$
The first is unconditional. Here are details to keep the constants independent of a parametrization or high derivatives of the surface.

Use a graph over the tangent disk of radius $r=1/2$ at any point. At plane radius $\rho$ the horizontal normal component $w$ has length at most $\rho$. Indeed lift each ray, parametrized by plane radius. The angle $\theta$ of the normal from the original vertical starts at zero and satisfies $|d\theta/d\rho|\le1/\cos\theta$ by the curvature bound and the graph speed. Integrating gives $\sin\theta\le\rho$ and proves continuation and regularity of this lift up to $1/2$. Dependence on the ray gives the single graph through the center. Its area factor $j_0\le(1-\rho^2)^{-1/2}\le2/\sqrt3$, and its inverse metric is $I-ww^T$. Consequently
$$
         \operatorname{div}_{\rm plane}(a\,Du)=j_0 f,\qquad
         a=j_0(I-ww^T),\qquad |I-a|_{\rm op}\le .62\rho^2 .
$$
For the Euclidean Laplacian in this disk the gradient of the harmonic part at zero is the disk average of $Du$ by integration of the boundary data. The center gradient kernel for the Dirichlet Green potential has norm at most $1/(2\pi\rho)$ and its derivative in the source variable off zero has norm at most $(\rho^{-2}+r^{-2})/(2\pi)$. These formulas follow by differentiating the logarithmic Green kernel, whose center gradient is $y(r^{-2}-|y|^{-2})/(2\pi)$ at source $y$. Apply it to $\Delta_{\rm plane}u=j_0 f+\operatorname{div}_{\rm plane}((I-a)Du)$. The gradient kernel vanishes at the boundary and the quadratic zero of $I-a$ removes the singular boundary term at the center. This gives
$$
       |V(0)|\le
        \frac{2}{\sqrt{3\pi}}(1/r+.62r)\|V\|_2
                    +\frac{2r}{\sqrt3}d<.04 ,                      \tag{7}
$$
using $\|Du\|_{L^2({\rm plane})}\le(2/\sqrt3)\|V\|_2$, $A\le450$, $B<112$.

For the conditional second estimate take the plane Hessian at zero. Its harmonic part has operator norm at most $2\|Du\|_2/(\sqrt{2\pi}r^2)$ in plane norms. In fact the second angular cosine and sine coefficients of the boundary values have squared sum bounded by the harmonic Dirichlet integral divided by $2\pi$, and harmonic extension minimizes this integral. For a plane right hand side $b$ the second derivative kernel at zero is the trace term $b(0)I/2$ plus the principal value kernel
$$
                 (I-2\hat y\hat y^T)(\rho^{-2}-\rho^2/r^4)/(2\pi).
$$
This follows by a second derivative of the same logarithmic kernel, with the trace term given by the Laplacian. For the part $f$ subtract the center value inside the integral, using the vanishing circular mean. Its total operator cost including trace is at most
$$
       d/2+\int_0^r\min(d,2\exp(1500)\rho)\frac{d\rho}{\rho}
                   \le d/2+d\left(1+\log_+(2r\exp(1500)/d)\right).
$$
This last expression is increasing for the $d$ used here and can be evaluated at its largest permitted value.

For the other terms the plane Hessian equals the covariant Hessian in graph coordinates plus a term of the form $\pm{\rm II}(w\cdot Du)$ by taking the tangential component of the second graph derivative. Therefore
$$
 |\Delta_{\rm plane}u-f|\le
      \tfrac43\rho^2|\nabla^2 u|+\tfrac73\rho\,\tfrac{2}{\sqrt3}|V| .
$$
Indeed the squared graph length of the lifted $w$ is at most $\rho^2/(1-\rho^2)$, and the absolute plane trace of the second form is at most $1+1/(1-\rho^2)$. These remaining terms vanish at zero. Adding the kernel estimates bounds the intrinsic Hessian at the center by
$$
 \frac4{\sqrt{6\pi}r^2}\|V\|_2+
 d/2+d\left(1+\log_+(2r\exp(1500)/d)\right)+
 \frac{2r}{3\sqrt\pi}\|\nabla^2 u\|_2+
 \frac{14r}{3\sqrt3}\|V\|_\infty <.5 .
$$
The inequality uses (5), (7), $A\le450$, $B<112$ and $r=1/2$. This proves (6).

## 5. The quadratic trace estimate

Identify tangent planes along the geodesic in (3) by parallel translation. Write $v=|V|$ and $M=\nabla V$. The differential of $\Phi$ is
$$
              I+M+U,\qquad {\rm rank}\, U\le1,\qquad
              |U|_{\rm HS}\le v^2(.501+.168 |M|_{\rm HS}).
$$
Indeed the component along the geodesic is affine in its time parameter. The perpendicular scalar Jacobi equation has coefficient of absolute value at most $v^2$ on $[0,1]$. For unit initial displacement or unit initial derivative the deviations from the affine solutions at time one are bounded by $\cosh v-1$ and $\sinh(v)/v-1$, by iterating the integral equation. These give the stated constants for $v\le.04$. The claim at zero speed follows from the derivative of the exponential at the zero section. Under the second part of (6) the differential is invertible since $\|M\|_{\rm op}<.5$ and the $U$ bound is less than $.002$. Degree one then gives a diffeomorphism.

Put $D=dF\,dF^*$ in the target tangent plane before correction. The singular values of $F$ lie between $\sqrt{1-\epsilon}$ and $\sqrt{1+\epsilon}$, giving
$$
       e(F)-J\le 1-\sqrt{1-\epsilon^2}\le .501\epsilon^2,\qquad
       |D-JI|_{\rm HS}\le1.416\epsilon .
$$
Since $J(1+\operatorname{tr}M)=\lambda$, expanding the new energy yields
$$
 (e(G)-\lambda)_+\le .501\epsilon^2+
    1.416\epsilon |M|_{\rm HS}
      +(1+\epsilon)\left(|U|_{\rm HS}+\tfrac12|M+U|_{\rm HS}^2\right).
$$
The linear term of $U$ uses rank one. By (5) and $v\le .04$,
$$
 \int_Y |U|_{\rm HS}\le A\epsilon^2(.501 B+.00672 Q\sqrt B),
       \qquad \|U\|_2\le .021\sqrt A\,\epsilon Q .
$$
Use $J\ge1-\epsilon$ to integrate in target variables. In the original units the result is
$$
 \frac1{A_t}\int_X(e(G_t)-\lambda_t)_+
 \le\frac{\epsilon^2}{1-\epsilon}
 \left[.501+1.416 Q+
       (1+\epsilon)\left(.501 B+.00672 Q\sqrt B+
                       \tfrac12(1.021 Q)^2\right)\right],              \tag{8}
$$
where $B,Q$ use the scaled area $A=A_t/R^2$. The density and area factors in (8) are invariant under this common scaling.

## 6. Actual areas, marks and regularity

The initial surface of the 142-piece movie is centrally symmetric, with $D_0<2.98768$ and reach at least $R$. Its full open normal tube of radius $R$ fits in the ball of radius $D_0/2+R$ about the center. Integrating the normal Jacobian and using the spherical total Gauss curvature gives
$$
        2R A_0+8\pi R^3/3\le 4\pi(D_0/2+R)^3/3 .
$$
Every area ratio to the middle lies in $[1-\epsilon,1+\epsilon]$. Thus $A_t\le A_0(1+\epsilon)/(1-\epsilon)<40.02$. This gives $A<450$. The right side of (8) in parts per million is bounded from above as follows, by direct substitution of $R=.298773$ and $\epsilon=.000106$.

| Assumed upper area in physical units | Upper cost in ppm |
|---|---|
| 40.02 | 1.4724 |
| 24 | .6249 |
| 23.35 | .5989 |

To apply the smooth calculation to the $C^2$ input, use its smooth material sphere and approximate the continuous family uniformly in spatial $C^2$ by smooth families continuous in the smooth topology. Local mollification and averaging over the fixed material and spatial reflection actions give these approximations. The coordinate sign actions of the published parametrization are smooth also at the polar charts. Embeddedness persists and reach is at least $R-o(1)$ uniformly. For the latter assertion the second derivative bounds near the diagonal give the tangent-ball test at radii strictly below $R$, and for separated pairs the original tangent-ball inequalities have strict room on reducing radius. Both estimates are uniform on this compact family. The metric bound becomes $\epsilon+o(1)$ and the areas converge. Under (2) the derivatives of the smooth density ratios converge uniformly in the original parameters, so the conditional derivative bound can be increased by $o(1)$.

Apply the preceding construction to the approximations and transport the resulting registration between their parameter spheres back to the exact surfaces using the original parametrizations. The metrics on source and target parameter spheres have relative errors $o(1)$ under this transport. Thus (8) holds with an added $o(1)$ because the corrected maps have uniformly bounded integrated energy by (8) itself. The bounds in (6) used strict numerical margins and also hold on sufficiently close approximations. The correction at the reference surface is the identity since there $f=0$. Choosing one sufficiently accurate approximation proves (1) and the stated conditional bounds. In this argument it is unnecessary to take an exponential map on a merely $C^2$ target.

Finally, the actual two-axis fixed labels giving the marked half-chord bound remain fixed by the correction, by the symmetry observation in Section 1. All the physical images are unchanged even for degree-one maps by surjectivity. Thus the same two material labels at the initial and designated later times retain the original strict chord comparison, and the image comparison is unchanged. When (2) holds the registrations themselves are embeddings satisfying both displacement tests. The positive trace excess in (8) still permits anisotropic strain, and the possible area imbalance has not been removed.

# One scalar quadratic equation on the material sphere, with a uniform inverse for recovering actual positions

**Proved.** For star-shaped closed spheres the only unknown per pose can be taken to be the squared radius divided by two, on the **fixed material metric**. There is an exact quadratic equation, also at parabolic points. For even data there is an explicit estimate taking its scalar defect to a $C^2$ physical embedding with a controlled pointwise Gram error, without estimating the derivatives of the scalar defect. A sharper test uses one linear elliptic solve and gains two orders at high spatial frequency. Tube, marked and unmarked tests below refer to those very embeddings. The equation remains to be solved at the required amplitude and with refinement on a common metric.

## A scalar equation that includes global closure

Let $g$ be a smooth metric on a material two-sphere. Use the nonpositive Laplacian convention. For smooth $u$ set
$$
  r=\sqrt{2u},\qquad p=\sqrt{2u-|\nabla u|_g^2},\qquad
  B=g-\nabla_g^2 u,\qquad h=r^{-2}(g-dr\otimes dr).
$$
Assume $u>0$ and $p>0$. Then $h$ is positive definite. Define
$$
    F_g(u)=1-\Delta_g u+\det_g\nabla^2_g u
                     -K_g(2u-|\nabla u|_g^2).
$$
There is the exact identity
$$
                     K_h-1=-\frac{r^4}{p^4}F_g(u).              \tag{1}
$$
Indeed use the graph of $r$ in the metric cone $d\rho^2+\rho^2h$. Its first form is $g$. The ambient Hessian of $\rho^2/2$ is the ambient metric, and the positive radial component of the normal is $p/r$ by orthogonal decomposition of the gradient. Thus the second form, with sign positive on a round sphere with outward normal, is $B/p$. In the cone each radial plane has curvature zero and the horizontal plane has curvature $(K_h-1)/\rho^2$. This follows by the connection formulas $\nabla_Y\partial_\rho=Y/\rho$ and $\nabla_Y Z=\nabla_Y^h Z-\rho h(Y,Z)\partial_\rho$ for lifted horizontal fields, with no mixed curvature terms. The graph sectional curvature in the cone is therefore $(K_h-1)p^2/r^4$. Substitution in Gauss gives (1).

If $F_g(u)=0$, choose a round developing isometry $n:(M,h)\to\mathbb S^2$. Then $X=r n$ is a closed embedded isometry of $g$. To recall the global step, the metric connection on $TM\oplus\mathbb R$ given by
$$
        D_Y(Z,s)=(\nabla^h_Y Z+sY,\,Y(s)-h(Y,Z))
$$
is flat when $K_h=1$, by direct commutation. Parallel identification with $\mathbb R^3$ from one frame on the simply connected sphere takes $(0,1)$ to a unit map $n$ with differential given by $(Y,0)$. This local isometry is a covering by compactness, hence a diffeomorphism. Its frame choice only changes a rigid motion. Conversely every embedded isometry with strictly positive support $X\cdot N$ has $u=|X|^2/2$ as above, $p=X\cdot N$ and $h$ the pullback by $X/|X|$, so it solves the equation. Smooth spatial input continuous in time in a sufficiently high norm, for example $C^6$, gives continuity into spatial $C^2$ by the frame integration starting from continuously chosen orthonormal frames. No polar conditions on an independently integrated cap need be imposed.

## A sup norm inverse for the angular correction

Suppose $h$ admits a fixed-point-free isometric involution $\iota$, and
$$
  0<\kappa\lambda\le K_h\le\lambda,\qquad
  0<\kappa\le1,\qquad d=\kappa^{-1}-1<1/2 .
$$
Use even functions, meaning $f\circ\iota=f$. Write
$$
      C_0=\frac{3/2+2d}{1-2d},\qquad
      C=\frac{C_0}{\lambda-2 C_0|\lambda-1|}.
$$
If the last denominator is positive, $\Delta_h+2$ is invertible on even functions, with inverse of sup norm at most $C$.

Here is a proof with constants. First use $\bar h=\lambda h$ so its curvature lies in $[\kappa,1]$. Its injectivity radius is at least $\pi$. For completeness, the perpendicular Jacobi length $j$ with initial data $0,1$ has $(j'\sin s-j\cos s)'=(1-K)j\sin s\ge0$ before its first zero for $s<\pi$. Thus there are no conjugate points at length below $\pi$. If the minimum cut distance were $a<\pi$, a pair realizing it would have two distinct minimizing segments. Indeed each cut point is conjugate or has distinct minimizers by the local exponential inverse and passage to the limit along the extended segment. The minimum below $\pi$ is attained by compactness and the same local inverse, which precludes coalescence of the limiting segments. Both segments give smooth local branches for nearby pairs of endpoints. Their two length gradients in the product have equal norm and must be opposite, since otherwise one can shorten both at once and obtain two different geodesics of length below the injectivity radius. Thus they form a smooth closed geodesic. A parallel unit normal along it is periodic by orientability. Moving the two arcs by this field using the exponential map shortens **both** for small nonzero variation: endpoint accelerations vanish and each second length variation is $-\int K\,ds<0$. The two smooth geodesic branches are no longer than their respective varied arcs for small variations. For example subdivide each original arc into short convex pieces and vary the intermediate vertices. The broken-path energy has positive definite Hessian in these vertices by the fixed-endpoint index form $\int(|D_s V|^2-K |V^\perp|^2)ds>0$ for a nonzero field vanishing at the ends (interval length $<\pi$). Thus the continued branch locally minimizes energy, and the varied arcs may be parametrized with constant speed. This contradicts the definition of $a$.

Also $\operatorname{dist}(x,\iota x)\ge\pi$. A smaller distance would give at a point realizing the minimum a unique minimizing segment, carried to its reversal by the isometry, with a fixed midpoint. Consequently the open hemispherical balls of radius $\pi/2$ about $x$ and $\iota x$ are disjoint and have polar coordinates up to their boundaries.

On each such ball in $\bar h$ use
$$
           w(s)=\tfrac12\cos s\log\cot(s/2),\qquad
                    s=\operatorname{dist}(\,\cdot\,,x)
$$
with the relevant center, extending by zero. It is nonnegative and decreasing, and both value and derivative vanish at $\pi/2$. Away from the center $w''+\cot s\, w'+2w=1$. The preceding Jacobi comparison gives $j\ge\sin s$ and $j'/j\ge\cot s$. In distributions,
$$
     (\Delta_{\bar h}+2)w={\bf1}_{\rm ball}-E-\pi\delta_x,\qquad
           E=(j'/j-\cot s)(-w')\ge0
$$
inside, with $E=0$ outside. The atomic mass follows from the logarithm. Write $A_i$ for that ball's area. Integration gives
$$
   \pi/2\le\int w\le (A_i-\pi)/2,\qquad
               \int E\le A_i-2\pi .
$$
The lower bound is comparison with the round hemisphere, where the identity holds with $E=0$.

Choose the sign of an even $f$ and the first center so that $f(x)=f(\iota x)=\|f\|_\infty$. Let $A$ be the total area, at most $4\pi(1+d)$ by Gauss–Bonnet. Put $L=\Delta_{\bar h}+2$. Pair the two identities with $f$ and sum. Using $\int f=\int Lf/2$, the complement of the two balls and both $E$ terms together cost at most $(A-4\pi)\|f\|_\infty$. Hence
$$
 2\pi\|f\|_\infty
 \le (A-\pi)\|Lf\|_\infty+(A-4\pi)\|f\|_\infty .
$$
This gives $C_0$. Since $\lambda L=\Delta_h+2+2(\lambda-1)$, absorption gives $C$. The real self-adjoint elliptic operator restricts to the even sector by averaging. The kernel bound gives existence there by the Fredholm alternative on the compact sphere. Smooth approximation extends its inverse to continuous data with the same bound, also agreeing with the weak elliptic solution.

## Returning a physical embedding at finite error

Use a common involution for every time, for instance the product of the three material mirrors, with $g,u$ even. Suppose the preceding curvature and denominator bounds hold uniformly. Put $T=(\Delta_h+2)^{-1}$ on even functions, and $a>0$. The tests
$$
  \|T(K_h-1)\|_\infty+C(e^{2a}-1-2a)\le a,\qquad
                       2C(e^{2a}-1)<1                           \tag{2}
$$
give an actual material embedding for which the relative Gram error against $g$ **equals** $\|e^{2v}-1\|_\infty\le e^{2a}-1$, where $v$ is computed by the contracting iteration
$$
                v=T(K_h-1)-T(e^{2v}-1-2v).
$$
In particular one may use $\|K_h-1\|_\infty\le 3\cdot10^{-7}$, $\lambda=1+3\cdot10^{-7}$, $\kappa=(1-3\cdot10^{-7})/\lambda$, $C<1.501$ and $a=4.6\cdot10^{-7}$ to obtain error $<10^{-6}$. The full test (2) allows high frequency components that the sup bound on curvature alone would lose.

Indeed the tests give a contraction of the closed sup ball about zero, using the maximum absolute derivative of the scalar nonlinearity on $[-a,a]$. Elliptic regularity gives smoothness of the fixed point. More explicitly the right side of the elliptic equation is bounded, hence $v$ is in $W^{2,q}$ for every finite $q$, and the usual local elliptic estimates then bootstrap the regularity. Under continuous $C^6$ time data in space, compactness of these estimates and uniqueness give continuity through spatial $C^3$. The metric $\tilde h=e^{2v}h$ has curvature one by $\Delta_h v=K_h-e^{2v}$. Develop it as above to get $n$, with a continuous frame choice, and put $X=r n$. The exact returned Gram is
$$
               \tilde g=dr^2+e^{2v}(g-dr^2).
$$
In a tangent direction annihilating $dr$ the full relative factor $e^{2v}$ is attained, and no direction has a larger absolute relative error. Thus the entire result controls the positions on the original material coordinates. For the same $g$ and sequence of inputs one may take $a\to0$ when (2) permits. This observation alone does not produce such a refinement.

## Tube and both displacements on these positions

Use
$$
   \tilde p=\sqrt{2u-|du|^2_{\tilde g}},\qquad
     \tilde b=(\tilde g-\nabla^2_{\tilde g}u)/\tilde p .
$$
The positive square root is the outward support, as follows by resolving $X$ in the orthonormal tangent frame and its normal. This formula for the actual second form follows in Euclidean space as for the cone. For any $R>0$ it suffices to test
$$
        \tilde p\ge R,\qquad -\tilde g/R\le\tilde b\le\tilde g/R.
$$
In fact every $X+sN$, $|s|<R$, has regular differential of the original orientation and positive support $\tilde p+s$. Its radial map is a covering of the sphere, hence a diffeomorphism. Along any fixed ray the offset radius has derivative the reciprocal of the normal's dot product with that ray, by normal projection of its derivative. Thus it increases strictly. This excludes all two-foot collisions and proves the required reach. Only first derivatives of $v$ occur in these further tests.

The initial diameter for even input equals $2\max r_0$: in the developed sphere the involution is orthogonal and has no fixed point, so it is the antipodal map. At a common label $z$, the two chords between $z$ and $\iota z$ give marked displacement at least $|r_t(z)-r_0(z)|$ for either rigid sign. Unmarked separation follows, for example, from a change in
$$
            V_t=\tfrac13\int_M r_t^3 e^{2v_t}\,dA_{h_t}.
$$
This is the exact bounded volume by integration over directions. A nonzero change excludes congruence, and compactness after bounding translations gives strict separation. One can also compare the maxima of $r_t$ and $r_0$ using the diameter formula.

These sufficient conditions are all on scalar fields with a fixed material metric. The direction maps come from the scalar correction. Solving for the radius fields and common metric with the stated geometry and small defect on the entire time interval is the outstanding task.
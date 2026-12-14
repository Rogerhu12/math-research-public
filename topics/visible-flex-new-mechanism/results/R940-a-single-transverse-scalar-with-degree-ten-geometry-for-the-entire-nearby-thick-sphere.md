# A single transverse scalar with degree-ten geometry for the entire nearby thick sphere

## A chart that covers a whole neighborhood

**Proved.** Use the [forty-span family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time) $X_t$ with outward normal $N_t$. Fix
$$
              L=\operatorname{diag}(1,1,\lambda),\qquad
              \lambda=.0491648,\qquad d=.18.
$$
For every time the map
$$
        \Phi_t(p,s)=(I+sL)X_t(p),\qquad -d<s<d,                         \tag{1}
$$
is a spatial $C^2$ diffeomorphism onto an open region containing **all** points of distance less than $.002076$ from the corresponding image. The chart is by straight segments, even though its choice of direction uses the earlier anisotropic linear flow.

At this time take a connected closed $C^2$ immersion $Y$, with normal $M$, satisfying both
$$
       \operatorname{dist}(Y(p),X_t)<.002076,\qquad
                    M\cdot L(Y-bM)\ge0,\qquad b\ge.29865.                \tag{2}
$$
Only the indicated one-sided distance is needed. Then in (1) it is exactly the graph of a unique scalar $u$ with $|u|<d$, up to a unique material relabeling. Both are $C^2$. For a family continuous in spatial $C^2$ the scalar and the diffeomorphism may be taken continuous in the same topology. In particular all such candidates can be sought with **one** unknown physical function and two material coordinates. The local focal test and the global support test are polynomial of degree at most ten in the two-jet of $u$. They require no derivatives of the old second form. Unlike a graph in the true unit normal, a $C^2$ scalar here gives a $C^2$ placement directly.

### Uniform bounds at the base

Suppress the time subscript. For the original uncorrected reference $X_*$ with normal $N_*$, the [verified support inequality](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality) is
$$
 N_*\cdot L(X_*-.30N_*)>
  .0054+.054\,|L(X_*-.60N_*)|+.30(.054)^2 .
$$
By the [forty-span displacement bound](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), each current point matches a nearest original point within $.00014$. The normals differ by less than $.0434$ by the [signed-distance estimate](./R940-normal-height-and-material-diffeomorphism-tests-on-the-actual-thick-forty-span-motion.md#verification-of-the-full-physical-tube-and-both-displacements). Expanding the support inequality at this matched pair yields
$$
\begin{aligned}
 N\cdot L X
   &>.30\lambda+.0054-.00014+.30\big((.054)^2-(.0434)^2\big)\\
   &>.0203.                                                         \tag{3}
\end{aligned}
$$
The discarded coefficient $.054-.0434$ of the old nonnegative norm is positive.

We also use $|X|<1.574$. The [radius calculation](../notes/R940-square-densities-and-the-shear-of-the-physical-octants.md#world-strip-and-amplitude-bounds-before-material-registration) uses the entire interval of diagonal physical factors, which includes the identity. More explicitly, the [program](../scripts/r940_the_area_derivative_of_a_world_field_which_preserves_every_arc_and_flattens_at_the_curvature_strip.py) at c4eb2b7802a1f4b5b9e005ea99ccc973206432cd, [run 49268922209](https://github.com/Rogerhu12/math-research-public/actions/runs/49268922209), job 151581810015, multiplies by the physical length unit and the interval $\exp([-.0000332,.0000332])$. For each of 240 angular panels, 102 radial spans and 71 time links it bounds the three world components on four radial subdivisions by spatial Bernstein hulls of all time controls. The angular remainder interval is included on each control. It bounds squared norm by the sum of their individual square bounds, then takes the maximal upper endpoint. The square root is below 1.573523. Reflection and exchange cover the remaining positions. This uses only the maximum of the upper bounds in that run, independently of its inconclusive integral test.

### Speed of the leaves and coverage

For $A_s=I+sL$ the outward normal on $A_s X$ is $N_s=A_s^{-1} N/|A_s^{-1}N|$. The normal speed in (1) is
$$
 N_s\cdot L X=\frac{N\cdot L X+
       \lambda(1-\lambda)s N_3 X_3/(1+\lambda s)}
                {(1+s)|A_s^{-1}N|}.
$$
The denominator is at most $1+d$ for $|s|\le d$, since the smaller eigenvalue of $A_s$ is $1+s$ for $s\le0$ and $1+\lambda s$ otherwise. Also $\lambda(1-\lambda)1.574/(1-d\lambda)<.0743$. Therefore the normal speed is bounded below by
$$
               m(|s|)=\frac{.0203-.0743|s|}{1.18}>0 .                  \tag{4}
$$
In particular the map is locally invertible. The compact embedded leaves are strictly nested. For example at any parameter a sufficiently short forward step moves every point outside the current leaf by the positive normal speed. The next leaf is a normal graph there by local inversion of the nearest projection, compactness and its degree one. The positive heights give strict inclusion of the bounded regions. This comparison holds for any two parameters in a neighborhood by the same argument with uniform local estimates, and hence for every ordered pair by finite subdivision. Thus (1) is injective even including the two end leaves.

The boundary of the open image consists of the two end leaves by compactness and local inversion. In these coordinates the gradient of $s$ has norm $1/(N_s\cdot LX)$, as it annihilates the leaf tangents and maps $LX$ to one. Along every rectifiable path from the base to a first boundary point the length is at least
$$
           \int_0^d m(\sigma)\,d\sigma
             =\frac{.0203d-.0743d^2/2}{1.18}>.002076.
$$
One may first integrate to interior points and then take the limit. Applying this to segments gives the asserted tube coverage.

### Uniqueness over the entire physical surface

Write a candidate point as $Y=X+s L X$ using (1). The identity
$$
             M\cdot L Y=(1+s)M\cdot L X-s\lambda(1-\lambda)M_3 X_3
$$
and (2) give
$$
       M\cdot L X\ge\frac{.29865\lambda-.18\lambda(1-\lambda)1.574}{1.18}
                     >.00121.
$$
Thus the candidate is transverse to the fibers of (1). Projection onto the base is a local diffeomorphism, hence a covering of the connected sphere by compactness, and a diffeomorphism by simple connectivity. In particular no other sheets can occur. Local inversion of (1), then of this projected diffeomorphism, proves the spatial regularity and uniqueness. On a time interval the stated continuity follows by compactness, since in local charts the inverse first and second derivatives depend continuously on the original two-jets and inverse first derivatives. Each reflection symmetry of the input parametrizations is preserved by uniqueness.

## A direct test on graphs

To use the chart constructively, take $Z=(I+uL)X$, $|u|<d$, and an inverse material map $\phi$, so the sought placement is $F=Z\circ\phi^{-1}$. Work in oriented local coordinates whose order gives the old outward normal. Set
$$
\begin{aligned}
 Z_i&=(I+uL)X_i+u_i L X,\\
 Z_{ij}&=(I+uL)X_{ij}+u_i L X_j+u_j L X_i+u_{ij} L X,\\
 W&=Z_1\times Z_2,\qquad G_{ij}=Z_i\cdot Z_j,\qquad
 D=\det G=|W|^2,\qquad Q_{ij}=W\cdot Z_{ij},\\
 f&=W\cdot L Z,\qquad k=W\cdot L W.
\end{aligned}
$$
By (1) the graph is embedded, $D>0$ and the chosen orientation is outward, since it agrees at $u=0$ and persists under scaling $u$ to zero. Impose
$$
 \boxed{\displaystyle
       D^2G-b^2 Q\,\operatorname{adj}(G)\,Q\succeq0,\qquad
                    f>0,\qquad D f^2-b^2 k^2\ge0.}                    \tag{5}
$$
The first inequality is equivalent to both principal curvatures having magnitude at most $1/b$. Indeed the squared symmetric matrix
$$
                 \left(G^{-1/2} Q G^{-1/2}/\sqrt D\right)^2
$$
must be bounded above by $I/b^2$. Congruence and clearing denominators give the first part of (5). The other two inequalities are equivalent to $M\cdot L(Z-bM)\ge0$ with $M=W/\sqrt D$. The [transversality criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-transversality-criterion) gives $\operatorname{reach}(Z)\ge b$. The entries of the matrix and the two scalar polynomials in (5) have degree at most ten in $(u,du,d^2u)$, since $G,W$ have degree at most two, $Q,f$ at most three and $D,k$ at most four. No scalar determinant of the matrix in (5) is required for the degree assertion.

For a given comparison metric $g$ and relative threshold $\epsilon$ the full metric test is
$$
              (1-\epsilon)\phi^*g\preceq G\preceq(1+\epsilon)\phi^*g.     \tag{6}
$$
For fixed $\phi,g$ the physical side is quadratic in the value and first derivatives of the scalar. This formulation works in charts regular at the poles. In the angular material chart the derivatives must use their true coordinate units.

Assume now that $u_t,\phi_t$ are continuous in spatial $C^2$, each $\phi_t$ is a diffeomorphism, and the scalars and maps preserve the three reflections, with the maps fixing the six marked axial points. In addition to (5) at $b=.298686$, require at the two endpoints
$$
                         |u_t|\,|LX_t|\le .000160.
$$
The images then have $D_0<2.98678$ and every reach is at least $.298686>.100002 D_0$. The marked gain exceeds $.896484760639-2(.000160)>.30004(2.98678)$. As in the [normal graph endpoint argument](./R940-normal-height-and-material-diffeomorphism-tests-on-the-actual-thick-forty-span-motion.md#verification-of-the-full-physical-tube-and-both-displacements), choose an attained marked radius outside the initial critical values to obtain $\delta_{\rm mat}>.30004D_0$ and $\delta_{\rm E}>0$ simultaneously. The argument uses Sard's theorem for a $C^2$ real function on the initial two-dimensional material sphere. These implications are independent of any fitting accuracy. Supplying (6) for one metric at one ppm and producing fixed-data refinement remain separate requirements.

## Linearized physical direction

For optimization one can equally take the derivative at $u=0$ of this polynomial chart or use normal and tangential velocities. Write $L X=\chi N+dX V$, so $\chi=N\cdot L X>.0203$. Then the first variation at $u=0$ along a scalar $w$ is
$$
      \dot G=\mathcal L_{wV}(X^*e)-2w\chi B,\qquad B=N\cdot d^2 X.
$$
Thus every infinitesimal normal amplitude can be obtained after compensating the prescribed tangential velocity by a material change. This is an equality of first variations. The exact equations (5) and (6) retain the quadratic and higher terms including the tangential change. In particular setting the material motion to zero would restrict the physical fit in fixed labels.

# R935. Independent spatial corrections on both sides of the common waist

The six-fifths material fixes the metric on two annuli, the open waist, and two stationary marked caps. Let $J(x,y,z)=(x,y,-z)$. Write the upper spatial annulus as $X_+$ and the lower one as $JX_-$. The two functions $X_+$ and $X_-$ can differ. Each starts from the same previously measured half and receives its own Cartesian displacement and its own final cap yaw and axial shift. Both use the original material coordinates and compare against the same fixed metric. In particular the angular derivative of the lower physical surface is $J(X_-)_p$. Reflection preserves its Gram tensor, so one must evaluate the tensor of $X_-$ separately whenever its controls change.

The common open waist is the original straight cylinder on the same measured planar section with the same angular registration. Its boundary position and both tangential and mixed derivatives agree in the signed axial coordinate. At the join to each spatial annulus the Cartesian additions have zero value and first and second derivatives, and each cap pose ramp vanishes on an open interval. The original common cylinder consequently retains its full two-sided $C^2$ continuation. At the other end the Cartesian field again has zero two-jet and the pose equals a constant rigid motion on an open interval. Applying that motion to the corresponding *entire* cap preserves the six traces, including the mixed one. The motion during the family rotates by $-\beta$ after shifting the material angle by $\beta$. The axially directed displacement and yaw commute with this rotation. Each cap and its marked grip therefore hold their true physical positions throughout the family. The two cap positions across *candidates* are independent. Their grip diameter has the lower bound furnished by the distance between one actual point on each cap at those two positions.

## Compact fixed-height corrections

Choose a material rectangle with angular width strictly less than a period and strictly inside one annulus. Use a constant unit spatial axis $u$, plane coordinates $P$, and height $h=u\cdot X$. If $k=g-dh^2>0$, a displacement in $u^\perp$ leaves $h$ and $k$ fixed everywhere on the rectangle. A plane displacement that vanishes on the boundary leaves the signed projected area unchanged by Green's theorem. Neither the signed area nor a pointwise planar polar projection ensures an isometry. On an oriented orthonormal frame of $k$, however, the real derivative matrix $B$ satisfies exactly
$$
 |B|_F^2-2\det B=(B_{11}-B_{22})^2+(B_{12}+B_{21})^2 .
$$
The two right-hand residuals are affine in the two components of a planar displacement. We fit them together with a scaled distance to the local oriented rotation and second-derivative regularization. The nonnegative Dirichlet defect and the two signed area estimates in the scientific output are finite quadrature observations. This proposal uses the planar identity proved in the existing fixed-height result.

For normalized chart coordinates $v,w\in(-1,1)$, the scalar spatial basis is $(1-v^2)^3(1-w^2)^3 v^i w^j$, extended by zero outside the chart. On every chart edge its full two-jet vanishes. Choosing the principal angular lift within a support of half-width less than $\pi$ gives a periodic $C^2$ field. Patches on different regions can use different physical axes. Adding overlapping patch fields generally changes each individual patch's original height. We recompute the complete tensor of the resulting spatial function after the sum and after the finite cap motion. All Cartesian and cap parameters for the two halves enter one proposed step.

## Whole-shell measurement

The retained closed mesh contains the upper annulus and its cap, one shared waist row, the independently changed reflected lower annulus, and its own stationary cap. The diameter comes from the complete phase-zero physical vertex set. Curvatures, ordered signed ball distances, the two sets of inward centers and the macroscopic image comparison use this assembled mesh, including pairs connecting the different halves. The continuous-yaw minimization compares each selected moving point with both stationary caps in each order and sign. Its angular optimization concerns the sampled material points. Spatial coverage, exact metric agreement and the required continuous reach still require proof. Every retained finite trial uses two construction grids and each accepted body has a separate independent observation when the public budget permits.

## Boundary vector area that an interior repair must retain

Let $\Omega$ be an oriented material disk with piecewise smooth boundary, $X$ a $C^2$ embedding there, $h=X^*e$ and $n$ its unit normal in the chosen orientation. Assume $(1-\eta)g\preceq h\preceq(1+\eta)g$ with $0\leq\eta<1$ and that both principal curvatures have absolute value at most $1/\tau$. A reach lower bound $\tau$ for the entire embedded surface implies this curvature bound. The following condition uses only the boundary positions in its observable. It does not require the interior positions of a proposed repair.

Stokes' theorem applied in the three coordinate directions gives
$$
 a=\frac12\oint_{\partial\Omega}X\times dX=\int_\Omega n\,dA_h .
$$
If $b(x,z)$ bounds the length in $g$ of a material path between $x$ and $z$ on the curvature-controlled surface, the normal along it turns by at most $\sqrt{1+\eta}\,b(x,z)/\tau$. Its endpoint angle is also at most $\pi$. Set $c=\cos\min\{\pi,\sqrt{1+\eta}\,b/\tau\}$ and $c_+=\max(c,0)$, $c_-=\min(c,0)$. Taking the square of the vector integral and bounding the two area factors yields
$$
 |a|^2\geq\iint_{\Omega^2}\!\big[(1-\eta)^2c_+ +(1+\eta)^2c_-\big]\,dA_g(x)\,dA_g(z).
$$
The upper bound $|a|\leq (1+\eta)A_g$ holds as well. Neither bound assumes injectivity of the Gauss map.

For a single material rectangle $I\times J$, suppose $g=ds^2+D(s)^2dp^2$. Take a connected angular lift of width $|J|<2\pi$, put $D_* = \sup_I D$ and $A_g=|J|\int_I D(s)\,ds$. The straight segment in these material coordinates has length at most the distance in the Euclidean coordinates $w=(s,D_*p)$. For independent samples $x,z$ with distribution $dA_h/A_h$,
$$
 1-|a/A_h|^2
 =\tfrac12\mathbb E|n(x)-n(z)|^2
 \leq\frac{1+\eta}{\tau^2}\operatorname{Var}_h(w).
$$
Here the variance of the vector $w$ means $\mathbb E|w-\mathbb E w|^2$. Using the $g$-area mean as a trial center gives $\operatorname{Var}_h(w)\leq (1+\eta)\operatorname{Var}_g(w)/(1-\eta)$. Under $dA_g/A_g$, the angular variable is uniform and independent of $s$. Consequently
$$
 |a|\ \geq\ (1-\eta)A_g\sqrt{\max\left(0,1-\frac{(1+\eta)^2}{(1-\eta)\tau^2}
 \left[\frac{\int_I s^2D\,ds}{\int_I D\,ds}
   -\left(\frac{\int_I sD\,ds}{\int_I D\,ds}\right)^2+
   \frac{D_*^2|J|^2}{12}\right]\right)} .
$$
On the actual six-fifths central material $D(s)=D_0+(D_1-D_0)S_5(s/(6/5))$ the three integrals are polynomial primitives. The formula applies separately to either material half and to every phase at the same material coordinates. A smaller proved radius may replace $\tau$ in the necessary lower bound.

To use only registered point positions, partition the oriented boundary at $X_0,\ldots,X_{N-1}$, with cyclic indexing. Put $a_P=\tfrac12\sum X_i\times X_{i+1}$ and let $\ell_i$ be the $g$-length of the intervening boundary arc. On a physical arc of length $l$, parametrized by unit tangent $T$, its difference from the chord contribution is
$$
 \tfrac12\int_0^l\int_0^s T(t)\times T(s)\,dt\,ds .
$$
Its norm is at most $l^2/4$. Thus $|a-a_P|\leq (1+\eta)\sum\ell_i^2/4$. This estimate remains valid for a small relative tensor error without any derivative bound on that error. For **exact** $h=g$ the meridians have zero geodesic curvature and each constant-$s$ arc has geodesic curvature of magnitude $|D_s|/D$. Since the surface normal curvature is bounded by $1/\tau$, one may bound each arc's spatial curvature by $k_i=1/\tau$ on a meridian and $k_i=\sqrt{\tau^{-2}+(D_s/D)^2}$ on a parallel. The integrand has norm at most $k_i(s-t)$, improving the error to $\sum k_i\ell_i^3/12$. For exact data take the smaller valid bound per arc.

If the lower area bound exceeds $|a_P|$ plus the polygon error or if $|a_P|$ exceeds $(1+\eta)A_g$ plus the error, any admissible repair must move at least one registered boundary position. Under a finite Cartesian update $X_i+Y_i$,
$$
 a_P(X+Y)=a_P(X)+\tfrac12\sum_iY_i\times(X_{i+1}-X_{i-1})+\tfrac12\sum_iY_i\times Y_{i+1}.
$$
The last term vanishes for a common line of displacements $Y_i=f_i u$. For general two- or three-dimensional steps it must be retained. A single fixed unit direction $n_0$ gives a sufficient linear lower condition $n_0\cdot a_P$ in the common-line case. Every realized body still needs its original metric, curvature, ordered normal-ball and whole-image tests.

The same vertices give a displacement scale for this particular repair. Let $L_P$ be the initial polygon perimeter, $L_g=\sum\ell_i$, and let $\Delta\geq0$ be the amount by which its measured norm lies outside the permitted polygon-area interval. For a second polygon $Y$ with matching material labels, set $Z_i=Y_i-X_i$. Polarizing the last identity gives
$$
 a_P(Y)-a_P(X)=\tfrac14\sum Z_i\times\big[(X+Y)_{i+1}-(X+Y)_{i-1}\big].
$$
Hence $|a_P(Y)-a_P(X)|\leq\frac12\max_i|Z_i|(L_P+L_P(Y))$. Every admissible $Y$ has $L_P(Y)\leq\sqrt{1+\eta}L_g$. It must move at least one of these material points by $2\Delta/(L_P+\sqrt{1+\eta}L_g)$. For this comparison the permitted interval must use a radius lower bound also valid for $Y$. A radius computed only from the initial trial body does not give such a common displacement estimate.

When the initial body is far from the material tolerance, its diameter need not remain fixed under repair. One can still use its measured diameter chord $d_0$: include the two endpoints of that chord among the tracked material points. If all tracked points move by at most $b$, the new diameter is at least $d_0-2b$. In the preceding lower-area inequality one may then use $\tau_b=\max\{\tau_*,(d_0-2b)/10\}$, where $\tau_*$ is any common radius lower bound for an admissible body. Its predicted minimum vector area decreases with $b$, whereas the maximum allowable change of the initial polygon area increases linearly in $b$. Any $b$ at which the lower inequality still fails gives a strict lower bound for the largest displacement of at least one of the tracked points. This comparison allows both the original diameter chord and every boundary point to move.

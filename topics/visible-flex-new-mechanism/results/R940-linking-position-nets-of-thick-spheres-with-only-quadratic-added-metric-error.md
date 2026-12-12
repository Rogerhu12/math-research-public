# Linking position nets of thick spheres with only quadratic added metric error

**Proved.** Fix a compact connected closed smooth material surface, a positive $C^{1,1}$ metric $g$, and $R>0$. There are constants $C,E_0>0$ depending only on these data and the fixed smoothing charts, with the following property. Suppose $0<E<E_0$ and a finite sequence of $C^2$ embedded positions $X_i$ satisfies
$$
      \operatorname{reach}X_i\ge R,\qquad
      (1-E)g\le X_i^*e\le(1+E)g,\qquad
                     \|X_{i+1}-X_i\|_\infty\le E^2.              \tag{1}
$$
The scale of lengths is fixed. The last bound can also be $C_0 E^2$ with constants depending on $C_0$. No closeness of derivatives between neighbors is assumed. There is a genuine motion continuous in spatial $C^2$, with induced forms $G_t$, satisfying
$$
 \begin{split}
   \|G_t-g\|_{g,\rm op}&\le E+C E^2,\\
   \operatorname{reach}F_t&\ge R-CE,\qquad
   \|dF_t\|_\infty+\|D^2F_t\|_\infty\le C .
 \end{split}                                                     \tag{2}
$$
At the knots the positions change by at most $CE^2$ in uniform norm. In fact the whole interval between neighbors stays within $CE^2$ of either input. A prescribed $C^{2,1}$ position in the sequence can be retained exactly. Finite symmetries can be retained using equivariant charts, with the prescribed position invariant under the corresponding action on maps if that option is used.

This has a different use from the [two-sided heat flow](./R940-a-two-sided-parabolic-relabeling-of-thick-spheres-with-error-loss-linear-in-heat-time.md). The latter keeps each physical image. Here the images change slightly but the error increment is quadratic, the spatial second derivatives are uniformly bounded as $E\to0$, and only **position** proximity is required for actual time interpolation. All constants below are uniform in the sequence length and the input material second derivatives.

## Local affine estimates before smoothing

Use fixed relatively compact coordinate patches, enlarging them a fixed amount for taking local averages. Near each point normalize $g$ at the point by a bounded linear coordinate change. On coordinate balls of radius $c h$ for fixed $c$ and small $h$, the metric differs from the identity by $O(h)$. In this paragraph $X$ is any one input map. The unit normals over such a ball differ from the central one by $O(h)$ by the shape-operator bound $1/R$ and the first-derivative bound. Let $P$ be orthogonal projection to the central tangent plane with an oriented orthonormal identification with $\mathbb R^2$. Then $D(PX)$ differs from $SO(2)$ by at most $C(E+h)$ everywhere. Indeed projection loses only $O(h^2)$ in squared lengths of tangent vectors, and the determinant sign is constant.

On a smaller ball there is a constant isometric linear inclusion $A:\mathbb R^2\to\mathbb R^3$ into the central plane such that
$$
         \left(\fint |DX-A|^2\right)^{1/2}\le C(E+h).              \tag{3}
$$
This is the planar geometric rigidity estimate with the $O(h)$ normal derivative restored. Compare G. Friesecke, R. D. James and S. Müller, [A theorem on geometric rigidity and the derivation of nonlinear plate theory from three-dimensional elasticity](https://doi.org/10.1002/cpa.10048) (2002), Theorem 3.1. We give the local proof used here. After rescaling to a unit disk write the projected map as a complex function $f$. Put $a=f_z,b=f_{\bar z}$. Then $||a|-1|+|b|\le C(E+h)$ and $\partial_{\bar z}a=\partial_z b$. Extend $b$ by zero and apply on the plane the Fourier multiplier of $\partial_z/\partial_{\bar z}$, with arbitrary bounded value at frequency zero. Its modulus is one almost everywhere, so the result $v$ has $L^2$ norm at most $C(E+h)$. Now $q=a-v$ is holomorphic in the disk by the distributional Cauchy–Riemann equation (equivalently use interior smoothing and the mean value formula). Its $L^2$ norm is bounded and $\||q|-1\|_2\le C(E+h)$. Interior derivative bounds give a uniform Lipschitz constant on the disk of radius $7/8$. Consequently $1/2<|q|<2$ on the disk of radius $3/4$ for small $E+h$, since a violation would force a fixed positive $L^2$ discrepancy on a small ball. There choose a holomorphic logarithm. Its real part has $L^2$ norm $O(E+h)$. Interior harmonic estimates and Cauchy–Riemann give $|\nabla\log q|=O(E+h)$ on the half disk, and its real part there is $O(E+h)$. Thus $q$ differs from one constant unit complex number by $O(E+h)$ there. This proves (3) on the half disk. Balls in this proof can start sufficiently large, with fixed factors, to cover all chart averages at the given center.

We also need a uniform value estimate, since (3) alone is a borderline Sobolev estimate. On a smaller ball the map is within $Ch(E+h)$ in uniform norm of **some** affine map. Indeed distances between projected points differ from their coordinate distances by a factor $1+O(E+h)$. For the upper bound integrate on the coordinate segment. For the lower bound let the physical chord length be $\ell=O(h)$. Projection of its segment to the surface gives length at most $\ell/(1-\ell/(2R))$, by the two-point normal inequality. The projected path stays inside a larger coordinate ball of radius $O(h)$ by the lower induced metric bound. Hence the physical chord is at least $(1-C(E+h))$ times coordinate distance. Its component perpendicular to the central plane is at most $Ch$ times coordinate distance by integrating the bound on normal components of the first derivatives. This proves the projected distance assertion. Take the center and the two coordinate points displaced by $h$ along the two axes in the enlarged ball. Their projected differences divided by $h$ have Gram $I+O(E+h)$. Subtracting squared distances to these three anchors recovers the coordinates of each projected point up to $O(h(E+h))$ relative to the affine map through the three anchors. The normal coordinate varies by $O(h^2)$. This proves the stated uniform estimate.

## One operator on positions

Take a smooth finite partition $\chi_j$ of unity and on each chart a fixed even nonnegative smooth kernel $\rho_h$ of mass one supported in a ball of radius $h$. Let $Z_j$ be the coordinate average of $X$ with that kernel, and put
$$
                       S_h X=\sum_j\chi_j Z_j .
$$
Translations commute with this operation. The uniform affine estimate gives $|Z_j-X|\le C h(E+h)$ since the kernel fixes affine functions. In any one chart at a point, all averaging operations can be compared to the same matrix in (3), with the fixed linear transformations between coordinate frames included. On the averaging balls chart differentials differ from their values at the center by $O(h)$, the Jacobians stay bounded above and below and the kernels are bounded by $C h^{-2}$. Thus, after this linear identification, **all** the input derivative matrices in the averages have a common mean square deviation at most $C(E+h)^2$ from a single matrix. The same bound holds with kernels of size $C h^{-2}$ on those balls, without requiring strict positivity of a kernel.

Write $L=\sum_j\chi_j DZ_j$ at the point, with the coordinate frame of each derivative evaluated at the center. The deviation of $(DS_hX)^t DS_hX$ from $L^t L$ is $O(h(E+h))$ because $\sum D\chi_j=0$. The Gram of the weighted mean $L$ equals the weighted mean of the Grams minus the matrix variance, positive semidefinite of norm at most $C(E+h)^2$. The means of the corresponding reference tensors in each chart differ from the reference at the center by $O(h^2)$ by evenness and $C^{1,1}$ regularity. Applying (1) before averaging gives
$$
       \|(S_h X)^*e-g\|_{g,\rm op}\le E+C(E+h)^2.                  \tag{4}
$$
For a second derivative of $Z_j$ put one derivative on the kernel and subtract the constant matrix in (3). This gives $\|D^2 S_h X\|\le C(1+E/h)$, including the ordinary bounded partition and chart terms. From now on set $h=E$.

## Curvature and all pairs

The normal $n_*$ of $S_h X$ at the center can be chosen within $Ch$ of the original $n_0$: the original derivatives used in the averages have components along $n_0$ of size $O(h)$ and the new Gram is uniformly positive. We claim that for each unit material direction $\xi$ in the metric $g$,
$$
         |n_*\cdot D^2 S_h X[\xi,\xi]|\le 1/R+C E .              \tag{5}
$$
For the chart averages first use the moving input normal $n(y)$ on each second derivative in its own chart. Each contraction is bounded by the corresponding input first form on the fixed coordinate vector divided by $R$, at most $(1+C(E+h))/R$. Replacing $n(y)$ by $n_*$ has small cost despite the lack of any tangential second derivative bound. Integrate the term
$$
         \int\rho_h(y)(n_*-n(y))\cdot\partial_{\xi\xi} X(y)\,dy
$$
by parts once, subtracting a constant vector from $\partial_\xi X$ before the differentiation. The resulting weights have size $O(h^{-2})$ since $|n_*-n(y)|\le Ch$, $|\nabla n|\le C$ and $|\nabla\rho_h|\le Ch^{-3}$. By (3) the contribution is $O(E+h)$. Coordinate second derivative terms involve only the averaged first derivatives, with $O(h)$ normal component. The terms with first derivatives of $\chi_j$ have the same bound and the second derivatives of $\chi_j$ multiply differences $Z_j-X=O(h(E+h))$. This proves (5).

For close material labels join them by a shortest induced geodesic of the new immersion in the material domain. Its length is at most a fixed constant times their material distance. A unit speed spatial curve of curvature at most $1/r$ and length $l\le\pi r/2$ satisfies
$$
 |p(l)-p(0)|^2\ge2r^2(1-\cos(l/r)),\qquad
 |n(0)\cdot(p(l)-p(0))|\le r(1-\cos(l/r)).
$$
Indeed integrate the tangent scalar products using their angle bound $|s-t|/r$, and integrate the normal component bound $\sin(s/r)$. These arguments apply to a $C^2$ immersion with $C^1$ induced metric by the geodesic first variation. In particular the chord is nonzero and the two-point normal inequality holds with $r=R-CE$ by (4) and (5), choosing the constant large. The near-label threshold can be fixed independently of $E$ and of the poses. For pairs above this threshold the original chords are bounded below uniformly by segment projection for chords shorter than $R$ and trivially for the others. The new chord changes by $O(E^2)$ and its initial normal by $O(E)$. This gives the two-point inequality for a possibly larger constant in $R-CE$ on these pairs also. Hence the new maps are embeddings with the stated reach.

## True interpolation and a fixed middle

Between consecutive smoothed positions take the physical chord. By differentiating the kernel the difference of the first derivatives of the two smoothed maps is at most $C E^2/h=CE$. The chord Gram is the convex mean of the endpoint Grams minus the product of the two weights times the Gram of this derivative difference. This proves (2) for the tensor. Second derivatives are uniformly bounded, and the chord normals are $O(E)$ from either endpoint normal. Hence (5) is retained by taking convex means and adding $O(E)$. The same near and far pair proof applies to the entire interpolation. The construction uses no common time derivative estimate.

If a fixed $C^{2,1}$ position $X_*$ is to be retained, add $X_*-S_h X_*$ at every knot after smoothing. Its value and first derivative are $O(h^2)$ by evenness, and second derivative $O(h)$ by Lipschitz continuity. Thus all estimates hold unchanged with enlarged constants and that knot is now exact. For symmetries include every group translate of the charts and divide the partition weights by the group order, using the transported chart coordinates. This again averages a fixed finite number of the local operators already estimated. The center correction respects the same symmetries when $X_*$ is invariant under the combined material and rigid actions.

In particular this applies to prospective finer fixed-input chains on the [actual sixteen-gap middle sphere](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md). Its center is $C^{2,1}$: there are finitely many spline pieces with matching second derivatives, and at a pole the remainder after the quadratic Cartesian jet is a sum of radial powers of order at least three with piecewise smooth angular factors, with bounded third Cartesian derivatives on the open pieces. The matched second derivatives extend Lipschitz across the rays and the pole by integrating on segments. Thus its metric is $C^{1,1}$. The diameter and the two displacement tests lose at most $O(E^2)$ by the position estimates. Strict uniform geometric margins suffice for sufficiently small $E$. This result needs chains on that same metric with controlled errors and sufficiently fine **actual positions**. It neither produces the chains nor assigns an effective one-ppm threshold to today's parameters.
# R2070. Exact angular projection across the poles and an isometric thick moving waist

**Conditional theorem.** In addition to the chart regularity and the vertical mirror from [R2046](R2046-the-normal-tube-and-two-displacements-of-a-single-rational-sphere.md), assume the horizontal half-turn of [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) is an exact spatial symmetry at every latitude, with angular shift $\pi$. Assume the same numerical bounds on this input as in R2046 and [R2050](R2050-an-all-time-relative-operator-bound-on-the-thick-large-motion-sphere.md), specifically order at most 14, initial radius below 1.657, marked radii above 1.3671 and below .7022, final radius above 1.8027 at shoulder knot 98, the support, reach and curvature bounds used below, and relative operator error at most .000260. The construction yields a strongly spatially $C^2$ movie $X_t$ on the same closed material domain. The following properties hold simultaneously.

* $X_0=P_0$. At every latitude the angular coefficient equals the original **initial** one. At both poles and on the waist the entire first form equals the initial form.
* $D_0<3.314$, the material displacement exceeds $.66428$, and the image displacement exceeds $.136$.
* The planar waist has reach at least $.33185$ throughout and retains its original tangent directions. It can separately be continued to an exactly isometric belt of total width $.14$ with the same reach.

**Scope correction.** R2046 by itself imposes central inversion combined with an angular shift when crossing the waist. That does not impose the extra spatial rotation used here. The earlier application of this theorem to that particular state is withdrawn. The R2046 tube and R2050 operator proofs used only the vertical mirror and the extension to the southern half. An actual input to this theorem must be checked separately.

The assertions on the full domain concern maps. Regularity away from the waist and poles, injectivity, full reach and the two other metric entries away from those sets require further work. The belt below has boundary. In particular this gives a nonlinear alternative to the two bounded-rank obstructions in [R2066](R2066-bounded-separation-rank-freezes-the-marked-planar-waist.md) without resolving the whole closure.

## Normalize the derivative, not the angular material coordinate

Use the northern shoulder $x$ and physical disk radius $r$ of R2046. Write $v_t=|P_{t,q}|$. Given a nonzero vector $A$ on each open latitude, set
$$
                 X_{t,q}=v_0 A/|A|.                              \tag{1}
$$
Take the unique periodic primitive with a specified angular mean. Start with $A=P_{t,q}$ and the mean of $P_t$. Only the two neighborhoods below need modifications. All fields on the right of (1) have horizontally antiperiodic components under $q\mapsto q+\pi$ and an odd vertical component under $q\mapsto-q$. Thus the primitive always exists. The mean has only a vertical component. On the common seam and the ordinary cell boundaries the matching radial two-jets match also after any number of angular differentiations. The two chain rules are preserved by (1) and by taking the primitive.

## First jet at the waist

At $x=0$, $P_t$ is horizontal and $P_{t,x}=H_t(q)e_z$. Use $h(x)$ equal to $x$ near zero and smoothly cut off strictly before shoulder knot 1. Change $A$ by adding
$$
      h(x)e_z\left(\frac{v_t(0,q)}{v_0(0,q)}H_0'(q)-H_t'(q)\right).
$$
Change the prescribed mean by adding $h(x)e_z$ times the mean of $H_0-H_t$. These choices can be made with common support for all times. Indeed the horizontal part of $P_{t,q}$ has positive minimum norm on the compact waist, hence stays nonzero in a uniform collar. Only vertical entries are changed there.

At zero the derivative $A_x$ is vertical. Differentiation of the scalar multiplier in (1) contributes zero since both the initial and moving angular vectors there are horizontal and both radial derivatives vertical. Hence $X_{t,xq}=H'_0 e_z$, and the mean fixes $X_{t,x}=H_0e_z$. This proves the full metric assertion there. Reflection through the waist plane gives the south. Horizontal first derivatives vanish in the transverse direction and vertical values and transverse second derivatives vanish at the waist, by the same parities as for $P_t$ and the odd local choice of $h$. Thus this is a $C^2$ gluing.

## The polar correction

In the Cartesian disk coordinates the derivative at the center has columns $a_te_x,b_te_y$ by the two mirrors and the horizontal half-turn. Both coefficients stay nonzero by immersion of $P_t$. Choose a smooth radial cutoff $\chi$ equal to one near zero and zero beyond half the disk radius. Replace $A$ there by
$$
  \operatorname{diag}\big(1+\chi(a_0/a_t-1),\
                 1+\chi(b_0/b_t-1),1\big)P_{t,q}.
$$
The factors are positive. The modified horizontal component is $r(-a_0\sin q,b_0\cos q)+O(r^3)$ near zero. The vertical component begins at order two. Thus $v_0/|A|=1+O(r^2)$ and the coefficient of $r$ in $|A|$ is bounded below. After angular integration the linear term is the prescribed initial one and the quadratic term is exactly the original moving vertical quadratic, including its mean. All remainders are $O(r^3)$ with the corresponding derivative bounds $O(r^{3-i})$ after $i\le2$ radial and up to two angular derivatives. Indeed the original central cell has finite powers and harmonics, and division after removing $r$ has a uniformly positive denominator. In Cartesian coordinates this proves the claimed joint $C^2$ extension with continuous time dependence. Without matching the linear part first, a direction-dependent factor at order zero could destroy differentiability.

All amendments vanish at time zero. Both the adjusted directions and the angular primitive therefore give the original initial sphere, with no relabeling.

## Macroscopic estimates

By the assumed operator estimate,
$$
            |v_t-v_0|<.000131v_0
$$
away from the poles. Let $\ell$ be the initial waist length. Its reach in the plane is at least $\rho=.33185$ by reflection. The planar tube area argument of R2066 with the initial radius bound gives
$$
             2\rho\ell\le\pi(1.657+\rho)^2,\qquad \ell<18.74.
$$
The substitution at the waist changes the derivative by less than $.000131v_0$ and the position by less than $.000131\ell/4<.00062$. Indeed opposite waist points are negatives and either half of the initial waist has length $\ell/2$. The two assumed marked radii give the material bound $.6649-.00062$ by the same two labels.

At shoulder knot 98 neither cutoff acts. Each scalar unit projection of the initial position is a trigonometric polynomial of order at most 14 and sup norm below 1.657. Hence $v_0\le14(1.657)$ by the trigonometric Bernstein inequality applied in the derivative direction. The mean-zero position correction has norm at most
$$
         \pi(.000131)14(1.657)<.00956
$$
by integrating to any angle along the shorter arc and averaging over the other angle. The northern point and its southern antipode therefore give half a final diameter greater than $1.8027-.00956$. Subtracting the initial radius bound proves the full image assertion over every Euclidean registration.

## The waist as an actual thick object

Its tangent direction has not changed. The waist curve is a geodesic of the original sphere by reflection, hence its original curvature is bounded by 3.013. After (1) its curvature is bounded by $3.013\sqrt{1.000260}<1/\rho$. Its original outward planar normal $N$ is the surface normal there. The assumed positive support margin as in R2046 is greater than .0214 after subtracting $\rho$, since the weight matrix acts identically on horizontal vectors and the R2034 test bounds the actual support surplus from below. Thus $N\cdot X_t>\rho$ at the waist.

For completeness all offsets $X_t+sN$ there, $|s|\le\rho$, have positive support and nonzero tangent with unchanged orientation. Their polar angle maps are covering maps of degree one by continuity from the original initial embedded waist. At fixed polar angle the radial distance increases with $s$, with derivative the reciprocal of the dot product of the outward normal and radial unit vector. Thus the entire signed strip is injective and the reach bound follows.

Extrude this corrected curve in the vertical direction over $[-.07,.07]$. Nearest points in the product are determined separately in each factor. This gives the same reach bound and exactly the metric $v_0(0,q)^2dq^2+dz^2$. The initial product diameter is below $\sqrt{3.314^2+.14^2}<3.317$, so both normalized hard bounds hold. Even the product images cannot all be congruent. A rigid congruence maps the two boundary components to the two boundary components, hence would make all the planar curves congruent. Their symmetry centers are unique. For a noncircular initial curve its orthogonal symmetry group about that center is finite, since an infinite closed subgroup would contain all rotations. Only finitely many placements of its mirror axes on the two prescribed axes are then possible. The circle case also has constant radius. The continuous marked radius on the horizontal axis cannot vary under these alternatives, contrary to the strict endpoint difference.

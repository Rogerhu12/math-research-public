# One material tensor for the 72-control sphere motion with a sharp two-pose test

## A bound independent of the chosen material tensor

**Proved by interval arithmetic.** On the motion defined below, every single comparison metric $h$ has maximum relative spectral error strictly greater than $85.55060026$ ppm. The obstruction already occurs on the original affine portions after moving both sides. It does not cover other physical displacements. In particular, a further reduction below this bound requires moving the trajectory or changing the time-dependent material labels.

### Physical motion

Start from [the 123-term motion](./R940-a-free-initial-vertex-and-123-compact-terms-lower-the-whole-sphere-motion-below-95-ppm.md), before adding any further compact terms. This retains the old two local vertex adjustments as well as all 123 terms. On the first 71 links add one displacement $B_i$ per integer time $i=0,\ldots,71$, interpolated affinely in link time even on the old cubic links. On the remaining 71 links apply the same time reversal, angular exchange and Cartesian exchange as before.

Use the [joint position reader](../scripts/r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history.py) at 54e0599e41e6e5a74a55d5a7a3b9b3f1e8ead085. The [search notes](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#true-physical-changes-driven-by-two-or-four-directional-terms) give the native generating procedure. The target-84 pressure-position.npz comes from [run 49236943228](https://github.com/Rogerhu12/math-research-public/actions/runs/49236943228), archive 16728855060 SHA-256 fd0270f778a904527098588b0ea71d66420500c68560fa6c2c092a1bec2cf128. File SHA-256 53865509d978460e1aa3157223578a5bf4e32c9ac74d54e4cf15fc600991e668. Use the $72\times1629$ coefficient array as exact binary rationals in physical length units. Its little-endian binary64 row-major SHA-256 is 5742edf96c467243e48ad22786568a65dfe4137ba98737eddf85e900aca0c049.

The first 1626 coefficients of each row use the cubic tensor product position basis at 20 equal angular intervals in the octant. Its radial knots are the old mesh entries numbered
$$
 0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102.
$$
The reflected control extensions in the pinned operators impose even horizontal and odd vertical parity at the waist, and the two coordinate mirror conditions on the sides. The last three radial control rows vanish, so the field is $O(\rho^3)$ in $\rho=1-v$ at the pole, with bounded angular derivatives through order two and the corresponding powers lost under radial differentiation. This gives a vanishing Cartesian two-jet at the pole.

The final three coefficients $(a,b,c)$ add only a vertical field. With $L$ the original meridian length parameter, form
$$
 a\,I(S)+(b+c\cos(2\phi))\,I\big(S L^2\rho^2/2\big),\qquad
 S=10u^3-15u^4+6u^5,\quad u=\max(0,\min(1,(v-.58)/.33)).
$$
Here $I$ is the quintic interpolant on every old mesh span with endpoint values, first derivatives and second derivatives prescribed by its argument. This specifies the exact transition used for the proofs. In a neighborhood of the pole this field is exactly a Cartesian quadratic plus a constant. At $i=71$ the horizontal arrays are each other's angular reversals, the vertical array is symmetric, and $c=0$, checked on the exact coefficient values. Thus the new family is continuous in spatial $C^2$ through all joins and both poles.

### Two exact prices in one direction

Take
$$
 v=.2665+.0238\cdot7/9,\qquad 480\phi/\pi=96.25,\qquad
 w=\frac{\cos\alpha}{L}\partial_v+\frac{\sin\alpha}{C}\partial_\phi,\quad
 \alpha=1824\pi/2048 ,
$$
with $C$ the constant angular scale in the pinned reader. In the coordinate units before the final common spatial scale, the [point check](../scripts/r940_a_positive_matching_of_true_directional_prices_on_the_72_control_motion.py) at 5fdaefb899dbc309556213d19c2711705d8472fc gives the following strict enclosures. It uses radial Bernstein evaluation, polynomial angular enclosures and the old and new position derivatives themselves. The direction search is outside the proof.

| Link time | Squared length in direction $w$ |
|---|---|
| $140$ | $1.26050012884332144 < A < 1.26050012884332145$ |
| $3.5$ | $1.26028447420739930 < B < 1.26028447420739931$ |

At time 140 the label is angularly reflected and the mixed component of the Gram matrix changes sign. The same global scale multiplies both lengths. Any common metric with maximum relative tolerance $\epsilon$ gives $A/(1+\epsilon)\le B/(1-\epsilon)$ for $\epsilon<1$. Hence
$$
 10^6\epsilon\ \ge\ 10^6\frac{A-B}{A+B}>85.55060026.
$$
The calculation is [run 49243532891](https://github.com/Rogerhu12/math-research-public/actions/runs/49243532891), job 151495629987. No optimality assumption on the witness or on the metric enters this bound.

## Principal curvatures and global geometry

**Proved by interval arithmetic.** The family above consists of embeddings with $D_0<2.986650$, and
$$
 \operatorname{reach}(Y_t)\ge .2986651>.1D_0
$$
at all times. At one common time it has $\delta_{\rm mat}>.30008D_0$ and $\delta_{\rm E}>0$.

Use the [interval geometry routine](../scripts/r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound.py) and its [full driver](../scripts/r940_all_time_bounds_on_the_24480_true_position_and_curvature_cells_of_the_joint_trial.py) at 240b7b6085c49377a67ad2984837fbebb9445b3a. These read the same position coefficients as the price calculation. For every material cell in the first octant and every vertex, hull the six radial Bernstein coefficients of each component of the complete position change relative to the [background before the 123 terms](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), using the full angular interval. The norm bound includes the physical scale. All tests are strict at $.000107$. They cover the whole link by affine interpolation of the displacement, including on the original cubic links.

### A linear lower bound for the two curvature tests

Set $b=.2986652$. In the chosen material frame write $J$ for the two-column differential, $H$ for any of the three second derivatives after addition of tangential terms, and $n$ for the unit normal. The required tests are
$$
 J^TJ\pm b\,(n\cdot H_{ij})_{ij}\succ0.
$$
First try the full interval hull of these inequalities after multiplication by the area element, using the cross product. On failure choose a fixed matrix $L_0$ by taking midpoints in the hull of $J$. Let $m^2$ be the smaller Gram diagonal of $L_0$ minus the magnitude of the off-diagonal, bounded from below. Use this test only when $m^2>0$ and
$$
 \delta=\sup\|J-L_0\|_F/m<1.
$$
The oriented normal $n_0$ of $L_0$ satisfies $|n-n_0|\le\sqrt2\delta$ and $1-n\cdot n_0\le\delta^2$. Indeed $|L_0^Tn|\le\delta m$ bounds the projection of $n$ onto the reference tangent plane by $\delta$, and this also works along the whole differential segment, fixing the acute sign.

For each $H$ use constants $w\in\mathbb R^2$ and $\alpha\in\mathbb R$, chosen from approximate tangential and normal projections. Since $n\cdot Jw=0$,
$$
 \left|n\cdot H-n_0\cdot(H-Jw)\right|
 \le\sqrt2\delta \sup |H-Jw-\alpha n_0|+\delta^2|\alpha|.
$$
Enclose the right side by intervals and add the resulting symmetric error interval to every involved Bernstein coefficient of the affine part. On the metric side use
$$
 J^TJ\succeq L_0^TJ+J^TL_0-L_0^TL_0 .
$$
The right side and the approximate second form are affine in the jets. Checking strict definiteness with both signs on every coefficient suffices by convexity. No derivatives of the choices of $L_0,w,\alpha$ occur.

### Polar and angular details

For position $X$ in physical units, put $\rho=1-v$. For nonterminal cells fix $r$ at the span midpoint value of $\rho$. The two columns and three second derivatives are
$$
 \frac{X_v}{L},\quad \frac{X_\phi}{Cr},\qquad
 \frac{X_{vv}}{L^2},\quad
 \frac{X_{v\phi}+X_\phi/r}{LCr},\quad
 \frac{X_{\phi\phi}-\rho X_v}{(Cr)^2}.
$$
On the terminal cell use $r=\rho$ pointwise. There $X_\phi$ vanishes to first order, and $\rho X_{v\phi}+X_\phi$ and $X_{\phi\phi}-\rho X_v$ to second order by the prescribed polar two-jet. Division drops the exact zero terminal coefficient and rescales the remaining Bernstein coefficients. This also supplies the limiting tests in a rotated polar frame.

All five vector fields have radial degree at most five after elevation. The time degrees are one and three. For each remaining angular polynomial in the local variable $x\in[-1,1]$ retain powers zero through three, convert to cubic Bernstein form and add the interval value of the higher-power remainder to each coefficient. This encloses the full fields for each $x$, independently of any use of the same remainder elsewhere. Subdivision uses de Casteljau in any of the three coordinates. The implementation can also restart from a smaller angular interval with the complete angular polynomials. Angular Taylor models enclose each required derivative by the Taylor remainder of that derivative, using the same bound on the final derivative of the analytic function. All compiled binary64 intervals use outward padding as in the [earlier focal calculation](./R940-thirteen-compact-position-changes-strictly-lower-the-whole-closed-motion-below-100-ppm.md). Approximate widths and midpoint choices serve only to choose a subdivision or a lower test.

[Run 49242068167](https://github.com/Rogerhu12/math-research-public/actions/runs/49242068167) partitions $0\le j<240$ by residue modulo four. Each part has all 102 radial spans for each of its 60 angular cells. Each cell covers 43 affine and 28 cubic links, with all other material octants and the second half of the trajectory given by reflections.

| Residue | Job | Successful leaves | Geometry JSON SHA-256 |
|---|---:|---:|---|
| 0 | 151490750966 | 880883 | 09d7d1daabeb648762b2d14ffd8cf481cd6708d8d7aff6f49520ccc39dedbcb5 |
| 1 | 151490750589 | 877107 | c1a22d7aa1bccc662ac66d1856441e0cc6da1d89b3169582e8fbf59a4b40caf1 |
| 2 | 151490750962 | 890342 | 5d08cdf840013fc815769695279d92153ba787732265d9401e4c71df1d27efbd |
| 3 | 151490751103 | 889969 | afbb2da98df2a79bcc00f701a1edf51862160139f41a33bb3a8775df049cecd0 |

All 24,480 cells pass, with 3538301 accepted leaves. The maximum subdivision depths are five in angle, seven in radius and three in time. No restart on a smaller angular interval was needed. The displacement and the resulting principal curvature bounds meet the [107-millionths transfer theorem](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md), including its three mirror symmetries. This proves the stated embedding, reach, initial diameter and simultaneous marked and unmarked displacement claims.
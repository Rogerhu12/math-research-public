# Three nonconstant mirror curvatures and one changing arc force a physical shape correction

**Proved for the specified eleven- and twelve-patch movies.** Preserve the physical surfaces at every clock of the [quartic construction](R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md), and allow any continuous family of material diffeomorphisms. Each approximation may choose all its diffeomorphisms and its own time-independent comparison metric. Then the uniform relative metric error has a strictly positive floor. Under material maps preserving the labelled quarter of the $xz$ mirror, the explicit floor is **greater than $30.64$ ppm**. For arbitrary maps the proof gives a positive floor without a numerical comparison to one ppm.

The new physical input when pursuing further refinement must consequently change some spatial surfaces. The [previous mirror calibration](R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) gives a way of doing so on a different input. Numerical three-axis changes at the end of this proof concern the present input.

## A finite intrinsic isometry group

Let a Riemannian two-sphere have three distinct commuting isometric involutions $r_x,r_y,r_z$, each fixing a circle pointwise and reversing the sphere orientation. If its continuous intrinsic Gaussian curvature is nonconstant on **each of the three circles**, its full intrinsic isometry group is finite.

To see this, choose conformal spherical coordinates centered for the metric area measure. An isometry preserves both the conformal structure (up to orientation reversal) and the area measure. It induces a Möbius or anti-Möbius transformation. Uniqueness of the centering boost implies that centered coordinates after an isometry differ only by an orthogonal map. Thus the isometry group is a closed subgroup of $O(3)$. For the centering argument see the [spherical coordinate construction](R940-an-RMS-squared-radius-test-without-antipodal-symmetry-recovers-the-whole-physical-spindle-sphere.md#centering-and-an-explicit-estimate). Equivalently, the compact group of conformal transformations fixes a point of hyperbolic three-space and hence is conjugate to an orthogonal group. These arguments apply to the spatially $C^2$ embedded spheres here. Their positive $C^1$ first fundamental forms determine the conformal structure. The continuous Gauss curvature of a $C^2$ immersion is intrinsic: in a local orthonormal frame the curvature measure is the distributional exterior derivative of the connection form, by $C^2$ approximation from smooth immersions. Isometries therefore preserve the continuous representative, including at the spline seams.

The three involutions act on the centered round sphere as plane reflections. Distinct commuting plane reflections have perpendicular normals. If their closed isometry group were infinite, its identity component would have positive dimension by the closed subgroup theorem. A two-dimensional Lie subalgebra of $\mathfrak{so}(3)$ cannot be closed under the cross product. The possibilities for this component are thus $SO(3)$ and an axial circle. Transitivity would make the curvature constant everywhere. In the circle case, each reflection preserves its axis as an unoriented line. The three commuting plane reflections have precisely their three normal lines as common invariant lines. The reflection normal to the circle axis fixes its equator, on which the connected rotations are transitive. The Gaussian curvature would be constant on that reflection circle, contradicting the hypothesis.

## Length comparison even when the labels can move

Let $G_t$ be a continuous movie of metrics on a compact sphere with the three fixed material isometries $r_i$ at every time. Assume $\operatorname{Isom}(G_0)$ is finite. Suppose continuous changes of labels $\phi_{j,t}$ and time-independent positive metrics $h_j$ have relative errors $e_j\to0$ for all $t$. Simultaneous composition with $\phi_{j,0}^{-1}$ makes $\phi_{j,0}$ the identity. The inequalities at zero and at $t$ then make $\phi_{j,t}$ bi-Lipschitz from $(S^2,d_0)$ onto $(S^2,d_t)$ with constant $L_j=\sqrt{(1+e_j)/(1-e_j)}$. For each mirror
$$
 k_{j,t}=\phi_{j,t}^{-1}r_i\phi_{j,t}
$$
is a self-map of $(S^2,d_0)$ with two-sided Lipschitz constant at most $L_j^2$. It depends continuously on $t$ and starts at $r_i$.

Every sequence of such self-maps with Lipschitz constants tending to one has a uniformly convergent subsequence whose limit is a surjective isometry. The supremum metric distance of $k_{j,t}$ to the **finite set** of isometries consequently tends to zero uniformly in $t$. Small disjoint neighborhoods of its individual isometries separate them. Connectedness of the clock and the initial value imply $\sup_t d_\infty(k_{j,t},r_i)\to0$. At any fixed clock, a subsequence of $\phi_{j,t}$ converges to an isometry from $G_0$ to $G_t$ commuting with **each labelled mirror**. Its restricted length on any mirror arc is preserved.

On the present sphere the $xz$ mirror is the fixed circle of $r_y$. Removing its intersections with the other two mirror circles gives four open arcs. Reflections in $x=0$ and $z=0$ relate their closures, so all four have the same intrinsic length on any one pose. An isometry commuting with the three mirrors must take a quarter-arc closure onto a quarter-arc closure, even if it exchanges endpoints of a coordinate axis. A change of this length therefore rules out the sequence above for arbitrary continuous material maps. A positive infimum follows by contradiction over all sequences, without a compactness hypothesis on the comparison tensors or on derivatives of the material maps.

When the material maps already preserve the arc, the two extreme observed lengths satisfy
$$
 \frac{\ell_{\max}}{\ell_{\min}}\le
 \sqrt{\frac{1+e}{1-e}},\qquad
 e\ge\frac{\ell_{\max}^2-\ell_{\min}^2}{\ell_{\max}^2+\ell_{\min}^2}.
$$
This two-pose inequality directly gives the quantitative statement.

## Checks on the physical positions

The twelve localized position fields all avoid a neighborhood of the three coordinate mirror circles. On these circles their positions and their two-jets agree with the original 285-control quartic field. The first half consists of 71 links, each divided into 102 radial cells and 240 angular cells. The second half is the previous exchange and time reversal. All numerical comparisons in the theorem use the first half.

At angular panel $j=0$ use local angular argument $x=-1$. At $j=239$ use $x=1$. At each of these angles evaluate the waist $(k,f)=(0,0)$ and an interior meridian point $(k,f)=(55,1/2)$. The initial Gaussian curvatures, rounded here, are

| Physical meridian | Waist axis point | Interior point |
|---|---:|---:|
| $xz$ | $8.32758101$ | $-0.61545984$ |
| $yz$ | $0.93493871$ | $-0.67292876$ |

The two different waist values test the third mirror. For $S=F_f\times F_x$ each enclosure uses $((S\cdot F_{ff})(S\cdot F_{xx})-(S\cdot F_{fx})^2)/|S|^4$. Radial derivatives are finite differences of the true quintic Bernstein controls; the angular derivatives are direct derivatives of the enclosing polynomials. All four normal denominators are strictly positive. [Source c045c1d9](https://github.com/Rogerhu12/math-research-public/blob/c045c1d9d7e0eebd957496d79d6badff082bbc1e/topics/visible-flex-new-mechanism/scripts/r940_test_whether_the_initial_gauss_curvature_is_constant_on_any_of_the_three_physical_mirrors.py) and [run 49390643907](https://github.com/Rogerhu12/math-research-public/actions/runs/49390643907/job/152013594151).

On the $xz$ meridian take time $0$ and time $38+\tfrac12$. At the latter time use the genuine quartic Bernstein combination of all five controls of link 38. On every radial cell the world speed squared with respect to the local fraction $f$ is a degree-eight polynomial $Q$. For one dyadic interval of width $d$, Simpson's rule for $\sqrt Q$ has remainder in absolute value at most $d^5\sup|(\sqrt Q)^{(4)}|/2880$. The verifier bounds all four derivatives of $Q$ and its positive lower bound before applying this estimate, and bisects until the local radius budget is below $10^{-10}d$. It includes both endpoints of each of the 102 cells. The two final counts are 817 and 818 integration subintervals, with lengths in $2.28673934\pm3.89\cdot10^{-9}$ and $2.28666926\pm4.68\cdot10^{-9}$ respectively. The direct interval ratio gives the strict inequality $10^6e>30.64$. [Source 903b60ea](https://github.com/Rogerhu12/math-research-public/blob/903b60eac88f6c457faa83cbe514da9b12ecc597/topics/visible-flex-new-mechanism/scripts/r940_enclose_both_complete_lengths_of_the_same_material_meridian_at_two_real_quartic_poses.py) and [run 49389967709](https://github.com/Rogerhu12/math-research-public/actions/runs/49389967709/job/152011186516).

A second integration freezes each of the six angular evaluations at its interval midpoint before forming any radial polynomial. If their componentwise enclosure radii are $e_0,\ldots,e_5$, the normalized radial derivative in that component differs from the frozen polynomial by at most $5\max_i(e_i+e_{i+1})$. This follows directly from the nonnegative degree-four Bernstein basis on $0\le f\le1$. The Euclidean norm of the three resulting error bounds is added to the integrated length on that cell. Running Simpson's rule on the fixed-coefficient polynomial gives the same two length intervals and the same 817 and 818 leaves; the final directed comparison again passes $30.64$ ppm. The angular argument is fixed at $-1$ throughout this meridian computation. [Frozen-coefficient source de550cb2](https://github.com/Rogerhu12/math-research-public/blob/de550cb229d01fb68f7095edb8b37ee65ee794ea/topics/visible-flex-new-mechanism/scripts/r940_enclose_both_complete_lengths_of_the_same_material_meridian_at_two_real_quartic_poses.py) and [run 49393358730](https://github.com/Rogerhu12/math-research-public/actions/runs/49393358730/job/152023256417).

## A physically modified input

On 285 quarter clocks, calibration of the three true arc lengths by actual diagonal changes has a positive numerical thickness margin if the initial diameter is evaluated on the moved physical surface. The fixed meridian lengths in both vertical mirrors can be taken near $2.286702$ and the fixed waist length near $1.534398$. Independent degree-five and degree-nine Gauss quadratures agreed on the original lengths to $8\cdot10^{-11}$. The optimized targets gave sampled initial logarithmic scale changes of $(-11.076,29.337,-21.557)$ ppm, a sampled initial diameter $2.986411$, and minimum sampled affine tube estimate $.29864946$. [Length calibration](https://github.com/Rogerhu12/math-research-public/actions/runs/49389346487) and [choice of length targets](https://github.com/Rogerhu12/math-research-public/actions/runs/49390231267).

There is a separate strict bound on the true initial diameter after such scaling. The initial radius on $k<79$ is below $1.49186394$. On $k\ge79$ it is below $1.493222287$ and the actual $|y|$ is below $.954550$. The latter estimate uses the six radial Bernstein controls of the uncorrected $y$ component on each cell and adds the entire $.00014$ physical displacement allowance. For upper bounds $(u_x,u_y,u_z)$ on the logarithmic factors, set $v=\max(u_x,u_z)$, with $u_y\ge v$. The squared outer-tail radius is at most
$$
 e^{2v}(1.493222287)^2+
 (e^{2u_y}-e^{2v})(.954550)^2.
$$
With the independently enclosed $y$ upper endpoint and component bounds $(-10,31,-20)$ ppm, the diameter is below $2.986464748$. This conditional diameter bound permits a smaller tube payment than multiplying the old full diameter by the largest scale. [Run 49390959765](https://github.com/Rogerhu12/math-research-public/actions/runs/49390959765/job/152014725374). The [full-clock interval calibration](./R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md) now incorporates the initial diameter bound and both physical displacement witnesses. The common metric on the whole surface still requires a physical and material solve.

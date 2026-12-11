# Sparse metric tests for every parallel scale and every pair of world matrices

Fix one time of a registered surface $F$ and its unit normal $n$. For a material tangent $v$ put $x=dF(v)$, $y=dn(v)$ and $h=g(v,v)>0$. A positive fixed scalar such as the required physical radius can be absorbed in $y$ for conditioning. For $Y=sF+q n$, the squared length of $dY(v)$ is a linear function of the three numbers $s^2,sq,q^2$ with row $(|x|^2,2x\cdot y,|y|^2)$. For $Y=LF+Mn+b$ form the six-vector $z=(x,y)$. The squared length is $z^TPz$ for the symmetric $6\times6$ matrix $P=[L\ M]^T[L\ M]$. Its 21 independent entries have row coefficients $z_i^2$ and $2z_i z_j$. Dropping positivity and rank restrictions enlarges both searches. The argument uses only the first derivatives of $F$ and $n$ and therefore applies even before asking for regularity or embedding of a candidate $Y$.

For either row width $m$ and any $m+1$ directions, let $c_i$ be the signed determinant formed by deleting row $i$ of the unnormalized coefficient matrix. Then $\sum c_i a_i=0$. A complete relative error bound $\epsilon$ at these directions requires
$$
 \epsilon\ \ge\ \frac{|\sum_i c_i h_i|}{\sum_i |c_i|h_i}
$$
whenever the denominator is positive. No limit on the sizes of $s,q,L,M$ enters this inequality. Using multiple tangent directions at one material position is permitted. For the unrestricted linear relaxation on any finite bank, linear programming duality attains its optimal error with a signed dual vector $w$, where $\sum w_i a_i/h_i=0$ and $\|w\|_1\le1$. An extreme point uses at most $m+1$ nonzero entries, since after separating signs there are at most $m+1$ independent affine conditions. For degenerate rank use any exact annihilating relation with its actual support. Every full-rank cofactor witness gives the displayed bound independently of numerical optimizer accuracy.

For a registered smooth parallel section $F'=s_0F+q_0n$ of the positive branch, $s_0>0$ and $n'=n$. The columns $(dF',dn')=(s_0dF+q_0dn,dn)$ differ from the original pair by an invertible triangular change. Consequently every subsequent scalar parallel-scale map lies in the same original class, and every subsequent $L F'+M n'$ lies in the same two-matrix class. Restricting geometry or macro motion can only reduce the available choices. A lower bound against one frozen material $g$ does not rule out a genuinely different world or an arbitrary change of material registration.

There is also an exact convex description of the two-variable constraint before relaxation. On the regular signed normal interval write $d=q/s$ and $z=1/s$. For a fixed $\epsilon<1$, each material station requires
$$
 \sigma_{\max}(T+dN)\le \sqrt{1+\epsilon}\,z,\qquad
 \sigma_{\min}(T+dN)\ge \sqrt{1-\epsilon}\,z,
$$
where $T,N$ are whitened by $g$. The larger singular value is convex in $d$. In a principal frame the smaller singular value is an infimum of functions $(\sum_i a_i(1-d\kappa_i)^{-2})^{-1/2}$ with $a_i\ge0$ and positive principal stretches. Each is a concave weighted power mean: its second variation has sign given by the Cauchy–Schwarz inequality. Their infimum is concave. If $R_+,R_-$ are the original true positive and negative signed distances to loss of the normal tube, the required true radius $r$ on this regular branch is equivalent to $rz\le R_+-d$, $rz\le R_-+d$. The signed-distance levels are shifted by $d$ and scaled by $s$, preserving the two normal cut and focal endpoints in the original world coordinates. Certified lower bounds for $R_\pm$ give sufficient thickness constraints; upper bounds inferred from finite source contacts give necessary ones. Previously established lower bounds on endpoint witnesses of the form $s a-|s-1|b-s|d|c$ give sufficient affine terminal inequalities after division by $s$ and resolution of both absolute values. Failure of a sufficient witness alone does not establish failure of the actual motion.

The [physical row evaluator](../scripts/r940_extract_four_or_twenty_two_true_metric_rows_obstructing_every_scale_parallel_or_two_matrix_normal_movie.py) selects rows from the actual frozen-target torus. It recomputes their cofactor ratio by ball arithmetic both for the binary two-jets and for explicit componentwise perturbations of those inputs. A bound on binary data transfers to the mathematical surface only after its true jets and the fixed target are enclosed in those perturbation boxes.


## Eliminating an unknown common metric and the initial physical coefficients

Take the same list of $N$ material tangent directions at two times. Form the two row matrices $A,B$ of width $m$ just described, with a common arbitrary positive weighting of the rows. Every pair of squared-length vectors for independently chosen physical transforms belongs to $\operatorname{col} A$ and $\operatorname{col} B$. Write them as $u,v$. If a single positive metric on the material surface has relative error at most $\epsilon$ for both worlds, then
$$
 |u_j-v_j|\le\epsilon(u_j+v_j)
$$
at every row, regardless of that unknown metric. Indeed, both entries are in $[(1-\epsilon)h_j,(1+\epsilon)h_j]$ for the same positive $h_j$. Let $\rho$ be the largest canonical correlation of the two column spaces in the weighted Euclidean metric. Then
$$
 \epsilon^2\ \ge\ \frac{\|u-v\|^2}{\|u+v\|^2}\ \ge\ \frac{1-\rho}{1+\rho}.
$$
The last step follows by bounding $u\cdot v\le\rho\|u\|\|v\|$ and $2\|u\|\|v\|\le\|u\|^2+\|v\|^2$. This extends the analogous cross-phase subspace-angle test for pure ambient affine stretch to the six physical features $(dF(v),dn(v))$ and uses actual scalar material directions throughout. Both times can have their own complete pair of ambient matrices. The initial embedding within this class and the common spatial tensor can both be freely chosen. A common time-independent reparametrization cannot evade the necessary condition: carry the tested tangent directions by that reparametrization. Independent changes of register at different times require a separate calculation.

For a short verifiable witness, take only $2m$ rows such that $D=[A,-B]$ is invertible, and put $S=[A,B]$. Then the difference and sum vector satisfy $\Sigma=SD^{-1}\Delta$. Choose an arbitrary nonsingular real preconditioner $C$ and a positive diagonal row weighting $W$. Suppose direct enclosures give
$$
 q=\|W(DC-I)W^{-1}\|_\infty<1,\qquad b=\|WSCW^{-1}\|_\infty.
$$
The norm is the largest absolute row sum. The true matrix $WDCW^{-1}$ has inverse norm at most $1/(1-q)$. It follows that $\|W\Sigma\|_\infty\le b\|W\Delta\|_\infty/(1-q)$. But the componentwise necessary condition above gives $\|W\Delta\|_\infty\le\epsilon\|W\Sigma\|_\infty$. Since $\Sigma$ has positive entries for an immersion, $\epsilon\ge(1-q)/b$. Choosing $C,W$ from ordinary numerical data costs no rigor when their stored dyadic values are used in the final interval operations. This certificate needs six directions for two independent parallel scales at each of two times, or 42 directions for independent full affine Gauss maps at the two times. Degenerate pairs of spaces can yield zero.

A positive bound $\delta$ also measures the multiplicative size of a physical correction outside the tested class. Suppose the two corrected material metrics differ from some pair in that class by relative factors in $[1-\eta,1+\eta]$. If the corrected pair admits a common error $\epsilon<\delta$, the uncorrected pair admits error at most $(\eta+\epsilon)/(1+\eta\epsilon)$ after one common rescaling of the target. This follows by multiplying the upper-to-lower ratios $(1+e)/(1-e)$ for $e=\eta,\epsilon$. Hence
$
 \eta\ge (\delta-\epsilon)/(1-\delta\epsilon).
$
This budget can accumulate over multiple physical steps and concerns the same registered material directions.

The [two-phase test](../scripts/r940_eliminate_the_unknown_common_metric_between_independently_deformed_parallel_or_affine_normal_torus_sections.py) selects shared directions of the returned body, bounds these matrix operations for the binary input, and then increases simultaneous componentwise error intervals on the physical jets. No candidate common tensor enters those enclosures. As in the one-time test, validating the real geometric inputs is a further requirement for a rigorous bound on the mathematical movie.


The sparse rows also give physical controls to test. Orient an annihilator so that $\sum_i c_i h_i>0$. At the retained base world its weighted signed residual is $-\sum_i c_i h_i$. Group its rows by physical point and put $M_p=\sum_{i:p_i=p} c_i x_ix_i^T$. Assign the world displacement zero value and ambient derivative $M_p$ at each of those sites. The first variation of the signed residual is $2\sum_p\|M_p\|_F^2$. At least one summand is positive: otherwise full rank of $dF_p$ implies $\sum_{i:p_i=p} c_i v_i v_i^T=0$ at every point, contradicting the nonzero target sum. At a time available for physical variation, install the jets by a sum of smooth world cutoffs applied to $M_p(X-p)$ in disjoint balls. Each center stays fixed. Additional marked points remain fixed by choosing the balls to omit them or by using the zero value at a shared center. A time cutoff extends this variation continuously within a free time interval. They improve the signed residual to first order. A candidate still has to be evaluated on the full metric and all physical geometry, including transitions between the selected points.

For a simple largest canonical correlation $\rho$, normalize the associated pair $u=Aa$, $v=Bb$ to unit Euclidean length in the weighted rows. A perturbation of the second physical phase gives
$$
 \dot\rho=(u-\rho v)^T\dot B b.
$$
Stationarity of the two unit vectors removes their coefficient variations. For a genuine ambient change $X\mapsto X+\lambda V(X)$ put $J=DV$, $H=D^2V$, $x=dF(w)$ and $y=dn(w)$. Then $\dot x=Jx$, $j=J^Tn$ and
$$
 \dot y=-(I-nn^T)(J^Ty+H(x,\cdot)^Tn)+(n\cdot j)y+(y\cdot j)n.
$$
These follow by differentiating the transported unit normal. The program groups the resulting first- and second-derivative loads at each distinct terminal position, fits both by a smooth compactly supported world field with zero displacement at all selected centers, and checks the correlation derivative against finite changes of the actual two-jets. It omits a derivative claim at an unresolved top cluster. Increasing this correlation weakens the directional obstruction. Full metric, thickness and motion still require evaluation on the altered movie.

Each saved terminal two-jet can be used on the entire original movie. In disjoint balls of radii $a_i$ about explicit world centers $c_i$, apply the displacement
$$
 V_i(c_i+z)=\left(1-|z|^2/a_i^2\right)_+^4\left[J_i z+\tfrac12 H_i(z,z)\right],\qquad
 Y_t=F_t+t^2(3-2t)h\sum_i V_i(F_t).
$$
The cutoff has zero first derivative at its center; it preserves the prescribed first and second jets there. With Frobenius matrix and tensor norms, $\|V_i\|_\infty\le a_i\|J_i\|+a_i^2\|H_i\|/2$ and $\|DV_i\|_\infty\le9\|J_i\|+5a_i\|H_i\|$. Take the maximum for verified disjoint balls, or the sum without any separation premise. The [whole-world evaluator](../scripts/r940_carry_the_measured_torus_subspace_pressure_into_a_real_spacetime_world_and_price_both_complete_targets.py) limits $|h|$ by both bounds, so the resulting ambient maps are globally injective, the initial surface is unchanged, and each terminal motion bound loses at most $|h|\|V\|_\infty$ in absolute length. It measures both signs of finite curvature and rolling-ball tests, the marked harmonic response, and all three Gram entries against the original frozen tensor and against the unchanged initial induced tensor. The uniform displacement and Lipschitz bounds alone do not certify the required reach on a changed surface.

## Seven initial anchors and short ordinary chords

The required two-sided reach provides a version that uses only positions and original Gauss normals at finitely many material vertices. It needs no material Jacobian or derivative of a normal. Fix seven initial vertices $w_0,\ldots,w_6$ with linearly independent columns $b_j=Z_0(w_j)-Z_0(w_0)$, where $Z=(F,n)$; any common nonzero scale on the last three coordinates is allowed. Write $B=[b_1,\ldots,b_6]$. For each tested material pair $(p_i,q_i)$ compute
$$
 \lambda_i=\|B^{-1}(Z_0(p_i)-Z_0(q_i))\|_1,\qquad h=5\max_i\lambda_i.
$$
For **every** choice of the initial physical map $Y_0=L_0F_0+M_0n_0+c_0$, the ordinary initial chord $c_{0i}=|Y_0(p_i)-Y_0(q_i)|$ is at most $D_0\lambda_i$. Indeed its vector is the same indicated linear combination of the six physical anchor chords, each of length at most the actual, freely changing initial diameter $D_0$. This includes scalar and parallel transforms. Under any invertible initial transformation of the six features, the coefficients $B^{-1}\Delta Z_0$ are invariant.

Suppose every candidate section has reach at least $r=D_0/10$ and their material metrics all lie between $(1-e)g$ and $(1+e)g$ for one fixed $g$. Let $\alpha=\sqrt{(1+e)/(1-e)}$ and $k=\alpha\arcsin h$. Assume $0<h<1$ and $k<1$. The short-chord metric-distortion theorem of Boissonnat, Lieutier and Wintraecken gives $c\le d_{\rm intrinsic}\le2r\arcsin(c/(2r))$ when $c<2r$. The initial bound gives $c_{0i}/(2r)\le h$. Comparing intrinsic path lengths between times then yields $c_{ti}/(2r)\le k$ at every time. Define $f(k)=\arcsin(k)/k$. Its monotonicity gives $d_{ti}\le f(k)c_{ti}$, so for **any** two tested sections,
$$
  \max\{c_{ti}^2/c_{si}^2,c_{si}^2/c_{ti}^2\}\le\alpha^2 f(k)^2.
$$
For nonzero chords their relative difference divided by their sum is therefore at most $(\alpha^2f(k)^2-1)/(\alpha^2f(k)^2+1)$. The two-phase inverse-matrix test above gives a **lower** bound $\delta$ on that same worst ratio, now using $\Delta F,\Delta n$ at the material pairs in place of the tangent vectors. If the bounds conflict, no choice of the two physical transforms at these phases satisfies the proposed $e$ together with the required reach. The inequality is monotone in $e$ and may be inverted. Taking shorter material pairs makes the chord-to-distance loss quadratic in their normalized size. Unlike the direct tangent test, this argument allows arbitrary additional time-dependent reparametrizations that fix the finite set of tested material endpoints; nothing about their derivatives is used. The seven auxiliary anchors only bound the initial diameter and need no across-time correspondence.

The [short-chord evaluator](../scripts/r940_test_all_affine_gauss_deformations_of_a_registered_torus_using_only_true_tiny_chords_and_seven_initial_anchors.py) selects seven actual initial anchors, constructs three dyadic scales of common material pairs, and verifies the coefficient, inverse and diameter inequalities with ball arithmetic over explicit perturbation boxes for the vertex values. A directed enclosure of the actual registered physical positions and normals in these boxes suffices for a rigorous geometric certificate. A certificate for only the binary vertex table remains conditional on that comparison. The initial coordinate solve uses its true $1$-norm, while the relative-length matrix tests use their weighted infinity norm.

For the ambient-affine subclass $Y=LF+c$, use the three features $F$ alone. Four initial anchors with three independent ordinary chords suffice for the diameter estimate, and two independent ambient-affine transforms need only twelve shared short chords for the inverse test. This part of the geometric certificate requires only directed positions at material vertices. It uses no normals of the source or any interface derivatives.

### Directed evaluation on the retained post-window torus

The [vertex evaluator](../scripts/r940_enclose_the_registered_vertices_and_gauss_normals_of_the_actual_post_window_world_before_similarity_and_parallel_normalization.py) composes the actual ordered periodic material shears with directed cardinal quintic values. The frozen marked disks use their recorded centers and radius, with the exact rational coordinate interpretation enclosed as well. It evaluates the original integer world spline and then its specified ambient Möbius transformation. The Gauss normal uses the two unregistered first derivatives; the sign of every ordered material shear is checked. The [comparison driver](../scripts/r940_certify_every_retained_material_chord_against_a_free_initial_affine_gauss_world_and_a_free_common_metric.py) reuses saved material endpoints from the short-chord selection and recomputes the dyadic inverse preconditioners on these geometric enclosures. It does not require a bound on the numerical area quadrature: the discarded timewise positive scale and the two recorded scalar parallel offsets act by an invertible change on the six features $(F,n)$. The three-column scalar-parallel and 21-column general tests therefore apply to the actual returned world's classes.

For the six-column pure ambient-affine subclass, dropping a nonzero prior normal offset would instead change the class. The driver checks the actual signed offsets at both times. If either is nonzero, it labels the raw pure-affine result separately and can test the true retained class over all magnitudes with those signs. Up to positive scale the position then has form $(1-u)F+u\operatorname{sign}(d)n$, $0\le u\le1$. Interval subdivision covers the two scalar parameters and uses the seven original augmented anchors for the initial diameter. A lower bound for this latter range is reported only when all its parameter boxes pass. The saved selection, binary error tests, and the geometric interval conclusion are distinct.

## Directed short chords on the actual registered surface

At the initial and final times, directed evaluations of the actual positions and Gauss normals on the saved post-window quintic and its ordered material charts give a shared-metric obstruction for the whole registered family $Y_t=L_tF_t+M_tn_t+c_t$. The matrices and translations can be chosen independently at the two times. The common positive tensor and the initial physical diameter are free. The new surface is required to meet its own reach bound $D_0/10$. Forty-two common material chords with parameter width $2^{-15}$ and seven initial affinely independent feature anchors give the directed chord-ratio lower bound $0.06378390703912$ and initial normalized chord upper bound $0.00122435280830$. The intrinsic-distance inequalities above exclude every common relative error $\epsilon\le0.06378362431$. Wider chords at $2^{-12}$ and $2^{-8}$ independently exclude $0.06376579$ and $0.05910362$.

For the independently scaled scalar-parallel subclass the six-row test excludes $\epsilon\le0.19494195116$ between the actual endpoints, with initial normalized chord upper bound $0.001094291284$. Between the initial time and the saved intermediate time $0.7331754554170662$ the corresponding lower bound is $0.14870448$. The 21-column certificate includes the pure ambient-affine subclass. Its separate twelve-row test left the immersion enclosure at one queried vertex unresolved, so the larger value from its floating search remains conditional. Altogether 644 distinct material vertex/time combinations were evaluated. Only the stated fixed material correspondence enters these exclusions. Arbitrary non-affine changes of the physical field or a new material correspondence remain available. The defining sparse endpoint and anchor tables are in the retained archive for run 48664644252, SHA-256 `e261fbdbf2f22b5667a72d32cb4c4a12dbeff51c04a118696b8f21ae3191d792`.

## Stability under a displacement bound on material points

At both tested phases write $Z_t=(F_t,n_t)$ and $\widetilde Y_t=A_tZ_t+c_t$ with arbitrary matrices. Suppose another movie $Y$ has initial diameter $D$, reach at least $D/10$ and common relative metric error $e$. After translations at each time assume that $Y$ and $\widetilde Y$ differ by at most $\eta D$ at every initial material point and at the tested terminal endpoints. The material labels are the given ones.

Normalize $D=1$ and denote the tested feature-world chord lengths by $a_i,b_i$, the new ones by $a'_i,b'_i$. Corresponding lengths differ by at most $2\eta$. The initial feature-world diameter is in $[1-2\eta,1+2\eta]$, hence the short initial chords of the new world have length divided by $2r$ at most $H=h(1+2\eta)+10\eta$. With $\alpha=\sqrt{(1+e)/(1-e)}$, $k=\alpha\arcsin H$ and $f(k)=\arcsin(k)/k$, the previous chord comparison at $0<H,k<1$ bounds $|(a'_i)^2-(b'_i)^2|$ by $s((a'_i)^2+(b'_i)^2)$, where $s=(\alpha^2f(k)^2-1)/(\alpha^2f(k)^2+1)$.

Let $M=\max_i w_i(a_i^2+b_i^2)$ for the positive diagonal certificate weights. The weighted error from replacing either the sum or difference by the true squared chord lengths is at most $E=4\sqrt{2w_{\max}M}\,\eta+8w_{\max}\eta^2$. The certificate bounds $\max_i w_i|a_i^2-b_i^2|$ below by $\delta M$, so $(\delta-s)M\le(1+s)E$. The initial six-feature chords span $\mathbb R^6$, since otherwise a nonzero rank-one square in their annihilator would contradict invertibility of the difference matrix. Form an invertible matrix $T$ from six independent tested chords. On the compact material surface $C=\sup_{p,q}\|T^{-1}(Z_0(p)-Z_0(q))\|_1<\infty$. Thus $M\ge w_{\min}(1-2\eta)^2/C^2$ when $\eta<1/2$, and
$$
\frac{\delta-s}{1+s}\le4\sqrt2\,x+8x^2,\qquad
x=\frac{\eta C}{1-2\eta}\sqrt{w_{\max}/w_{\min}}.
$$
For each fixed $e$ strictly below the certified threshold of the actual 42-row six-feature obstruction, $\delta-s>0$ at $\eta=0$. Continuity therefore excludes a positive neighborhood in normalized material position, even for corrections of unbounded derivative. A numerical radius requires a bound for $C$ and the certificate weights. The proposed movie's own initial diameter, marked correspondence and true reach are essential.

# Four characteristic releases on a wide material disk keep its exact metric, its endpoint witnesses and a two-sided normal strip

The smaller hard geometry has Enneper scale one, height $H=2.0048$, material radius $q=.8352$ and requested ordinary tube radius $r=.4699$. Use natural coordinates $X+iY=e^{i\pi/4}z$ and the exact fixed metric
$$g=(1+|z|^2)^2|dz|^2.$$
We prescribe the entire square $|X|,|Y|\le c=.60$ intersected with the material disk to agree with the actual Enneper immersion, including its position and frame. Each coordinate axis extends another $.2352$ beyond that square inside the disk. This gives a different boundary-value input from the [four narrow characteristic extensions](R940-four-independent-characteristic-traces-give-a-complete-annulus-for-a-prescribed-new-radial-curvature-density-on-the-saddle-disk.md).

## Exact continuation

Write $\sigma=\log(1+p^2)$, $p=|z|$, and use the characteristic two-form chart $(L,M,N)=2(2A,1+AB,2B)/(1-AB)$. In the signed characteristic labels $(\alpha,\beta)$, prescribe $P=1$ and the trace $A$ on $\beta=0$, and $Q=1$ and the trace $B$ on $\alpha=0$. In the four respective directions $+\alpha,-\alpha,+\beta,-\beta$, prescribe the signed traces
$$ .006(1,-.65,-.85,.55)\,S((|t|-.60)/.18). $$
Here $S$ is the smooth flat step $b(x)/(b(x)+b(1-x))$, $b(x)=e^{-1/x}$ on $x>0$ and zero otherwise. The same proof permits independently reduced or reversed traces with absolute values at most .006 and the same support. The coordinate signs used to reflect numerical quadrants are undone before the two-form is developed in space.

With $F=(A+B)(\sigma_Y+A\sigma_X)$ and $G=(A+B)(\sigma_X+B\sigma_Y)$ the characteristic system is
$$
 X_\alpha=P,\quad B_\alpha=GP,\quad (\log Q)_\alpha=(AG-F)P/(1-AB),\\
 Y_\beta=Q,\quad A_\beta=FQ,\quad (\log P)_\beta=(BF-G)Q/(1-AB).
$$
On the horizontal axis take $X=\alpha,\ Y=-\int A$ and on the vertical axis $Y=\beta,\ X=-\int B$. This gives $X_\beta=-BQ,\ Y_\alpha=-AP$ by differentiation. The integral equations on signed past rectangles have a local contraction on small boxes and continue while their values are bounded and $1-AB$ is bounded away from zero. Differentiation at each finite order solves linear Volterra equations on those same boxes. All data and solutions are smooth across both axes since the signed traces are identically zero near the origin. On every past rectangle in the prescribed square the unique solution is the undeformed one.

On the whole label disk $|(\alpha,\beta)|\le .90$ start with $m=\max(|A|,|B|)\le .04$ and $1/1.10\le P,Q\le1.10$. Past rectangles of every point stay in the disk. Since $|\nabla\sigma|\le1$, the two nonlogarithmic right sides for $A,B$ have absolute value at most $2(1+.04)1.10 m$. Taking the running maximum up to $d=|\alpha|+|\beta|$, all fields have zero departure before $d=.60$. Gronwall gives
$$m\le .006\exp(2.288(.90\sqrt2-.60))<.029.$$
The logarithmic equations now give
$$ |\log P|,|\log Q|\le .90(1.10)\frac{2(.029)(1+.029)^2}{1-.029^2}<.063 . $$
These inequalities close both bootstraps. Each diagonal entry in the label Jacobian differs from one by less than .066 and each off-diagonal entry has magnitude less than .032. The Jacobian differs from the identity by less than .10 in operator norm (use its maximum absolute row and column sums). The map is thus injective on the convex label disk. Integrating the two cross derivatives from the axes gives $|X-\alpha|,|Y-\beta|\le .90(.029)(1.10)$. Its boundary stays at radius greater than $.859>q$, and degree gives a single inverse on the whole physical disk. The square, wherever it meets that disk, is fixed pointwise in this inverse.

Gauss and Codazzi hold for the prescribed form. Integration of the compatible frame and position equations on the simply connected disk gives an actual immersion with the orientation and position of the original central piece. The trace on the positive characteristic axis, for example at label $(.80,0)$, is nonzero and the associated physical point remains at radius less than $q$. The resulting second form differs from Enneper at that physical point, whereas an open central neighborhood and its directed frame agree. Varying this trace therefore gives a genuine change of spatial immersion on the one fixed metric.

## Global ordinary normal strip on the entire disk

On $p\ge c$, the operator-norm change in the shape matrices in the common intrinsic orthonormal frame is at most
$$\frac{2}{(1+p^2)^2}\frac{2m}{1-m}.$$
This follows by the absolute row sums of the difference. Both principal curvatures on the released region have absolute value less than $1.15$; on the unchanged inner region they are bounded by 2. Along a radial ray the two material frames have the same intrinsic connection. The difference of their spatial angular velocities, expressed in their own frames per unit change of $p$, has norm at most $4m/((1-m)(1+c^2))<.088$. Integrating the relative rotations gives the following Euclidean bounds, where $d=(p-c/\max(|\cos(u+\pi/4)|,|\sin(u+\pi/4)|))_+$:
$$ |N-N_0|\le .088 d,\qquad |X-X_0|\le \tfrac{.088}2(1+q^2)d^2<.075d^2 . $$
Indeed the two frames are identical over the initial radial segment lying in the square. In particular the global displacement is below .00415.

For two material points write $s=|z-w|$. For $s\ge1.10$, the [exact phase chord identity](R940-all-material-pairs-on-the-rotating-Enneper-disk-and-its-prescribed-negative-curvature-extensions-pass-the-closed-surface-short-chord-test.md) gives original spatial chord at least $s-s^3/12\ge1.10-1.10^3/12>.989$. The new chord exceeds $.989-.00830>2r$. Both ordered radius-$r$ balls are therefore clear.

For $s\le1.10$, the material straight segment has intrinsic length at most $1.10(1+q^2)<1.869$. A shortest geodesic stays in the disk: in radial arclength coordinates the metric is $d\ell^2+P(\ell)^2du^2$ with $P'>0$; a geodesic in the complete intrinsic plane cannot have a radial maximum above its endpoints, by $\ell''=PP'(u')^2$. The center poses no restriction. This geodesic has spatial curvature bounded by $B=2$. Apply the [short-arc and chord estimates](R940-near-pair-normal-ball-certificates-on-one-sided-radial-minimal-annuli-only-use-curvature-up-to-the-actual-outer-cut.md) to its length. For $L\le\pi/B$, the positive Green kernel of $D^2+B^2$ gives both normal-ball inequalities. For $\pi/B\le L<(\pi+2\arccos(Br))/B$, tangent projection at midlength gives chord at least $(2/B)\sin(BL/2)>2r$. The upper length threshold exceeds 1.90 here, since $\pi>3.14$ and $\cos(.33)\ge1-.33^2/2>.9398$. Distinct points have distinct spatial images by the same middle-tangent bound or the far-chord test. For all ordered pairs the two ball inequalities imply $d_0^2\ge2r|N\cdot\Delta X|$. At offset $|t|<r$ this leaves squared distance to any other foot strictly larger than $t^2$, giving injectivity of the ordinary normal strip. The bound $B<1/r$ supplies its local regularity. These are strip and ordered-ball statements on the smooth disk including rim pairs; a closed completion has further cross-piece and edge conditions.

## Marked phase motion and the material scope

For each such spatial disk $Y$ fix the complete material movie
$$ F_\tau(z)=U_{-\tau}Y(e^{i\tau}z),\qquad0\le\tau\le\pi/2, $$
where $U$ denotes rotation about the same vertical axis as the starting geometry. The induced metric equals $g$ on every point at every time. The four material marks $z=q,-q,iq,-iq$ and their rotated locations at the **two endpoints** all belong to the fixed square since $q/\sqrt2<.60$. Consequently the exact endpoint positions, normals and jets of all four are preserved. The [rigid-quotient displacement proof](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md) uses these endpoint witnesses together with the true lower support directions. A completion retaining those supports therefore keeps $\delta_{\rm mat}\ge2q^2=1.39511808$. At intermediate phases a label is guaranteed unchanged only when $e^{i\tau}z$ is in the square in the natural axes. The fixed metric of this upper disk gives no claim of an existing compatible lower connection. The weak-axis short paths on the earlier complete initial geometry and its full two-rim Dirichlet mismatch still constrain any attempt to use that initial metric.

The uniform proof applies to all signed trace amplitudes through .006.

## The wide disk against the true smaller lid

The following estimates apply to every choice of the above four smooth traces bounded by .006. They price the **larger radius .47** in all six ordered upper/lower tests. The true lower component is the [smaller eccentric horizontal lid](R940-a-smaller-saddle-disk-and-a-new-reflected-lid-keep-one-percent-curvature-room-in-the-hard-geometry-and-a-strict-complete-initial-diameter.md), with $a=.9416$, $\ell=.9426$, $r_s=.47005$, roll ramp .0001, vertical side .0004 and eccentricity .05.

Here are details that sharpen the crude angle-independent deformation bound only where the two physical components nearly touch. Interchange the two natural axes and reflect their signs as necessary. Along a radial ray leaving the square let $x=p c_1>.60$, $y=p c_2$, where $c_1\ge c_2\ge0$ and $c_1^2+c_2^2=1$. On the axis-label strip write $\ell_1=|\alpha|-.60>0$ and $b=|\beta|\le.60$. For clarity, the preceding logarithmic bound actually gives $P,Q<1.063$. The trace and solution for $B$ vanish on the line $|\alpha|=.60$ when $b\le.60$. The global bound on $G$ and integration along $\alpha$ give $|B|\le1.063(2)(.029)(1.029)\ell_1$. Consequently the two cross-coordinate identities imply
$$
 \big||\alpha|-x\big|\le .068 b\ell_1,\qquad
 \big||\beta|-y\big|\le .031\ell_1,\qquad
 \ell_1\le1.044(x-.60).
$$
These inequalities remain applicable to the end of the ray. It starts with $|\alpha|=.60$, $b<.60$ and cannot cross that first line again while $x>.60$. At a first $b=.60$ its physical radius would be at least $\sqrt{.60^2+(.60-.031(.90-.60))^2}>.841>q$. The estimates use magnitudes and allow the small label to cross zero.

Let $T(b)$ be the supremum of $|A|+|B|$ up to small label magnitude $b$ and throughout the large-label increment $\ell_1$. For these fixed limits the two equations give
$$
 (1-1.10\ell_1)T(b)\le .006S(\ell_1/.18)+1.10\int_0^b T(u)\,du.
$$
Indeed $|FQ|,|GP|\le1.10(|A|+|B|)$, the large-label trace of $A$ is bounded by the term written, and the other input trace on the start of this strip vanishes. Thus, setting $l=1.044(p c_1-.60)_+$ and $b_*=p c_2+.031l$, we may use
$$ T_*=\frac{.006S(l/.18)}{1-1.10l}\,
           \exp\!\left(\frac{1.10 b_*}{1-1.10l}\right) .$$
In the radial frame inequality replace the numerator $4m$ by $4T_*$ and keep $1-m\ge.971$ in the denominator. Integrate from $.60/c_1$ to $p$ to bound the normal error $e_N$; integrate $(1+p^2)e_N$ on the same range to bound position error $e_X$. Each signed center is within $e_X+|i|R e_N$ of its original center. For an angle box with $v=\cos 2u$ use $c_1^2=(1+\sqrt{1-v^2})/2$. The [directed program](../scripts/r940_bound_the_complete_wide_saddle_by_characteristic_envelopes_and_price_all_six_true_lower_ball_orders.py) integrates the positive bounds by 16 upper rectangles on the enlarged radial interval for each parameter box. It takes upper bounds on both $c_1,c_2$ for the numerator, and the lower radial endpoint for $1+p^2$ in the denominator of the angular-velocity bound. All quantities in the step/exponential are bounded monotonically. It then adds the error to the old center norm or center-to-static-lid distance as appropriate, subtracts it from each ordered clearance, and allows the upper core to move both down and radially outward before testing the actual reflected floor.

Run **47650345174**, job **146084702022**, checked **520** boxes, retaining **324** leaves with exact normalized area one and zero unresolved leaves. The initial hard convex hull including the compulsory inward radius-.47 balls has diameter at most **4.64983062084703**, below $2q^2/.3=4.6503936$. All six upper/lower ordered gaps over every phase are at least **.000672398604737981**. The entire moving upper inward core remains above the reflected, unraised floor by at least **.00020329407293020313**. The latter is a comparison with a specified floor, without assigning that floor's own metric or claiming it is the required connection. The inequalities concern all label positions of the exact developed disk, independent of the numerical integration in the next section. Artifact **15987618864**, 10395 bytes, SHA-256 **c723881543dd9f3e14ccf93270bc411100af4dc35a36206f50ebcf71643f5048**.

## True physical developments at larger trace amplitudes

Run **47649619673**, job **146082429151**, integrated the four actual signed quadrant tables and the full three-dimensional relative frames. At each one of the three fixed strengths the characteristic mesh had 160, 320 and 640 radial units; physical radial/angle resolutions were $64\times256$, $128\times512$, and $256\times1024$. The finite values in the table are from the last level. The angular error compares the Fourier derivative of the independently integrated positions to the recovered material angular tangent.

| Trace multiplier | Largest position change | Largest normal change | Max rim absolute mean curvature | Min label Jacobian | Largest angular tangent error | Least lower comparison |
|---:|---:|---:|---:|---:|---:|---:|
| .006 | .0002768001 | .002196923 | .00479972 | .997580 | $1.02\,10^{-7}$ | .00396460 |
| .10 | .0046186651 | .036692164 | .08291659 | .958292 | $1.03\,10^{-6}$ | .00016556 |
| .30 | .0139892260 | .112006775 | .27347015 | .865340 | $6.91\,10^{-6}$ | $-.00727375$ |

The least lower comparison in this table is the value of a conservative horizontal-radius/height envelope. Its negative value does not prove a physical intersection. The two larger inputs have numerical evidence at three fixed-input refinements. The proof and directed comparisons above use the .006 input bound. At every level the retained square and the four endpoint positions had exactly zero numerical displacement. At the smallest strength the last two refinements differed in position by $1.43\,10^{-8}$ and in each true second-jet component by at most $3.10\,10^{-6}$. At strength .30 these quantities were $8.78\,10^{-7}$ and $.000155$.

The [four-quadrant integrator](../scripts/r940_evolve_the_wide_natural_square_of_the_smaller_saddle_with_four_independent_nonanalytic_axis_traces.cpp), [physical development](../scripts/r940_develop_true_wide_characteristic_saddle_disks_preserving_the_four_actual_endpoint_marks.py) and [parameters](../scripts/r940-wide-natural-square-three-independent-strengths-on-the-smaller-saddle.json) reproduce artifact **15987706546**, 365975109 bytes, SHA-256 **87f7bfcd65a465676d082ce4a399626172bcb0911b4cd40489a69a3c9af11471**. It includes the raw Goursat tables, true normals, labels, second forms and six material jets at all nine resolutions and strengths. No terminal placement of these new pieces on the original complete initial metric is established.

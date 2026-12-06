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

The numerical sources use three refinements at each of three distinct trace strengths. Their full scope and outputs will be recorded separately. The uniform proof above applies to all signed trace amplitudes through .006.

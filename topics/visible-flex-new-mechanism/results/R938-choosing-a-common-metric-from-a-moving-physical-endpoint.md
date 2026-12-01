# Choosing a common metric from a moving physical endpoint

Let $M$ be the material sphere. Choose one end $X_*:M\to\mathbb R^3$ and use its first fundamental form $g=X_*^*e$ as the target for the entire physical family. The end used for this choice can be the final physical end. The radius and amplitude hypotheses still use the diameter of the actual initial physical image. During the choice of $g$ the candidate $X_*$ can move. After selecting it, the equality problem on this material surface has a fixed target.

## Applying the two-frame comparison to an endpoint surface

The two-frame quadratic supports in [R935, Section 6 and its two-coordinate extension](R935-a-finite-Cartesian-full-step-after-freezing-the-material-chart.md) already compare an affine trial frame with an affine target frame. Here the reference frame is the tangent matrix of the actual moving wide-end surface at every label. This identifies a single new induced metric and couples its change to all physical times. Use any common material chart. Put the two tangent vectors in the rows of $A$ for $X_*$ and of $B$ for a second physical time. In a finite position step, take the same affine control vector $c$ for both matrices. Their values at $c=0$ are $A_0,B_0$. Set
$$
 L_A=A A_0^T+A_0A^T-A_0A_0^T,\qquad
 L_B=B B_0^T+B_0 B^T-B_0B_0^T .
$$
Choose fixed constants $0\le l<1$ and $u\ge0$ for this trial. Require the two affine, symmetric matrix inequalities
$$
 \begin{pmatrix}(1+u)L_A&B\\ B^T&I_3\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}L_B&\sqrt{1-l}\,A\\ \sqrt{1-l}\,A^T&I_3\end{pmatrix}\succeq0 .
$$
Every control satisfying them gives
$$
 (1-l) A A^T\preceq B B^T\preceq(1+u)A A^T.
$$
Indeed $A A^T-L_A=(A-A_0)(A-A_0)^T$, with the corresponding identity for $B$. Take Schur complements of the displayed $I_3$ blocks. At zero step the Schur complements coincide with the original two Gram comparison margins. Their first differentials include the variation of the entire reference tangent matrix. This applies after congruence by any fixed invertible two-dimensional material frame. The exact margins lost in the upper and lower constraints are respectively $(1+u)(A-A_0)(A-A_0)^T$ and $(B-B_0)(B-B_0)^T$. These identities give a quantitative cost for a simultaneous finite update. Several fixed choices of $l,u$ may be tried separately. Varying $u$ and $A$ together generally destroys affinity of the upper block.

The two comparisons alone allow degeneration of both matrices. A separate lower bound on the reference can likewise be imposed by $L_A\succeq m g_{\rm ref}$ for some old positive material form and prescribed $m>0$. Each of these tests has the same scope as its covered material and time points. For a measured step an exact negative eigendirection of either block gives a scalar affine separating inequality. Rechecking the smallest eigenvalue after a proposed step detects any directions missed by earlier separating planes.

## An endpoint motion with a global position bound

For the rounded strip used by the reversed strong bend, the material coordinates $P=(u,y,h)$ lie in $[-1,1]^3$. In the rounded defining equation, $|h|\le R$ and a lateral excess $v$ beyond a straight face satisfies either $v\le\sigma$ or
$$
 v^2-\sigma v+2\sigma^2/7\le R^2 ,
$$
which gives $v\le R+\sigma$. The stored longitudinal and transverse half-lengths plus $R+\sigma$ are smaller than one. Put $z=(P+1)/2$. The tensor Bernstein polynomials $b_j(z)$ of any common degree $k\ge1$ are nonnegative and sum to one on this entire cube. A field
$$
 U(P)=\sum_j b_j(z)c_j,\qquad c_j\in\mathbb R^3,
$$
satisfies $\sup_M |U|\le e=\max_j|c_j|$. The first two spatial derivatives on the actual curved material are the chain-rule derivatives of this same polynomial. If the patch is viewed through a radial parameter chart, its second derivative includes $dU[D^2P]$.

Add $w(s)U(P)$ to the physical positions. In the reversed family let $s=0$ be the wide end and $s=1$ the compact initial physical end. For example take $w(s)=1-10s^3+15s^4-6s^5$. Its first two endpoint derivatives vanish, $0\le w\le1$, and the compact end is unchanged. At the wide end the new metric is the first form of $X_*+U$. Earlier independent Cartesian corrections at intermediate times can be retained as additional variables. Additional fields with zero endpoint value need no endpoint displacement budget. The tensor-cube restriction supplies increasing spatial freedom under degree elevation. Restrictions of ordinary polynomials approximate ambient $C^2$ fields in $C^2$ on compact cubes after smooth extension, and each such polynomial has a tensor Bernstein representation at a sufficiently high degree. The norm cap is an explicit optional constraint on the chosen end movement.

Suppose the retained compact end (including any separately proposed change to it) has a whole-image diameter upper bound $\bar D$. Suppose its distance from the unshifted wide end has registered material lower bound $a$ and rigid-image lower bound $b$. The new pair has lower bounds $a-e$ and $b-e$. For the first assertion apply the triangle inequality at each common material label and each rigid motion. For the second apply the Hausdorff triangle inequality to the move of the wide image; the pointwise correspondence gives Hausdorff distance at most $e$. Infima over rigid motions preserve both lower estimates. Consequently $a-e\ge3\bar D/10$ and $b-e>0$ suffice for the two endpoint amplitude conditions. The geometric radius required by that initial-diameter bound is $\bar D/10$. Reach of the changed end and all intervening surfaces needs a new all-partner curvature and ball argument. An amplitude transfer uses only positions.

## Freezing one selected form

A sequence of coupled design steps changes the selected target. To pass to a fixed problem, keep the actual selected end and its calculated $C^2$ position function, and let $g_*$ denote its first form. All subsequent refinements are compared to $g_*$. More generally, suppose a later design form $g_c$ obeys $(1-\theta)g_*\preceq g_c\preceq(1+\theta)g_*$ with $0\le\theta<1$ throughout $M$, while a family obeys $(1-l)g_c\preceq h_s\preceq(1+u)g_c$ throughout its covered domain. Multiplication yields
$$
 (1-l)(1-\theta)g_*\preceq h_s\preceq(1+u)(1+\theta)g_* .
$$
This separate estimate specifies the accumulated error when giving a fixed-target result. Numerical improvements while moving the reference provide design data. A complete fixed-metric conclusion also requires the stated bounds on the whole material and time domains.

The earlier [coherent reversed sphere](../computations/request-r938-coherent-compact-initial-sphere-after-the-complete-endpoint-return-20261201.json) kept the wide form fixed. The complete-endpoint convex supports control position amplitudes independently of the present joint differential constraints.

## The two movable physical endpoints of the coherent strip

Write $s=1-t$, with $t$ the physical time. Let $X_s$ denote the received coherent position on the rounded material in coordinates $P=(u,y,h)$. Its wide end $X_0$ uses the true primitive of the degree-40 polynomial velocity and its director. Let $\delta=3/128$. The proposed position, including its values at both ends, is
$$
 Z_s(P)=(1-\delta s^3)X_s(P)
  +\sum_{j=0}^3 B_j^3(s)V_j(P).
$$
Here each $V_j$ contains tensor cubic Bernstein polynomials in $(P+\mathbf1)/2$. At the compact end and intermediate times it also contains concentrated quadratic modes. The four vector coefficient blocks are independent. The wide block has zero concentrated coefficients. All spatial and time parameters describe one position function. In particular the compact end can change after the wide metric has been frozen.

The rounded material lies in $[-1,1]^3$, with $|h|\le R$. On this material and the convex intervening prism the wide-end ambient expression is
$$
 \Psi(u,y,h)=\big(\Re(C(u)+ih e^{-i\alpha(u)}),\,y,\,
                         \Im(C(u)+ih e^{-i\alpha(u)})\big).
$$
The polynomial velocity $C'=P(z)$ has $0\le z\le1$; $0\le\alpha\le a\pi$ and $|\alpha'|\le a/r$, including both constant tails. Use the source parameters $a$, $r$ and $R$, and the stored angle constant used by the primitive. If $P(z)=\sum p_j z^j$, define $V$ as the sum of the real and imaginary absolute values of $p_0-1$ and of every $p_j$ for $j\ge1$. The $u$-column of $D\Psi-I$ has length at most $V+Ra/r$, the $h$-column has length at most $a\pi$, and the $y$-column is zero. A bound $e_1$ on the norms of the wide Bernstein controls bounds the displacement and each of its three directional partials has norm at most $3e_1$. Indeed, a derivative has the nonnegative Bernstein weights of the preceding degree times $3/2$ times consecutive control differences. Hence
$$
 m=1-V-Ra/r-a\pi-\tfrac{21}{4}e_1>0
$$
implies $|Z_0(P)-Z_0(Q)|\ge m|P-Q|$ on the entire material. This follows by integration of the derivative difference from the identity along a straight material-coordinate segment, which is allowed to enter the prism interior. It also bounds every tangent stretch from below and proves that the selected wide-end metric is positive definite. The calculation uses the actual polynomial coefficients as exact dyadics. It gives no reach assertion for the physical image.

For the concentrated fields take pairwise disjoint open source-coordinate balls of radius $1/64$, centered at stored spatial material coordinates of observed high-curvature points. For $z=|v|^2$, $v=64(P-P_i)$, each scalar field is $v_kv_l(1-z)_+^4$, $1\le k\le l\le3$. These functions have continuous second derivatives, vanish with their first derivatives at the center, and their six Hessians there span the symmetric matrices. Their absolute values are bounded by $\max_{0\le z\le1}z(1-z)^4=256/3125$. A displacement upper bound $e_0$ at the compact end is therefore the maximum norm of its broad controls plus $256/3125$ times the largest, over all centers, of the sum of the six local vector norms. Vanishing at touching boundaries makes the same estimate valid for closed supports. The implementation checks disjointness using the actual stored centers. The center value, gradient and second derivative of the total field remain linked to this one position formula at patch transitions.

Let $\bar D$ bound the old compact diameter and let $A,B$ be its two old absolute amplitude lower bounds from the wide end, for the registered material and the images respectively. A translation allows the contraction to be compared about any actual compact-image point. Thus the compact displacement in this comparison costs at most $\delta\bar D+e_0$. The complete new initial diameter and amplitude estimates are
$$
 D_{\rm new}\le (1-\delta)\bar D+2e_0,\qquad
 \delta_{\rm mat,new}\ge A-(\delta\bar D+e_0+e_1),\qquad
 \delta_{E,\rm new}\ge B-(\delta\bar D+e_0+e_1).
$$
The last two comparisons use independent Euclidean registration of the ends and the triangle inequality for their two distance functions. The implemented experiment retains the absolute radius $41/500$ only for candidates whose complete new initial-diameter upper bound is at most $41/50$. It measures the physical curvatures and ordered ball conditions again at both changed ends and the intervening times. A few bounded strong- or weak-curvature observations alone cannot prove a normal tube on the continuous family.

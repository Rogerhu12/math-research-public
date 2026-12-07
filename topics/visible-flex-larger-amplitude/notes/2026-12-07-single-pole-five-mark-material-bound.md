# A single northern pole pays the alternating-height contribution

This is a one-pole corollary to [R1364](../results/R1364-exact-six-mark-displacement-of-a-mixed-spatial-waist.md). It uses the same four material labels and full Euclidean alignment as that result. In place of two fixed axially separated poles, it uses the distance from *one* fixed pole to the center of the moving four points. This suits an asymmetric two-cap surface whose complete northern disk is already present.

Let $P,Q$ be horizontal vectors. For some $z_0,z_1$ consider the cyclically ordered four material positions
$$
 (P,z_0),\quad(Q,z_1),\quad(-P,z_0),\quad(-Q,z_1).
$$
Their positions at the other time are the next entries in this cycle. For a material quarter phase on a half-turn-symmetric polar disk these come from one latitude at labels $q,q+\pi/2,q+\pi,q+3\pi/2$. A fifth material label has the same position $(0,0,z_p)$ at the two times. It suffices that a preliminary common registration of the second configuration gives these positions, because the subsequent minimization ranges over every rigid motion. Let
$$
 H=(z_0-z_1)/2,\quad a=(z_0+z_1)/2-z_p,\quad J=|\det(P,Q)|,\quad
 d_r^2=|P|^2+|Q|^2-2J,\quad d_0^2=d_r^2+4H^2 .
$$
If $J\ge2H^2$ and $\sqrt2\,|a|\ge d_0+2|H|$, the minimum over $U\in O(3)$ and $c\in\mathbb R^3$ of the **maximum** of the five labelled distances is exactly $d_0$. In particular every containing surface has material displacement at least $d_0$ for these two times. When $P=(x,0)$ and $Q=(0,y)$ with $x,y>0$, this is $\sqrt{(x-y)^2+(z_0-z_1)^2}$.

Translate coordinates by the common centroid of the quadruple. Its vertical coordinates alternate $H,-H$; the fixed pole is now $-a e_3$. Choose the horizontal quarter turn $R$ whose sense makes $P$ closest to $Q$ after that turn; when $\det(P,Q)=0$ either sense gives the same answer. For $U\in O(3)$ set $V=R^TU$ and $t=V_{33}=U_{33}$. The horizontal cross-covariance of the quadruple in this cyclic matching is $(QP^T-PQ^T)/2$ on the horizontal plane, namely $\det(P,Q)$ times the positive horizontal quarter-turn matrix divided by two. The mixed horizontal-vertical covariances vanish by the opposite pairs. Consequently the mean squared quadruple error of $Uv+c$ is exactly
$$
 |c|^2+d_r^2+J(2-V_{11}-V_{22})+2H^2(1+t).
$$
This identity holds for all translations since both quadruple means are zero. The singular values of the horizontal block of $V$ are $1,|t|$: its Gram matrix is the identity minus the rank-one outer product of the horizontal part of row three. Thus $V_{11}+V_{22}\le1+|t|$, including for orientation-reversing $U$.

For $t\ge0$ the mean is at least $|c|^2+d_0^2+(J-2H^2)(1-t)\ge d_0^2$. For $t<0$ it is at least $|c|^2+d_r^2$. The pole error is at least $|a|\,|(U-I)e_3|-|c|\ge\sqrt2\,|a|-|c|$. If all five errors were less than $d_0$, the pole would force $|c|>2|H|$ and the quadruple mean would exceed $d_0^2$. This proves the bound in both cases. The alignment $U=R,c=0$ fixes the pole and gives each of the four other labels error exactly $d_0$; this proves sharpness even after optimizing reflections.

For an entire northern patch registered about the same axis one may scan all $s,q$. If all $\det(P,Q)$ have the same weak sign, one horizontal quarter turn gives the pointwise error $d_0(s,q)$ everywhere. If a maximizing orbit satisfies the two displayed inequalities, the minimax on that entire patch equals this maximum. A single qualifying orbit is sufficient for a lower bound, irrespective of the other determinant signs.

The nonmirror high-winding northern calculation reported axial data $(x,z_0)=(.824441401613,1.600358747671)$, $(y,z_1)=(1.436929095317,1.355165667806)$ and $z_p=0$. Substitution gives $J\simeq1.18466$, $2H^2\simeq.03006$, $\sqrt2|a|-d_0-2|H|\simeq1.18494$, and $d_0\simeq.659742996441$. On that sampled northern word the five labels allow an initial closed diameter up to $5d_0\simeq3.2987149822$ for the material requirement; the reported sample ratio was $.22956699$. The algebraic corollary is exact. Those world coordinates and the diameter of the proposed receiver remain numerical until their actual whole-world evaluation is enclosed; the southern weld, positive image distance and uniform reach are separate.

## Reproducible current northern input

The cited numerical northern word is the literal seed in [`r389_two_cap_tail_cold.js`](../computations/reverse_6b811939/r389_two_cap_tail_cold.js), source closure at `828add2004e9f609ac119ee948ee6a9c6eae304b`, before any homotopy update. Its independent Cartesian auditor is [`r389_paired_world.js`](../computations/reverse_6b811939/r389_paired_world.js), with the actual full-radial cap audit in [`r389_cap_tangent.js`](../computations/reverse_6b811939/r389_cap_tangent.js). A closed receiver has not been produced by this input. The finite sampled value is used only to guide the design; the exact corollary above supplies the formula to enclose on the final same body.


# A closed four-turn sphere with two wide isometric saddle disks and a diameter witness

**Status.** Proved for the closed geometric motion and for the metric on its three prescribed pieces. The first form on the connecting annuli and the required quantitative reach of the full sphere remain open.

Keep the full moving material belt $|Y|\le1.04$ of [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md). There is a strong spatial-$C^2$ motion of a single closed embedded sphere retaining that exact belt and two exact isometric saddle disks of material radius $6/5$. The entire initial sphere has diameter $D_0\le9.962$. At the final time the material displacement modulo the full Euclidean group exceeds $2.04$ and the whole-image Hausdorff displacement modulo that group is at least $.139$. Each disk has reach at least $32/9$, including the boundary. The signed unit normal products of all three prescribed pieces are regular, individually injective and mutually disjoint over the full time interval.

## The two disks

Set $R=6/5$, $k=1/36$, $a(t)=1/8+(2/9-1/8)t$, $b(t)=-k/a(t)$ and $H(t)=4.35+.77t$, for $0\le t\le1$. Write $I_c(v)=\int_0^v\sqrt{1-(k+c^2)s^2}\,ds$. Use the new physical disk
$$
 S_t(x,y)=\left(I_a(x),I_b(y),H(t)+\tfrac12(ax^2+by^2)\right),\qquad x^2+y^2\le R^2 .
$$
The second disk is $J S_t$, where $J$ is rotation by a quarter turn about the vertical axis followed by reversal of the vertical coordinate. Both have an exact open extension across their material boundary. In particular $|a|,|b|\le M=2/9$ and $(k+M^2)R^2=1/9$. Their common first form and curvature are
$$
 g=dx^2+dy^2-k(x\,dx+y\,dy)^2,\qquad K=-k/(1-k(x^2+y^2))^2 .
$$
Indeed $S_x=(A,0,ax)$ and $S_y=(0,B,by)$ with $A=I_a'(x),B=I_b'(y)$. Their Gram determinant is $Q=1-k(x^2+y^2)$ and their upward normal is $(-axB,-byA,AB)/\sqrt Q$. The mixed second form vanishes and its diagonals are $aB/(A\sqrt Q),bA/(B\sqrt Q)$. These Cartesian formulas include the pole.

Put $u=I_a(x)$ and $v=I_b(y)$. The graph domain is the sublevel $(I_a^{-1}(u))^2+(I_b^{-1}(v))^2\le R^2$ and is convex. Each summand has second derivative $2/A^4$ or $2/B^4$. The graph height $f$ has gradient $(ax/A,by/B)$ and Hessian $\operatorname{diag}(a/A^4,b/B^4)$. Consequently
$$
 |\nabla f|\le MR/\sqrt{8/9}=\sqrt2/5,\qquad
 \|\nabla^2 f\|\le M/(8/9)^2=9/32 .
$$
For any closest disk point $P=(u_0,v_0,f_0)$ to an exterior point $P+d\xi$, take $d>0$, $|\xi|=1$. Given a second point $Q'$ above a domain vector $w=(u-u_0,v-v_0)$, convexity allows the graph variation over the segment in direction $w$. The first variation at its initial end gives $(\xi_h+\xi_z\nabla f_0)\cdot w\le0$, also at boundary points and for conormals. Taylor's formula gives $\xi\cdot(Q'-P)\le(9/64)|Q'-P|^2$. Expansion of $|P+d\xi-Q'|^2$ excludes another nearest point whenever $d<32/9$. Compactness gives existence. The same Taylor estimate for either unit surface normal, with absolute value, shows the two signed unit products are injective on each disk. Their differentials are regular since the principal curvatures obey $|\kappa_i|\le9/32$ by the graph bounds.

The entire signed unit product on either disk has horizontal radius at most $6/5+\sqrt6/9<1.473$ using $|N_h|=|\nabla f|/\sqrt{1+|\nabla f|^2}$. R1789 bounds the corresponding belt product outside horizontal radius $1.52$. There is also strict distance between the ordinary unit neighborhoods. For the exact belt use the R1777 local coordinates $u=c(X-d/2)-sY$, $v=s(X-d/2)+cY$ in each turn after resetting $X$ to its local sector. Its height is
$$
 c h v-\sqrt2 s\,m(u)=hY+s(hu-\sqrt2 m(u)),\qquad |u|\le S .
$$
Here $c^2+s^2=1$, $h\in[0,1]$, $|s|\le1/\sqrt2$. The odd function $\sqrt2 m(u)-hu$ is nondecreasing because $m'=\cos\phi$, $|\phi|\le B$, $\cos B=h/\sqrt2$. Its absolute value is at most $\sqrt2 M_b-hS$, where $M_b=m(S)\le\sin(B-\epsilon/2)+\epsilon\le1.0002$ and $\epsilon=.0002$. Thus the turn height has absolute value at most $2.0402$ for $|Y|\le1.04$. The panels have constant height at fixed $Y$, agreeing at their ends. Disk heights have absolute value at least $4.35-MR^2/2=4.19$. The belt-disk distance is at least $2.1498$ and the two disks have distance at least $8.38$.

## An actual closed completion with a controlled initial size

Use the smooth closed sphere of [R1781](R1781-smooth-geometric-caps-and-two-rigid-curved-polar-disks-on-the-four-turn-belt.md) immediately before its optional small curved polar graphs are inserted. It retains correctly labelled planar patches about $(0,0,\pm(1+L_t))$, one on each complementary disk of the exact belt. Its initial image lies in the ball of radius $4.981$, by its explicit $.001$ smoothing allowance on the original $4.98$ ball. In each positive planar patch register the material coordinates on $D_R$ by $(x,y)\mapsto(\delta x,\delta y,1+L_t)$ for a fixed $\delta>0$ small enough to extend slightly past $R$. Use the $J$-image registration on the other patch.

Join this upper registered graph to $S_t$ by affine interpolation of its three coordinate functions in a parameter $\lambda\in[0,1]$. Each horizontal coordinate is strictly increasing in its own material variable, so these are embedded graphs, including on slightly enlarged disks. Their horizontal radii are at most $R$ on the stated disks and all upper heights are positive. Use their $J$-images below. The two graph families remain disjoint inside the cylinder of radius $1.21$, uniformly separate from the prescribed belt. At $t=0$ the graph interpolations have norm below $4.70$: $1+L_0<3.16$, each initial target has horizontal radius at most $1.2$ and height at most $4.51$, and the ball is convex. The same strict room persists under a sufficiently small enlargement of the disks.

Extend the $\lambda$-velocity of each graph to a smooth ambient vector field depending on $(t,\lambda)$. For instance, use the horizontal inverse maps of the enlarged graphs, a material cutoff equal to one on $D_R$, and a cutoff in vertical distance from each graph. Compactness allows the fields to be supported inside that cylinder, in disjoint upper and lower neighborhoods, and inside the $4.70$ ball when $t=0$. Their $\lambda$-flows carry every original disk label to its designated saddle point. Apply the resulting diffeomorphism to the whole sphere at each $t$. It fixes the entire belt and a neighborhood thereof. The initial flow acts inside the $4.70$ ball and fixes its exterior, so it preserves containment of the initial *whole* sphere in the $4.981$ ball. The material pieces match the adjoining annuli through both jets. The quarter-turn reflection symmetry can be retained by choosing the R1781 cutoffs and radial smoothing invariant under its finite group, and using equivariant fields here. The upper disk itself is invariant under the half turn with material map $(x,y)\mapsto(-x,-y)$. The two free annuli consequently reduce to one problem with this half-turn symmetry.

The smooth family of embeddings gives some positive uniform reach by the tubular neighborhood theorem and compactness in the strong spatial-$C^2$ topology. Our numerical lower bound on disk reach and the unit belt tube apply to the prescribed material pieces. The ambient flow provides no comparable quantitative reach estimate on the free annuli. The belt's two original opposite labels still give $\delta_{\rm mat}>2.04>.2D_0$. The terminal disk centers have separation $10.24$. Any isometric placement of the initial image has diameter at most $9.962$. Since a Hausdorff perturbation by $d$ changes diameter by at most $2d$, the claimed whole-image bound follows, allowing improper Euclidean motions as well.

## Boundary data still required on one annulus

The metric of a collar of the full disk rim is $(1-kr^2)dr^2+r^2dq^2$. In inward physical arclength $s$ at $r=R$, $r_s=-5/\sqrt{24}$ and $r_{ss}=kR/(1-kR^2)^2$. The outside rim of the upper annulus is the closed material geodesic $Y=1.04$ on the original belt. Any smooth completion with these exact boundary jets has signed total Gaussian curvature $5\pi/\sqrt6$ on that annulus. Indeed the disk contributes $2\pi(1-1/\sqrt{1-kR^2})$ by its displayed curvature and area form, while the entire upper cap ending at a geodesic has Gauss--Bonnet integral $2\pi$. These data specify a new fixed metric on the two wide polar disks and a true closed target. The intervening annular first form still has to be made constant in material coordinates throughout the motion, together with a full normal tube of radius $.1D_0$ and fixed-object refinement.

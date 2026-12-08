# R1409. The exact ambient quotient for a material quarter turn on a planar-mirror double

**Proved under the actual labeled symmetry and embedding hypotheses below.** This evaluates the entire material quarter-turn error, including all internal latitudes. It does not assert the existence of a qualifying macro-thick closed input.

Write $L=\pi/2$. Let $F(s,q)$ be an embedded material sphere, with longitude $q\bmod 2\pi$, signed meridian coordinate $-S\le s\le S$, and one point at each pole. Center three perpendicular ambient mirror planes at their intersection $O$. Choose the horizontal coordinate signs so that the material first quadrant at $s>0$ has positive $x,y$. Assume the following **actual equivariances** about $O$: the material maps $q\mapsto -q$, $q\mapsto\pi-q$, and $s\mapsto-s$ act on the world by changing the signs of $y,x,z$, respectively. These hypotheses concern the labeled world. A radial metric alone does not supply them.

Define the unnormalized material error between the snapshots $F(s,q)$ and $F(s,q+L)$ by
$$M=\inf_{A\in O(3),\,a\in\mathbb R^3}\sup_{s,q}|F(s,q+L)-A F(s,q)-a|.$$
For $O$ as origin, write the two positions as $(P,z),(Q,w)$, $P,Q\in\mathbb R^2$. Then
$$
 M=\max_{s,q}\sqrt{|P|^2+|Q|^2-2\det(P,Q)+(z-w)^2},\qquad
 D=2\max_{s,q}|F(s,q)-O|.
$$
The quarter turn $R(x,y,z)=(-y,x,z)$ about the common polar axis attains the infimum. Reversing the horizontal coordinate orientation replaces $R$ by its inverse in the corresponding coordinates.

**Orbit lower bound.** Fix a material pair. Take four points at $q+iL$, $i=0,1,2,3$, and their four waist-reflected mates. The horizontal cycle is $P,Q,-P,-Q$ with heights $z,w,z,w$ in the first group and the opposite heights in the other group. The target advances this cycle by one place. Both lists have centroid $O$. With centered coordinates the mean squared residual of an arbitrary rigid motion is exactly
$$
 |a|^2+|P|^2+|Q|^2+z^2+w^2
 -(A_{21}-A_{12})\det(P,Q)-2A_{33}zw .
$$
This follows by averaging the horizontal dot products $(Q\cdot AP-P\cdot AQ)/2$ in the horizontal block of $A$. Reflection in $z$ cancels the cross terms with its vertical block. Thus the worst residual squared is at least $|P|^2+|Q|^2-2|\det(P,Q)|+(|z|-|w|)^2$. This assertion includes arbitrary translations and improper orthogonal motions. Repeated points on the fixed sets may be counted with multiplicity.

**One sign for every pair.** At any interior point of the material first quadrant off the waist, $x=0$ would identify the distinct points $q$ and $\pi-q$ through their ambient reflection, contradicting injectivity. The identical argument applies to $y$ and to $z$ on a material hemisphere. Connectedness fixes their signs, and the positive choice for $x,y$ is available globally. For $0<q<L$ write $F(s,L-q)=(x',y',z')$ so $P=(x,y)$ and $Q=(-x',y')$. Hence $\det(P,Q)=xy'+yx'>0$ and $zw\ge0$. Advancing both entries by $L$ leaves the determinant unchanged, since $\det(Q,-P)=\det(P,Q)$. The opposite hemisphere has the same horizontal coordinates. Continuity covers axes and poles. Consequently $R$ reaches the orbit lower bound at every material point simultaneously. The group also contains $F(-s,q+\pi)-O=-(F(s,q)-O)$, giving the diameter identity by taking antipodes of a farthest point.

**Single-quadrant world scan.** For $0\le s\le S$, $0\le q\le L$, substitute the actual centered world coordinates at $q$ and $L-q$ into
$$M=\max\sqrt{(x-y')^2+(y-x')^2+(z-z')^2}.$$
The mirrored pairs use the same material latitude. In particular, a mirror-axis pair contributes $\sqrt{(x_0-y_L)^2+(z_0-z_L)^2}$. No axis maximization assumption is used. A full quadrant is still needed for $D$. The simple reader evaluates these maxima on an evenly spaced closed angular grid. For an established embedded double this is a discretization of the exact quotient. On an open or mismatched half it measures the formal reflected data. With extra marked patches that break these equivariances, a preserved witnessing eight-point orbit still gives its lower bound; the full equality uses the stated symmetry.

If $|F_s|\le u$, $|F_q|\le v$ uniformly, and the grid includes both boundaries with largest spacings $h_s,h_q$, set $H=(u h_s+v h_q)/2$. For exact arc-length radial isometries one can take $u=1$, $v=\sup r$. With each centered grid position within Euclidean error $\eta$, the exact quantities lie in $[M_{grid}-2\eta,M_{grid}+2(\eta+H)]$ and $[D_{grid}-2\eta,D_{grid}+2(\eta+H)]$, intersected with the nonnegative reals. The same estimate applies to paired positions because $q\mapsto L-q$ preserves the grid. It provides a direct full-domain test when the world and its derivative bounds are controlled. Pure angular reparametrization of a static input preserves its image; an image-changing movie still needs its additional construction on that same input.

The pure reader is [whole_quarter_material_scan.js](../computations/reverse_6b811939/whole_quarter_material_scan.js). Its input is one centered physical quadrant per latitude, with no change to the material chart, metric or surface. Run `node whole_quarter_material_scan.js < /tmp/actual-world-quadrants.json`; this temporary input is generated by the actual candidate's world development. Grid values retain their finite-sampling scope. The original diameter normalization and image-change requirement are unchanged.

## An intrinsic bound on which latitudes can supply a material mark

For this section let $F$ also be a $C^2$ isometric immersion of a smooth rotational metric $dt^2+r(t)^2dq^2$ with a regular pole at $t=0$. The physical vertical axis and $R$ are as above. Choose an oriented orthonormal basis in the material pole tangent plane, and write the radial geodesics as exponential images of its unit vectors $(\cos q,\sin q)$. The differential $dF$ at the pole is a linear isometry of this plane onto the physical horizontal tangent plane. Horizontal tangency follows also from the two transverse material meridian mirrors and their two ambient fixed planes. With the coordinate signs chosen by the interior first quadrant, this linear isometry intertwines increasing $q$ by $\pi/2$ with the same $R$. Thus the two initial Darboux frames along $q+\pi/2$ and along the $R$-image of $q$ agree. This uses isometry and regularity at the pole; the general mirror embedding hypotheses alone do not fix the initial unit tangent as a function of the material angle.

Suppose $\|S\|_{op}\le C$ everywhere. Let $K(t)$ be the Gaussian curvature. Define
$$ b(t)=\begin{cases}C-K(t)/C,&K(t)>0,\\2C,&K(t)\le0.\end{cases} $$
For every $q$,
$$ |F(t,q+\pi/2)-RF(t,q)|\le\int_0^t(t-u)b(u)\,du $$
in the centered frame. Indeed the radial geodesic carries the parallel tangent frame $U=F_t$, $T=F_q/r$. In the physical orthonormal frame $(U,T,N)$ its derivatives are $U'=\ell N$, $T'=mN$, $N'=-\ell U-mT$. Writing the frame matrices as $A_i'=A_i B_i$, one has $\|B_1-B_2\|_{op}=\sqrt{(\ell_1-\ell_2)^2+(m_1-m_2)^2}=|(S_1-S_2)e_1|$. Here the two second forms are expressed in the same abstract ordered pair of parallel tangent directions. If $K>0$ on the circle, its connectedness and continuity give the same definiteness sign everywhere. Its two principal curvatures have absolute values in $[K/C,C]$. The difference of two self-adjoint matrices lying between the same scalar bounds has norm at most the width $C-K/C$ of that interval. At other circles the triangle inequality gives $2C$. Duhamel's formula, with orthogonal propagation on both sides, gives $\|A_1(u)-A_2(u)\|\le\int_0^u b(v)dv$. Integrating the tangent difference from the common pole gives the claim.

In a positive round-metric polar piece $K=k$ the upper bound is $(C-k/C)t^2/2$ irrespective of the actual shape of that piece. Thus with $\operatorname{reach}\ge D/10$ a latitude of this piece can supply $M>D/5$ only if $t>\sqrt{(2D/5)/(10/D-kD/10)}$ when the denominator is positive. If it vanishes, every such pair there agrees under $R$. Separately, at the plane mirror waist all unit meridian tangents point along the same vertical direction. So $M(s)\le M(0)+Cs^2$ with $s$ the arc distance from that waist. These bounds apply to a genuine common radial metric and global curvature budget. They provide conditional search bounds on incomplete computed shapes.


## Half-sector motion for other dihedral orders

Replace the two meridian mirror hypotheses by a genuine labeled dihedral action of order n≥3. Put h=π/n. The material reflections q↦−q and q↦2h−q act as the physical vertical mirrors at angles0 and h, and the waist reflection changes the sign of z. Orient the fundamental material sector to the physical sector0≤arg(x+iy)≤h. This is the standard faithful sector correspondence; it must hold for the actual world. Let R_h be the physical rotation through h.

Then the exact ambient quotient of q↦q+h is
\[
 M_h=\sup_{s,q}|F(s,q+h)-R_hF(s,q)|.
\]
If n is even, the same central-inversion argument gives D=2sup|F−O|. For odd n the quotient identity still holds, but this diameter identity is not asserted.

To prove the quotient, fix P,z and Q,w at q,q+h and take their2n alternating rotated images, followed by the waist-reflected mates. Translation again contributes |a|² to the mean squared residual. For n≥3 the rotation average of a real horizontal block of A∈O(3) is αI+βJ. With complex horizontal coordinates p,q, its averaged target/source correlation is
\[
 \tfrac12(q\bar p+e^{2ih}p\bar q)=e^{ih}c,\qquad
 c=\operatorname{Re}(e^{-ih}q\bar p).
\]
The resulting mean squared residual is
\[
 |a|^2+|P|^2+|Q|^2+z^2+w^2
 -2c(\alpha\cos h+\beta\sin h)-2A_{33}zw.
\]
Orthogonality gives αcos h+βsin h=tr(R_{−h}A_{xy})/2≤1 and |A33|≤1. Embedding and the actual mirrors keep the paired points in successive sectors: their horizontal angular difference is between0 and2h. Thus c≥cos(h)|P||Q|≥0. The paired heights have the same sign, so zw≥0. The mean squared error is therefore at least
\[
 |P|^2+|Q|^2-2c+(z-w)^2.
\]
One R_h simultaneously attains this bound at every orbit point. Taking the supremum proves the formula for all rotations, improper orthogonal maps and translations.

In one fundamental sector, pair F(s,q)=(x,y,z) with F(s,h−q)=(x',y',z'). The residual equals
\[
 \big[(x-\cos h\,x'-\sin h\,y')^2
 +(y-\sin h\,x'+\cos h\,y')^2+(z-z')^2\big]^{1/2}.
\]
The same position-error and grid-coverage estimates as above apply. For a pure fourfold word use n=4,h=π/4; a mixed twofold word has no automatic fourfold equivariance. The polar Duhamel bound extends to any phase h if the pole tangent is intertwined with R_h by the genuine radial metric, since its frame-difference estimate is independent of the phase.

### Convex horizontal latitudes cannot supply a D4 half-sector macro mark

Let a simple convex planar latitude γ(t), parametrized by arclength, have total length P and γ(t+2L)=e^{2ih}γ(t), where L=P/(2n). Its oriented tangent angle is monotone and turns exactly2h over2L; over any L it therefore turns between0 and2h. Put
\[
 a=\int_t^{t+L}T(v)\,dv,\qquad b=\int_t^{t+L}T(v+L)\,dv.
\]
Then a+b=(e^{2ih}−1)γ(t), and
\[
 \gamma(t+L)-e^{ih}\gamma(t)=\frac{e^{ih}a-b}{1+e^{ih}}.
\]
Each paired tangent obeys |e^{ih}T(v)−T(v+L)|≤2sin(h/2), so the entire longitude range satisfies
\[
 \sup_t|\gamma(t+L)-e^{ih}\gamma(t)|\le L\tan(h/2)
 \le\frac{\pi}{2n}\tan\!\frac{\pi}{2n}\operatorname{diam}\gamma.
\]
For the last inequality, the variation of a convex curve's projection in a fixed direction is twice its width. Integrating |T·u| over directions gives P=∫₀^πwidth(θ)dθ≤πdiam γ. This also covers non-strict convexity by continuity.

At n=4 this is π(√2−1)diam(γ)/8<.163diam(γ). Thus every horizontal convex latitude of an exact radial-metric D4 body supplies less than.2D under the half-sector phase, including off-axis points. A successful witness at this phase must use a nonplanar or nonconvex latitude. This statement is about the specified half-sector phase; it does not silently exclude other phases or other symmetry classes.

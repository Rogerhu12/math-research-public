# R798. A finite isometric Bour annulus with a closed material section, a large stroke and linked edges

## 1. A new input

Lengths below are in units of a positive common scale $c$; take $c=1$. Put $a=.13$, $b=.38$, $V=1.28$, $0\le t\le\pi/2$, and $h=.29\sin^2t$. The annulus has material coordinates $w\bmod 2\pi$ and $-V\le v\le V$. Define
$$
 r=1+a\sin2w,\qquad z_0=b\sin w,\qquad
 \tau=(\pi/2)\cos w,\qquad E=(r')^2+(z_0')^2.
$$
$E>0$ everywhere. At time zero, cylindrical coordinates of the image are $(r,\tau+v,z_0)$. In $(r,Z)$ its central trace has one transverse crossing. Its two branches have different spatial angles. This crossing is useful for both closure equations, and its framing changes what can be attached to the two edges.

Define a fixed metric on this annulus by
$$
 g=E\,dw^2+r^2(dv+\tau'\,dw)^2.
$$
We construct a family having this metric exactly, with both section periods zero, whose unaligned Hausdorff displacement exceeds $.533$, while its initial diameter is below $2.385$. Its endpoint annuli are noncongruent. It has no fixed material open patch. Its edges have absolute linking number one. Sections 6 through 8 distinguish three completions to genuinely closed embedded tori and give their different metric and grip conclusions. No completion below meets every requirement of the topic.

## 2. The real frequency and both periods

Set $s=w-\pi/2$ modulo $\pi$ in $[-\pi/2,\pi/2]$. Where $r'\ne0$ put
$$
 U(s)=(1-h^2/r^2)\left[1+\frac{b^2}{4a^2}\frac{\sin^2s}{\cos^22s}\right],\qquad
 \omega^{-2}=\min U,\qquad \rho=\frac{\sqrt{r^2-h^2}}{\omega}.
$$
At a zero of $\cos2s$ the limit is $+\infty$. There is one nondegenerate minimum $s_h$ per half period, and
$$
 |s_h|<.015,\qquad 1\le\omega<1.062,\qquad
 0\le (1-\omega^{-2})-h^2 < .045h^4\quad(h>0).
$$
Here are bounds establishing these statements without sampling. Outside $|s|<.25$, the lower bound $(1-h^2/.87^2)(1+2.13\sin^2(.25))$ exceeds $1-h^2=U(0)$. Check the two endpoints $h^2=0,.0841$ since both sides are affine. Inside that interval write $f=\sin s/\cos2s$, $P=1+b^2f^2/(4a^2)$ and $G=1-h^2/r^2$. We have $|f|<.283$, $|f'|<1.42$, $f'\ge\cos(.25)$, and $ff''\ge0$. For the last sign, on the positive half use $f''=\sec(2s)[-\sin s+4\cos s\tan2s+4\sin s(\tan^22s+\sec^22s)]$ and reflect. Hence $P\le1.173$, $|P'|<1.8$ and $P''>3.99$. Direct differentiation with $.87\le r\le1.13$, $|r'|\le.26$, $|r''|\le.52$ gives $G>.888$, $|G'|<.067$, $|G''|<.194$. The product has $U''>3.07$. Since $|U'(0)|=4ah^2$, the stated estimates follow from the mean value theorem and the strong convexity quadratic at zero; $\min U\le 1-h^2$ gives $\omega\ge1$. The minimizing station is real analytic in $h$ on a neighborhood of the closed parameter interval by the implicit function theorem.

Define the signed square root
$$
 (Z')^2=(1-h^2/r^2)E-(r')^2/\omega^2.
$$
On $0\le w<\pi$ take the positive sign below $\pi/2+s_h$ and the negative sign above. Extend with $Z'(w+\pi)=-Z'(w)$. The zero is regular for the signed derivative. Indeed on $|s|<.24$
$$
 Z'=-|r'|(s-s_h)\sqrt{\int_0^1(1-y)U''(s_h+y(s-s_h))\,dy}.
$$
Away from that strip the radicand is strictly positive, including the zeros of $r'$. Thus the signed function and its derivatives are smooth in both material and phase. Put $\chi'=-h Z'/(\omega\rho^2)$. This derivative is also antiperiodic. For either derivative $p$ take the primitive $-\tfrac12\int_w^{w+\pi}p(x)\,dx$. It has the prescribed derivative, is antiperiodic and hence periodic over $2\pi$. Use the resulting primitives $Z,\chi$. They equal $z_0,0$ at time zero. The actual two spatial periods in the section direction both vanish.

The field in Cartesian world coordinates is
$$
 F_h(w,v)=\big(\rho\cos\phi,\rho\sin\phi,Z+h(\tau+v)\big),\qquad
 \phi=\chi+\omega(\tau+v).
$$
Before the material change $V_*=v+\tau$, the two coordinate derivatives have squared lengths $E,r^2$ and scalar product $\rho^2\omega\chi'+hZ'=0$. For the first length use $\rho'=rr'/(\omega\sqrt{r^2-h^2})$ and $\rho^2(\chi')^2+(Z')^2=r^2(Z')^2/(r^2-h^2)$. This proves all three rows of $g$, including at $h=0$ and at the moving zeros. It gives an immersion and continuity into strong $C^2$ on the entire compact annulus.

## 3. A spatial embedding through the finite endpoint

Set $e=h^2/r^2$, $\delta=1-\omega^{-2}$, $\gamma=(2a/b)^2<.469$, and $u=|\sin s|$. The bound $|r^{-2}-1|\le.733u$ follows by writing $r=1-a\sin2s$. Therefore $|\delta-e|\le .045h^4+.733h^2u$, while $e<.112$. The normalized square of $Z'$ differs from $(1-e)u^2$ by at most $.0291u+.00015$. The upper square is at most $(u+.015)^2$; the lower is at least $(.94u-.025)^2$ for $u\ge.045$. Else use $u<.045$ and the upper estimate. Opposite signs from $z_0'$ occur only for $u<.015$, when even the sum of magnitudes is at most $.045b$. These bounds give $\|Z'-z_0'\|_\infty\le .085b$ and $\|Z-z_0\|_\infty\le\pi(.085b)/2<.051$.

The screw invariant in a lifted angular chart is $j=Z-(h/\omega)\chi$, with $j'=Z'/(1-e)$. Its normalized square differs from $u^2/(1-e)$ by at most $.0371u+.000191$. The upper bound lies below $(1.062u+.018)^2$, and the lower exceeds $(u-.03)^2$ for $u\ge.05$. The remaining small and opposite-sign intervals satisfy the same absolute error bound as above. Hence
$$
 |j'-z_0'|\le .085b,\qquad |j-z_0|<.134b.
$$
We must justify using a lifted, rather than a circle-valued, angle. Put $k_m=(.87^{-2}+1.13^{-2})/2<1.053$. The antiperiodic function $\chi+h\omega k_m j$ has derivative of absolute value at most $.27h\omega(1.085b)$ since $\chi'=-h\omega j'/r^2$ and the half-range of $r^{-2}$ is below $.27$. Its absolute value is below $.054$. Cauchy-Schwarz applied to the cosine in $\tau$ and the sine in $z_0$ gives
$$
 |\omega\tau+\chi|\le
 \omega\sqrt{(\pi/2)^2+(h k_m b)^2}+.134 h\omega k_m b+.054 <1.746.
$$
Thus $|\phi|<1.746+1.062(1.28)<\pi$. Every image is in a single fixed slit angular chart, so actual coincidences have exactly equal lifted $j$.

Equal radii imply either identical labels, antipodal labels, or labels related by the reflections $w'=\pi/2-w$, $3\pi/2-w$ modulo $2\pi$. For either reflection, the unperturbed height difference is, up to sign, $\sqrt2 b\sin(w-w_*)$ with its zeros at the fixed labels. At distance at least $\pi/4$ from those labels the absolute difference is at least $b$; the perturbation is below $.268b$. In the intervals of radius $\pi/4$ about the fixed labels the derivative of this difference has constant sign and magnitude at least $b$, while its perturbation is at most $.17b$. The only surviving equalities are the fixed labels themselves. Antipodal equality requires $j=0$. The bounds give $|\sin w|<.134$, and strict derivative sign near $0$ and $\pi$ gives exactly one root near each. At such a root $|\chi|<.054$. The angular separation of the central points is $2|\omega\tau+\chi|$, between $\pi\sqrt{1-.134^2}-.108>3.00$ and $1.062\pi+.108<3.445$. Its distance from $2\pi\mathbb Z$ exceeds $2.83$, while the two sector intervals overlap only if this distance is at most $2\omega V<2.72$. For identical $w$ the lifted angle strictly increases with $v$. This proves injectivity, including the edges and phases $0,\pi/2$. The strict inequalities also give a common, slightly enlarged closed $v$ interval on which this is an embedding.

## 4. Displacement, congruence, local curvature, and the grip

At $h=.29$ choose $v=1.28$ and $w=\arctan(b/(.29\pi/2))$. The world height is at least $.29(1.28)+\sqrt{b^2+(.29\pi/2)^2}-.051>.913$. Initially every point has height at most $.38$. The initial diameter is at most $\sqrt{(2.26)^2+.76^2}<2.385$ and at least $2(1.13)\sin(1.28)>2.147$, by taking both sector endpoints at a maximum of $r$. Thus the bare annulus passes the raw displacement ratio.

For the intrinsic metric use sectional arclength $dl=\sqrt E\,dw$ before the $v+\tau$ shift. The Gaussian curvature $K=-r_{ll}/r$ depends only on $w$. It vanishes at $w=\pi/2$ and is positive at $w=\pi/4$, so analytic nonconstant $K$ has regular level arcs. Those arcs are circle pieces at $h=0$ and helices of nonzero torsion at $h>0$. A Euclidean congruence would preserve regular level arcs and their torsion. Hence the endpoint images are noncongruent, and their distance modulo rigid motions is strictly positive by compactness of bounded translations and the orthogonal group. On the other hand every nonempty open material patch contains a genuine $v$ segment. Its torsion change prevents any phasewise Euclidean normalization from making this open patch fixed. A material grip requires an additional piece.

At phase zero the larger meridian curvature has absolute value
$$
 \frac{2ab\sqrt{1-x}(1+2x)}{[4a^2(1-2x)^2+b^2x]^{3/2}},\qquad x=\cos^2w.
$$
The denominator before the $3/2$ power is $.0676-.126x+.2704x^2>.05290$. The numerator is at most $2ab\sqrt2$. Thus its magnitude is below $11.6$; the circular curvature is at most $1/.87$. The earlier different trial $a=b=.10$ has meridian curvature $8a/b^2=80$ at $x=1/2$, where $r'=0$, $|r''|=4a$ and $|z_0'|=b/\sqrt2$. The present all-phase normal tube is not established at the threshold from this initial curvature computation.

## 5. What the two edges can bound

Use the single slit chart above with projection to $(r,Z)$ at $h=0$. Both oriented boundary components project onto the same immersed closed curve, with a single transverse double point at $w=0,\pi$. Shift the projected curve of one component by a sufficiently small smooth in-plane normal push. The shifted component is ambient isotopic to the original, since the components are compact disjoint. In disjoint small parameter neighborhoods of the two crossing labels there are exactly two mixed crossings by transversality. There are no others: in the injective local strips away from the double point the normal push is disjoint from its centerline; on the complementary separated pairs use compactness. The angle coordinate of the high branch exceeds that of the low branch even on opposite edges, since $\pi-2V>0$. Thus the overstrand direction and the understrand direction follow the same two projected tangents at both mixed crossings, up to small perturbation. Their oriented signs agree. The signed crossing formula for two disjoint knots gives linking number of absolute value one. The computation in the slit chart computes the usual ambient linking number: a compact bounding singular chain for either component can be chosen in that chart, which is diffeomorphic to $\mathbb R^3$, and its intersection number is unchanged by inclusion. Embedded isotopy in $h$ preserves that number.

Disjoint embedded disk caps would force linking number zero. Consequently a completion on the other side by two separate disks is impossible. A connecting annulus is possible, with genus one after closure.

## 6. An embedded double-periodic torus with one full metric row in the complementary annulus

Write $p=F_h(w,V_*)$, now using $V_*$ for the original bounded material $v$ itself. Its unit normal $n$ is obtained from $F_w\times F_v$. Reversing that normal everywhere is harmless. Except for the rigid screw motion all these quantities are independent of $V_*$. On the signed normal chart $T=p+qn$ the ambient metric is
$$
 dq^2+g_{ij}\,du^i du^j-2q b_{ij}\,du^i du^j+q^2 c_{ij}\,du^i du^j,\qquad
 b_{ij}=n\cdot F_{ij},\quad c_{ij}=n_i\cdot n_j .
$$
Here $u=(w,V_*)$, with the original angular shift retained. At fixed $w$ this becomes $dq^2+A_h(w,q)dV_*^2$ with $A_h=r^2-2q b_{vv}+q^2c_{vv}$. All sufficiently small signed $q$ on the slightly enlarged annulus form a one-to-one chart, uniformly in phase. Indeed the Jacobian at $q=0$ is nonzero; failure at $q_k\to0$ with distinct base points would limit to a collision on the compact enlarged annulus, which is embedded. For base points tending to the same point use the inverse function theorem also retaining $h$ as a coordinate in the enlarged map. Use its domain slightly beyond each compact material boundary before applying this argument. This proves a positive uniform width, without making it a target-scale numeric width.

Put $S(s)=10s^3-15s^4+6s^5$, $\beta=\pi S$, $I_c(s)=\int_0^s\cos\beta$, $I_s(s)=\int_0^s\sin\beta$, $k=I_s(1)>0$. Symmetry gives $I_c(1)=0$, $I_c(s)>0$ on $(0,1)$ and $I_s(1-s)=k-I_s(s)$. At each $w$ join the four following physical pieces in the $(V_*,q)$ chart:

1. The segment $q=0$ from $-V$ to $V$.
2. $(V+10dI_c(s)/r,\ dI_s(s))$, $0\le s\le1$.
3. The segment $q=kd$ from $V$ to $-V$.
4. $(-V-10dI_c(s)/r,\ d[k-I_s(s)])$, $0\le s\le1$.

All cap interiors are disjoint from the segments and from each other. Curvature vanishes at all four joins in this normal-coordinate plane, and the joins are regular after arclength parametrization. In fact the transverse displacement relative to the adjacent straight line is $O(\operatorname{distance}^4)$ at the join; the composite has matching derivatives through order three. Dependence on $w,h$ is smooth along each side and the same matching holds in material coordinates. Their total true length is
$$
 L_h(w,d)=2Vr+2V\sqrt{A_h(w,kd)}
 +2d\int_0^1\sqrt{100\cos^2\!\beta(s)\,A_h(w,dI_s(s))/r^2+\sin^2\!\beta(s)}\,ds .
$$
The expression extends smoothly as a signed function of $d$ through zero, whether or not negative $d$ is used as a physical length. There $L_h=4Vr$. Since $|b_{vv}|/r\le |F_{vv}|/r=\omega\sqrt{1-h^2/r^2}<1.062$, the possibly negative contribution to $\partial_d L_h(w,0)$ from the return straight segment has magnitude below $2V(1.062)$. The two bent ends contribute at least $20\int_0^1|\cos\beta|>9$: on each outer quarter $|\cos\beta|\ge\cos(\pi S(1/4))>.94$. The total derivative exceeds $6.28$, uniformly. Fix a sufficiently small positive $d_0$. The equation $L_h(w,d)=L_0(w,d_0)$ has a unique small positive solution smooth and periodic in $w$ and smooth in $h$, with $d=d_0$ at zero. This follows from the implicit function theorem about the entire compact $d=0$ locus; the leading ratio $\partial_d L_0(w,0)/\partial_d L_h(w,0)$ is bounded above and away from zero. Shrink the single allowed upper bound for $d_0$ to keep all offsets and both outward ends in the uniform normal chart proved above.

Label this simple closed physical section by its true arclength divided by $L_0(w,d_0)$, measured from the beginning of the front segment. The endpoint labels form a second circle. The result is a closed embedded torus, continuous in strong $C^2$, with exact metric coefficient $g_{yy}=L_0(w,d_0)^2$ on the entire torus. On the front segment the inverse label is exactly $v=y L_0/r-V$ at every phase. Hence *all three* Gram coefficients agree there with their time-zero values. A second independent period has thus been paid physically, including both return bends. For all coefficients of the complement use the displayed tube formula with the actual $w$ derivative of $d$ and of the inverse arclength label. Nothing here proves that its $ww$ or $wy$ coefficient agrees with the initial value. For each fixed admissible positive $d_0$ the compact isotopy has positive minimum reach. As the nominal thickness goes to zero the two faces approach each other, so this existence argument cannot pay $.03D$. The front/back distance here is a variable normal offset $kd(w,h)$; at the initial phase it is constant $kd_0$. In particular at the initial phase choose an interior front normal segment of that length to the parallel rear face. Its midpoint already gives the upper estimate $\operatorname{reach}\le kd_0/2$: if the reach were larger, the open ball tangent on that normal at radius strictly between $kd_0/2$ and the reach would contain the opposite point. The theorem does not assert a fixed open grip for this particular length-matched family.

## 7. A separate closed torus with a real fixed grip and a macroscopic whole-image displacement

The following construction uses the same primary front. Its complementary annulus is different during motion from the length-matched one in Section 6.

Start with the smooth embedded torus of Section 6 at $h=0$, with $kd_0<.005$ and with its right and left small bends contained in the enlarged embedded annulus. Choose the normal orientation so that at $w=3\pi/4$, $v=0$ the back face goes toward the axis. There $r=.87$, $r'=0$, $z_0'=-b/\sqrt2$, and the selected normal is exactly inward radial. On the entire initial torus the cylindrical radius is at least $.87-kd_0$ by the triangle inequality, with equality at this back point. The open radial ray from that point toward the axis is disjoint from the initial torus. It leaves the rear sheet transversely, pointing out of the thin solid torus. Use this ray to attach a narrow smooth neck to a small fixed rounded body in $\rho<.65$, $|Z|<.32$. In that cylinder bend the ray down to the new body before attaching it. The attachment can be made by removing one small disk from each boundary and joining their collars by the boundary of a narrow tube around the chosen arc. Indeed the straight radial portion beyond the first collar has positive distance from the initial torus, the remaining arc is compact in $\rho<.65$, and the two ends have transverse collar charts. Round the joins with a smooth arclength profile. One may take the added body from a flattened ball supporting a true planar vertical disk of radius $.26$ in a tangent plane to the radius-$.36$ cylinder, centered at height zero. Its circular section is within $\rho\le\sqrt{.36^2+.26^2}<.45$. Place the neck on another small open patch, leaving the disk unchanged. For instance first construct the flattened ball in the slab $.34< X <.47$ in suitably rotated horizontal coordinates with $|Y|,|Z|\le .29$, use its $X=.36$ face for the displayed disk, and attach near its opposite face. Disk, neck and rounded joins can all remain in the bounds $\rho<1.14$, $|Z|<.39$ satisfied by the initial thin torus. This operation attaches a sphere by a neck and preserves genus one.

If distinguishing images under arbitrary Euclidean reflection is required, put four small disjoint cubically truncated normal bumps on four small planar patches of the added fixed body. Use distinct radii and noncoplanar centers. Three patches can be on the broad face, and a fourth on a different flat facet; such a facet is obtained by a local planar flattening before the bumps and in the same bounds. In each patch the graph $m(1-|x-c|^2/r_j^2)_+^3$ is $C^2$ and fails to be $C^3$ exactly on its boundary circle. All other pieces of the body and neck are smooth and the two thin return bends are $C^3$, so these four are the only such circles on the entire initial surface. Take heights small enough to retain the box. The three distinct centers on the broad face can be chosen noncollinear and the fourth strictly outside that plane. Include the broad face with its bumps in the fixed grip; its diameter is at least $.52$ using untouched opposite rim points. This grip contains a relative open set.

Every primary annulus throughout the isotopy satisfies $\rho\ge\sqrt{.87^2-.29^2}/1.062>.77$. The section embedding extends a little past its material boundary and past each phase endpoint. On a neighborhood in space and phase, extend its true material velocity $\partial_h F_h(w,v)$ constantly along its normal using the uniform normal coordinates of Section 6. Multiply by smooth cutoffs equal to one on the entire original front, tapering to zero before the ends of the enlarged chart. These cutoffs may be supported in $\rho>.72$ and a common bounded ball. Extend this field by zero and integrate the ordinary time dependent vector field throughout $0\le h\le.29$. Its compactly supported smooth flow is an ambient diffeomorphism, restricts to exactly the prescribed motion on the full front by uniqueness, and is identically the identity on $\rho\le.70$. Apply it to the entire initial marked torus, including the attached body and neck. This is a strong $C^2$ isotopy of embedded closed tori. All four distinguished circles remain fixed pointwise. Any image congruence must map each circle to itself (different radii), hence fix all four noncoplanar centers, and is the identity.

For this construction $D\le\sqrt{2.28^2+.78^2}<2.411$. Its actual fixed grip has diameter at least $.52>.2D$. The primary witness of Section 4 belongs to the final closed torus, while every initial point has height below $.39$. Consequently its whole-image Hausdorff displacement exceeds $.523>.2D$. Its two endpoint images cannot be congruent, so their Euclidean-quotient Hausdorff distance is positive. The compact isotopy gives a positive uniform reach by the normal-chart argument, also at the $C^2$ markers. Its value has not been shown to reach $.03D$. The remaining fixed-metric costs are on this family's complement of the true front and the stationary added body. The arclength-root theorem of Section 6 does not transfer there. Conversely the fixed grip and four markers belong to this second torus only.

## 8. One closed family with the entire transverse metric coefficient and a stationary broad rear arc

We can obtain the full transverse metric coefficient, the open grip, macroscopic displacement and quotient noncongruence in one torus. The initial metric in this construction is the actual pullback of its own initial torus, including the modifications described below. On its principal face it is exactly the metric of Section 1.

First locate a world region avoided by the entire moving front. If its cylindrical radius $\rho\le.87$, then
$$
 r^2-.87^2\le h^2+.87^2(\omega^2-1)<1.84h^2.
$$
Here $\omega^2-1\le h^2(1+.045h^2)/(1-h^2-.045h^4)$. For the closest $w_*=3\pi/4$ or $7\pi/4$ modulo $2\pi$ we have $r-.87=2a\sin^2(w-w_*)$, so $|\sin(w-w_*)|<2.02h$ and $|w-w_*|<2.17h$ when $h>0$. Thus $z_0\le b/\sqrt2+.59h$. For the positive lobe use its decreasing absolute derivative in the direction of its maximum; for the negative lobe the upper bound follows already from $b|w-w_*|$.

An error bound vanishing at $h=0$ is needed here. Section 3 gives, for $u=|\sin s|$,
$$
 \left|\,|j'|/b-u\,\right|
 \le [(1-e)^{-1/2}-1]u+
       \frac{\sqrt\gamma}{1-e}\sqrt{.045h^4+.733h^2 u}
 \le .724h^2+.665h.
$$
If the signs of $j'$ and $z_0'$ differ, add $2u\le 2|s_h|\le .34h^2$. The signed derivative error is at most $.98bh$, and hence $|j-z_0|<.59h$ by antiperiodicity. In the region $\rho<.87$, $\phi<-1.5$, a front point would therefore have
$$
 Z_{\rm world}=j+h\phi/\omega
 < b/\sqrt2+(.59+.59-1.5/1.062)h < b/\sqrt2
$$
at positive pitch. At zero pitch the front radii are all at least $.87$. We have proved that the open set $\rho<.87$, $\phi<-1.5$, $Z_{\rm world}>b/\sqrt2$ in the chosen angular chart avoids the compact spacetime sweep of the front.

For this separate initial thin torus, use the four pieces of Section 6 with a smooth return. Replace $S(s)$ by $\int_0^s\exp[-1/(x(1-x))]dx$ divided by its value at one, extended by constants at the ends. The rounded joins are flat to all orders, and reflection symmetry still gives $I_c(1)=0$. All the radial and height bounds for the initial torus persist. Choose the inward orientation at $3\pi/4$. On its straight rear the radius there is $.87-kd_0$, and the height is $b/\sqrt2$. Moving $w$ slightly below $3\pi/4$ makes the height strictly larger while retaining radius strictly below $.87$. Indeed $z_0'=-b/\sqrt2$ at that station, and the inward rear correction to height just below it is nonnegative: it has vertical component $-r'/\sqrt E>0$. Choose a small closed $w$ interval $I$ on that side. For each $w\in I$ the entire original rear rectangle $-1.20\le v\le-.45$ has $\phi<-1.5$ since $\tau(3\pi/4)=-\pi/(2\sqrt2)$. It is a compact subset of the open swept-free region. With $kd_0<.005$ its radius exceeds $.86$. The diameter along the subarc $-1.18\le v\le-.47$ is at least $2(.86)\sin(.71/2)>.59$. All these assertions persist on a slightly larger rectangle.

Choose four disjoint tiny smooth coordinate patches strictly inside that rectangle and away from a small parameter interval about $v=-.75$. Flatten a smaller disk in each patch using its regular tangent graph and a smooth cutoff. These modifications can be arbitrarily small in position and first derivative. Choose three noncollinear centers and a fourth off their affine plane. Such centers exist on this rear open patch: each fixed $w$ traces a true circular arc and the height changes with $w$. On these flat interiors insert the four marked bumps as in Section 7, using the fourth positive-part power in place of the third. They give four Euclidean circles, retain their centers, and are the only points failing to be $C^4$. The marked base remains $C^3$. Choose all position alterations below $.0001$, supported strictly inside the swept-free region. The true front and the chosen subarc endpoints are unchanged. Construct the ambient flow of Section 7 about the front, now choosing its support disjoint from a fixed open neighborhood of this entire rectangle. A common spatial separation exists by compactness. The resulting material torus is denoted $B_h(w,y)$, where $y$ labels the *initial* full transverse circle. It is stationary on the rectangle, exact on the front, and embedded at all phases. The following physical modification imposes the remaining transverse length requirement without moving the designated material grip between phases.

Cut each complementary transverse arc into three intervals using the two interior stations of its original rear straight $v=-.45,-1.20$. The stations are periodic smooth functions of $w$. From the front endpoint $v=+V$ around the back to $v=-V$, choose one compact subinterval of the smooth rear straight on each of these three intervals, say near $v=.15,-.75,-1.25$ respectively. The wave supports avoid the flattened and marked disks. Use the original rear $v$ as a common smooth coordinate on each wave support. Elsewhere choose any smooth increasing circular coordinate for the transverse label; for example use initial arclength. The choice does not change lengths. Let $f_N$ on each such support be a fixed smooth cutoff, equal to one on a smaller interval, times a sinusoid of integer frequency $N$ in the rescaled support coordinate. It vanishes smoothly outside; $\int |(f_N)_y|dy$ tends to infinity uniformly in $w$ because this is total variation and the chosen plateau contains a fixed positive fraction of a common number of periods. Let $n_h$ be the torus unit normal. For one interval and constant $a\ge0$ the resulting spatial arc is $B_h+a f_N n_h$; its length is exactly
$$
 P_{w,h}(a)=\int |(B_h)_y+a[(f_N)_y n_h+f_N(n_h)_y]|\,dy.
$$
All three supports are disjoint. Choose a uniform $0<d_*<.0001$ inside the signed normal chart of the entire compact family $B_h$. This width exists by the argument in Section 6, including at the $C^2$ stationary patches. Its numerical value is not asserted here. A normal graph of height at most $d_*$ is embedded and regular regardless of spatial derivatives of that height: projection back to its original sheet is single valued and its tangent part contains the invertible map $1-a f_N S_h$, where $S_h$ is the shape operator.

First use the smooth unmarked base in the root equation (including the four smooth flattenings). For each of the three intervals choose a constant $\Lambda_i>\max_{w,h}P_{w,h}(0)$, with any sufficiently small strictly positive headroom. Fix one sufficiently large finite integer $N$, the same for all phases and all fibers. The normal component of the derivative gives $P_{w,h}(d_*)\ge d_*\int |(f_N)_y|dy>\Lambda_i$ for all intervals. The norm of an affine function is convex, so $P_{w,h}$ is convex. There is a unique positive root $a_i(w,h)<d_*$ of $P_{w,h}(a_i)=\Lambda_i$; its derivative in $a$ is at least $(\Lambda_i-P_{w,h}(0))/d_*>0$ by the convex secant inequality. Regularity of the tangents gives smooth length integrands, and the implicit function theorem gives smooth root functions in $w,h$.

Now restore the four actual marked disks. Their entire spacetime neighborhood was stationary and none intersects any wave support. The extra length $B_i(w)$ that they contribute is independent of both phase and amplitude, so the physical lengths of the marked, corrugated intervals are exactly $\Lambda_i+B_i(w)$, fixed throughout. This avoids differentiating the roots through any moving mark interface. The marked length integrands are $C^2$ in material coordinates since the base with the fourth-power bumps is $C^3$.

At time zero impose the same construction and use its true metric as the initial metric. Reparametrize the resulting transverse circles by the arclength of these *new initial* circles, measured from their common front endpoint. Every complementary interval has exactly its fixed marked length $\Lambda_i+B_i(w)$ at every time. The front also has its original true length $2Vr(w)$. Consequently the material transport maps the front and all its endpoints to the original prescribed front labels, and maps each return interval onto the corresponding interval. On every $w\in I$ the whole middle interval was stationary prior to modification. Its normal, amplitude root and corrugation are the same for every phase. The phasewise arclength transport thus fixes that entire middle interval pointwise. In particular the four marked circles are stationary and the true material grip has diameter greater than $.58$, even allowing both $d_*$ displacements. Normal corrugations vanish on neighborhoods of the marks, and all material changes preserve their spatial images.

This is one torus family with (i) all three initial tensor components on its exact principal front, (ii) the actual initial $g_{yy}$ over its entire closed material torus, (iii) a fixed open grip of diameter above $.58$, (iv) initial diameter below $2.413$ and raw displacement above $.522$, (v) positive rigid-motion quotient distance, and (vi) a positive uniform reach. The explicit diameter and stroke margins follow from the initial cylinder and height bounds in Section 7, with less than $.0002$ additional position error. The four distinct circles with noncoplanar centers rule out a congruence by the same argument. The physical normal-graph amplitudes are smooth by the unmarked root construction. The image away from the four stationary marked circles is therefore smooth, even if the final material arclength coordinate has fewer classical derivatives. The orientation and bounded-translation compactness argument therefore gives strictly positive quotient distance.

Only a single finite $N$ is used; it creates a new fixed input and provides no refinement argument for the missing $ww$ and $wy$ entries. On an unmodified initial near-front/back material point pair outside every wave and mark, the initial spacing remains $kd_0$ with the separation along the front normal. Its initial reach is at most $kd_0/2$. This combined family therefore still fails the required thickness for the displayed thin choices. A finite thick replacement of the returns with controlled curvature and both remaining tensor entries is required.
## 9. Parallel faces and the mean curvature of this particular family

For any isometric family having the same signed mean-curvature function $H\ne0$, the extra choice $q=1/H$ gives the exact parallel graph metric $(1-K/H^2)g+dq^2$. Indeed Cayley-Hamilton gives $c=2Hb-Kg$ in the signed-normal formula of Section 6. This identity can give a second whole isometric face on an umbilic-free Bonnet patch. A principal focal value lies between $0$ and $1/H$ at every nonumbilic point, in the direction of the sign of $H$: when $H>0$ the larger principal curvature exceeds $H$, and when $H<0$ the smaller one is below $H$. The identity does not give an embedded gap or a closing ribbon.

In fact the present Bour annulus changes its mean-curvature function for every $h>0$. In the orthonormal frame belonging to the unshifted coordinates $(l,V_*)$, $dl=\sqrt E\,dw$, $V_*=v+\tau$, write the shape matrix as $(L,M;M,N)$ with normal $F_w\times F_v/|F_w\times F_v|$. Directly from the screw derivatives
$$
 M=-h\omega/r^2,\qquad N=\omega Z'/(r\sqrt E).
$$
For example the normal has cylindrical components $(-rZ'/(\omega\rho\sqrt E),-h\rho'/(r\sqrt E),\rho'\rho\omega/(r\sqrt E))$. Contract it first with $F_{wV_*}=(-\omega\rho\chi',\omega\rho',0)$ and then with $F_{V_*V_*}=(-\omega^2\rho,0,0)$ before normalizing by the tangent lengths. Since all entries depend only on $l$, Codazzi on $dl^2+r^2dV_*^2$ gives $N_l=(r_l/r)(L-N)$, or $(r^2(N-H))_l=-r^2H_l$. If $H_h=H_0$, the two values $r^2(N-H)$ differ by a constant $C$. Subtracting the two Gauss identities $r^4(H^2-K)=[r^2(N-H)]^2+(h\omega)^2$ yields $2C r^2(N_0-H_0)+C^2+(h\omega)^2=0$. Nonzero $h$ forces $C\ne0$ and then $H_0$ constant. But at $w=\pi/2,3\pi/2$, $N_0=0$ and $L_0$ takes the two opposite nonzero values $\pm b/(4a^2)$. Thus this finite annulus cannot use the Bonnet parallel-face identity to pay its complementary metric.

## 10. Numerical access and scope

The first companion source evaluates all six material jets of the finite exact primary annulus, including the mixed derivative. It uses the stationary scalar root, signed divided difference and antiperiodic primitives above. A second companion evaluates the closed length-matched torus of Section 6 in its two periodic material coordinates. It differentiates the true thickness and inverse-arclength equations twice and evaluates both return bends as well as both faces. Its default working thickness is a numerical choice; the proof gives an unspecified sufficiently small interval of certified thicknesses. The signed-root, primitive, thickness and arclength integrals define the mathematical fields. The Gauss quadrature order identifies their numerical evaluations. Neither source represents the distinct marked-body ambient-flow construction of Section 7. No mesh output or interval certificate is used in the proof.

One fixed-metric thick closed torus still requires the remaining two-dimensional fields on its complementary annulus, quantitative signed-normal separation there, and compatible matching to its fixed open part. The exact principal annulus and its three specified completions establish only the claims identified for each.

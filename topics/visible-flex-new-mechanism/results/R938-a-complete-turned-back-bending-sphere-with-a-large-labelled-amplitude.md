# A complete turned-back bending sphere with a labelled amplitude above three tenths of its initial diameter

Keep the [scale-four initial sphere and its fixed induced metric](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md). For the analytic rounded-quarter reference there is an embedded continuous family whose labelled displacement modulo all rigid motions exceeds $.81$, and whose unlabelled quotient distance is positive. The same conclusions for its stored binary-quarter realization require the two explicit quarter values and the mild bounds stated below; their new physical evaluation is not asserted here. The entire lower disk keeps its metric, as do two open physical pieces of the lower rounded return. This construction releases the former rigid upper Enneper pose. The induced metric and reach of the rest of the closed sphere must be recovered on a common deformation. The geometric displacement proof uses the same labels in both images and the [initial diameter bound](R938-a-common-enclosing-ball-for-the-complete-initial-scale-four-sphere.md) $D_0<2.682$.

## The same initial sphere and a complete ambient evolution

Use $y$ unchanged. Write the initial lower generating line in $(x,z)$ as $C_0(u)=(c_0(u),-1-j_0(u))$, with angle $\theta_0=\operatorname{atan2}(j'_0,c'_0)$, speed $\nu=\sqrt{(c'_0)^2+(j'_0)^2}$. It is straight and horizontal before $u=-.1$ and affine past the mild turn, whose end lies before $.45$. The published initial controls give $|c'_0-1|<.000006$, $|j'_0|<.0031$, whence $|\theta_0|<.0032$ and $|\nu-1|<.00002$. These inequalities hold on the two affine extensions as well. At the positive end write $\theta_e$ for the constant angle. Put $\sigma(u)=\theta_e S((u+.1)/.6)$ for the clipped smoothstep of the reference. Its absolute derivative is less than $.011$ and $|\sigma|<.0032$. The coordinates of an initial physical point are the unique $(u,h)$ in
$$
 (x,z)=C_0(u)+h(\sin\sigma(u),\cos\sigma(u)).
$$
This is a transverse frame rather than the Frenet frame in the interior of the old mild bend. On both far affine ends it is the true upward normal.

For clarity about this inverse, for every initial height in the enclosing range solve
$$
 x=c_0(u)+(z+1+j_0(u))\tan\sigma(u).
$$
On $|u|\le1.4$ the actual mild bounds give $|j_0|<.0047$, the physical range satisfies $-1.00441<z<.10$, and the right hand side differs from $u$ by less than $.004$. Its derivative is $c'_0+j'_0\tan\sigma+(z+1+j_0)\sec^2\sigma\,\sigma'>.987$. The endpoints bracket $|x|<1.312$. This defines a single $C^2$ coordinate map on a neighborhood of the compact reference, with $-.01<h<1.12$. In the marked flat zone this is simply $u=x,h=z+1$.

In the first half of the motion smoothly increase $a$ from zero to one. Put $\theta=(1-a)\theta_0$, $\sigma_a=(1-a)\sigma$, and integrate the centerline derivative $\nu(\cos\theta,-\sin\theta)$ from $A=-.40$, where the center is $(A,-1)$. Map $(u,h)$ to this centerline plus $h(\sin\sigma_a,\cos\sigma_a)$. At $a=0$ the initial field is recovered pointwise with all material derivatives. On the initial compact coordinate rectangle the determinant is $\nu\cos(\theta-\sigma_a)+h\sigma_a'>.98$. More explicitly, at fixed output height the derivative of the horizontal output is this determinant divided by $\cos\sigma_a$; between any two proposed inverse points the corresponding intermediate $h$ lies in $(-.03,1.15)$ since the center height varies by less than $.01$. This proves global injectivity there. At $a=1$ the central direction and transverse direction are horizontal and vertical.

In the second half increase $b$ from zero to one, with constant endpoint germs in time or smoothstep time factors. Take $r=.28$, $e=1/256$, $B=A+\pi r+e$, and $\alpha(A)=0$,
$$
 \alpha'(u)=r^{-1}\{S((u-A)/e)-S((u-B+e)/e)\}.
$$
Thus $\alpha(B)=\pi$, and $.48<B<.485$. Integrate $C_b'=\nu T$, $T=(\cos(b\alpha),-\sin(b\alpha))$, from the same $A$, and use $C_b+h n$, $n=(\sin(b\alpha),\cos(b\alpha))$. With $h_*=-.02$, the offset centerline $C_*=C_b+h_*n$ has strictly positive speed $\nu+h_*b\alpha'$. For $u<v$,
$$
 [C_*(v)-C_*(u)]\cdot n(u)
 =-\int_u^v(\nu+h_*b\alpha')\sin(b\alpha(w)-b\alpha(u))\,dw\le0 .
$$
The other order follows by using the terminal normal. This holds even at $b=1$ because the entire range of turning is at most $\pi$. Distinct parameters give distinct centerline points: with genuine turning the strict sine integral separates them, and on a straight interval their tangent component is strictly increasing. Thus the intersection of all inner supporting halfplanes contains the centerline. For each $h\ge h_*$ the nearest point of this closed convex intersection to $C_*(u)+(h-h_*)n(u)$ is $C_*(u)$, by the supporting-plane inequality, including $h=h_*$. Two such normal rays cannot identify different labels. Their coordinate Jacobian is $\nu+h b\alpha'>0$. Retaining the extrusion coordinate $y$ proves an embedding of the original complete closed sphere at every time. The common material field is continuous in $C^2$, also across the time join.

On the entire unmarked lower disk $h=0$, so its first form remains $\nu^2du^2+dy^2$. The three original marks lie below $A$, where both maps are the identity. On either exterior affine end the two physical frames at every stage are related by a single rigid motion on that end. In particular open pieces of the rounded return on the positive and negative $x$ sides preserve their full fixed metrics and all six traces. There is no constraint fixing the upper disk separately.

## Two registered return points give the material lower bound

Start on the lower rounded quarter at distance $v_*=5/32$ along its original quarter parameter measured outwards from the flat disk. Use labels $p=0,\pi$. Write its radius as $X=1.005+c$ and its unperturbed height as $-1+j$. The analytic quarter has $0\le\theta(w)\le w/.30$, so
$$
 c\ge v_*-v_*^3/(6(.30)^2)>.148,\qquad 0\le j\le v_*^2/(2(.30))<.041 .
$$
The calculations below need only $c>.147$, $0\le j<.042$. For the stored binary quarter the two statements are tests at one dyadic argument of its own degree-six Bernstein primitives. The already published 624 enclosing-ball controls concern a different polynomial and are not substituted for those two evaluations.

The negative point is $(-X,-1+j)$ in the generating plane and is fixed. At the positive point the initial horizontal error from $X$ is below $.00001$ and the vertical error from $-1+j$ is below $.00441$. Its initial coordinate satisfies $|u-X|<.0041$ by the same inverse bound, and $|h|<.052$ since $|j_0|<.0047$. This lies strictly in both affine tails. The initial chord of the two labelled points exceeds $2(1.005+.147)-.00001>2.303$.

At final time, integrating the portion with unit speed would give zero horizontal increment across $[A,B]$: the angles at reflected arguments sum to $\pi$. Its vertical descent is between $2r$ and $2r+e$, since $du-r\,d\alpha$ has nonnegative mass $e$. Restoring the known speed $\nu$ costs less than $.00002$ per unit parameter length. The positive point therefore has terminal horizontal coordinate within $.00004$ of $A+B-u$, and vertical coordinate $-1-J-h$, where $.5599<J<.564$. The negative point is unchanged. The terminal horizontal separation is below $.090$, since $A+B=-.8+\pi(.28)+e<.085$. The terminal vertical separation is below $.564+.052+.042=.658$. The terminal chord is less than $.665$. For any orthogonal part $Q$ of either sign and any translation $d$, the two labelled residual lengths have sum at least the absolute change in their mutual separation. It follows that
$$
 \delta_{\rm mat}\ge (2.303-.665)/2=.819>.3(2.682).
$$
The initial positions, terminal labelled residuals, and original diameter all refer to the same sphere. This strict bound persists under further deformation that fixes the positions of these two labels. If the initial positions remain fixed and each terminal witness moves by at most $e_1$, the bound loses at most $e_1$. If the initial witnesses also move by at most $e_0$, the loss is at most $e_0+e_1$; a diameter upper bound must then likewise allow the changed initial surface.

For an independent quotient-of-images witness, take the original circle at the start of the *upper* rounded quarter, with labels $0,\pi$. Its points have unperturbed radius $1.005$ and height $.085$; the lower mild weights there vanish. The negative point stays at height $.085$. At the positive point the true transverse height is greater than $1.080$ and the terminal depth is greater than $1+.5599+1.080$. Hence the final diameter exceeds $2.724$. The rigid Hausdorff distance from the initial image is at least $(2.724-2.682)/2>.020$ by matching diameter endpoints. Both amplitude conclusions survive without any distinguished fixed marks.

The marked lower sheet has a two-sided radius-$.2682$ comparison for the analytic lower law. In the strong-turn stage one can choose the displaced centerline $h_*=-.2799$: $\nu-.2799\alpha'>0$. The same convex projection gives both-sided normal injectivity at every smaller radius and thereby the two point-ball inequalities on the entire unmarked generator. Extrusion adds a nonnegative square to every chord. On the first flattening stage the analytic mild turning range and curvature are less than $.0032$ and $.01$. The tangent chord projection is at least $\cos(.0064)$ times arclength, and the absolute normal projection is at most $.01$ times half the squared arclength. For marked-to-bent pairs the intrinsic separation is at least $.0175$ up to the $\nu$ allowance. If the actual turn difference exceeds $.1$, project the chord on its bisecting tangent and integrate $ds\ge .2799\,d\theta$ to get length at least $2(.2799)\sin(.05)$. Otherwise that chord is at least $.999$ times the parameter separation. The relaxation from $.2799$ to $.2682$ leaves squared margin above $10^{-5}$; the earlier position and normal perturbation costs are below $10^{-6}$. Pairs entirely on the initial marked plane use the original graph bound. For an actual stored mild velocity, the first-stage derivative bound requires a check on its true arclength curvature. The whole intervening wall and the released upper region, including their partners on the lower sheet, are additional curvature, reach, and metric conditions.

## Fixed-metric continuation after releasing the turning zone

The [signed boundary obstruction](R938-the-signed-curvature-at-the-earlier-hinge-boundary-of-the-scale-four-reference.md) excludes an exact isometric continuation of the original metric that prescribes this entire lower turning zone. It does not invalidate the ambient embedded family proved here. The fixed-metric search must therefore let this zone, the wall and the upper region move. The two labelled witnesses above and the old marked neighborhoods may remain fixed at their specified time-dependent positions. No uniform $10^{-6}$ first-form obstruction follows from that signed second-form argument.

If the upper-quarter diameter witness is released, strict image noncongruence can instead use the original three identifiable marked circles and a retained positive-tail witness. The three marked neighborhoods stay pointwise unchanged. The marker argument in the [two-hard-motion ambient extension](R938-an-embedded-ambient-extension-of-both-earlier-hinge-hard-motions.md) makes any congruence fix their centers individually. Their horizontal projections are noncollinear and their heights differ, so their affine plane is neither vertical nor horizontal. The only nonidentity orthogonal motion fixing the three centers is reflection in that plane, and it does not preserve their horizontal tangent planes. A congruence must therefore be the identity. The retained positive lower-quarter witness has terminal height below $-1-.5599+.052<-1.5$, whereas the entire initial sphere lies above $-1.00441$. The two images differ. Compactness of the orthogonal group and boundedness of any approximating translations then give strictly positive Hausdorff distance modulo rigid motions. This inference requires that no new piece acquire one of the three distinctive marker singularities; regular finite smooth fields with their stated matching second jets preserve the already used locally Lipschitz condition away from the marks. No quantitative Hausdorff lower bound is claimed after releasing the original diameter witnesses.

## A wider moving entrance on the same initial metric

Only the newly imposed turn is changed here. The original scale-four reference, its old mild profile, the coordinate inverse above, and its induced metric remain fixed. Use
$$
r_w=\frac{11}{40},\qquad e_w=\frac1{20},\qquad
A=-\frac25,\qquad B_w=A+\pi r_w+e_w,
$$
and
$$
\alpha_w'(u)=r_w^{-1}
 \{S((u-A)/e_w)-S((u-B_w+e_w)/e_w)\}.
$$
The entry is wider, the two ramps remain disjoint, and the total turn is still $\pi$. The original reference profile's smoothing parameter is not set to $e_w$.

The entire first flattening stage stays as above. In the second stage replace $\alpha$ by $\alpha_w$ and integrate the same actual initial speed $\nu$. The global convex-projection embedding proof applies unchanged: $\alpha_w$ is nondecreasing with range $[0,\pi]$, the compact initial transverse rectangle still has $h>-.01$, and the offset $h_*=-.02$ obeys $\nu+h_*b\alpha_w'>0$ for every phase $0\le b\le1$. This constructs a full embedded geometric family from the same initial sphere. The proof uses its actual integrated mathematical centerline, not a discretized substitute.

For a material displacement witness use the same two lower-quarter angles $p=0,\pi$, now at $v_*=7/32$. On the analytic quarter the same integral estimates give
$$
c\ge v_*-\frac{v_*^3}{6(.30)^2}>.199,\qquad
0\le j\le\frac{v_*^2}{2(.30)}<.080.
$$
For the stored binary quarter these are new assertions about its own primitives at $7/32$; the old successful $5/32$ comparison is not substituted for them. The coordinate bounds above imply $|u-X|<.0041$ and $|h|<.090$ at the positive point, while the negative point is unchanged. Both lie beyond the new turn's affine ends. The initial chord exceeds
$$
2(1.005+.199)-.00001>2.407. \tag{8}
$$

Symmetry gives zero horizontal integral across the turn when $\nu=1$. The known speed allowance changes the full terminal horizontal position by less than $.00004$. Also
$$
0<A+B_w=\frac{11\pi}{40}-\frac34<\frac4{35}.
$$
The last inequality follows from $\pi<22/7$. Thus the terminal horizontal difference is less than $.119$. The nonnegative measure $du-r_w\,d\alpha_w$ has total mass $e_w$. Its integral against $\sin\alpha_w$ is between zero and $e_w$, while
$r_w\int_0^\pi\sin\theta\,d\theta=2r_w$. After the speed allowance the downward center displacement satisfies
$$
.5499<J_w<.6001.
$$
The terminal vertical difference is therefore less than $.6001+.090+.080<.771$. Since
$.119^2+.771^2<.781^2$, the terminal chord is less than $.781$. Applying the same all-rigid, two-label bound to (8) gives
$$
\delta_{\rm mat}>\frac{2.407-.781}{2}
=.813>.8046>.3D_0. \tag{9}
$$
As before, prescribed witness positions can be retained during a full spatial correction; moving them requires the actual error allowance, and any change of $F_0$ requires a new diameter bound. No hard turning interval is prescribed by this two-point condition.

The original three marked neighborhoods still precede $A$ and stay fixed. A positive lower-tail point with $h=0$ has terminal height below $-1.5499$, whereas the initial sphere lies above $-1.00441$. If that point and the marked neighborhoods are retained and the stated marker-identifiability hypotheses continue to hold, the already proved exclusion of every nonidentity congruence gives $\delta_E>0$ after releasing the upper region. This is a separate image argument; (9) alone would not suffice.

This wider seed does not establish a smaller measured curvature peak, a complete rolling-ball bound, or the fixed metric on the whole surface. Those are new physical questions. In particular the finite cubic-Hermite antiderivative used in the accompanying continuation is one complete $C^2$ position representation, but it is not the exact integral used in the convex-projection proof. Its actual positions and six jets, and those of every added Cartesian field, must be evaluated on that same representation. Neither this embedding theorem nor the lower bound (9) is automatically transferred to a different numerical primitive. The paired actual jobs retain the original scale-four metric and separately measure the original and wider moving-turn descendants.


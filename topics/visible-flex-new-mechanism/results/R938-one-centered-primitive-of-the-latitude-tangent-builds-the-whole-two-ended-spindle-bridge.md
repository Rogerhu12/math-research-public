# One centered primitive of the latitude tangent builds the whole two-ended spindle bridge

**已证明（全环位置参数化、固定参考的充分门及真实法球凸内域）；尚未给出满足这些门的完整厚等距桥。**

The [normal-velocity and curvature criterion](R938-the-normal-velocity-and-curvature-of-all-latitudes-determine-a-common-rotational-metric.md) tests the physical latitudes of a given immersion. Here the unknown is the oriented unit tangent of each entire latitude. Two scalar angle fields specify it. A single position then has prescribed circumference, exactly closed latitudes, the actual two donor collars, and an explicit fixed-metric error bound. There is no independent frame development on different meridians. The construction applies to the [new thick negative shoulder and the exact positive spindle cap](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md).

## The position, including both true collars

Let $t$ increase from shoulder to disk. Work away from the poles on one closed annulus with fixed material $u$ of period $2\pi$. For a given meridian metric use positive $p,\lambda$ with $g=\lambda^2dt^2+p^2du^2$. Take two $\pi$-periodic odd scalar fields $a,z$ and set
$$
 \theta=u+a,\qquad
 e=\big(\sqrt{1-z^2}(-\sin\theta,\cos\theta),z\big),\qquad |z|<1 .
$$
Its half-turn and meridian reflection force $\langle e\rangle=0$, where angular means are taken in the original $u$. Let $J$ be the unique periodic primitive with $J_u=e$ and $\langle J\rangle=0$. The map
$$
 X=c(t)e_Z+p(t)J(t,u)                                             \tag{1}
$$
has exactly $X_u=pe$ and exactly the chosen two spatial mirrors. Conversely every aligned mirror-symmetric position with speed $p(t)$, nonvertical horizontal projection of its oriented tangent and horizontal tangent winding one has (1), by taking $c=\langle X_Z\rangle$. Here nonvertical means $|e_h|>0$. Choose the lift using the actual positive tangent on the marked first mirror. Smooth $a,z,p,c$ suffice; $C^2$ with the stated inequalities already gives a $C^2$ position. Its physical second derivatives are $(c''e_Z+(pJ)_{tt},(pe)_t,pe_u)$.

For the new donors use their original material labels and orientations. Their horizontal tangents do not vanish. The shoulder has strictly convex projected rings. The cap has $N_Z>0$ and each inward radial geodesic rises strictly away from the rim. More explicitly its projected rim turns positively since $[e_h,(e_u)_h]=-v N_Z+p\ell T_Z>0$ with poleward $T$, $v=-.8$, inward circumferential second form $\ell>0$, and outward $N=e\times T$. Both true tangent lifts can be continued into short open collars with $\theta_u>0$. Prescribe the actual $e,p,\lambda$ on these collars, with $c$ equal to the donor centroid up to one additive vertical translation on the upper receiver. Equation (1) then agrees there as a position, hence in all six physical jets. The left translation is fixed by the true shoulder. Only one right height is allowed over its whole disk. Integral reconstruction below produces it.

## Free search and the exact finite-dimensional radial projection

At fixed $t$ write $b=p_t/p$, $d=c_t/p$ and
$$
 W=J_t+bJ+d e_Z,\qquad
      X_t=pW,\qquad (E,F,G)=p^2\big(|W|^2,W\cdot e,1\big).        \tag{2}
$$
With $a,z$ given, the mixed term divided by $p^2$ is
$$ J_t\cdot e+b(J\cdot e)+d\,e_Z\cdot e .                         \tag{3}
$$
Thus the mixed term is a two-column real scalar projection on each ring. The remaining radial requirement is that $|W|^2$ be positive and independent of $u$. The physical endpoint requirements on the radial scalars are
$$
 \int b\,dt=\log(p_R/p_L),\qquad
 p(t)=p_L\exp\!\int_{t_L}^t b,\qquad
 c(t)=c_L+\int_{t_L}^t p\,d\,dt .
$$
On prescribed open end collars the logarithmic derivatives $b$ and the actual $d=c_t/p$ are known; the amplitude integral makes the right $p$ agree with its actual donor on the whole collar. The upper height is the resulting right centroid plus the known cap pole-to-centroid difference. The admitted interval $[.85,1.22]$ and the outward vertical choice guarantee separation of the three donor tubes.

For example choose smooth starting functions $b_0,d_0$ equal to the donor data near both ends. Use any finite smooth radial basis supported in the free interior for their increments. Coefficients enter (3) linearly on the whole annulus, with the single linear scale constraint above. Ordinary weighted least squares with this constraint solves the full mixed-term subproblem. A positive quadratic penalty about a chosen starting pair gives an invertible problem even on rings where the two columns vanish or are dependent; at least one available $b$ direction must have nonzero integral. Rank deficiency can also be kept as freedom for the independent radial-speed and height requirements. This construction claims no control of $|W|^2$ from the mixed fit alone. In the search one can choose $\lambda^2=p^2\langle|W|^2\rangle$ where this is positive, using the true donor clocks on their open collars. For any selected $\lambda$, if
$$
 D_1=\sup\left|p^2|W|^2/\lambda^2-1\right|,\qquad
 D_2=\sup\left|p(W\cdot e)/\lambda\right|,
$$
the full relative metric error is bounded by $(D_1+\sqrt{D_1^2+4D_2^2})/2$, directly from the two eigenvalues of the relative error matrix in the $g$-orthonormal frame. Choosing different radial references is permitted in the initial search. Subsequent refinement is evaluated against a single fixed $p,\lambda$.

## A simultaneous convex solve for the actual bridge, clock, and tube

Fix the angular tangent template in (1). In the following subproblem the variables are the physical circumferential scale $p$, centroid $c$ and positive meridian speed $\lambda$. They can vary in a finite smooth radial basis with the given two donor collars fixed. Use $U=p_tJ+pJ_t+c_t e_Z$, so $U=X_t$ is affine in the variables. Fix any trial unit director $n\perp e$, pointing in the intended positive meridian direction. For $0<\varepsilon<1$ impose
$$
 \left\|(U,(U\cdot e)/\sqrt\varepsilon)\right\|
       \le\sqrt{1+\varepsilon}\,\lambda,\qquad
 \left\|(\sqrt{1-\varepsilon}\,\lambda,\sqrt{1/\varepsilon-1}\,U\cdot e)\right\|
       \le U\cdot n .                                              \tag{5}
$$
Both are convex second-order cones. The upper Loewner inequality on the Gram of $(U/\lambda,e)$ is precisely the first inequality, by its Schur complement on the angular diagonal. The lower Loewner inequality requires
$\lvert U-(U\cdot e)e\rvert^2\ge(1-\varepsilon)\lambda^2+(1/\varepsilon-1)(U\cdot e)^2$.
The second cone suffices and is exact when $n$ is the actual normalized component of $U$ perpendicular to $e$. At any immersed reference with a feasible error one can choose that reference direction without losing its metric feasibility. If an earlier choice of $n$ is inconsistent with the geometry, infeasibility of its inner problem does not rule out a new template or director.

The actual radius condition $\|c e_Z+pJ\|\le1.25$ is also convex. End germs are affine, including the one free translation $H$ of the positive disk; $H\in[.85,1.22]$ is a linear interval. A common lower bound on positive $p,\lambda$ may be imposed over the bridge. Those coordinates need not be used at the genuine poles. Use the closed material surface with the actual fixed shoulder, the bridge (1), and the two registered caps, including their reflected copies where appropriate. In regular charts all its positions and first differentials are affine in these same radial variables.

One more convex constraint controls every **true normal chord** on this closed map. Let $X_0$ be an embedded reference position of the same marked surface. For each ordered pair $x\ne y$ fix
$$
 D_0=X_0(y)-X_0(x),\qquad
 \xi_{xy}=(DX_0(x))^\dagger D_0\in T_xM .
$$
The symbol denotes the unique material tangent whose image is the orthogonal projection of $D_0$ onto the reference tangent plane; it can be computed in any regular chart. For $D=X(y)-X(x)$ impose the single cone
$$
       2r\,\|D-DX(x)\xi_{xy}\|\ \le\ 2D_0\cdot D-|D_0|^2.        \tag{6}
$$
The norm of the true normal projection of $D$ is bounded by the norm on the left before multiplication by $2r$, and $2D_0\cdot D-|D_0|^2=|D|^2-|D-D_0|^2$. Thus both tangent balls of radius $r$ at $X(x)$ exclude $X(y)$. Also $D=0$ is impossible because $D_0\ne0$. Under (5), immersion and compact injectivity therefore give an embedding. For completeness, if two different points were nearest to a point at distance $\delta<r$, the connecting vector of length $\delta$ at the first would be normal there, and equality of squared distances would give $|D|^2\le2\delta|\Pi^\perp_xD|$, contrary to (6). This proves reach at least $r$. At $X_0$ the cone reduces to the exact ordered normal-chord inequality, with no extra efficiency factor. For close pairs in regular charts $\xi_{xy}=(y-x)+O(|y-x|^2)$; the tangent subtraction makes the norm quadratic in material distance for every smooth trial. Cone (6) is required also across seams and for any donor pairs not separately proved to satisfy the ordered inequalities. Injectivity of material normal lines on an open donor alone is not used as a replacement for those pairs.

Thus, on any frozen tangent template, radial functions, pole placement, a physical diameter upper bound, metric accuracy and global reach can be constrained together in one convex subproblem. A semi-infinite constraint over all labels is distinct from a finite working list. Violated ordered pairs or physical metric directions can be used to enlarge such a list; a continuous certificate still needs all labels, including the near-diagonal limit. As a local alternative when screening focal points, the [affine second-form curvature cone](R938-convex-constraints-that-control-the-actual-curvature-and-phase-metric-of-an-affine-position-change.md) applies to this same position. For $r>.25$ a solution inside $B(1.25)$ has strict reach over $D/10$. Any true solution with the strict radius and symmetric tangent-chart assumptions belongs to its own inner problem by taking its own position for $X_0$ and its true director for $n$. This identifies a constructive sufficient search with no extra restriction at an exact feasible reference. It supplies neither that reference nor an existence proof for the unresolved bridge.

## A vector defect for a frozen reference

Set $v=p_t/\lambda$ and $k=|e_u|$. On a branch with $k>|v|$ choose
$$
 V=-{v\over k^2}e_u+\sigma\sqrt{1-v^2/k^2}\,{e\times e_u\over k},
 \qquad \sigma\in\{1,-1\}.
$$
Then $V\perp e$, $|V|=1$, $V\cdot e_u=-v$. These are exactly the requirements on the orthogonal unit meridian tangent: differentiating $X_u=pe$ along true meridian arclength gives $e\cdot V_u=v$. Conversely these three equations give exactly the two displayed directions. The sign is positive on each of the specified true collars since $e_u=-vT-p\ell N$, $N=e\times T$ and $\ell>0$. Over the interior one may seek this same strict positive branch as a sufficient design. In a general solution with a zero of the circumferential normal curvature the sign need not persist. The undivided requirements on $V$ make sense also at $k=|v|$, including $k=v=0$ if a regular director is actually available there.

Set $c_t=\lambda\langle V_Z\rangle$ and
$$
 Z={(pJ)_t\over\lambda}-(V-\langle V\rangle).                    \tag{4}
$$
By the two mirrors $\langle V\rangle$ is vertical for the symmetric choice of sign. Formula (1) gives $X_t/\lambda=V+Z$ exactly. Thus $Z=0$ is equivalent to a true orthogonal isometry on the selected branch, with translation fixed on the left. Equivalently $(pe)_t=\lambda V_u$ in distributions together with the centroid formula. Equation (4) requires only $e,e_t,e_u$ and a periodic primitive. It never differentiates $V$ in angle. If $|Z|\le\eta<1$, the columns $(V+Z,e)$ differ from the orthonormal pair $(V,e)$ by a matrix of operator norm at most $\eta$. This proves immersion and full relative Gram error at most $2\eta+\eta^2$ for the actual position. The same comparison holds on every phase-composed map because the target has true circle symmetry. At both open end collars $V$ equals the actual donor tangent, hence their positions are preserved up to the one vertical registration. All bounds on the complete $C^2$ map's diameter, second form, and cross-piece normals can now be checked on (1) with its own derivatives. A small $Z$ alone gives no curvature or reach estimate.

## An explicit admissible starting path for the new donors

This step provides starting angle fields, a positive clock, and the correct two physical end collars. It asserts neither a small $Z$ nor a thick bridge. Keep the entire prescribed shoulder and cap. At each attachment use its actual immersion on a slightly extended germ; on a short added interval compose the tangent and meridian radius with a smooth radial change that is the identity at the germ and becomes constant at the interior end with all derivatives flat. The derivative of this change can be chosen in $[0,1]$. In physical radial coordinates this cannot spoil $k>|p'|$ since it leaves the angular curve unchanged and only scales $p'$ down. Use the constant value $\lambda=1$ for this starting construction.

On short constant-$p$ intervals smoothly interpolate the real lifts $\theta$ and vertical entries $z$ from each frozen end to the planar tangent specified by $\theta_*=u+.004\sin(2u),\ z_*=0$. Convex interpolation keeps $\theta_u>0$ and $|z|<1$, hence $k>0=|p'|$. On the middle planar section $k\in[.992,1.008]$. Decrease $p$ from the larger end value to the smaller with a long constant-slope portion $p'=-.96$ and short smooth ramps inside that same interval of slopes. Before fixing a new input, the lengths of these intervals may be chosen. The core slope length can be set to match the exact two radii because their difference is positive. On its constant-slope part $V_Z=\sqrt{1-(.96/k)^2}<.31$. In the limit of short interpolation and ramp intervals, the increase of centroid height there is at most $.31(.824-.209)/.96<.20$. Everywhere else in the added short intervals $|V_Z|\le1$. The shoulder endpoint height is at most $.24$, and the pole-to-cap-rim centroid difference is less than $2(.22524)^2$. Thus sufficiently short intervals initially give a computed pole height below $.85$. Inserting a planar constant-$p$ segment at the middle tangent raises that height by precisely its length, since $V=e_Z$ there. It gives any chosen starting $H$ strictly between $.85$ and $1.22$ with both true collars intact. The planar noncircular middle tangent and its geometry are starting controls which may change in subsequent fits. They do not prescribe another rigid band in the sought immersion. The deposited lengths and radial reference must be frozen for a claimed fixed-metric refinement.

Consequently two scalar angle fields with hard donor collars give actual registered positions for the whole annulus throughout the search. Obtaining a small, uniformly controlled (4), or the corresponding two uniform errors in (2), on one fixed reference while verifying the same bridge's global normal tube is still the substantive existence problem. The [one static sphere and marking argument](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md) then converts the complete physical certificate to every phase. For a refinement family the fixed marker also needs the uniform geometric margin stated there.

## A registered embedded reference and a nonempty starting cone

The two actual donors above also give a choice of embedded $X_0$ with the same marked open collars and the physical diameter budget. Write $\varrho_h=|X_h|$ here. On the upper shoulder its true frame bounds give
$$
 X\cdot N\ge .293(.83)-1.184(.065)(.584)/.9978-.24(.584)>.057 .
$$
Indeed $X_h=h n_h^*+b\widehat e$, $N_h\cdot n_h^*=T_Z/|e_h|$ and $N_h\cdot\widehat e=-e_Z^{\rm comp}N_Z/|e_h|$, with $e_Z^{\rm comp}$ the vertical component of the unit tangent. On the exact cap $N_Z>\cos(3.68\cdot .22524)>.67$ and $|N_h|<.74$, so $X\cdot N>.7485(.67)-.22524(.74)>.33$ throughout for the entire admitted interval of pole heights. At the shoulder rim $X_Z/\varrho_h\le .24/.293<.82$; the disk rim has $X_Z/\varrho_h>.7485/.22524>3.32$. The shoulder has positive physical azimuth derivative at every label. The cap's projected nonpolar latitude curves have positive oriented curvature by $-vN_Z+p\ell T_Z>0$. Their tangent winding is one by continuation from the regular pole. Their two mirrors and half-turn put the center inside each strictly convex projected curve, so physical azimuth is a regular degree-one parameter there as well. In coordinates $(t,\phi)$ of physical azimuth, $X=\varrho_h n(\phi)+X_Z e_Z$ satisfies
$$
 X\cdot(X_\phi\times X_t)=\varrho_h^3\,\partial_t(X_Z/\varrho_h)|_\phi .
$$
Thus the direction slopes on both true collars increase with $t$, using the common poleward orientation, and the two retained direction regions are disjoint.

For clarity, the [two-rim spherical annulus construction](an-embedded-world-bridge-with-two-prescribed-rim-jets-in-a-spherical-annulus.md) can now be made at fixed physical $\phi$. Extend the donors slightly and copy open ends. Between them prescribe the derivative of $\zeta=X_Z/\varrho_h$ as the sum of each true positive derivative multiplied by a short nonnegative end cutoff and $C(\phi)\psi(t)$, where $\psi$ vanishes on the copied ends and is positive through the free interior. The supports overlap so the sum is positive everywhere. Choose $C(\phi)$ by the required integral of $\zeta_t$; shrinking the end cutoffs gives $C(\phi)>0$ by the uniform separation just established. This gives the exact $\zeta$ on both open ends. Independently interpolate the physical radii $|X|$ by a smooth convex combination of the two extended donor radii and any fixed interior value in $(0,1.25)$. After shrinking the copied ends, all values remain strictly below $1.25$. The resulting position at angle $\phi$ is the chosen radius times $(n(\phi)+\zeta e_Z)/\sqrt{1+\zeta^2}$. It is a single radial graph and fills the gap between the two donor graphs. Preserve both meridian mirrors in these scalar choices and reflect the joined upper half across the waist. This gives a complete $C^2$ embedded sphere with the same two actual collars and $D<2.50$.

For every free latitude $|\partial_\phi X_h|\ge\varrho_h>0$. Reparameterize by normalized true arclength starting on the marked first mirror. On the copied donor collars this recovers their original $u$, since they already have uniform angular speed and that origin. Tangent winding remains one, so the resulting actual reference is in chart (1). Choose any $0<r_0<\operatorname{reach}(X_0)$, which exists for a compact $C^2$ embedded surface. For its actual $U=(X_0)_t$ choose smooth positive $\lambda_0$ equal to the true speed on the collars, and such that $2\lambda_0^2>\max_u(|U|^2+(U\cdot e)^2)$ throughout the free bridge. The inequality has strict room at the exact collars. The Schur complement gives a relative maximum Gram eigenvalue strictly below two, and immersion gives a positive minimum. Compactness therefore gives some $\varepsilon_0<1$ for the full Gram error. Taking $n$ from the physical meridian direction and the ordered chords from this same $X_0$, cones (5) and (6) hold at $(\varepsilon_0,r_0)$ on the complete sphere. The reference has a proved positive tube and an embedded whole position. Neither its tube radius nor its metric accuracy has been identified with the target endpoint values. The initial $\lambda_0$ is a search choice; a claimed refinement must freeze the selected metric.

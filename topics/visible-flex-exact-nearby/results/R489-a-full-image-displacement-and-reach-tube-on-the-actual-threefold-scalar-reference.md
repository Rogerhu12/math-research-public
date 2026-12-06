# R489. A full-image displacement and reach budget around the 848-node threefold scalar reference

This is a conditional result at the actual 847-panel, 46-mode input on the repaired R487 metric. It gives an explicit first-derivative tolerance for a $5\%$ full-image Hausdorff witness and a separate second-derivative tolerance for reach. A solution of the global embedding equations in these tolerances is still required.

## The fixed reference and the hypotheses

Let $g_*=w_*^2(dT^2+d\theta^2)$ be the exact unperturbed R487 metric. $T=0$ is the southern join at $w_*=1$. The [physical clock](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-R487-848-clock.json) fixes 848 dyadic nodes $T_i$. Its entries agree entry by entry with the [archived physical times](../notes/2026-12-06-e68bc6c3-R487-46-scalar-material-time.json) after subtracting the specified southern clock offset. The [three archived nodal traces](../notes/2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs) give the rational cosine coefficients of $\bar v,\bar v_T,\bar v_{TT}$ at these same nodes, for all $\cos(3j\theta)$, $0\le j\le128$. Use the unique quintic Hermite interpolant on every exact pair $T_i,T_{i+1}$ for every mode. This defines one scalar $\bar v$ on the full annulus. Set $\bar r=\sqrt{2\bar v}$. The center for the underlying bidirectional trial is $O_z=2.1031944$, with the northern pole-height input $4.20644613$.

Consider a closed $C^2$ threefold, reflection-symmetric isometric immersion of a sphere in $\mathbb R^3$, axis through $O$. The rotational material metric is $g=w^2(dT^2+d\theta^2)$ on the annulus; these coordinates are shared with the reference. Write $r=|X-O|$, $v=r^2/2$. Require throughout the annulus
$$
 \left|w/w_*-1\right|\le .000105,\quad |r-\bar r|\le .0001,\qquad
 |\partial_T(r-\bar r)|,\ |\partial_\theta(r-\bar r)|\le .0001\,w .
 \tag{1}
$$
Suppose both caps from their cut circles to their respective poles have meridian arclength at most $.01834$ and principal curvatures of absolute value at most 6. Then $X$ is embedded, $D<4.212$, and one of the two rigid phase rotations by $\pi/3$ satisfies
$$
 d_H(R_{\pi/3}X(M),X(M))>.21080>.05D.
 \tag{2}
$$
The phase sign can be chosen to carry the designated wide meridian to the narrow one. A reflection interchanges the two choices. The bound is for whole point sets.

For reach add the following annular assumption. Compare the matrices of $\operatorname{Hess}_g v$ and $\operatorname{Hess}_{g_*}\bar v$ in their respective ordered orthonormal material frames $(w^{-1}\partial_T,w^{-1}\partial_\theta)$ and $(w_*^{-1}\partial_T,w_*^{-1}\partial_\theta)$. Require operator-norm difference at most $.25$. Then the whole annular principal curvatures have absolute value below $7.078$, and the unmarked closed immersion already has reach at least $1/7.5>.03D$.

A direct sufficient tolerance in the original scalar variable is
$
 |v-\bar v|\le.000055,\qquad |v_T-\bar v_T|,\ |v_\theta-\bar v_\theta|\le.000055\,w .
$
Indeed the six Bernstein coefficients of each radial panel give $\min_{i,k}(V_{0,k}^{\rm low}-\sum_{j\ge1}|V_{j,k}|^{\rm up})$ as a lower bound on $\bar v$. Over the complete archive this gives $\bar r>1.08406831$ (the lowest coefficient occurs at panel 437, Bernstein index 1). Consequently $r>1.0839$ and $|r-\bar r|=2|v-\bar v|/(r+\bar r)<.0000508$. At the reference $\lvert \bar r_i\rvert\le w_*$ by the positive support calculation. From $v_i=r r_i$ and $w_*/w\le1/(1-.000105)$ one gets $|r_i-\bar r_i|<.0000977w$ for each material coordinate. The second-derivative price for reach remains separate.

The original R487 caps have the required small intrinsic lengths. The southern cutoff gives $\arcsin(.998e^{-4})/.998<.01834$ (the dyadic clock changes this by less than $10^{-12}$). The northern join radius satisfies $W\le\exp(T_{60}u(T_{28}))<2.31$ by the R487 slope signs. Its explicit cap formula gives $x<.0068$ at the northern cut, $|u|>.9999$ between that cut and the pole, and length at most $W x/.9999<.016$. The cap curvature hypothesis concerns the actual immersion. The compact phase column $|\lambda|\le .000103$, $\|h\|_\infty\le1$ of R487 obeys the metric part of (1).

## Center support, radius and polar directions

The [full interval checks](../notes/2026-12-06-e68bc6c3-amplitude-R489-scalar-witness-certificate.mjs) and [receipt](../notes/2026-12-06-e68bc6c3-amplitude-R489-scalar-witness-receipt.json) give $r<2.103375$ throughout the annulus, $r>2.10317$ on the two designated cut-axis points, and
$$
 s=|(X-O)\cdot N|=r\sqrt{1-(r_T^2+r_\theta^2)/w^2}>.40017
$$
on the whole annulus. On either cap the distance $d$ of the pole from $O$ is greater than 2 by the cut estimate and the meridian length bound. The unit tangent of any arclength-parametrized meridian is initially horizontal, since the tangent plane at a threefold pole is horizontal. Its Euclidean curvature is bounded by 6, because it is a material geodesic. With $a=.01834$, its horizontal displacement is at most $a$ and its vertical displacement from the pole is at most $3a^2$. Its normal changes in angle by at most $6a$. Hence cap support is at least $d(1-18a^2)-a>1.96$. Also $d\le r_{\rm cut}+3a^2$, and the whole cap has
$$
 r\le r_{\rm cut}+6a^2+\frac{a^2}{2(d-3a^2)}<2.106 .
$$
These bounds give $D<4.212$. The direction map $n=(X-O)/r$ is a local diffeomorphism everywhere by positive absolute support. Compactness makes it a covering of the round sphere. The simply connected target gives degree one in absolute value and a global diffeomorphism. In particular $X$ is embedded and
$$
 \gamma=n^*g_{\mathbb S^2}=(g-dr^2)/r^2 .
$$
The two poles have opposite directions. The fixed meridians of material reflections are round meridians for $\gamma$. Their increasing spherical latitudes measured from the southern pole are obtained by integrating $\sqrt{\gamma_{TT}}$ along the corresponding axis.

Only the *difference* of the two spherical latitudes at the southern cut enters the witness. In each of the two meridian planes the signed horizontal displacement after arclength $a_s$ satisfies $a_s-6^2 a_s^3/6\le R\le a_s$: integrate the lower bound $\cos(6s)\ge1-18s^2$ for the horizontal tangent component. Both meridians have the same $a_s\le a$. Their cut latitudes equal $\arctan(R/(d-\Delta z))$ with $|\Delta z|\le3a^2$. Subtracting, using $|\arctan'|\le1$, bounds the absolute difference by
$$
 6a^3/(d-3a^2)+6a^3/(d-3a^2)^2<.000028 .
$$

## A material rectangle excludes every point of the phase image

Choose the wide-axis point $p$ with $\theta=\pi/3$ and $T=(T_{410}+T_{411})/2$. Its radius lies in $[1.1397,1.1402]$. Let $p_0$ be on the narrow axis $\theta=0$ at the same true spherical latitude. Its direction is the desired rigid phase rotation of $n(p)$, by the material angular normalization at the regular pole and the two mirror planes. Along either axis the spherical length density is $\sqrt{w^2-r_T^2}/r$. Integrating on the whole annulus from the cut to the selected endpoint and including the polar difference just bounded gives
$$
 .55255<T(p_0)<.55465 .
$$
The wide-minus-narrow comparison at the lower endpoint is greater than $.00012539$ and at the upper endpoint is less than $-.00016276$, including every error in (1).

On $\mathcal R=\{.18\le T\le.85,\ |\theta|\le.32\}$ put $c=.64$. The piecewise constant values of $b$ are $.43,.60,.70,.76$ between successive breaks $.18,.29,.44,.52,.85$. The complete local test gives
$$
 \gamma\ \ge\ b(T)^2\,dT^2+c^2\,d\theta^2.
$$
Indeed $w^2-b^2r^2$ and $w^2-c^2r^2$ are positive there. The exact rank-one test subtracts $r_T^2/(w^2-b^2r^2)+r_\theta^2/(w^2-c^2r^2)$ from 1. All accepted boxes leave more than $.1160$.

Write $B(t)=\int_{.18}^t b$. A path starting at $p_0$ which stays in $\mathcal R$ has length at least the Euclidean distance of its endpoints in coordinates $(B(t),c\theta)$. A path which exits pays at least
$$
 e=\min\{B(.55255), B(.85)-B(.55465),.32c\}=.2048
$$
before first exit. Thus all exterior image points are at distance at least $r(p)\sin e>.23177$ from $Y=r(p)n(p_0)+O$, by minimizing distance over all radii at an angle at least $e$. For an interior point $q$ use the angular lower bound
$$
 d_0=\min\{e,\sqrt{\operatorname{dist}(B(T),[B(.55255),B(.55465)])^2+c^2\theta^2}\}.
$$
The exact squared Euclidean distance is at least
$$
 (r(q)-r(p))^2+4r(q)r(p)\sin^2(d_0/2).
$$
All 58404 accepted local angular-radial boxes give distance greater than $.21080102$. The reflected half of the rectangle gives the identical bound. Points in the rest of the full sphere were covered by the first-exit argument, independently of azimuthal symmetry reductions. This proves (2).

## Reach and stationary grips

In orthonormal coordinates $A=(\bar v_{TT}-u_*\bar v_T)/w_*^2-1$, $B=(\bar v_{T\theta}-u_*\bar v_\theta)/w_*^2$, $C=(\bar v_{\theta\theta}+u_*\bar v_T)/w_*^2-1$, where $u_*=(\log w_*)'$. For any Euclidean immersion $\operatorname{Hess}_g v-g=((X-O)\cdot N)\,II$. The norm of the reference two-by-two symmetric matrix is $(|A+C|+\sqrt{(A-C)^2+4B^2})/2$. The checker adds the full $.25$ discrepancy before dividing by a lower bound for the **true** support on the same box. Its 2471 accepted boxes bound this ratio by $7.077180$. With the cap hypothesis and support bound, the inward and outward normal layers of R342 give reach at least $1/7.5$.

If the two polar caps contain genuine stationary flat grip patches, their union has diameter greater than $4$ in the limit of poles (the pole separation is $d_s+d_n>4$). The stationary marking construction of R453 can use four distinct curvature levels $7.15,7.25,7.35,7.45$ above the unmarked curvature bound, with global curvature below $7.5$. Choose marks with $C^1$ cost small enough to retain support greater than $.3$ and pointwise $C^0$ cost less than $.00003$. The phase family changes the whole-image Hausdorff witness by at most $.00006$ and $D$ by at most $.00006$, leaving (2) above the $5\%$ threshold. The stationary distinguished marks give $\delta_{\rm E}>0$ by the same argument as R453, and the normal layer bound persists at every phase. This application requires actual caps and a common closed nonlinear solution after the grip construction. The tolerance result by itself provides neither.

## What the certificate encloses

The [fine radial metric table](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-radial-metric-enclosures.mjs) uses the rational Hermite pieces of R487 with outward fixed-point arithmetic at denominator $2^{128}$. On the southern chart it integrates $(\log w_*)'=u_*$ on intervals of length $1/32768$ using the two endpoint values, including the full first-root value enclosure in the one interval crossing that root. Monotonicity is known from R487. The [global table](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs) uses the same argument at step $1/1024$, includes both extrema, and evaluates the northern cap from its explicit analytic formula. The allowance $1.0011$ covers a fractional coarse cell since $|u_*|\le1$. The first-derivative and curvature checks use the actual metric allowance in (1).

The [angular and radial interval code](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs) converts each quintic to Bernstein coefficients from its two exact value, first-derivative and second-derivative jets. It differentiates the Bernstein coefficients for radial derivatives. For angular intervals it sums the first 32 physical harmonics with interval sine and cosine and includes every remaining stored harmonic through 128 by its coefficient norm with the corresponding derivative factors. The sine and cosine enclosure uses reduction by 256, Taylor terms through degree 18 or 19 with error below $2\cdot10^{-20}$, and eight interval doublings. Valid ball tests use $\sin x\ge x-x^3/6$ for $0\le x\le.11$, and the same inequality for the exterior threshold $x=e$. The axis integrals use the signs $1$ and $(-1)^j$ for the two exact meridians, with adaptive dyadic radial subdivision to widths at most $.00009$. A direct Bernstein coefficient norm encloses the radius at every annular point. Cut and pole error accounting is as above.

The elementary binary64 interval endpoints are padded by $2^{-48}(1+|x|)$ after arithmetic. Square-root candidates are checked by squaring. The compressed integer recurrences and the clock identity are checked before accepting any bounds. The recorded result is from the V8 component runs and the combined threshold test; the executable certificate prints the same fields from the fixed public inputs. Run `node 2026-12-06-e68bc6c3-amplitude-R489-scalar-witness-certificate.mjs` in the notes directory.

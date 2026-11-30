# Complementary hard centers and a diameter budget for the lowered wall

**Scope update, 2026-11-30.** The opposed-center and embedded-seed statements below hold only in their stated scope. The same full hard layout is now excluded by [two interior balls and the stationary curvature radius](R938-two-interior-balls-exclude-the-lowered-three-quarters-disk-layout.md), in either choice of global bounded side. The complete 51-direction solves for active lengths 3.25 and 3.75 were never launched. The separate opposed-center cover actually passed in run 46401319558; that result does not imply existence of a closed completion with the required reach.

Place the entire marked stationary wall with parallel radius $S=2/5$ at upper height $Z_t=-29/20$, translating its previous position by $-7/20$. Use the same actual radius $R_b=\operatorname{fl}(1.02)+3/10$, rounded flange radius $R_i$, bottom engravings, and [stationary profile and six traces](R938-a-stationary-wall-and-the-entire-Enneper-disk-at-radius-two-fifths.md). The stationary first form, the [long active metric](R938-one-buffered-material-from-the-Enneper-disk-to-the-lower-planar-rim.md), and both open material germs retain their lengths, slopes and second derivatives. The new spatial end data translate the complete outer planar germ. The authentic Enneper disk and its open extension stay in their original coordinates. The stationary and moving pieces use the same orientation as in [the upper-wall obstruction](R938-complementary-balls-exclude-the-minus-eleven-tenths-wall.md). Put $\tau=2/5$. We check complementary centers with that fixed absolute radius; its relation to the diameter is established separately below.

## Every hard disk–wall pair

Use the Enneper formula and notation of the upper-wall obstruction. For $x=|p|^2$, $c=\cos2\phi$, $z=xc$, $g=1+x$, the horizontal radius squared of $C=E-\tau n$ equals
$$
 A=x(1+x/3)^2-\frac43 z^2+\frac{4\tau(1-x/3)}{1+x}z+\frac{4\tau^2 x}{(1+x)^2}.
$$
At the nearest angular position on the rim the squared distance between this center and an outer rim center is
$$
 (R_b-\sqrt A)^2+\big[z-Z_t-2\tau/(1+x)\big]^2 .
$$
To also cover the upper flange and side, use the lower bound with positive parts of **both** quantities inside the squares. Indeed the radius of any of their outer centers is at least $R_b$, and its height is at most $Z_t+\tau$. These inequalities follow immediately from the upper flange and $r\ge R_i$, $z_{\rm side}\le Z_t$, $n_r\ge0$, $n_z\le1$. The whole hard parameter rectangle is $0\le x\le(377/500)^2$, $-1\le c\le1$. This contains the complete actual extension since $r(a)<.754$. The public evaluator subtracts $4\tau^2$ from the displayed lower bound. It encloses $A$ above by directed rational products, uses monotonicity of $x/(1+x)^2$ here and takes an upper square root by integer arithmetic on a $2^{-80}$ lattice. Every positive leaf certifies both angular orders and every corresponding rim, flange and side point. Unresolved leaves retain their entire parameter bounds.

The other opposite pair has the disk center $E+\tau n$ at height at least $-.754^2>-.569$, since $n_z>0$. On the unmarked stationary part all inner centers are at most $Z_t-\tau$, by subtracting $\tau n$ from the parallel wall. An inner center of an engraved bottom point has height at most $z(\pi)+\tau\le Z_t-\tau$ as well. The vertical difference exceeds $2\tau$. In the original order an outward bottom center has height at most $z(\pi)\le Z_t-2\tau$. The disk inner center has height at least $-.754^2-\tau>-.969$, again giving a vertical separation exceeding $2\tau$. These arguments include the boundary circles and all marks.

## Both centers based on the same prescribed piece

For the unmarked stationary part the centers displaced inward and the exterior supporting planes are those of a convex parallel body of radius $\tau$. Its inside and outside tangent balls have disjoint interiors. For two graph points on the bottom let $h$ be their horizontal displacement and $L=.314$ an upper bound on the Hessian norm. The unit normal map has Lipschitz constant at most $L$ in horizontal coordinates and each ordered chord–normal dot product has absolute value at most $L|h|^2/2$. In [R882 (2)](R882-opposite-side-rolling-balls-and-the-required-clearance-above-a-marked-flat-bottom.md) either sign is therefore bounded below by $(1-\tau^2L^2-2\tau L)|h|^2>0$ for distinct points. Relative to a side or upper-flange center both centers of a genuinely engraved point have radius below $.223+\tau(.0063)<.226$, by direct differentiation of the three disjoint profiles. Both centers of a side or flange point have radius $\ge R_b>1.3199$, so these opposite centers have distance greater than $2\tau$.

For two disk points write $h=q-p=\delta e^{i\alpha}$ and $m=(p+q)/2$. Set $a=|m|$, $b=\delta/2$. Then $a^2+b^2\le(377/500)^2$ by the parallelogram identity. The same exact chord and endpoint formulas used in the stationary-wall paper give
$$
 \frac{|E(q)-E(p)|^2}{\delta^2}\ge 1+2a^2-\frac23b^2,\qquad
 |n_q-n_p|^2=\frac{4\delta^2}{g_pg_q}.
$$
In the sum of the two endpoint normal dot products the leading terms $\delta^2\cos(2\alpha)$ cancel. Subtract their two $1/g$ coefficients using $|g_p-g_q|\le2a\delta$ and bound the remaining cubic terms by their absolute values. Thus
$$
 \frac{|(E(q)-E(p))\cdot(n_p+n_q)|}{\delta^2}
 \le\frac{2a\delta}{3}\frac{\delta^2+g_p+g_q}{g_pg_q},
 \quad g_p+g_q=2(1+a^2+b^2),\quad g_pg_q\ge1+2a^2+2b^2 .
$$
The first lower bound on the squared chord is positive on this domain. Multiply the R882 (2) lower bound divided by $\delta^2$ by $g_pg_q$. The result is bounded below by the polynomial
$$
 1-4\tau^2+4a^2+\frac43b^2+4a^4+\frac83a^2b^2-\frac43b^4
 -\frac{32}{15}ab(1+a^2+3b^2).
$$
The second public cover proves its sign by monotone rational endpoints on rectangles in the first quadrant, excluding only rectangles wholly outside the disk constraint. Positive leaves certify both complementary signs for every distinct pair. At $\delta=0$ the two balls based at that same point have centers exactly $2\tau$ apart. Either opposed-center inequality also implies the associated point-to-ball inequalities by the triangle inequality.

## An embedded overhang on this placement

Use the two-ended graph $X_0=(1-v)E+v(Re_r+Z_t e_z)$ with $u,v=S(u)$, $S(t)=10t^3-15t^4+6t^5$ clipped by constant extension, and the authentic continuation clocks defined below. Here $u=\operatorname{clip}_{[0,1]}((s-1/200)/(s_{\rm end}-1/200-1/32))$. Continue the core in its true arclength through $1/200$, then with speed $1-S$ on width $.12$ to a constant. Define $R=R_b$ minus the identical outer continuation applied to $s_{\rm end}-s$ with authentic width $1/32$. Then $E$ is taken at the inverse of $r+r^3/3$ in the continued core arclength. Write $(r,\theta,z)$ for the resulting world cylindrical coordinates. In order set
$$
 f=S(10u)S(4(1-u)),\quad T=S((u-.22)/.28),\quad
 z_1= Z_t+(z-Z_t)[1+f(.30\cos2\phi-.30)],
$$
$$
 r_1=r+.48S((z_1-Z_t)/.72)T,\qquad
 \theta_1=\theta+\frac{\pi}{5}S((r_1-.91)/.22)S((z_1-Z_t)/.70).
$$
The horizontal projection of $X_0$ is $A e^{i\phi}-B e^{-3i\phi}$ for $A=(1-v)r_E+vR$, $B=(1-v)r_E^3/3$, where $r_E$ is the continued Enneper parameter. We have $A>3B$, $A'\pm B'>0$ since the two radial speeds are nonnegative and $R>1.22>r_E+r_E^3/3$. At every $s$ at least one relevant weighted speed or $v'$ is positive. This proves a positive polar projection determinant and increasing $s$ with horizontal radius at fixed physical azimuth. The radial circles are simple star-shaped circles since $\partial_\phi\arg P>0$ (multiply by $|P|^2$ and bound below by $(A+B)(A-3B)$). Thus the height change stays on a single graph. The multiplier is in $[.40,1]$. At fixed azimuth and modified height, adding the radial offset is an injective regular radial map with derivative at least one, using the nondecreasing $T(s)$; extend $T$ constantly past the two rims. The last change is a shear in the azimuth invertible by subtraction. Together these maps preserve regularity and embedding of the actual complete cap. All added fields vanish on the hard open ends; on the inner one $r<.898<.91$ and on the outer one $z=Z_t$. At $u=1/2,\phi=0$ the multiplier is one, $T=1$ and $z_1-Z_t>.72$, whence $r_1>(.609+1.228)/2+.48>1.398>R_b$. This cap is a genuine spatial overhang. All interior points away from its outer flat opening have $z_1>Z_t$, and at the flat opening both transverse moves vanish. It meets the entire stationary part only at the common boundary. Rotation about the vertical axis with inverse rotation of the material label gives the complete continuous family; the stationary shell and its marked holding region are fixed.

The unmarked parallel core lies in the cylinder $r\le1.33$, $-1.926\le z\le-1.84$, and the whole marked stationary part is within $.400025$ of it, by translation of the explicit stationary profile estimates. Every moving point satisfies
$$
 r_1<\min(1.801,\,.971+.350v+.48T),\qquad -1.45\le z_1\le .64-2.09v .
$$
The following outward bounds follow by inserting the monotone quintic at the ends of each $u$ interval. The third column is deliberately an upper bound on $z_1+1.926$, allowing direct use of the deepest core cylinder face.

| $u$ | $r_1$ upper bound | $z_1+1.926$ upper bound |
|---|---:|---:|
| $[0,.22]$ | $1.000$ | $2.567$ |
| $[.22,.35]$ | $1.27$ | $2.412$ |
| $[.35,.425]$ | $1.53$ | $2.075$ |
| $[.425,.5]$ | $1.63$ | $1.817$ |
| $[.5,1]$ | $1.801$ | $1.522$ |

Squaring shows that on each row $(r_1+1.33)^2+(z_1+1.926)^2<3.599^2$. The same bounds give $r_1^2+(z_1+.8)^2<1.96^2$. The core disk also satisfies the first row. Thus mixed separation is less than $3.599+.400025<4$, moving–moving separation is less than $3.92$, and stationary–stationary separation is less than $3.47$. This proves $D<4$ for this complete seed, so $\tau=2/5$ is sufficient for the required $D/10$ if that radius is achieved. The stationary portion itself provides a fixed open holding region of diameter greater than $.8$.

The public opposite-center calculation concerns the two prescribed pieces. The two covers report their own status and entire terminal rectangles. The overhang proof gives a complete embedded initial world and its diameter budget. Its remaining metric strain, contacts involving the open connector, and macroscopic movement must be evaluated on this same world. A perturbed world carries its own diameter and physics.

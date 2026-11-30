# Translating a complete turn while keeping both closed end caps and every longitudinal material length

The position of a turn, rather than its total angle, can change inside a closed thickened strip. The family below has a new fixed initial metric, two exactly matched longitudinal end germs, uniformly positive reach, a labelled amplitude greater than $0.205$ and a positive change of image. It matches the longitudinal metric on the whole middle strip and all three metric entries on both open faces and both end caps. The remaining metric error has a single explicit shear coefficient. This gives spatial data on one sphere; it does not establish a complete isometry.

## Moving the turn and retaining the complete material

Use the hinge $p_\sigma$, smooth step $S$ and material equation of [the rounded strip](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md), now with
$$
L=1,\quad w=.02,\quad r=.14,\quad e=.008,\quad R=.07,\quad
\sigma=2^{-30},\quad b=(\pi r+e)/2.
$$
Let $\alpha$ be its increasing full turn, with $\alpha=0$ at $u\le-b$, $\alpha=\pi$ at $u\ge b$, $\alpha(-u)=\pi-\alpha(u)$ and $0\le\alpha'\le1/r$. Put $d=.27S(t)$ and $\alpha_d(v)=\alpha(v-d)$. Define the plane frame and generator by
$$
T_d=(\cos\alpha_d,-\sin\alpha_d),\qquad
N_d=(\sin\alpha_d,\cos\alpha_d),\qquad C_d'=T_d,\qquad C_d(-1/2)=0.
$$
Its left and right straight portions have lengths $a+d,a-d$ where $a=1/2-b>.276$. Thus the entire moving turn stays within the two actual straight end collars. Its height drop $J$ satisfies $2r\le J\le2r+e$. Indeed the positive measure $dv-r\,d\alpha_d$ on the turn has total mass $e$. The horizontal displacement of the complete turn is zero by symmetry.

For every point of the original common material
$$
M=\{(u,y,h)\colon h^2+p_\sigma(|u|-1/2)+p_\sigma(|y|-w)=R^2\}
$$
solve the strictly increasing scalar equation
$$
V+h\alpha_d(V)=u+h\alpha(u).
\tag{1}
$$
Both derivatives with respect to their own longitudinal argument are bounded below by $1-R/r=1/2$ and above by $3/2$. Both sides range over the entire real line. On common straight end germs, including both caps, $V=u$. On $[-1/2,1/2]$ the true map is an orientation-preserving diffeomorphism onto the same interval for each $h$. Consequently $(u,y,h)\mapsto(V,y,h)$ is a diffeomorphism of the whole smoothed material sphere, jointly through second order in space and time, with identity initial value. Take
$$
F_t(u,y,h)=(C_d(V)+hN_d(V),\,y)
$$
in planar and transverse coordinates. Its image is exactly that of the translated turn with the original smoothed cross sections.

In the orthogonal moving frame the spatial differential is
$$
\big((1+h\alpha'(u))du+f\,dh,\ dy,\ dh\big),
\qquad f=\alpha(u)-\alpha_d(V).
\tag{2}
$$
In particular the frozen initial form is the restriction of $(1+h\alpha'(u))^2du^2+dy^2+dh^2$. Equation (2) matches its entire restriction to $dh=0$, including every fixed-$(y,h)$ longitudinal segment in the middle. It matches all three entries on each upper and lower flat material face $h=\pm R, |y|<w$, and on both full caps and straight germs. On a curved transverse side the mixed discrepancy is precisely $2(1+h\alpha'(u))f\,du\,dh$ and the remaining quadratic contribution is $f^2dh^2$. This identifies the actual two terms to be corrected.

## A uniform radius for unequal end lengths

The infinite generator and its positive-speed inward offsets have the same convex supporting normal argument as the companion rounded strip, for any radius $s<r$. Their complete ordered normal balls are therefore clear. Cutting the two tails at different lengths requires an additional endpoint check. In coordinates with the left entrance at horizontal coordinate zero the whole curved arc has nonnegative horizontal coordinate: its horizontal derivative changes sign only at the halfway angle and its net displacement is zero. The two straight tails project onto negative half-lines. At either endpoint the inward tangent points towards increasing horizontal coordinate. A point of the segmented curve lying behind this endpoint must be on the opposite straight tail and so differs in height by $J\ge2r$. Its chord is at least $2r$, enough for either radius-$s$ ball in every unit direction. For points ahead of the endpoint the extra outward-tangent component in the endpoint normal cone only decreases the scalar product with the chord. These two cases give the full ordered ball inequalities for every endpoint direction. The chord comparison and the interval product therefore give reach at least $r$ for the median rectangle $K_d=C_d([-1/2,1/2])\times[-w,w]$. They also give the squared-distance formula used in the companion proof on the tube of radius $r$.

At unsmoothed level distance $R$, the outer normal center lies at distance $2R=r$; continuity of the distance along the normal ray from distances $<r$ gives the same empty open ball at the endpoint $r$. The inner and outer balls thus give comparison radius $R$. At a point of the smoothed shell the matched point on this level is within $2\sigma$ and the two normal directions differ by at most $42\sigma$, since the gradients differ by at most $2\sqrt2\sigma$ and the level gradient has norm $2R$. On a straight chord of length at most $.001$ the companion Hessian formula applies with $|h|<.071$, the two longitudinal terms having disjoint supports. Its operator norm is at most $\max(2,2(.071)/(.14-.071))<2.06$ and $|\nabla f_{\rm level}|>.139$. This gives the ordered inequality at $\tau=.066$ since $.066(2.06)<.139$. For longer chords of length $l$, the enclosing generator rectangle has horizontal width at most $a+.27+r+e<.695$ and height $J\le.288$; hence all shell chords have length $<1$. At both endpoints the comparison normal inequality gives
$$
2\tau|n\cdot\Delta|\le (\tau/R)(l+4\sigma)^2+
2\tau(4\sigma+42\sigma l)<.944l^2+15\sigma<l^2.
$$
The last inequality uses $l\ge.001$ and $\sigma=2^{-30}$. The ordinary strict nearest-point comparison on this closed embedded level proves $\operatorname{reach} F_t(M)\ge.066$ at every time. The increasing reparametrization (1) preserves this conclusion for the full material map.

## Two labelled points and an independent diameter comparison

Initially the centerline fits a rectangle of width at most $a+r+e<.4243$ and height at most $.288$. The product with the transverse interval and its smoothed radius-$R$ tube give
$$
D_0\le\sqrt{.4243^2+.288^2+.04^2}+2(.07+\sqrt2\sigma)<.655.
$$
Thus $.066>.1D_0$. Use the two true labels $(u,y,h)=(\pm1/2,0,-R)$. Equation (1) leaves both labels unchanged. Their initial separation is $j=J-2R$, where $.14\le j\le.148$. Their end frames stay fixed, and the final relative displacement has horizontal component $2d=.54$ and the same vertical component $j$. Their change in separation is at least $\sqrt{.54^2+.148^2}-.148>.410$. This proves $\delta_{\rm mat}>.205>.3D_0$, including improper rigid registrations.

For a separate image witness, use the two points with $h=0$, $y=w+p_\sigma^{-1}(R^2)$, $u=-1/2$ and $u=.27$. These belong to the same material and (1) again gives $V=u$. At the final time the latter lies halfway around the true turn, whose horizontal travel from the entrance is at least $r$ by the same positive excess measure. Their horizontal separation is at least $a+.27+r>.686$. Therefore $D_1>.686$ and the rigidly registered image discrepancy is greater than $(.686-.655)/2=.0155$. No estimate on a discrete interpolation is used for these image or material claims.

The two endpoint labels and this separate diameter pair can be retained during a subsequent spatial correction. An implementation may move both curved sides and the face and cap neighborhoods; it must then measure the actual corrected full metric and all ordered geometry. Formula (2) and the uniform reach above apply to the displayed reference family before such additional changes.

## A sharper initial diameter and the radius used by subsequent corrections

At the centered initial configuration compare the actual median generator with a semicircle of radius $r$ and the same two straight tail lengths $a=1/2-b$. Pair points on the turns by tangent angle and points on a tail by their distance from its turn endpoint. For any two ordered labels, the two oriented displacements differ by the integral of the unit tangent against $d\mu=du-r\,d\alpha$ over the portion of the turn *between these labels*. The straight segments have identical displacement. As $d\mu$ is positive and has total mass $e$, the chord difference is at most $e$, including a chord with endpoints on opposite straight tails.

For the ideal generator the diameter is exactly $r+\sqrt{a^2+r^2}$. Put its circle center at $(0,0)$, its semicircle in the right half-plane, and its two tails along $[-a,0]\times\{\pm r\}$. The full circle is within distance $r+\sqrt{a^2+r^2}$ of either tail endpoint; convexity of distance along each segment gives the same bound for each tail point. Distances within the arc are at most $2r$. The two-tail distances are bounded by $\sqrt{a^2+4r^2}\le r+\sqrt{a^2+r^2}$. From either far tail endpoint the line through the center reaches the right semicircle at exactly $r+\sqrt{a^2+r^2}$. Hence the actual centered generator has diameter at most this value plus $e$. The median product and the smoothed shell consequently satisfy
$$
D_0\le\sqrt{\bigl(r+\sqrt{a^2+r^2}+e\bigr)^2+(2w)^2}
        +2(R+\sqrt2\,\sigma)<.600 .
$$
Indeed $\pi>3.1415$ gives $a<.2761$, and $.2761^2+.14^2<.3096^2$. The median generator diameter is therefore less than $.4576$; adding the transverse interval in quadrature gives less than $.4594$. The final radius increment is $2(.07+\sqrt2\,2^{-30})$.

The uniform reach of the displayed translated family is still at least $.066$. For a subsequent corrected shape with the very same frozen initial sphere the sufficient absolute radius may now be taken as $.0600>.1D_0$. The two material labels still give $\delta_{\rm mat}>.205$. The true final diameter lower bound from the preceding section also improves the independent image conclusion to $\delta_{\rm E}>(.686-.600)/2=.043$. These statements use only the actual analytic geometry and elementary upper and lower bounds; a spatial correction must establish its own ordered clearance at its chosen radius.

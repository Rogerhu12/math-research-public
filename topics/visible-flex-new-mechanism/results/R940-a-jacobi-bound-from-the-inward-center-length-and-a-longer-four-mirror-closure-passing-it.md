# A Jacobi bound from the inward center length and a longer four-mirror closure passing it

**Proved.** The [two-characteristic motion with north-pole degrees three and six](R940-two-characteristics-change-the-pole-degrees-of-the-same-thick-four-mirror-waist-to-three-and-six.md) has a further length restriction. In the small-parameter range used below the strong planar geodesic is **too short** for a positive radial metric on its cap, even allowing curvature up to $1/.29$. Its available center-arc excess is below $.00054$. The angular Jacobi equation requires a strictly larger excess.

Adding one symmetric pair of points to the supporting center hull gives an actual smooth closed motion in which the common mirror length from the positive ring to the pole is in $(1.7840,1.7847)$. It passes the new inequality for every truncation radius along the meridian and every rolling radius in $[.29,.292]$. The lower cap has the reflected statement. The same open waist and polar metric, the same two degree comparisons, the four equal mirror lengths, fixed area form and total mean curvature, $D<2.908$, reach at least $.291$, terminal material witness $>.882$ and positive unmarked motion all hold. There is still no full common metric on the transition annuli.

## A necessary condition on a single planar meridian

Take a nonnegatively curved radial cap of metric $ds^2+J(s)^2du^2$ with
$$
 J(0)=0,\qquad J'(0)=\sigma,\qquad J(L)=j,\qquad J'(L)=-b,\qquad b>0 .
$$
Here $s$ is distance from the regular pole and $\sigma$ is $2\pi$ divided by the period of $u$. Suppose a radial geodesic is a planar convex arc from $(0,H)$ to $(x,z)$ in horizontal and upward coordinates, parametrized by arclength with tangent $(\cos\alpha,-\sin\alpha)$ and outward normal $(\sin\alpha,\cos\alpha)$. Let $\alpha(0)=0$, $\alpha(L)=\beta<\pi$ and assume a principal curvature bound $1/r$. Thus $0\le\alpha'\le1/r$. This includes the geodesic in the reflection plane of a supported positive cap.

The chord of the inward centers in horizontal and **downward** coordinates is
$$
 Z_r=(x-r\sin\beta,\ H-z-r(1-\cos\beta))=d_r(\cos\phi,\sin\phi).
$$
Assume $d_r>0$, $0<\phi<\beta$. Write
$$
 L_r=r\beta+d_r,\quad \Delta=L-L_r,\quad
 A=\max(\phi,\beta-\phi)\le\pi/2,\quad c_A=\tfrac12-A^2/24>0 .
$$
For $0\le v\le L$ use $f_v(s)=s(v-s)_+$ and define
$$
 a_0=r\phi,\qquad a_1=L-r(\beta-\phi).
$$
Then $\Delta\ge0$, and
$$
 \boxed{\displaystyle
 r\big[(\sigma+b)v-j-bL\big]\ \le\
 \frac{\sigma}{r}\left(\int_0^{a_0} f_v(s)\,ds+
                       \int_{a_1}^L f_v(s)\,ds\right)
 +\sigma\sqrt{\frac{v^3\Delta}{3c_A}} .}
 \tag{1}
$$

To prove this, integrate the inward-center velocity $(1-r\alpha')(\cos\alpha,\sin\alpha)$, and project onto the direction of its chord. This gives
$$
 \Delta=\int_0^L(1-r\alpha')(1-\cos(\alpha-\phi))\,ds\ge0 .
$$
In particular $a_0\le a_1$. Set
$$
 \alpha_0(s)=
 \begin{cases}
 s/r,&s\le a_0,\\
 \phi,&a_0\le s\le a_1,\\
 \beta-(L-s)/r,&s\ge a_1 .
 \end{cases}
$$
The same last integral with $\alpha_0$ is zero. The terms containing the angle derivative are identical by substitution at the endpoints. Therefore
$$
 \Delta=\int_0^L(\cos(\alpha_0-\phi)-\cos(\alpha-\phi))\,ds
 \ \ge\ c_A\int_0^L(\alpha-\alpha_0)^2\,ds .
$$
Indeed the curvature bound forces $\alpha_0$ to lie between $\alpha$ and $\phi$ at every $s$. For $u=|\alpha-\alpha_0|$, $t=|\alpha_0-\phi|$, the difference $\cos t-\cos(t+u)$ is at least $1-\cos u$ when $t+u\le\pi/2$. Since $1-\cos u\ge (1/2-A^2/24)u^2$, the estimate follows.

At each point of the arc $0\le K\le\alpha'/r$ by the determinant of the nonnegative shape form. From $J''=-KJ$ and concavity,
$$
 (\sigma+b)v-j-bL\le \sigma v-J(v)
 =\int_0^v(v-s)J(s)K(s)\,ds
 \le\frac{\sigma}{r}\int_0^L f_v(s)\alpha'(s)\,ds .
$$
Replace $\alpha$ by $\alpha_0$ on the right and integrate the difference by parts. The error before multiplying by $\sigma/r$ is at most $\|f'_v\|_2\sqrt{\Delta/c_A}$, with $\|f'_v\|_2^2=v^3/3$. This proves (1). It couples curvature in the transverse direction to length in the meridian plane.

## The actual limiting length of the earlier cap

Use the [constant negative waist](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) and the [four-mirror support closure](R940-equal-meridian-lengths-on-all-four-mirrors-of-a-thick-sphere-with-the-exact-negative-waist.md). The $L$ in this note always starts at the pole and ends at the chosen positive join. Use $r_0=.292$ in the support construction and the pole $H=1.3162$. The strong unperturbed endpoint in the limit of vanishing extra collar width has
$$
 \begin{gathered}
 1.39355<x<1.39382,\qquad .33145<z<.33170,\qquad
 1.6593<\beta<1.6597,\\
 .9962<\sigma<.9966,\qquad 1.0479<j<1.0482,\qquad
 .2915<b<.2920 .
 \end{gathered}
 \tag{2}
$$
For $x,z,\beta$ use the formulas there with $x=b_x+b_*(\cosh(.93\cdot.332)-1)$, $z=z_s-r_0\sin\gamma$, $\beta=\pi/2+\gamma$. For the last three use $\pi/(2\mathcal L),\cosh(.93\cdot.332),.93\sinh(.93\cdot.332)$. The bounds remain strict in the actual construction by sufficiently small choices at each subsequent step.

In the limit, the projected center support on the strong meridian for $0\le\theta\le\beta$ is precisely that of the segment joining $(0,H-r_0)$ to $(a_s,z_s)$ in the original upward convention. Here $a_s=x-r_0\sin\beta$, $z_s=z-r_0\cos\beta$. To verify this statement outside the strong rotational arc, run [the segment verifier](../scripts/r940_check_the_support_segment_before_the_strong_mirror_of_the_negative_waist.js) in Node without arguments. The same V8 run data as in the waist verification give, in columns $0$ through $5450$, with the component errors enlarged to $.000481$,
$$
 Y_x<1.0955,\qquad Y_z+.605Y_x<1.021 .
$$
For all larger columns the limiting ring is on the exactly rotational arc, since $x_{\rm aux}\ge5450\cdot2.6/8192$ and $y_*<.347$ imply $x_{\rm aux}-y_*>1.351$, with the other characteristic also in the constant part. The level there is at $y_*$ by uniqueness. Hence $Y_x\le a_s$ and $Y_z=z_s$ there. The positive slope magnitude $(H-r_0-z_s)/a_s$ is less than $.605$ by the endpoint bounds of the four-mirror result. This proves the upper segment comparison for normals from the north to the horizontal. For normals thereafter up to the rim, use the nonnegative combination of the horizontal and rim normals as in that result. Both support at $(a_s,z_s)$. The variable pair $(0,\pm A,1.024)$ projects to $(0,1.024)$, which cannot increase any of these supports.

The integral of support plus the endpoint term for arc length in that proof now gives exactly $L_{r_0}$ in the limit. The two characteristic changes preserve the limiting positions and normals uniformly. Thus after taking sufficiently small positive widths, analytic approximation errors, collar lengths and smoothing scales, the actual closure has
$$
 L<L_{r_0}+.00003,\qquad 1.7723<L<1.774 .
 \tag{3}
$$
Here $L_{r_0}$ on the right can use the actual perturbed endpoints. This assertion uses only continuity of the support **values** in the integral and the prescribed position and tangent data at each endpoint. The nonumbilic polar change is likewise arbitrarily small. Equality of the four lengths is then imposed and preserved as in the earlier construction.

The actual closed diameter at the first time exceeds $2.90$. Indeed the limiting strong center satisfies $|(a_s,z_s)|+r_0>1.451$ by the strong endpoint formulas. The direction proportional to $(a_s,0,z_s)$ is north of the rim, so on the retained cap the support in that direction has at least this value. Central symmetry and passage to sufficiently small changes give the assertion. Consequently the normalized reach goal for this motion requires the bound used next.

## A contradiction at one truncation

Take $r=.29$. For $r\le\rho\le r_0$, (2) gives $.543<\arg Z_\rho<.546$ and
$$
 L_\rho'=\beta-\sin\phi_\rho-\sin(\beta-\phi_\rho)<.25,\qquad \phi_\rho=\arg Z_\rho .
$$
For these bounds, first note that the argument decreases with $\rho$, since $Z_{\rho,2}\sin\beta<Z_{\rho,1}(1-\cos\beta)$. Bound the two components at each endpoint of the interval and bracket the tangent of the argument there. Thus (3) implies $\Delta<.00054$. In particular $A<1.117$, $c_A>.447$, $a_0<.15834$, $a_1>1.44837$.

At $v=1.5$ the left side in (1) is greater than $.10616$. The first term on the right is at most
$$
 \frac{.9966}{.29}
 \big[I(.15834)+I(1.5)-I(1.44837)\big]<.06679,
 \qquad I(t)=.75t^2-t^3/3 .
$$
The last term is less than $.03675$. Their sum is strictly too small. This excludes a radial metric on the positive cap with these strong mirror data. In this setting a radial continuation of the given $u$-clock would have to use the mirror, since its outgoing unit normal geodesic at the join is the planar mirror geodesic by symmetry and uniqueness.

## A larger center arc on the same band

Add the two centers
$$
 (\pm.55,0,.79)
$$
to the upper support hull, with the lower changes obtained by reflection. They do not interfere with the ring. In the limiting strong plane $(.55,.79)$ lies strictly **above** the segment from the pole center to the strong center. At any rim normal $N_z<0$, the point of that segment at the same horizontal coordinate therefore gives a strictly larger scalar product, uniformly by compactness. The same holds for the reflection and persists for all small changes. The added centers are within the radius bound and preserve the weighted support proof, which uses positive center heights, horizontal symmetry and the comparison with the rim. They also leave the protected north neighborhood and weak support unchanged. In the weak plane their projections are below the pole center and above the weak rim center at horizontal zero, so the corresponding support terms are dominated on both sides of the horizontal normal.

The limiting strong support now gives the two segments through $(.55,.79)$, hence length
$$
 L_{\rm new}=r_0\beta+
 \sqrt{.55^2+(H-r_0-.79)^2}+
 \sqrt{(a_s-.55)^2+(.79-z_s)^2}.
$$
Indeed both segments occur in the upper convex boundary, and splitting the length integral at the two tie normals gives the sum of the lengths of the segments plus the circular contribution. Substitution of (2) gives $1.7840<L_{\rm new}<1.7847$. For example the two center coordinates in the formula lie in $(1.10269,1.10298)$ and $(.3573,.3576)$ by the original four-mirror endpoint bounds. The weak length still passes from below $1.52$ to above $1.803$. The length signs, hence the intermediate value construction, hold with a strict margin. Use the same successive smooth choices and integral corrections to keep $1.7840<L<1.7847$ in the new motion. The waist and pole tests are unchanged because their data have been left intact.

For the whole range $.29\le r\le .292$, one has $L_r\le L_{r_0}<1.7736$ by (2), so $\Delta>.0104$. The square-root term in (1) exceeds $.0829v^{3/2}$ for $v>0$ since $c_A\le1/2$. The difference of the left side and this last lower bound is increasing on $[0,L]$ by its derivative. At $1.5$ the left side is less than $.107$ and the bound is above $.152$. At $L$ the left side is below $.214$ and the bound is above $.197$. For $v\ge1.5$ even the first interval $[0,a_0]$ in the first term of (1) contributes more than $.058$, by $\phi>.543$. This proves the entire family of comparisons. It is only a necessary test. The same radial Jacobi function would have to work on the other mirrors and at every intermediate angle as well.

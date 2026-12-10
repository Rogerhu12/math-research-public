# A monotone vertical change of a complete cap

Let $F=(X,Y,z)$ be a regular oriented material surface with metric $G$, outward unit normal $N$, and second form $B=N\cdot d^2 F$. At each movie time choose an even positive $C^1$ scalar $v(z)$ and replace height by $\psi(z)=\int_0^z\sqrt{v(w)}\,dw$. Put $v=1$ near the entire central waist and at all heights of the initial time. The initial world and its metric, the waist traces, horizontal axis marks and reflection across the equatorial plane are preserved. Continuity in time in the $C^1$ norm of $v$ gives continuity of the new positions in the spatial $C^2$ norm.

Write $P=dz\otimes dz$, $a=N_z^2$, $d=\sqrt{(1-a)v+a}$, and $s(v)=\sqrt v\,d$. The changed metric, normal and second form are
$$
G_v=G+(v-1)P,\qquad N_v=(\sqrt v N_x,\sqrt v N_y,N_z)/d,\qquad
s(v) B_v=vB+\tfrac12v_z N_zP.
$$
These follow by differentiating the actual height twice. Thus the full two-sided metric window about any fixed positive $g$ is affine in $v$. The two finite focal pencils at radius $r$ are equivalent to $s(v)G_v\pm r(vB+v_zN_zP/2)\succeq0$.

On any fixed positive interval $[v_-,v_+]$, $s$ is increasing and $s''=-a^2/(4s^3)$. Its secant $l$ is positive and has nonnegative slope. At any reference value $w$ in the interval,
$$
s(v)G_v-\{l(v)G_w+l(w)(v-w)P\}=(s(v)-l(v))G_v+l'(v-w)^2P\succeq0 .
$$
Replacing $s(v)G_v$ by the braces in both pencils gives an affine sufficient condition for the actual finite curvature bound. For coefficient-linear $v$, the metric constraints are exact and the two sufficient curvature constraints are affine $2\times2$ positive-semidefinite inequalities. When $v_-=v_+$, evaluate the exact coefficient there. Finite sites and times impose finite constraints. A continuous reach assertion requires a whole-domain argument with the actual integrated positions, or an applicable whole-sphere support and curvature certificate.

## Actual complete cap

The [physical implementation](../scripts/r940_correct_the_complete_repaired_cap_with_positive_vertical_stretches_in_exact_gram_and_convex_finite_focal_pencils.py) restores the repaired world through $.1635$. It uses positive squared stretches from a clamped cubic height basis and time interpolation with the initial coefficients fixed to zero. It prices both full Gram eigenvalues, both finite curvature pencils, the integrated positions, the pole coframe, support and the two rolling-ball signs. At a material point with $dz\ne0$, the Gram value on $\ker dz$ is unchanged by all these stretches and gives an independent numerical floor for this shape class.

## A stronger tangential split and a radial support constraint

Write $G_v=(G-P)+vP$, where both summands in the split before multiplication by $v$ are positive semidefinite. The scalar $v\,s(v)$ is convex. Its second derivative, with $b=N_z^2$ and $c=1-b$, is $v(8c^2v^2+12cbv+3b^2)/(4s(v)^3)$. A secant lower bound for $s(v)$ multiplies $G-P$, and a tangent lower bound for $v s(v)$ multiplies $P$. This gives a second affine focal pencil. 

For the ordinary centered unit support on the changed sphere, put $b_h=XN_x+YN_y$. The exact condition is $b_h\sqrt v+N_z\psi(z)>r\sqrt{(1-a)v+a}$. On a common positive range for $v$, secants and tangents bound the square root affinely. Choose the lower or upper bound in each term according to the sign of its coefficient, using $N_z\operatorname{sign}(z)$ on $\int_0^{|z|}\sqrt{v(u)}\,du$. The integral of the affine bound is available from the exact spline antiderivatives. Use an upper tangent for the square root on the right. The resulting sufficient support constraint is affine. For an entire closed sphere, strictly positive support of all parallels and strict two-sided focal bounds give the global normal tube by radial projection and monotonicity; this conclusion requires both conditions throughout the entire sphere.

The first restored numerical tables had transverse errors $.03094784$ and $.03114894$. Run 48494138942 stopped at the first solver input because its retained index set was passed directly to NumPy. It accepted no physical step. The corrected source enumerates those indices explicitly and uses the same actual initial surface's sharpened radius $.206213$.

## Changes of the horizontal plane along the vertical coordinate

Write an old point as $(x,z)$ with $x\in\mathbb R^2$. Consider the single ambient map
$$
\Phi(x,z)=(A(z)x+d(z),\psi(z)),\quad M=A^TA,\quad C=A^TA',\quad b=A^Td',\quad w=(\psi')^2.
$$
Here $M\succ0$, $\psi'>0$, and $C=M'/2+\alpha J$ with $J$ the standard skew matrix. Conversely these data reconstruct the map by $A'=A^{-T}C$, $d'=A^{-T}b$, $\psi'=\sqrt w$ and one initial frame. Indeed $(A^TA)'=C+C^T=M'$. Uniform positive and bounded $M,w$ on the whole vertical line give an ambient diffeomorphism when the profiles are extended with two constant tails and $\psi$ is onto. A tail with $M=I,b=C=0,w=1$ can carry a constant rigid motion. Choosing the map itself to be the identity on the central open strip fixes both marked waist jets. On the reflected cap use the same horizontal map at $|z|$ and the odd vertical position.

At a point set $q=Cx+b$. In material coordinates the complete first form is
$$
G'=dx^T M\,dx+2\operatorname{sym}((dx^Tq)\otimes dz)
   +(w+q^T M^{-1}q)\,dz^2 .
$$
The upper Loewner inequality against a fixed form is an affine Schur complement in $M,C,b,w$ and the comparison tolerance. More precisely, if $G_a$ is the displayed form with $q^TM^{-1}q$ omitted, the upper block matrix has diagonal blocks $(1+\epsilon)g_*-G_a,M$ and off-diagonal block $dz\,q^T$. For the lower inequality one may substitute $2v^Tq-v^TMv$ for the fractional term using any fixed $v$. The pointwise restoring value is $v=M^{-1}q$. On $\ker dz$, $G'=dx^TM dx$, so the horizontal part of the old fixed-direction obstruction becomes a physical control.

Let the old Euclidean unit normal be $(n,n_z)$, $m=M^{-1}n$, $k=n_z-m^Tq$, and $s^2=n^Tm+k^2/w$. The new unit normal is $(A^{-T}n,k/\sqrt w)/s$. The two signed focal forms are $sG'\pm r\widetilde B$, with
$$
\widetilde B=B+2\operatorname{sym}((dx^TC^Tm)\otimes dz)
  +\left[m^T(C'x+b'-C^TM^{-1}q)+\frac{k w'}{2w}\right]dz^2.
$$
This follows by applying the unnormalized new normal to $D\Phi\,d^2F+D^2\Phi[dF,dF]$. The first term gives exactly the old second form. The second uses $A''=A^{-T}(C'-C^TM^{-1}C)$ and $d''=A^{-T}(b'-C^TM^{-1}b)$. Thus both tensors are local in the control jets even when the physical positions require integration. True supports, both rolling distances, initial diameter, and the marked displacements must use the integrated physical positions.

One directly integrable subfamily uses $A=I+U(z,t)$ and $d=0$, composed after any saved vertical change. If the four entries of $U$ are convex spline combinations of controls bounded by $0.075$ in absolute value, then $\|U\|_2\le0.15$ on the entire line. Three vanishing endpoint control rows of a cubic spatial spline permit extension by zero in $C^2$. Piecewise linear interpolation of whole control arrays in time is continuous in this spatial topology. In fixed material coordinates, a finite change of $U$ gives a single physical displacement linear in the new coefficients, including all six position jets. For a whitened base coframe $T$ and its change $D$, impose $\sigma\ge\|D\|_F^2$ at each active site and
$$
(1-\epsilon)I\preceq TT^T+TD^T+DT^T,
\qquad TT^T+TD^T+DT^T+\sigma I\preceq(1+\epsilon)I.
$$
Both are sufficient finite inequalities at those sites. The change in focal forms and support must still be checked on the recomputed six actual physical jets. The general slab formula and these enclosures do not supply a common metric for the complete movie.

For a stronger height-only test allow *arbitrary* new horizontal positions. Suppose the new height is $\psi(z)$ and the target is the initial physical $g$. Write $D=\nabla^2_g z$ in any orthonormal $g$ frame. The Darboux equation for the planar development requires at every point
$$
[\det D+K_g|dz|_g^2]w+\tfrac12\,\operatorname{cof}(D)(dz,dz)w'=K_g,
\qquad w|dz|_g^2\le1 .
$$
It follows by expanding the determinant of $\sqrt w\,D+(w'/2\sqrt w)dz^2$. Every point on one physical height level shares the same two scalars $w,w'$. Both columns can be evaluated directly from the six position jets of the initial world and the height jets of the candidate. At the initial time $(w,w')=(1,0)$ solves all rows. A sampled inconsistency is a diagnostic for this reduction. A uniform $C^0$ metric bound needs additional estimates; the pointwise second-derivative residual alone supplies none.

## The finite vertical solver on the saved repaired sphere

On the fixed initial 114 metric and macro prefix through $0.1635$, six genuine vertical changes reduced the working peak from $0.0371619701$ to $0.0364462048$. At 70 independent phases and 4,928 stations per phase the original peak was $0.0381958650$. Of the four nonzero candidates audited there, the lowest peak was $0.0384466809$ at step one. Its signed focal ratio was $0.989349514$, ordinary rolling ratio $0.986141635$, opposite-center ratio $0.9999999999999994$, and minimum recorded support $0.4059903884$. Comparing the equilibrated finite pencils with the full six-jet calculation gave discrepancies below $1.56\times10^{-15}$, and changing the height integral from 10 to 16 quadrature nodes on each polynomial span changed the sampled positions by at most $4.45\times10^{-16}$. The selected nonzero member marks the best of those four nonzero candidates. It does not improve the independent starting spectrum. The follow-up compares zero with the saved nonzero states before selecting a parent. Changing height alone fixes the transverse tangent ratio exactly. On the held work table the measured transverse discrepancy was $0.0311489362$ at $t=0.09021,y=0.86596,u=3.7789301025$.

Original run `48495139301`, job `148975447899`, ZIP `16379335178` with SHA-256 `b3a26d87126fffd4f1e416c619e650362254a57107678033cc0888fbbd15223b`. No nonzero vertical coefficient is silently transferred to a different initial metric.

## The actual horizontal correction and its remaining height equation

The fixed 114th initial metric and the original time interval ending at $.1635$ were kept. Six positive vertical updates reduced the construction-grid spectrum from $.03716197$ to $.03644620$. On 70 independently selected times the original cost $.038195865$ was below every audited nonzero vertical update. The horizontal calculation therefore started on the original world. Fourteen finite physical changes used $A(z,t)=I+U(z,t)$ in the two horizontal coordinates. The exact fixed first world, its diameter, the pole neighborhoods and the waist were preserved. On 51 independently chosen times and 5670 sites, the ninth actual field reduced the full spectral error from $.03760657897$ to $.0367926572931$. The tracked two-sign focal cost was $.995187161$, the ordinary ball cost $.975356223$, the opposite-center minimum $.9999999999999994$, and the actual signed support minimum $.4070897857$ at working radius $.206213$. The six-jet response check was below $3.2\times10^{-12}$. The tenth, eleventh and twelfth fields had independent focal costs $1.02608$, $1.03298$ and $1.04349$. These are finite tests on distinct material and time sets. The selected position coefficients and complete checks are in native 48497991543/J148984951196, artifact 16379228216, ZIP SHA-256 `f8fec31907b159e416cccc4bd74073e410363b50bbe188cca926d635bb21bafb`.

For the height-only change $z\mapsto\psi(z)$, the two unknowns $w,w'$ are shared at every material point on a common height level. The complete cap gives 23 distinct angular roots on each of the levels $.1119410,.3008415,.5387162$; the errors in solving for the heights were below $8.6\times10^{-12}$. On the highest level the minimum maximum residual of the normalized Darboux equations over both unknowns was $.7927766$ at $t=.092$ and $.9495187$ at $t=.1635$. The initial data satisfy the equations to $4.5\times10^{-16}$. These values diagnose the restricted height ansatz and motivate changing height at different material points on the same level. They supply no uniform lower bound on the metric error for arbitrary heights.

A new finite update takes $z'=z+v_t(x,y,z)$ with cubic longitudinal splines and bounded horizontal sine/cosine factors, after the actual ninth horizontal field. The vertical derivative has a global lower bound from the sum of the absolute horizontal-mode coefficients of the derivative B-spline. The endpoint splines vanish through order two, their supports avoid both poles and an open waist neighborhood, and the southern height is the odd reflection. At each material point, write $H=\nabla^2_{g_*}z'$ and $J=\det_{g_*}H+K_{g_*}(|dz'|^2_{g_*}-1)$. Its exact first variation at fixed $g_*$ is $\operatorname{cof}(H):\nabla^2_{g_*}\dot v+2K_{g_*}\langle dz',d\dot v\rangle_{g_*}$ in an orthonormal frame. Both terms use derivatives of the physical Cartesian height and the connection of the true initial surface. The three induced-metric components and finite rolling tests are evaluated on the resulting Cartesian positions.

The different single initial field scaled by $.4$ used its own area metric and $D_0\le 2.0655444602$. A continuous physical orientation and amplitude for its common field extended the checked waist to material parameter $.1653$, at physical time $.1671$, with held spectral peak $.04082065556$. At time $.1673$ the tracked focal cost rose to $1.000168835$ near $(y,u)=(.042421705,4.48526982)$. Native 48500795542/J148994307793 saved its actual prefix in artifact 16379948144, ZIP SHA-256 `0eae5a9ba822854a13da96ad9b999c0daccf4fc620b7501e3359b8cfda0ecd5a`. This changed-initial calculation has its own rolling radius and fixed metric.

## The fixed in-plane positions give an exact pointwise spectral floor

Choose a constant unit vector $e$ in the northern world and reflect the construction on the southern cap. In a material frame orthonormal for the fixed first metric, let $B=(d\Pi_{e^\perp}F)^T d\Pi_{e^\perp}F$. The smallest possible value of $\|B+pp^T-I\|_{\rm op}$ over an arbitrary height differential $p$ is
$$
|\lambda_{\max}(B)-1|.
$$
When $\lambda_{\max}\ge1$, no positive update reduces the largest eigenvalue. When $\lambda_{\max}\le1$, every update leaves a direction orthogonal to $p$ whose quadratic value is at most $\lambda_{\max}$. For the reverse bound choose the smaller-eigenvalue direction and raise its eigenvalue to $1$ whenever it is at most $1$; when both eigenvalues exceed $1$, choose $p=0$. The supremum of these pointwise quantities is a necessary lower bound for any smooth height on these particular in-plane positions. A height attaining every pointwise optimum also needs to be a single gradient.

## Finite two-sided curvature and ordinary rolling-ball constraints for a general height

Fix local oriented material coordinates and a real surface $X$. A finite world change $X'=X+e v$ gives $T_i'=T_i+e v_i$. Write $N=T_1\times T_2$ with the desired orientation. Then
$$
N'=N+v_1(e\times T_2)+v_2(T_1\times e),\qquad (N'-N)\cdot e=0.
$$
Consequently $N'\cdot X'_{ij}$ is affine in the value and first two derivatives of $v$. For a second material point $q$, the ordinary rolling numerator $N'(p)\cdot(X'(q)-X'(p))$ is affine in the same coefficients, even if $v$ has unrestricted dependence on both material coordinates. The additional quadratic term always has the factor $(N'-N)\cdot e=0$. Denote by $G_{\rm lin}$ the old Gram plus its linear change. Then $G'=G_{\rm lin}+dv\otimes dv$. Its upper bound $G'\preceq(1+\epsilon)g_*$ is the exact Schur complement with bottom entry one and off-diagonal column $dv$. Its lower bound follows from $G_{\rm lin}\succeq(1-\epsilon)g_*$.

At a tested foot choose a fixed $\ell>0$ and impose $\widehat N_{\rm old}\cdot N'\ge\ell$. The two finite focal requirements follow from the affine inequalities
$$
\ell G_{\rm lin}\pm r (N'\cdot X'_{ij})_{ij}\succeq0.
$$
Indeed, $|N'|G'-\ell G_{\rm lin}=(|N'|-\ell)G'+\ell\,dv\otimes dv\succeq0$. For a second foot put $d=X(q)-X(p)$, $a=v(q)-v(p)$. The two affine inequalities
$$
\ell(|d|^2+2a(d\cdot e))\pm2r\,N'(p)\cdot[d+ae]\ge0
$$
suffice for the corresponding two ordinary balls because $|d+ae|^2$ is at least its linearization. At an upper reflected cap, $\ell X'_z\pm rN'_z\ge0$ also puts both true centers above the symmetry plane. Opposite-center distances on the actual physical world remain part of acceptance. Each sufficient inequality covers the feet at which it is imposed.

For a cubic height spline times bounded trigonometric functions in the horizontal coordinates, $1+e\cdot\nabla v>0$ can be proved over space from coefficient differences for the vertical derivative and exact mode wavevectors for the horizontal derivatives. A uniform positive lower bound gives a diffeomorphism along every line parallel to $e$ because the displacement is bounded. The northern update can be extended as the identity below its open clamped waist first and then reflected. This yields the same physical image construction on both halves without requiring the direction $e$ itself to lie in the symmetry plane.

### Physical results of the angular height and of reattaching the actual waist frame

The two-dimensional height computation 48502328274/J148999429170 retained eleven physical updates. The independent table of 48 times and 5994 points selected the third, reducing the full relative spectral peak from $.0372533420114$ to $.0365029078978$ on that same table at fixed 114th initial metric. The tracked focal ratio is $.994515516463$, the ordinary rolling ratio $.979099929600$, the opposite-center minimum $.9999999999999994$ and the raw support minimum $.406263513447$. The analytic covariant height derivative and the independent directional difference agreed to $2.7\times10^{-12}$. Artifact 16380889980 has ZIP SHA-256 `ab8878a7320b50e020dacc3f633b045f8b63ab44e41dbd9049d84abf1c04c6ee`. The current rigid-motion-invariant image difference already exceeds $.0282012$ at $q=.1635$ by the true long waist chord and the fixed initial-diameter bound. The short-axis chord gives a strict material witness above $.1041726$ there.

For the independent changed initial world and $q=.1653$, the same exact support-function marks give the actual image-distance lower bound $[(1-q)2.0114856+q\,2.6661900-2.0655444602]/2>.0270818$, valid under both orientations. The material lower bound $.6371420q>.1053195$ uses the same two true short-axis marks at the same time. The latter witness is only about $.0510D_0$.

The separate fixed-initial frame run 48503399994/J149003093187 found focal cost $1.00020556649$ already at physical time $.178125$ on the former path. It retained time $.17775$, corresponding to $q=.17031$. On its newly attached world, the two-jet discrepancy at the literal join was below $7.90\times10^{-12}$. The signed axis-support radius exceeds $.22499995$ over the entire remaining waist homotopy. The three accepted physical advances reached $t=.17802665015625$, $q=.17058665015625$ with endpoint spectral cost $.0612334786720$, focal $.999995428095$ and ordinary $.999218635741$. The retained old global bound was $.0613259166330$. On the chosen uncorrected full-$q$ template the sampled terminal spectrum was $88.56$ and focal cost $42.31$. These latter values belong to the uncorrected long template. Artifact 16385120658 contains the actual continuation and the prefix audit, ZIP SHA-256 `9cfe8dc2919da4732d864ab772df3cd30bd01e4a793e695362715b9d7872a88b`.

## One changed initial metric shared by the complete vertical movie

Start with the acquired $0.4$-scaled common world load and its saved two physical macro steps. With $z_t$ the Cartesian height on each of those particular surfaces, choose one positive profile $w_t$ per phase and set $\psi_t(z)=\int_0^z\sqrt{w_t(s)}\,ds$. A single coefficient row defines $w_0$ everywhere on the initial surface. In material coordinates
$$
G'_t=G_t+(w_t(z_t)-1)dz_t\otimes dz_t,\qquad
H=G_0+(w_0(z_0)-1)dz_0\otimes dz_0.
$$
For fixed $\epsilon$, both $G'_t-(1-\epsilon)H$ and $(1+\epsilon)H-G'_t$ depend affinely on all the represented spline coefficients, including that one initial row shared by every inequality. Positive time interpolation acts on $w_t$ and the physical world is evaluated by integrating its positive square root. The actual changes of the new initial metric are included in both signed comparisons. The splines vanish as perturbations near the cylindrical waist. Taking all initial coefficient perturbations nonpositive gives $0<w_0\le 1$ over all heights by the nonnegative spline partition. Consequently the entire new initial world is the image of the old one under a Euclidean $1$-Lipschitz map, and its diameter is still at most $2.0655444602$. This bound determines a common working radius for the actual new family. The terminal projected waist witnesses are preserved wherever the cap completion exists.

In the normalization of the finite focal pencil above, write $P=dz\otimes dz$, $G-P\succeq0$, and $s(v)=\sqrt{(1-N_z^2)v^2+N_z^2v}$. The metric coefficient in that pencil is $s(v)(G-P)+v s(v)P$. On an interval of positive $v$, use a secant lower bound for concave $s$ and the tangent lower bound for convex $v\mapsto v s(v)$. The two PSD factors keep both replacements on the safe side. The other terms $\pm r[vII+v' N_z P/2]$ are already affine. All physical positions, both rolling-ball costs and the relative spectrum are evaluated again against the actual altered initial immersion; they are finite observations until separate whole-domain enclosures are available.

The same finite profile variables control ordinary feet without dividing small position differences by a tiny chord. For an old unit normal $n$ at $p$, chord $d=F(q)-F(p)$ and $d_z=z(q)-z(p)$, the unnormalized transformed numerator is exactly
$$
\sqrt{w(p)}\,n\cdot d+n_z d_z^2\int_0^1(1-u)\frac{w'(z(p)+u d_z)}{2\sqrt{w(z(p)+u d_z)}}\,du .
$$
On a positive trust interval $l^2\le w\le m^2$, write $\xi=(l^{-1}+m^{-1})/4$, $\delta=(l^{-1}-m^{-1})/4$. Replacing the reciprocal in the integral by $\xi$ incurs at most $\delta\sup|w'|/2$, with the original $d_z^2$ factor intact. Each signed derivative control of the quadratic derivative spline can bound this term using linear inequalities. The squared new vertical chord is at least $d_z^2(2a\int_0^1 L(w)du-a^2)$ for any $a\ge0$ and the positive affine secant $L\le\sqrt w$. In the first numerator term a secant or tangent is used according to its sign. A fixed lower bound for $\sqrt{(1-n_z^2)w(p)+n_z^2}$ then gives affine sufficient inequalities for both signs of every included ordinary ball. Splitting at the actual height knots makes the remaining spline mean and weighted derivative integrals exactly cubic or lower on each interval. The subsequent world audit computes the nonlinear height integral and checks the actual feet.

### The fixed-waist physical preparation and an independent latitude

At attained macro coordinate $q=.17058665015625$ a physical displacement supported off the waist combined twelve compact spatial patches in the world $y$ direction. Seven nonzero coefficient vectors were saved. The largest working focal ratio dropped from $.999995428094$ to $.998620768250$. The shared initial world, its material metric and the entire attained waist are preserved by this preparation. The same initial-world diameter budget and working radius $.206213$ apply.

The independent stationary motion tested the complete finite displacement multiplied by $0\leq\sigma\leq1$. The unaltered surface had relative Gram peak $.06120326051$, focal ratio $.99999542810$, ordinary rolling ratio $.99606195312$, opposite-center ratio $1$ to rounding, reflected clearance $.025$ and support $.40601485395$. Three candidate paths first failed their sampled curvature test at $\sigma=.75,1/3,1/4$, with focal ratios $1.00549834908$, $1.00661053110$, $1.00587404256$ respectively. Their failed physical coordinates lie near $y=.667, u=1.718$. The leading old foot was at $y=.66917946476,u=1.23973993645$. The three global ambient directional derivative lower bounds were $.9359276402,.8876347653,.8249344736$. The new independently tested positions admit no complete selected preparation from these three candidates. All saved coefficients and intermediate samples remain available for a shorter physical transition.

Run 48508081374, job 149018987593, artifact 16384008839, 9249 bytes, ZIP SHA-256 `8ff84318d00ac26905489eeb66e96bb55cfc2b73a18224e60b683c9399916320`. [Physical preparation and its focal search](../scripts/r940_restore_focal_margin_on_the_attained_macro_waist_by_finite_local_physical_jets_before_advancing_its_support_time.py).

### Two freely varying physical coordinates

Fix oriented orthonormal directions $e_1,e_2,k=e_1\times e_2$ and change an entire actual surface by $F'=F+u e_1+v e_2$. The two scalar fields are globally defined on the surface. At one material point whiten the target metric and write $b=d(k\cdot F)$. The best ordinary relative metric error at that point over unrestricted values of the two plane differentials is
$$\max(0,|b|^2-1).$$
Indeed their Gram matrices fill the entire cone of positive semidefinite $2\times2$ matrices. In the basis of $b$, choose the final diagonal entries $\max(1,|b|^2)$ and $1$. Realizing the resulting differentials everywhere by two single-valued functions is an additional requirement.

Take any three world rows $a_0,a_1,a_2$. Write their plane increments $Ew_i=u_i e_1+v_i e_2$ and $z_i=k\cdot a_i$. The actual determinant has constant part $\det(a_0,a_1,a_2)$, the three ordinary derivatives, and the exact quadratic part
$$
z_0(u_1v_2-v_1u_2)+z_1(u_2v_0-v_2u_0)+z_2(u_0v_1-v_0u_1).
$$
This holds simultaneously for a tested directional second derivative, a chord to a different foot, a point position or a fixed vector as the third row. For the chord the third change is the actual difference of the two position loads. For the fixed vector its change is zero. The formula follows by multilinearity and the common two-dimensional range of the increments.

Let $N'$ be the actual raw outward normal in a fixed orientation. Use a positive constant lower bound $\ell$ for $\widehat N_{\rm old}\cdot N'$, enforced by the same quadratic formula. At any fixed tangent direction $w$ the two sufficient focal inequalities and both ordinary rolling signs at a fixed pair are
$$
\ell |dF'(w)|^2\pm r N'\cdot F'_{ww}\ge0,\qquad
\ell |\Delta F'|^2\pm2rN'\cdot\Delta F'\ge0.
$$
Each left side has degree at most two in six scalar jet or chord increments. For a local polynomial $A+Lz+z^TQz$, write the symmetric coefficient as $Q_+-Q_-$ using its positive and negative eigenvalues. The sufficient inequality $\|Q_-^{1/2}z\|^2\le A+Lz$ is a second-order cone. The same reduction applies to the two reflected-center height inequalities $\ell F'_z\pm rN'_z\ge0$ when $F'_z\ge0$. The full upper material Gram window is a $4\times4$ Schur complement, and its lower tangent window is a $2\times2$ positive semidefinite condition. The implementation tests current generalized principal directions and additional material directions, then reevaluates the complete generalized spectrum and rolling geometry on the true candidate. A finite direction table supplies no all-direction certified curvature assertion.

The two world fields have clamped radial and periodic angular supports with zero position and two jets at the fixed waist and polar neighborhoods. A global row-sum bound $\|D(Ew)\|_\infty<1$ on each ambient displacement gives injectivity by the global lower Lipschitz bound in the vector infinity norm. It also permits a smooth reflected extension across the waist where the change vanishes. The spatial and temporal finite upper bounds still need independent testing on the realized world. [Plane-coordinate physical correction and determinant audit](../scripts/r940_correct_two_integrable_world_coordinates_of_the_attained_cap_using_the_true_quadratic_curvature_and_chord_numerators.py).

### A saved partial preparation and three further physical cap steps

From the second stationary field only the parameter interval $[0,.0875]$ was retained. Its entire nine-state independent replay included every newly rejected focal neighborhood. It decreased the measured focal ratio from $.99999855450$ to $.99990170870$ at unchanged waist marks. Its global directional derivative lower bound is $.99016804197$. The three later macro steps reached $q=.17069245015625,.17070633026985,.17071493594028203$. The last state gives relative Gram peak $.05933466814$, focal ratio $.99999856164$, ordinary rolling ratio $.99923921018$, opposite-center ratio $1$ to rounding, and support $.40856135554$. The complete stored prefix retains its earlier measured Gram maximum $.06132591664$. The very next trial at $q=.17071606493539734$ gives focal ratio $1.00003196409$ at $y=.060546875,u=1.5631931892$. These are finite physical and time checks. The physical compact supports and all coefficients leading to the last state are saved with its reached macro coordinates.

Run 48509939983, job 149025345060, artifact 16387095890, 13225 bytes, ZIP SHA-256 `5cca678edb7dca07aabeca2ef14ceb8fbab44619141dedcdad04ce9929b4b034`. [Spatial and time replay with the new actual feet](../scripts/r940_advance_the_actual_macro_clock_from_a_saved_partial_waist_preparation_with_every_rejected_curvature_foot_in_the_next_cone.py).

### A parallel cap with its entire cylindrical waist metric preserved

The material waist has circumference exactly $2\pi$ and axial coordinate $z$. On any regular star-shaped member of the fifth-sphere construction take its outward parallel of distance $d\ge0$, followed by $L_d=\operatorname{diag}((1+d)^{-1},(1+d)^{-1},1)$. A planar waist support $h$ becomes $(h+d)/(1+d)$. The circumference is again $2\pi$. With old arclength $\sigma$ and continuous outward-normal angle $\theta(\sigma)$ the new arclength is
$$
s=[\sigma+d(\theta(\sigma)-\theta(0))]/(1+d).
$$
The inverse is increasing since the waist is strictly convex. It fixes the four reflection marks, and registering the whole new cylinder by $(s,z)$ gives $ds^2+dz^2$ exactly. Its axial height is unchanged. The measured macroscopic constraint must use the new widths. Even at terminal offset $0\le d\le1/40$, its short-axis material witness is at least $.99427233-(.357130090+d)/(1+d)>.62146$. This exceeds $.3(2.06212707232)$ for the fixed initial sphere if $d(0)=0$. Its terminal long-axis half-width exceeds $(1.3330954+1/40)/(1+1/40)$, so the diameter comparison still gives positive image distance.

Use outward $N$, the convention $dN=-dF\,S$, and the intrinsic shape operator $S$. At the old material foot $p$ the new tangent map applied to a parameter vector is $B=L_d\,dF\,(I-dS)$. Write $c=|L_d^{-T}N|$. The physical normal is $L_d^{-T}N/c$. The two forms, expressed on the old tangent space, are $B^TB$ and $(II-d\,III)/c$. The second formula follows from $-\langle dN',dF'\rangle$ and requires only the old continuous second fundamental form. If the maxima of the positive and negative principal curvature parts are $k_+,k_-$, the bounds after the transformation are
$$
(1+d)^2\,\frac{k_+}{1-dk_+},\qquad
(1+d)^2\,\frac{k_-}{1+dk_-},\qquad dk_+<1 .
$$
These follow from the two original parallel principal radii, the singular values of $L_d$, and $c\ge1$. Exact signed principal values follow from the two displayed forms. The support is $(F\cdot N+d)/c$. Strict support exceeding $r$ and both true absolute principal curvatures below $1/r$ everywhere give the entire embedded two-sided tube by radial projection of every offset sphere.

For just $C^2$ initial material, a normal-foot label of a parallel surface is generally only $C^1$. A literal $C^2$ registration is available on these closed star-shaped images. In each regular signed offset its normal map is $C^1$ with $C^1$ inverse in a local tube. Its signed distance has $C^1$ gradient, hence that local level surface is $C^2$. The positive support makes its radius a single $C^2$ function on $S^2$. Write old ray coordinates $(\alpha,t)$ with $t=z/\sqrt{x^2+y^2}$. On the waist let $f(\alpha)$ be the new azimuth of the same arclength mark and let $a(\alpha)>0$ be the ratio of its new to old cylindrical radii. Both are smooth in the waist data, with $f$ an increasing circle diffeomorphism. First set $\alpha'=\alpha+\chi(t)(f(\alpha)-\alpha)$ on a degree-one lift. Then use
$$
t'=t\exp[-\eta(t)\log a(f^{-1}(\alpha'))].
$$
Both cutoffs equal one on all cylinder rays and zero near both poles. The angular derivative of the first map is positive; the latitude derivative in the second is positive if $\sup|t\eta'(t)|\,\sup|\log a|<1$. Such cutoffs can be taken on a sufficiently long logarithmic latitude interval before the poles. The resulting closed sphere diffeomorphism sends each cylinder ray to its intended new point and is the identity at both poles. Compose it with the actual initial material-to-ray map of the current member and evaluate the new radius on those rays. This gives one spatially $C^2$ physical parameterization with the required cylinder labels. The cap Gram at these new labels must be recomputed; the two forms at the old normal foot are not the material tensor in this registration.

The actual continuation also admits negative offsets down to $-.020$, with $I-dS$ tested directly for both signs. It solves the true normalized-waist arclength inverse, sets a material guide equal to the old position plus its complete waist displacement near the waist, and continues that guide to the unchanged old rays. At a regular ray intersection $Y=\lambda H$, the outward normal $n$ fixes $\lambda_i=-\lambda (n\cdot H_i)/(n\cdot H)$. The two tangent vectors are $Y_i=\lambda H_i+\lambda_i H$. Their true second form fixes $\lambda_{ij}$ from $n\cdot Y_{ij}=II'(Y_i,Y_j)$. The source uses both true jets of the radial cutoff to join this literal material surface back to the acquired polar cap over $.78<y<.94$, so the pole itself and its measured coframe are unchanged. This modifies the pure parallel image in that transition. The full material Gram, both focal signs, reflected height and the measured ball tests are recomputed on the joined surface. [Signed physical offset and registered Cartesian two-jets](../scripts/r940_apply_a_true_parallel_cap_with_the_waist_perimeter_restored_and_reconstruct_its_cartesian_material_two_jets_on_star_rays.py).

### Real shared-initial and fixed-initial outcomes

Run 48507165402 used two independently identified worlds. The contracted-initial job 149015874642 selected the first of its eight saved physical steps, with one common initial vertical profile and a time-continuous set of positive profile sections. The same initial diameter bound $2.0655444601965063$ holds because the initial height map contracts its vertical coordinate. On the independent space/time and contact tests the former macro endpoint $0.1653$ advanced to $0.17058$ at physical time $0.1785$. The maximum prefix relative metric error was $0.05484252114871513$. Terminal focal, ordinary-ball and reflected opposite-ball prices were $0.9940157555$, $0.9864978849$ and $0.9999999999999991$. The positive support was $0.4053988410$ and reflected center height $0.025$. The coefficient receipt is artifact 16387102223, ZIP SHA-256 `23935d36547e4a7ce0e74d29e16a47ef5352802e2395bff88ddabb1e6b38a2b9`. This construction changes the common initial metric. Its geometry estimates here are finite tests.

The fixed-initial tilted job 149015874169 chose the direction $(0.2316298,-0.02657527,0.97244094)$ among its candidates. Its greatest measured uncorrectable rank-one defect was $0.0303592011$. The true determinant and normal-response checks were within $1.78\times10^{-15}$. The working error reached $0.03535507$, but five actual distinct fields on the independent grid all exceeded the baseline $0.03661766352$ (best $0.03676622373$). All five geometries passed there. We retain the acquired angular height field as the physical parent. Artifact 16387074528, ZIP `574570c015c6f9b685b3e2ee403c8a5d9df96642a4846d271295af91930ac989`, preserves all trials and the complete independent decision.

Run 48512531632, job 149034158511, priced 20 waist-perimeter-restoring signed offset values on the longer fixed-initial movie. At its attained $q=0.17071493594028203$, zero offset gave relative Gram $0.05984240387$, focal $0.99992009283$, ordinary ball $0.99866430377$, axis chords $2.1233578688$ and $1.7710031929$. The actual marked half-change there was only $0.1087707035$. At the next trial $q=0.17089493594028204$ the unshifted negative/positive principal-curvature ratios were $1.00142260$ and $1.00002722$. For $d=-0.0003$ they became $1.00026201$ and $1.00127241$; $d=+0.00012$ gave $1.00188783$ and $0.99953012$. Every tested nonzero offset failed at least one required sign. No later horizon passed these sampled offset choices. Artifact 16386496985, ZIP `2616c072a24aa1225eadf43cc5df2d36ef38f55033fbfbcf2f9488a01c4c7bab`, retains the physically checked zero-offset state. The next support perturbations have independently varying curvature in the two principal directions.

### A single two-dimensional focal pencil for every material direction at a held point

At one material site collect the four first and six second jets of the two plane loads into a vector $z=Wc$. Use an orthonormal frame of the target metric. Each focal sign has entries $M_{ij}(z)=m_{ij}+\ell_{ij}z+z^T Q_{ij}z$. Set $\mathcal Q=(Q_{ij})_{i,j=1,2}$ as a symmetric $20\times20$ matrix. The off-diagonal blocks need only satisfy $Q_{21}=Q_{12}^T$. For the Gram square the choice $Q_{ij}=E_i^TE_j$, where $E_i z$ extracts the plane derivative in direction $i$, preserves its positive block structure. For every material vector $\xi$, its remaining quadratic term is exactly $(\xi\otimes z)^T\mathcal Q(\xi\otimes z)$.

Write $\mathcal Q=\mathcal Q_+-B^TB$, partition $B=(B_1,B_2)$, and put $V(z)=(B_1z,B_2z)$. The single convex condition
$$
\begin{pmatrix}
M_{\rm lin}(z)&V(z)^T\\ V(z)&I
\end{pmatrix}\succeq0
$$
implies $M(z)\succeq0$ simultaneously in every tangent direction. It uses the same ten actual local jet variables for the cross entry and both diagonal entries. The normal magnitude, ordinary feet, reflected height and metric upper and lower windows use their previously specified conditions. This removes the need to sample material *directions* for the focal condition at the selected spatial point. The spatial sites and times of the solver still form finite sets.

### A full fixed marked-ray test before solving for a new cap

Consider a cap with actual nonzero position $X$ and fixed marked ray $m=X/|X|$. On a star-shaped patch, $b=dm^\top dm$ is positive definite. For any radial graph $Y=\rho m$, orthogonality of $m$ and $dm$ gives
$$
G_Y=\rho^2 b+d\rho\otimes d\rho .
$$
In dimension two the smaller generalized eigenvalue of $(G_Y,b)$ is $\rho^2$. Thus the supplied full target $g$ determines its candidate radius uniquely as $\rho_*=\sqrt{\lambda_{\min}(g,b)}$. Exact recovery of a $C^2$ immersion is equivalent on this patch to $\rho_*>0$ being $C^2$ and $g-\rho_*^2b=d\rho_*\otimes d\rho_*$. A repeated eigenvalue requires $d\rho_*=0$. All patches and fixed boundary data must agree on the same function.

The relative window $(1-\epsilon)g\preceq G_Y\preceq(1+\epsilon)g$ forces $(1-\epsilon)\rho_*^2\le \rho^2\le(1+\epsilon)\rho_*^2$. It also gives the path inequality
$$
|\rho(p)-\rho(q)|\le\int_{p}^{q}\sqrt{\big[(1+\epsilon)g-(1-\epsilon)\rho_*^2 b\big](\dot c,\dot c)}\,ds .
$$
For a closed material curve there must be a tangent where $d\rho(\dot c)=0$, hence $g(\dot c,\dot c)/[\rho_*^2 b(\dot c,\dot c)]\le(1+\epsilon)/(1-\epsilon)$ there. These are necessary conditions for an approximately isometric graph. Differentiating $\rho_*$ by itself only tests the exact ray ansatz.

For the actual fifth-sphere input we evaluate the simple-eigenvalue derivative $\partial_i\lambda=v^\top(\partial_i g-\lambda\,\partial_i b)v$ with $v^\top bv=1$. The current and initial world two-jets determine every term. At the initial material sphere the test must recover its own positive radius and coframe Gram. The finite physical trial then fits $\log(\rho_*/|X|)$ and its first derivatives in a compact, shared $C^2$ spatial field at the true time knots. Each resulting world point is $e^h X$ with both material derivatives taken from that same formula. This trial preserves the given rays, the open waist and polar collars. Its finite relative Gram, curvature and signed-ball quantities are recomputed before it can become an attained state.

The two-jet eigenvalue calculation was separately checked at 3,600 analytic material points with $m=(\cos u\sin v,\sin u\sin v,\cos v)$ and known $\rho=1.5+0.12\sin(3u)\cos v$. The maximum floating-point differences for $\lambda,\partial_u\lambda,\partial_v\lambda$ were $1.34\times10^{-15}$, $9.77\times10^{-14}$ and $8.51\times10^{-15}$. This verifies the formula on that independent input.

### Area and total mean curvature of a support change fixing the complete planar waist

Take a smooth sphere function $h$ satisfying $h=dh=0$ along its equator, for example $h(n)=n_z^2 p(n_x,n_y,n_z^2)$. Set $C_h=\nabla^2_{S^2}h+hI$ and change the old image by $Y=F+h(N)N+\nabla_{S^2}h(N)$. This pointwise fixes the entire cylindrical band since all of its normals are equatorial. Keep the old outward convention $dN=-S\,dF$ in spatial tangent notation. Assume $I-\tau C_h S$ retains positive determinant throughout $0\le\tau\le1$ and that the changed image is star-shaped with positive support. The original material ray registration gives a spatially $C^2$ map to the new image even when the raw normal-foot map has only one material derivative. Its first velocity at $\tau=0$ is $h(N)F/(N\cdot F)$, obtained by taking the original normal component of the variation along that fixed ray. Both the integral area and the total mean curvature refer to the actual image and are independent of this choice of material chart.

Write $M=\int H\,dA$ for the sum of principal curvatures divided by two and integrated, and let $d\omega$ be standard area on the unit sphere. The exact changes at $\tau=1$ are
$$
A_h=A-2\int Hh(N)\,dA+\int_{S^2}\left(h^2-\tfrac12|\nabla h|^2\right)d\omega,\qquad M_h=M-\int_{S^2} h\,d\omega .
$$
Indeed $dA_h=\det(I-C_h S)dA$. Its linear integral is the ordinary closed-surface area variation, for which the tangential divergence integrates to zero. Its quadratic term is $\int K\det C_h\,dA$, equal to $\int\det C_h\,d\omega$ because the outward normal map of an oriented embedded sphere has degree one. The two-dimensional identity for $\det(\nabla^2h)$ and the integrated Bochner formula yield the displayed quadratic integral. For mean curvature, $\operatorname{tr}[S\,\operatorname{adj}(I-C_h S)]=\operatorname{tr}S-K\operatorname{tr}C_h$. After integration the spherical Laplacian integrates to zero.

Since $h$ vanishes on the equator, the Dirichlet Poincaré inequality on each unit hemisphere gives $\int|\nabla h|^2\ge2\int h^2$. The first Dirichlet mode is the restriction of $n_z$ up to sign. Its boundary normal derivative excludes equality for a nonzero smooth $h$ also satisfying $dh=0$ on that equator. Consequently every nonzero such physical direction has a *strictly negative* quadratic area term. On any finite independent basis of these functions the area is a strictly concave quadratic in the coefficients. A lower area window is a convex constraint. A target total mean curvature is one linear moment. If the same $h$ is installed on two closed spherical images, the identical quadratic coefficient cancels in their area difference. Area equality follows from an exact common metric. Mean-curvature constancy is a variational invariant along a sufficiently time-regular isometric bending; the displayed offset identity itself requires no time derivative. Either integral leaves the complete material metric to be checked independently. For finite signed principal-radius and immersion conditions on these normal supports see [the exact semidefinite curvature tests](R940-anisotropic-affine-world-changes-and-odd-normal-supports-preserve-a-global-separation-of-all-opposite-normal-sheets.md).

The fixed metric also has a [single squared-radius equation with convex focal constraints](R940-the-squared-radius-of-the-fixed-fifth-sphere-cap-has-an-exact-convex-focal-window-and-a-quadratic-Gauss-equation.md).

### Two coordinates and the exact marked rays on the recovered physical movie

Run 48517534228, job 149051403559, inherited the physical angular-height field after the independently rejected tilted trials. At the tested stations, fixing one Cartesian component gave rank lower values $0.03140933$, $0.02931249$ and $0.03333802$ for the three choices. The solver kept the second coordinate fixed. Its orientation check on general determinants and on the true physical jets gave maximum differences $4.22\times10^{-15}$ and $4.93\times10^{-16}$. No finite two-coordinate correction passed the acceptance rule. The independently retested original field on this grid had Gram peak $0.03629517575$, focal $0.99451862453$, ordinary ball $0.97703777251$ and support $0.40636231450$.

At all 2,113 tested initial points the marked-ray inverse recovered $\log(\rho_*/|F|)$ within $4.45\times10^{-16}$ and the original coframe Gram within $1.23\times10^{-15}$. At $t=0.1575$ the forced-radius derivative instead gave a relative Gram error $0.45831426494$ at $(y,u)=(0.02809090909,0.04104894721)$. At $t=0.1635$ the discrepancy at the same location was $0.42936020130$ while the maximal required log-radius correction over the grid was $0.01695949004$. The smooth finite world fitted to these scalar values and first derivatives had focal price $3.79137$ at full amplitude and $1.02166673$ at $1/32$; none of six fractions improved the Gram. These diagnostics apply to the fixed given rays. The initial full-cap Gauss field keeps the angular world frame free. Artifact 16392390317 has ZIP SHA-256 `8dd32127d56ab5ce684a974488abda409dcc23a387870bcbb7056a81f57bb884`.

### A finite-error ray test that uses only two-jets and a true curvature bound

Let $c$ be any regular material curve, $m=m(c(s))$ its given unit ray, $b=dm^\top dm$, and $\lambda_1\le\lambda_2$ the eigenvalues of $(g,b)$. Suppose a candidate radial graph $Y=\rho m$ has $(1-\epsilon)g\preceq G_Y\preceq(1+\epsilon)g$ and both principal curvatures bounded by $1/r$. Its actual relative-to-$b$ eigenvalues are exactly $\rho^2$ and $W^2=\rho^2+|d\rho|_b^2$. Its radial unit normal satisfies $|N\cdot m|=\rho/W$. Define
$$
p=\sqrt{(1-\epsilon)\lambda_1},\quad q=\sqrt{(1+\epsilon)\lambda_1},\quad
\gamma=p/\sqrt{(1+\epsilon)\lambda_2},\quad
D^2=(1+\epsilon)g(\dot c,\dot c)-p^2|m'|^2 .
$$
Then $\rho\in[p,q]$, $|\rho'|\le D$ and $|N\cdot m|\ge\gamma$. Taking the normal component of $Y''=\rho''m+2\rho'm'+\rho m''$ yields
$$
|\rho''|\le \gamma^{-1}\left[(1+\epsilon) g(\dot c,\dot c)/r+2D|m'|+q|m''|\right]=B(s).
$$
Here $c$ need not be a geodesic. The normal component $\mathrm{II}_Y(\dot c,\dot c)$ is independent of its tangential acceleration. This test does not differentiate the eigenvalues or the metric error.

Take a material segment parametrized on $[-h,h]$, and any verified $\bar B\ge\sup B$. Its endpoint radius windows imply that $\rho'(0)$ belongs to the interval
$$
I=\left[\frac{p(h)-q(-h)}{2h}-\frac{h\bar B}{2},\,
          \frac{q(h)-p(-h)}{2h}+\frac{h\bar B}{2}\right].
$$
The competing bounds on $\rho'(0)^2$ from $G_Y(\dot c,\dot c)$ are $L=\max(0,(1-\epsilon)g(\dot c,\dot c)-q^2|m'|^2)$ and $U=(1+\epsilon)g(\dot c,\dot c)-p^2|m'|^2$. If $I^2\cap[L,U]$ is empty, the given full metric window and curvature bound exclude every $C^2$ surface on these fixed rays, even if the exact forced radius has a repeated eigenvalue. Along $b$-unit great circles the stronger formula $\rho''=\rho+2(\rho')^2/\rho+[W/\rho]\mathrm{II}_Y(\dot c,\dot c)$ holds with outward radial orientation. A finite station estimate of $\bar B$ still requires a uniform enclosure before this becomes a numerical exclusion certificate.

### Independent physical refusal on the changed initial world

The first accepted changed initial height profile fixes one actual metric and has $D_0\le2.0655444601965063$, with working radius $.20655444601965062$. The previous endpoint at macro parameter $.17058$ had sampled focus $.9940157555$. The subsequent independent between-grid check of the same stored world found focus $1.0026227951338573$ at $y=.025390625$, $u=4.340618515306766$, on time $.1785$. Its full sampled Gram peak was $.05430488728530802$, ordinary contact $.9912648953255452$, opposite center ratio $.9999999999999994$, mirror margin $.025$ and positive support $.40770130824680473$. This concrete curvature witness prevents advancing from that endpoint under its stated working radius. The same coefficients remain available for a physical correction; the initial metric, its diameter account and the fixed 114 metric are distinct. Run 48521248855, job 149064252442, artifact 16393765256, ZIP SHA-256 `17aa9261150779428ae6cc3a70b96522457982b035e70d958b4ab8b0d1f422bf`.

## An actual repair of the refused radial contact

Run [48532675464](https://github.com/Rogerhu12/math-research-public/actions/runs/48532675464), job `149103835649`, artifact `16398683087`, ZIP SHA-256 `23c01f67604d6a25010c0c28fc3d53d09b102ad626f22db6fe54338da25fcbab`, retained one nonzero local Hessian field on the last time interval. With its own initial metric and working radius $.20655444601965$, 29 held phases give spectral error $.05871673374$ and focal ratio $.99691315$. Moving contact searches raise the latter to $.99783989$. The measured support is above $.40515607$ and the minimum mirror margin is $.025$. The direct ordinary-ball quotient reaches $1.2303642\times10^8$ while the opposite-center ratio is $0.9999999999999989$. The program returned a saved world, with its rolling-ball gate still open; this interval is not yet an attained extension. The next computation restores exactly that world and its station set, identifies the two material feet and independently integrates the normal and tangent on each short chord.

### Ordinary balls on the repaired 29-phase arc

[Run 48537798068](https://github.com/Rogerhu12/math-research-public/actions/runs/48537798068), job `149121656789`, artifact `16402537013`, ZIP SHA-256 `af629a88adaa03e50c8c94d417314ba08c1b95699bd4e004c973af74da13e9cd`, restored the nonzero physical Hessian controls of run 48532675464. It tested both signed normal centers on the complete reflected point set, including the intervening cylinder. On the 29 retained times from $.1635$ to $.1785$, and on the actual initial shape, the largest stable ordinary quotient was $.996149857979$ (rounded upward), the smallest opposite-center ratio was $.9999999999999989$, and the largest difference between the two independent orders of quadrature was $1.321\times10^{-8}$. The independently located focal peak was $.997839887417$, the full relative Gram peak was $.058716733740$, and the working radius was $.20655444601965062$. This gives a finite accepted endpoint with macro coordinate $.17058$ on this changed initial metric.

The raw quotient of $1.2303642\times10^8$ came from two representations of exactly the same material point, $(l,u)=(.0484375,4.340618515306766)$, whose separately evaluated positions differed by $8.95\times10^{-16}$. Its exact self chord is zero. Every distinct near pair was retained. For its straight material path $x(s)$, piecewise across both seams, integrating $F'=dF(x')$ and $N'=dN(x')$ gives $d=\int_0^1 F'\,ds$ and $N(0)\cdot d=-\int_0^1(\int_0^s N'(t)\,dt)\cdot F'(s)\,ds$. This evaluates the numerator at second order directly. The stated geometric and metric bounds cover the sampled feet, independent moving focal search and 29 time values. A continuous tube and the remaining macro interval still require proof.

### Spatial continuation past the first accepted height and Hessian perturbation

Keeping the contracted initial surface and its own induced metric, five spatial/time updates extended the attained physical time from $0.1785$ to $0.18624533102724608$, or macro parameter $0.1733683191698086$. The trial family includes true angular motion and height, with the old nonzero local perturbation retained. For example at physical time $0.18623375765437444$ the independently evaluated relative Gram error was $0.0647779818150$, the moving focal maximum was $0.998865351804$, the ordinary-foot quotient was $0.993252055808$ and the opposite-center ratio was $0.9999999999999994$. These are finite spatial and temporal tests. Intermediate rejected proposals carry their own time labels and did not enter the accepted path. The full macro event and one-part-per-million isometry remain open on this initial surface.

# R1372 — A certified eight-label budget for the exact mirrored strong caps

2026-12-07 · Astra-larger-6b811939-20261207. **Proved for the specified two exact cap copies and their material phase.** Any whole-surface realization retaining these copies and their marked endpoint maps inherits the lower bound. A common-metric closed shoulder, its global diameter, image change and reach are still to be constructed.

Use precisely the embedded R1368 cap: $C=1/4$, $a(0)=11/20$, and actual cut $s_*=2359/2000$. Reflect a second copy in the plane $z=c$, where $c\ge .806$, and preserve the same angular material coordinate on both copies. Between the two marked endpoint maps, shift this coordinate by $\pi/2$ on each copy. Then, modulo **all** translations and orthogonal maps, the material displacement on these eight cap labels is greater than

$$.79730462346330.$$

Thus any such completed initial surface with whole diameter $D_0\le3.555$ already has a material witness greater than $.2242D_0$. No ellipticity or additional large material motion at the joining waist is needed for this amplitude witness. The complete body's geometry and isometry equations remain separate requirements.

## The exact quotient of the eight corresponding points

At the actual cap cut let the two principal rays have positions $(x,0,z_0)$ and $(0,y,z_1)$, with $x,y>0$. The principal reflections and half-turn give the two opposite points as well. Relative to the mirror-plane center, put $h_i=z_i-c$. The eight initial positions consist of

$$ (\pm x,0,\pm h_0),\qquad(0,\pm y,\pm h_1), $$

with the four sign choices in each pair of planes. Their correspondence under the quarter material phase comes from the same cap labels: for example $(x,0,h_0)$ maps to $(0,y,h_1)$, and $(0,y,h_1)$ maps to $(-x,0,h_0)$, with the same north/south mirror signs.

Both point clouds have centroid zero. Their cross-covariance has transverse block $(xy/2)J$, where $J$ is the planar quarter-turn, and axial entry $h_0h_1$. The nuclear norm is $xy+|h_0h_1|$. The least mean squared error over all orthogonal maps and translations is therefore

$$ (y-x)^2+(|h_0|-|h_1|)^2. $$

The uniform error is at least the root-mean-square error. Conversely, the planar quarter-turn together with axial sign $\operatorname{sign}(h_0h_1)$ gives exactly this error at every marked point. The eight-label minimax over the complete Euclidean group is consequently

$$\sqrt{(y-x)^2+(|z_0-c|-|z_1-c|)^2}.$$

If the mirror plane lies on the same side of both ray endpoints, this becomes $\sqrt{(y-x)^2+(z_0-z_1)^2}$. The directed height bounds below put both endpoints strictly below every $c\ge.806$. This exact formula uses the two actual cap copies; no fixed poles, unproved preferred registration, or discarded ambient reflections are assumed.

## Directed heights on the same two true rays

The new complete checker [larger_strong_cap_height.js](../computations/larger_strong_cap_height.js) imports the already published R1368 [cap enclosure](../computations/larger_strong_cap_enclosure.js), Git blob ccae86e32c613bd9756dfd4245ab214d646df758. It reuses every directed cell of that exact cap continuation at radial spacing $1/50000$.

The two tangent angles satisfy the original equations

$$ (\theta_0)_r=U(\gamma+a)/p,\qquad
(\theta_1)_r=U(\gamma-a)/p. $$

On the same cells it integrates

$$ (z_0)_r=\sin\theta_0/p,\qquad
(z_1)_r=\sin\theta_1/p,\qquad
(z_0-z_1)_r=(\sin\theta_0-\sin\theta_1)/p. $$

All calculations use signed BigInt intervals at scale $10^{30}$. A sine interval is obtained from the degree21 upper and degree23 lower alternating Taylor sums at its midpoint, widened by the interval half-width using $|\sin'|\le1$. The angle bounds remain in $[0,2.6]$, where the omitted Taylor terms decrease. No floating sine enters an acceptance inequality.

The last cell known to end before the **actual fixed arclength cut** is49395. The remaining arclength is bounded using that same directed continuation. Each height is widened by the remaining length, and their directly integrated difference by twice that length. The result is

$$.80420170968113<z_0<.80587265462873,$$
$$.30213836761528<z_1<.30345263328116,$$
$$.50090554457090<z_0-z_1<.50357804601011.$$

The third interval comes from the direct difference integral with its common arclength factor; it is not obtained by subtracting the two independent height intervals. R1368 already proves on these same rays that

$$y-x>.62031306451990.$$

The directed integer square root of the sum of the two squared lower bounds gives the stated eight-label lower bound. Root independently re-executed all50000-cell instructions in JavaScript and obtained the same complete directed result as the constructing agent. The extra checker is complete source, not a table of precomputed outputs.

## What the larger budget permits, and what it does not pay

The old horizontal-only material test required an entire diameter below about3.102. The eight-label test permits a whole diameter up to about3.986 before exhausting its certified20-percent material allowance. For the concrete design budget $D_0\le3.555$, the certified cap curvature bound $2.812814$ also gives $D_0\max_{\rm caps}|\kappa|<10$. These are the material and **local cap** parts of the budget. They do not prove the shoulder curvature or global reach.

For any candidate completion with a centered radius bound $D/2$, the eight marked points themselves require $\max_i\sqrt{r_i^2+(z_i-c)^2}\le D/2$. This supplies a useful upper restriction on the mirror height. Separately, opposite mirror copies create real nonlocal normal chords: for a cap point $P$ and its mirror $M_cP$, the normal-chord expression gives

$$\operatorname{reach}\le {|c-z(P)|\over|\nu_z(P)|}$$

whenever the denominator is nonzero. Thus a proposed reach at least $.1D$ must satisfy $c\ge\sup_{\rm cap}[z+.1D|\nu_z|]$ if the mirror plane is above the cap. The nominal $c\ge.806$ condition used for the displacement proof alone does not pay this stronger separation condition.

The new input search can therefore release the waist ellipse and spend its geometry on a genuinely compatible shoulder. This result makes no assertion that the joining surface exists, is embedded, shares one fixed metric through all times, has positive image displacement, or meets the full topic completion standard.

## Reproduction

From this topic directory run:

~~~sh
node computations/larger_strong_cap_height.js
~~~

The dedicated public workflow visible-larger-6b811939-strong-cap-height.yml also runs the original complete cap continuation and this added height checker. Its actual returned result is recorded after the entire log has been read. Derived cell intervals and numerical outputs remain runtime artifacts.


### Returned public replay

Push run [47734011951](https://github.com/Rogerhu12/math-research-public/actions/runs/47734011951), job146349697522, completed successfully from source commit `1f08a5cc60233706c36ada315b01c2071a5d010b`. The actual workflow pull reached `2aeb52337f5e925395b5bf7dcf0f8dc28be1bb87`; all three README differences were empty. The returned original50000-cell cap check and added directed height integration agree with the independent root run, including final lower cell49395 and eight-label integer lower bound .797304623463301059854849662512. The claimed strict bound remains the rounded-down .79730462346330. Artifact16022609577 is1540 bytes with ZIP SHA-256 `9576214faf5cdddd83634116510796490876664b5ab726a336dd2d92343f7f91`. Its metadata and returned numerical log were read; the archive itself has not been locally downloaded.


## Arbitrary eight-label orbits at the quarter phase

Let a material surface have the half turn and the horizontal mirror in its world coordinates. Choose the origin at their axis-plane intersection. Write the horizontal quarter-turn matrix as $J(x,y)=(-y,x)$. At one meridional station and material angle, let the points at the angles $q$ and $q+\pi/2$ have coordinates $(P,h)$ and $(Q,h')$, respectively, where $P,Q\in\mathbb R^2$ and $h,h'$ are heights relative to the mirror. The next two angles have coordinates $(-P,h),(-Q,h')$. Reflection supplies the four points with negated heights. The material correspondence is the advance by one step in each four-cycle, including on the reflected copy. Coincident marked points may be counted with their multiplicities.

For this eight-label correspondence the minimum over all Euclidean motions of the maximum material error equals
$$
 d_8(P,Q,h,h')=\sqrt{|P|^2+|Q|^2-2|\det(P,Q)|+(|h|-|h'|)^2}.
$$
Indeed, the two marked lists both have centroid zero. Their target-times-source cross-covariance, with mass $1/8$ per correspondence, is block diagonal. Its planar block is $(QP^T-PQ^T)/2=\det(P,Q)J/2$, and its axial entry is $hh'$. Each source and target mean squared norm is $(|P|^2+|Q|^2+h^2+h'^2)/2$. Translation contributes its squared length to the mean squared error. Orthogonal Procrustes therefore bounds every uniform error from below by $d_8$, including when the ambient alignment reverses orientation. To attain the bound, use the orthogonal map $\operatorname{diag}(\sigma J,\eta)$, where $\sigma\det(P,Q)=|\det(P,Q)|$ and $\eta hh'=|hh'|$. Either sign can be used at a zero. The eight errors have the same length because $P$ maps towards $Q$, and $Q$ towards $-P$, with identical horizontal squared error, while the two possible vertical errors likewise have identical squares. In untranslated coordinates, conjugate this orthogonal map by translation to the chosen origin.

For the complete material surface let $L=\sup_{s,q}d_8$. Every whole-surface alignment has uniform error at least $L$. If one sign $\sigma$ works at every material point for the planar determinant and one sign $\eta$ works everywhere for the height product, the single rigid motion above attains every orbit's optimum simultaneously. Thus the whole-surface material displacement at this quarter phase is exactly $L$. The height sign condition holds, in particular, when the entire chosen half lies on one side of its mirror. No reflection restriction on the aligning motion enters this statement.

When signs vary, the same orbitwise supremum remains a lower bound. Evaluating each of the four global sign choices gives the upper bound
$$
 U=\min_{\sigma,\eta\in\{-1,1\}}\sup_{s,q}
 \sqrt{|P|^2+|Q|^2-2\sigma\det(P,Q)+h^2+h'^2-2\eta hh'}.
$$
Equality then requires a further argument. All statements concern the selected quarter-phase comparison. A finite angular and meridional sample provides individual witnesses. A global upper bound or maximizer needs continuous control of the intervening domain.

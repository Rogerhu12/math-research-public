# Retaining the inner matched Hu modes while moving part of the meridian excess to a second outer lobe

The [two tangent-rim estimates for the original high-excess cap](R940-a-complete-thick-reference-with-two-flat-ports-can-preserve-the-tight-two-mode-core-and-have-positive-meridian-excess.md) exclude the required material amplitude at one ppm when the exterior is retained. This construction changes the actual radial first form while keeping the two already matched inner boundary lines.

Keep its radial graph from the inner plane through $X=-3/4$ of the analytic middle solution, where $r_{XX}=2a r_X+(X^2-7/5)r$, $a=\sqrt{18/5}$, and $w=\lambda e^{-2aX}r_X$. Just as before, $y=\log r$ and the two height fields are $e^{aX-X^2}$ and $X e^{aX-3X^2/2}$. Only their already matched inner pieces are inherited. With $r_c=r(-3/4)$, $q=w/\sqrt{1+w^2}$ and $c=\nu_r(r_c)$, replace all radii $r>r_c$ by the following new profile.

Measure local length $s$ inward from the end of the new outer strong section. Use peak normal slope $p=0.815$, derivative magnitude $m=3.4$, and smoothing width $d=0.001$. Write $S(t)=10t^3-15t^4+6t^5$, $I(t)=\int_0^t S(x)\,dx$, $b=2^{-192}/\sqrt{1+2^{-384}}$. The five positive local lengths are
\[
 d,\ (P-e)/m,\ d,\ (P-l)/m,\ d,\quad
 P=p-md[1/2-2I(1/2)],\quad e=b+md/2,\quad l=q+d(m+c)/2 .
\]
Thus the outside strong endpoint is $r_b=r_c+\sum d_i$. In order from $r_b$ inward the five normal-slope pieces, with $t$ increasing from zero to one on each piece, are
\[
 b+md I(t),\quad e+md_2t,\quad P+md[t-2I(t)],\quad
 P-md_4t,\quad l+d[-mt+(m-c)I(t)].
\]
At the inner join the normal slope is $q$ and its derivative with respect to **outward** radius is $c$. Their true graph height is the integral of $\nu/\sqrt{1-\nu^2}$, including the weak outer connector and oscillatory flat port. The outer radius remains $R=1.06$, and the upper graph is installed on the closed shell of depth $H=0.72$ with reference parallel radius $\rho=0.29$.

The full second slope excursion changes the long paths from every inner material circle to the exterior. The material profile and the solution of the outside angular equation must therefore be computed again. In the numerical implementation the old inner template uses its already proved coefficients; its small interval root box can be retained when specifying the exact object. The new outside weak section uses six independent levels, with endpoints held at the original positive base. Up to two of these six levels are solved to match the existing outer infinite-tail natural lines at both frequencies. [New outside matching equations and whole radial measurements](../scripts/r940_retain_the_inner_two_natural_lines_and_match_a_new_outer_high_curvature_lobe_of_the_closed_hu_sphere.py) · [Directed outside propagation and matching](../scripts/r940_verify_the_two_new_outer_natural_lines_and_the_common_metric_of_the_changed_hu_lobe.py).

The central position is now evaluated through $r=e^{aX}[C D_\nu(\sqrt2X)+D D_\nu(-\sqrt2X)]$, $\nu=(7/5-a^2-1)/2$. The two constants are fixed by $r(T)=1,r_X(T)=v_R$. The height difference between two central stations is $\int \lambda e^{-2aX}r_X^2\,dX$. Each remaining strong or weak segment uses the primitive of the same slope supplied to the first and second fundamental forms. This replaces a finite implementation which tabulated height and slope separately on the middle and ignored a tiny additive position integral on the flat connectors. The strict old natural-line statement uses its separate analytic operator and directed integrations. [Single-position radial implementation](../scripts/r940_integrate_one_radial_position_through_both_true_flat_ports_and_the_entire_closed_hu_cap.py).


### Two moving caps and a fixed spatial center

A distinct construction puts the original inner-lobe upper cap and its central inverse at the two ends of the same closed side, now of depth $0.86$. The two reference heights have magnitude below $0.41$, so their pointwise vertical separation exceeds $0.86+0.58-0.82=0.62$. This exceeds twice the certified radius $0.29$. The graph and parallel-foot proof applies on each cap and across both. The diameter is at most $0.58+\sqrt{2.122^2+0.86^2}<2.88$. The original reference modes can be extended to the lower cap by central inversion, or one can extend them by zero there. The single-cap obstruction used a globally fixed exterior and a translation by half the upper pole difference. With two centrally opposite cap motions every antipodal pair is present; for any orthogonal comparison its optimal translation fixes the spatial center. Indeed $\max(|v-b|,|-v-b|)^2\ge |v|^2+|b|^2$.

For exact image separation there is a feature test which also accommodates upper heights slightly above the old horizontal plane. Suppose each evolving cap stays in horizontal radius $R$, both caps are centrally opposite about the same point, and their heights leave a small open band around the center in which the fixed vertical side is the entire surface. Near horizontal support directions $n$, the gap of at least $\rho$ in horizontal radius lets the stationary side determine the support function. This function depends strictly increasingly on $|n_z|$ in a sufficiently narrow band: the points at greatest horizontal radius include a positive-height vertical segment. On the upper half of that band each maximizing point has height at least the top of this segment, while the derivative of the horizontal factor $\sqrt{1-n_z^2}$ tends to zero. Place inward dents only on short proper subsegments of the vertical generators, retaining their two ends. The stationary side has the same convex hull as before the dents.

A rigid map between two entire images must preserve their common center. Its orthogonal part $O$ maps the horizontal-direction band to another band having an open intersection with the first. Strict monotonicity of the common support there implies $(n\cdot e_z)^2=(n\cdot Oe_z)^2$ on an open set, so $Oe_z=\pm e_z$. Place two centrally paired inward dents at distinct small positive heights and at azimuths on independent horizontal lines, with just one dent at each of these positive heights. After composing with central inversion if necessary, an axial symmetry preserving these two measured cross sections fixes both directions, hence is the identity. The original side has a strict margin for any tube radius below $0.29$; the dents can be chosen sufficiently small in $C^2$ to retain a radius greater than $0.288$. Any subsequent finite upper graph whose angularly displaced image differs at a common horizontal argument then has positive unmarked displacement, subject to the stated conditions on the *actual* finite cap. The full material amplitude and the complete common metric require separate evidence.


### Exact new outer matches and the complete clamped-path test

The five physical stages have a common two-mode root. Directed integration of the central frame to $X=-3/4$ gives $r_c\in[0.5946549363991693,0.5946549363991698]$ and $\nu_r\in[-1.598907487066785,-1.598907487066780]$. The new strong endpoint is in $[1.040531921671192,1.040531921671193]$. At the new outside weak aperture both ratios $f/(rf_r)$ lie between $1.2489784577210\,10^{-17}$ and $1.2489784577231\,10^{-17}$. The direct smooth-ramp fit has independently evaluated residuals below $2.3\,10^{-18}$ and smaller numerical control singular value $0.0030620$. Using 3,834 interval ODE cells and the enclosed infinite natural branches, the two-dimensional correction on zero-based weak levels 3 and 5 maps its closed box of radius $10^{-3}$ into a box of radius $0.000647578$ about its center, with Lipschitz constant below $0.009468$. This proves an actual common radial metric with the newly matched outside fields and the retained matched inside fields. Its two infinitesimal angular motions are nonrigid and compact on the closed surface. The sampled second derivatives of the centrally normalized outside fields still reach $8.47\,10^{74}$.

Direct quadrature measures the graph depth as $0.6357360207159901$ and the meridian excess as $0.2482717135056713$. A separate rigorous height budget uses, for each strong excursion, at most $2(1-\sqrt{1-p^2})/3.4$ from the two linear legs and $0.003p/\sqrt{1-p^2}$ from the three smoothed corners. The rest costs less than $0.019300+10^{-48}$. Their sum is below $0.67<0.72$. The bounds on the original central curvature, the two new derivative budgets $3.4$, and the positive weak slopes establish $|\nu'|<1/0.29$ and $|\nu|/r<1/0.29$ everywhere. The fixed-exterior graph argument thus gives reference reach at least $0.29$ and diameter below $2.820823$.

One can also test the old tangent-lens family without numerical inference. The two exact peak positions lie in $[0.332,0.3331]$ and $[0.799,0.802]$. Each actual slope $\nu$ dominates both cones $p-3.4|r-r_{\rm peak}|$ and zero, giving an integer lower Riemann sum for every needed meridian or tangent-path excess. For a compensated phase the known bound for half the pole difference is $p_*=\sqrt{1+\epsilon}L-R$. Translate by $t$ times the actual pole difference, $0\le t\le1$. The corresponding three upper estimates are $2s+2(1-t)p_*$, $2k+2tp_*$, and $2ts+2(1-t)k$ in the notation of the preceding cap. At fixed radius their minimum is concave in $t$. On each of 200 shift intervals the endpoint values therefore give a lower bound on the *upper-bound expression itself*. Taking the maximum over the tested radii proves that for every $t$ this expression is at least **0.947694320000028**, even at zero metric error. Its rigorous meridian-excess lower bound is **0.241686080362628**. The earlier fixed-exterior test consequently allows room above $0.30D$ for this input. An actual motion of that size remains to be constructed. [Returned parameters, directed matrices and physical mode samples](https://github.com/Rogerhu12/math-research-public/actions/runs/48757041447), external ZIP SHA256 `05532c5bcd5525a120a2d8a2706f442ea36fc6d664f0569af299a9716af9f924`.

## Outward-facing paired caps with independent phases

On the new matched two-lobe metric there is also a complete reference with two independently movable caps. Reflect the upper radial graph in its horizontal rim plane so its height is outward, then install its central inverse as the bottom cap. Set the straight belt height to $H=0.05$, keep $R=1.06$ and $\rho=0.29$. The center is at $z=-(H+2\rho)/2=-0.315$. Both joins have the original planar port jets. Reflection preserves the cap metric and the absolute principal curvatures. Its normal parallels are single graphs over the horizontal disk through the full open $\rho$-tube by the positive projected Jacobian and boundary degree. The face heights before offsets have a gap at least $0.63>2\rho$. The side parallel stays outside the projected disk. Hence the complete reference has reach at least $0.29$. Each cap point has horizontal radius at most $1.06$ and vertical distance from the center below $0.315+0.67$. Each side point has horizontal radius below $1.351$ and vertical distance at most $0.315$. Consequently the complete diameter is below $2.894012<10\rho$. These bounds use the proved positive-slope and height estimates on the whole second lobe.

Let $X$ now be any realized upper disk clamped to this circular collar and write $X_\phi(r,u)=R_{-\phi}X(r,u+\phi)$. From a centrally paired initial surface install $X_{\phi(t)}$ above and the central inverse of $X_{\psi(t)}$ below, with both phases initially zero. Each phase carries the same metric error relative to the angular average of the actual first form, including its mixed component. Both rigid boundary jets are fixed. Independent phases therefore use one material metric through time. The finite cap still needs its own focal, depth and diameter bounds.

There is a direct unlabeled witness. Suppose the cap is a single graph over the full radius-$R$ disk, the upper and lower caps stay in their respective open half-spaces, and the side is centrally symmetric. Its side supplies the two horizontal coordinate extrema in both signed directions. Vertical extrema are symmetric since neither compensated rotation changes a cap's height range. The three coordinate midranges of the terminal surface $Y$ are therefore zero in centered coordinates. If a rigid image of the centrally symmetric initial surface is within Hausdorff distance $d$ of $Y$, its center $c$ satisfies $|c_i|\le d$ by those extrema; reflection in $c$ now gives $d_H(Y,-Y)\le(2+2\sqrt3)d$.

In the actual finite representation the inner disk of radius $a=0.04$ is a plane rotated by angle $\alpha$ about a horizontal axis, with horizontal translation of magnitude $|b|$ along its direction of slope. Put $u=|\sin((\phi-\psi)/2)|$ and $s=a|\cos\alpha|-|b|u$. If $s>0$, the two projected inner plates contain the radius-$s$ disk centered at their midpoint. Their heights agree at its center and their slope vectors differ by $2|\tan\alpha|u$. At distance $s/2$ in the direction of this difference, the distance to the other infinite plane is $s|\sin\alpha|u$. Points of its graph outside the common disk are horizontally at least $s/2$ away. Include the horizontal escape distance to the side and the vertical escape distance to the other half when taking the minimum. A nonzero result divided by $2+2\sqrt3$ is a true lower bound on the unlabeled endpoint distance. It applies without adding a mark to the image. The finite material threshold requires a separate signed-rigid calculation.

### Two planar witnesses for the unmarked motion

Let the upper cap be a graph and let the lower cap be the central opposite of an independent compensated phase of the same graph. The fixed side attains both horizontal supporting planes in every horizontal direction. Both cap rotations have the same highest point. Hence the support midpoints of the closed terminal set \(Y\) vanish in every horizontal direction and in the vertical direction. If an initially centrally symmetric rigid image approaches \(Y\) within Hausdorff distance \(d\), its center \(a\) satisfies \(|a_{xy}|,|a_z|\le d\), and \(d_H(Y,2a-Y)\le2d\).

Write \(\alpha\) for the nonzero angle of the true inner plate, \(b\) for the horizontal displacement of its center, \(p\) for the radius of the flat inner material disk and \(\beta=|\sin((\phi-\psi)/2)|\) for the relative phase. The projections of the two upper plates in \(Y,-Y\) contain the disk of radius \(s=p\cos\alpha-|b|\beta\) about the midpoint of their centers. Their two slopes differ by \(2|\tan\alpha|\beta\). Let \(k=|\sin\alpha|\beta\), \(z_*>0\) be a lower bound for the height of every upper-cap point, and assume \(s>0\). Then
\[
 \delta_E\ \ge\ \min\!\left\{\frac{s k}{1+4k},\frac{z_*}{2}\right\}.
\]
Indeed take two points on the first plate at horizontal displacements \(\pm s/(1+4k)\) from that midpoint along the slope difference. If \(d\) is smaller than the displayed threshold, their partners on \(2a-Y\) remain in the second plate after subtraction of \(2a\). Their horizontal displacements cost at most \(4d\), the true side projects outside the disk, and a lower-cap partner costs at least \(2z_*-2d>2d\). The signed distances of the two points to the *same translated plane* differ by \(4sk/(1+4k)\), yet each would have magnitude at most \(2d\). This proof includes both components of \(O(3)\). It only bounds the movement of the unmarked image. The .30 material requirement is a separate comparison.

For each compensated phase the cap image is an ambient rotation and its boundary is flat. Thus the area, volume and integrated mean curvature of the resulting closed movie remain constant for all phases while each nonzero pair above has positive unmarked motion.

The unchanged rotational reference also gives the uniform upper bound \(\delta_{mat}\le2\|V\|_\infty\) for a finite world displacement \(V\). Both phase values of every fixed material label lie within \(\|V\|_\infty\) of its one reference position. Thus small coefficient scales that pass a prescribed spectral tolerance still have a separately priced, possibly very small material movement.

For an explicit all-phase stability check, let \(F=(x,y,h)\) be the certified outward reference cap, let \(V\) be the actual finite displacement before compensation, and suppose \(\|DV\|\le u<1,\ \|D^2V\|\le v\) in the Cartesian disk. The old metric dominates the flat metric. Its Christoffel vector on any Euclidean unit direction is \(D^2h[\xi,\xi]\,Dh/(1+|Dh|^2)\), of length at most \(\|D^2h\|/2\). Removing this old tangential connection in both worlds and taking the new normal component gives
\[
 \sup |\kappa_{\rm new}|\le
 \frac{\sup |\kappa_{\rm old}|+v+u\|D^2h\|/2}{(1-u)^2}.
\]
The complete three-Gram error against the radial reference is at most \(e=2u+u^2\), and against the actual induced initial metric of the two caps it is at most \(2e/(1-e)\) for \(e<1\), including every intermediate phase.

The literal strong ramps bound \(|\nu'|\le3.4\); the central bound is \(2.625\). On the flat port's infinitely decreasing blocks, the cutoff derivative is at most \(10H/(rh^{13})=10h^3e^{-n^2/10}/r\) since the cutoff density has integral at least \(e^{-16/3}/2\) and peak \(e^{-4}\). The finite weak ramps have height below \(10^{-48}\) and fixed log width \(2^{-42}\), with their bounded log-height slopes in the archived correction boxes. These bounds give \(|\nu'|\le3.44\) everywhere. Since \(\nu(0)=0\), also \(|\nu|/r\le3.44\). With \(|\nu|\le.94\) this yields \(|Dh|<2.8\) and \(\|D^2h\|<90\).

The program uses the complete finite quintic coefficient rows with actual knots. The first two derived control rows bound each radial function and its two derivatives. For the angular factor of frequency at most \(n\), its first two derivative norms are at most \(n,n^2\); for a radial or azimuthal vector multiply the scalar harmonic by the rotating unit vector and use \(n=k+1\). The zero interior-port value and first derivative allow \(|f|/r\le\|f'\|\), \(|f|/r^2\le\|f''\|/2\), and \(|f'|/r\le\|f''\|\). Thus no angular singularity is estimated at the pole. The core tilt uses \(h(a)\) at its first strong radius, so its horizontal center differs from the explicit translation parameter by at most \(10^{-40}|\alpha|\). All exact inequalities define the finite analytic world with its radial primitive. Floating sample comparisons serve to choose the two phase endpoints.

If the resulting upper graph stays above \(.29\), all its open normal parallels are graphs on the same disk. For each offset its horizontal projection has positive Jacobian by the curvature bound and boundary degree one. At a fixed horizontal coordinate the vertical velocity of an offset is the reciprocal of the positive vertical normal component. This proves disjointness of different offsets. The reflected lower parallels stay below zero and the fixed side's parallels project outside the cap disk. The original bound on the side's diameter is unchanged. These checks apply to this one closed movie at all times for each coefficient scale actually accepted by [the paired finite-world evaluator](../scripts/r940_bind_both_independent_phases_of_an_attained_hu_cap_to_one_strictly_thick_closed_physical_motion.py).

### A directed lower bound from an attained angular length

At a fixed radius let \(A(u)=|\partial_u X|^2\) for the actual candidate. An arbitrary common positive comparison form and relative error \(\epsilon\) imply \(|A(u+\phi)-A(u)|\le\epsilon(A(u+\phi)+A(u))\) pointwise in the fixed material labeling. Hence the \(L^2\) ratio of the two sides, without \(\epsilon\), is a necessary lower bound. In the present finite physical basis the angular polynomial \(A=\sum_m E_m e^{imu}\) is real and even. Its ratio squared is exactly
\[
 \frac{2\sum_{m>0}\sin^2(m\phi/2)E_m^2}
 {E_0^2+2\sum_{m>0}\cos^2(m\phi/2)E_m^2}.
\]
The numerator uses both cap coordinates and every harmonic. Write the planar position as \(\sum a_j e^{iju}\) in the complex horizontal plane and the height as \(\sum b_j e^{iju}\). All the present coefficients are real. Then \(E_m=\sum_j j(j-m)(a_j a_{j-m}+b_j b_{j-m})\). All heights that are independent of angle cancel under this derivative. The rational knot and phase data in the evaluator therefore give the bound on each tested radius with rational Taylor enclosures only for the core tilt. It applies to the full continuous-time member because it already applies at its attained endpoints.

For the highest profile order \(k\ge3\), write \(a,b\) for the horizontal coefficients at \(k+1,1-k\) and \(c\) for the vertical coefficients at \(\pm k\). The coefficients at \(2k\) of \(G_{uu},G_{rr},G_{ru}\) are
\[
 (1-k^2)ab-k^2c^2,\quad a'b'+(c')^2,\quad
 \frac{i}{2}\big[(k+1)ab'-(1-k)a'b+2kcc'\big].
\]
If they all vanish on a knot span and \(abc\ne0\), differentiation of the first equation and use of the third gives \((1-k)a'/a+(1+k)b'/b=0\) and \(2c'/c=a'/a+b'/b\). With \(k=6\) this requires \(a^5/b^7\) constant. For nonconstant real polynomials one may consider their complex roots, at which the multiplicity of each root of \(a\) must be a multiple of seven. The actual quintics on that span cannot satisfy this except in the constant case. The argument permits a single surviving horizontal helicity when \(c=0\), and it permits other radial representations and infinite angular expansions. The displayed finite necessary bound, including all lower frequencies, is evaluated on each selected actual coefficient array.

### Actual finite two-lobe worlds and the full circumference chart

The nonlinear run retained sixteen complete coefficient arrays, numbered 0 through 15, before its time limit. Its last construction-grid phase-orbit error was .08509224, its focal ratio .99798300, and its original marked witness .05597323. The independent outward-pair evaluation used the stored fields 1, 8 and 15. For unscaled field 15 the selected phases gave signed sampled RMS .09260479 and 1.05054916. Its exact angular length already forces every common registered target to have relative error at least .0586659373651922. The pole-to-side estimate that divides by 2.9 is used only for candidates with a proved diameter bound. In particular it is omitted for the unscaled fields 8 and 15.

There is also a closed, fixed small member with a fully specified induced initial metric: field 1 scaled by \(2^{-19}\). Its complete tube radius is at least .29, its initial diameter is below 2.9 and its all-time relative metric error is at most \(5.913204\,10^{-7}\). The two-plane lower bound gives \(\delta_E>4.71991\,10^{-12}\), while \(\delta_{\rm mat}<1.64950\,10^{-8}\). The registered angular length gives a positive error floor of \(2.156825573\,10^{-9}\) for these frozen coefficients. Neither the finite material threshold nor convergence at fixed input is implied by passing one ppm on this small member.

To change actual material coordinates on the unscaled field, set \(s=|X_u|,\ \ell=(2\pi)^{-1}\int s,\ \theta=\ell^{-1}\int_0^u s\). On the tilted rigid inner disk this chart is the identity, and it is the identity on the fixed outer port. At fixed \(\theta\), put \(h=X_r\cdot X_u/s,\ S=|X_r|^2-h^2,\ W=h+\ell'\theta-\int_0^u s_r\). The three components are \(S+W^2,\ell W,\ell^2\). Against their actual complete angular mean the independent peak on the last field was .106550883, and the focal ratio .999440763. The nonlinear three-coordinate update using derivatives of both angular primitives, \(s\) and \(\ell\), reduced the independent peak to .104997634 with focal ratio .999774754. The inner tilt and its translation were held fixed. Three finite-difference radii gave relative derivative discrepancies \(8.68\,10^{-10},3.11\,10^{-11},1.22\,10^{-11}\). These last spatial/metric figures are sampled; the exact circumference identity holds on the entire disk.

[Saved nonlinear fields](https://github.com/Rogerhu12/math-research-public/actions/runs/48757615193), ZIP SHA256 739570fcd59c1cb6eccfbdb74407348e5c52c59b31da32d88904d0722cfe537b. [Outward pairs, complete bounds and the new corrected field](https://github.com/Rogerhu12/math-research-public/actions/runs/48769148541), ZIP SHA256 9f916c21a5b468c819e6dee310ce376877bd0609f52a620c29801b9685676de1.


### Complete diameter and material motion on the actual fitted caps

Center the fixed side and use the outward upper cap at height \(0.315-h\). Its old reference slope has magnitude below 2.8 everywhere, its height excursion is below .67, and from \(r=.595\) outward the normal slope is at most .815. Thus \(0.315-h\le .315+1.41(1.06-r)\) on that outer interval. The fixed side lies in the centered ball of radius \(\sqrt{1.351^2+.315^2}\); its opposite points give \(D_0\ge2.70\).

On each angular and radial cell the actual spline displacement is bounded by its exact Bernstein coefficients. This gives the diameter and a second bound valid for every choice of compensated upper and lower phase. Write \(u=U(r,\theta)\) for the inverse circumference coordinate and \(P(r,\theta)=R_{-\theta}X(r,U(r,\theta))\). Relative to the identity rigid motion, the displacement at each material label has length at most the diameter of its \(P(r,\cdot)\) curve. The angular drift \(u-\theta\) is minus the primitive of \(\sigma/\bar\sigma-1\), where \(\sigma=|X_u|/r\). Reflection gives zero drift at \(0,\pi,2\pi\); intersecting the two directed integrals on each half-circle includes all intermediate material angles. The stationary side contributes zero.

On unscaled physical fields 1, 8 and 15 and on the first circumference-corrected field this procedure gives \(D_0<2.774473644\). Their complete compensated material upper bounds in the circumference charts are respectively .001859, .077437, .133240 and .133150. On field 15 the direct angular labels give .131086. These bounds are below the necessary material displacement \(.3D_0\ge .81\). The last circumference-corrected field's whole cap lies inside radius 1.204019. This leaves room for further actual cap motion while the fixed side controls the diameter. The smallest certified normalized angular speed among the four fields exceeds .93725.

A nested position basis retains the full physical inner plate and adds radial quintic knots and angular modes 7 and 8. Its 497 coefficients reproduce the previous six jets to \(4.02\,10^{-15}\) on the independent transfer test. The finite-difference relative errors for the physical principal-curvature and registered mark loads were \(1.85\,10^{-10}\) and \(5.57\,10^{-12}\). Eight saved physical changes reduced the independent complete relative metric peak from .10521054 to .09564079; the final sampled focal ratio at radius .29 was .99930446. The two fixed material witness signs gave .08928316 and 1.00935286. These are values of the new fields on the independent mesh. The preceding diameter and all-phase bounds refer to the four explicitly certified fields.

[Directed whole-cap and circle integrals](../scripts/r940_bound_the_actual_entire_outward_hu_caps_and_their_registered_phase_motion_by_radial_and_angular_cells.py) · [Nested physical shape and mark loads](../scripts/r940_continue_the_attained_arclength_hu_world_in_a_nested_radial_and_angular_space_with_physical_curvature_and_signed_mark_loads.py) · [Actual coefficients and directed enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48775402803), ZIP SHA256 baf3b1fb1134665ee759aa11f2cfe7b7f28ce3aaed6ae2db269273e7ff116ebe.


### Tilting every circular latitude while keeping the two-lobe reference metric

Fix the actual reference \(g=\lambda(r)^2dr^2+r^2d\theta^2\) of the matched two-lobe disk on \(0\le r\le R_o=1.06\), where \(\lambda\le B=2.974\). Suppose a changed cap is clamped to the same circle and each material latitude is a Euclidean circle parametrized by normalized arclength. Its center, radius, plane, and initial angular direction may depend on \(r\). Write it as
\[
 Y=C(r)+R(r)e(r,\theta),\qquad e=E_1\cos\theta+E_2\sin\theta,\quad t=e_\theta,\quad N=E_1\times E_2 .
\]
Assume the circle family is \(C^1\) for \(r>0\) and its complete Gram tensor lies between \((1-\epsilon)g\) and \((1+\epsilon)g\), \(0\le\epsilon<1\). The area at the terminal time and all angular phase choices are free. Take the boundary normal to be \(e_z\), using the orientation induced by the clamped angles. Put \(\gamma_\pm=\sqrt{1\pm\epsilon}\). The angular Gram entry gives \(\gamma_-r\le R\le\gamma_+r\). Write \(e_r=\sigma t+\tau N\), with \(\tau=-N'\cdot e\). The first harmonic of \(Y_r\cdot Y_\theta\) is \(R C'_\parallel\cdot t\). Its amplitude is bounded by the mixed Gram error \(\epsilon\lambda r\), as is seen by subtracting opposite angles. Also
\[
 \tfrac12\{|Y_r(r,\theta)|^2+|Y_r(r,\theta+\pi)|^2\}
 =|C'|^2+(R')^2+(R\sigma)^2+R^2\tau(\theta)^2.
\]
Its oscillation is \(R^2|N'|^2\), giving \(R|N'|\le\sqrt{2\epsilon}\lambda\). Averaging \(Y_r\) on the circle gives \(|C'|\le\gamma_+\lambda\).

Let \(\alpha(r)\) be the spherical distance from \(N(r)\) to \(e_z\). Integrating from the clamped port yields \(\alpha(r)\le \sqrt{2\epsilon}B\log(R_o/r)/\gamma_-\). Since \(|C'_{xy}|\le |C'_\parallel|+|C'|\alpha\), the center obeys
\[
 |C_{xy}|\le R_o(\epsilon B+\gamma_+\sqrt{2\epsilon}\,B^2)/\gamma_- .
\]
Here \(\int_0^{R_o}\log(R_o/r)\,dr=R_o\). At a fixed latitude choose a horizontal rotation differing from the frame \([E_1,E_2,N]\) by operator norm at most \(\alpha\). It commutes with every compensating vertical phase rotation. The material displacement at that latitude therefore has norm at most \(2|C_{xy}|+2R\alpha\), including arbitrary twist of the circle frame about its own normal. Since \(r\log(R_o/r)\le R_o/e\), the identity rigid comparison of both clamped caps and their fixed side gives
\[
 \delta_{\rm mat}\le {2R_o\over\gamma_-}
  \left[\epsilon B+\gamma_+\sqrt{2\epsilon}\,(B^2+B/e)\right].
\]
At one ppm the right side is below **.029805**, while the fixed side demands at least .81. At \(\epsilon=0\) the circles have one axis and a fixed center projection. This computation concerns the stated reference and material chart.

More generally let an actual cap \(X\) be close to such a clamped circle field \(Y\) in the same material coordinates, with \(\|d(X-Y)\|_{g,\mathrm{op}}\le h\). If \(X\) meets the original \(\epsilon\) metric window, \(Y\) lies in the metric window with error \(e'=\epsilon+2\sqrt{1+\epsilon}h+h^2\), provided \(h<\sqrt{1-\epsilon}\) and \(e'<1\). The common boundary gives \(\|X-Y\|_\infty\le hBR_o\). Add \(2hBR_o\) to the displayed phase bound evaluated at \(e'\). For this disk, \(\epsilon=10^{-6}\) and \(h=.00036\) give an upper bound below .808. Thus a cap attaining .81 at one ppm requires a larger first-derivative departure from every such moving-circle model. The spline worlds above have general noncircular latitudes and also allow a different common radial comparison form.


### Letting the inner plate incline and translate

Fourteen accepted changes started from the eighth nested world above. The polar plate acquired a genuine inclination and translations in its original meridian plane. The last independent mesh gave complete relative spectrum error .088454225 and focal ratio .998711166 at radius .2774474. The two material witness values were .09971106 and 1.0092332. A directed Bernstein and angular bound puts the whole cap within radius 1.208894, sufficient for the same initial diameter ceiling 2.774474 used in selecting that tube scale. The normalized angular speed stays above .8991890. The all-phase displacement upper bounds are .134875 in the original clock and .138307 after arclength registration; these values still fall below the required .3 times the initial diameter. The bounded physical world has a complete saved field; the focus and relative spectrum values in this paragraph are mesh tests.

[Free polar plate, physical shape derivatives and mark optimization](../scripts/r940_open_the_actual_tilt_and_center_of_the_attained_nested_hu_plates_with_a_certified_whole_cap_diameter_budget.py) · [Fourteen actual changes](https://github.com/Rogerhu12/math-research-public/actions/runs/48777367031), ZIP SHA256 e0a3f0662bb81e6a7ac0be1619bef38452e45ea6794a911321f2439012956310.


### A moving-circle obstruction with an arbitrary common metric and a partial phase sweep

Assume the initial embedded sphere is centrally symmetric, with two centrally opposite copies of one disk and a fixed side. The copies move by independent continuous angular phases and compensating ambient rotations about the side axis as above. Assume that the initial surface has reach at least \(r=D_0/10\), that the fixed horizontal boundary circle has radius at least \(.9r\), and that the material latitudes on each cap are exact Euclidean circles parametrized by normalized arclength. They can have arbitrary moving centers, signed plane orientations and twists along the cap. If all these compensated surfaces are within one ppm of a single material metric, **the complete material motion is below \(.194D_0\)**. The common metric can be nonradial. The phases need only trace continuous paths from zero to their claimed values.

Consider one cap and one terminal phase \(\phi\). Put \(b=|\sin(\phi/2)|\) and \(a=\max_{\text{phase path}}|\sin\varphi|\), using a continuous lift starting at zero. Then \(a\ge b\). When \(b<.08\), rotating the old spatial point and moving its angle around its own circle costs at most \(2D_0 b<.16D_0\). Indeed the centrally symmetric initial surface lies in the centered ball of radius \(D_0/2\), and every circle radius is at most \(D_0/2\).

For \(b\ge.08\), use the angular mean of the initial Gram tensor to choose radial arclength \(s\) and add a radius-dependent angle to eliminate the mean mixed term. This fixed change of coordinates commutes with phase shifts. All calculations below hold away from the pole; the displacement bounds extend continuously there. Write \(Y=C+R e\) as in the preceding section. Then the mean of \(E=|Y_s|^2\) is exactly 1, \(G_{\theta\theta}=R^2\), and the frame spin \(\sigma\) is zero. Let \(\delta=2\epsilon/(1-\epsilon)\) with \(\epsilon=10^{-6}\). At each crossed phase \(\varphi\),
\[
 -\delta G(\theta)\preceq G(\theta+\varphi)-G(\theta)\preceq\delta G(\theta).
\]
Since \(Y_s\) is a vector of angular degree one, \(E\) has degree two. Integrating \(|E(\theta+\varphi)-E(\theta)|\le\delta E(\theta)\) gives \(|e^{ik\varphi}-1|\,|\widehat E_k|\le\delta\). Use the terminal phase for \(k=1\) and a phase achieving \(a\) for \(k=2\). It follows that \(|E-1|\le d=\delta(1/b+1/a)<.000051\). Put \(\Lambda=\sqrt{1+d}\). The change of the mixed entry \(R C'_\parallel\cdot t\) is bounded by \(\delta R\Lambda\), so \(P=|C'_\parallel|\le\delta\Lambda/(2b)\). The change of the antipodal mean of \(E\) is bounded by \(\delta(1+d)\) at each crossed phase. The explicit degree-two expression in the preceding section gives
\[
 R|N'|\le k=\sqrt{\delta(1+d)/a},\qquad b k<.001415,\qquad bP<.000001001 .
\]
The meridian speed perpendicular to its circle, \(\sqrt{E-(C'_\parallel\cdot t)^2}\), exceeds \(m=.99997\). Averaging \(Y_s\) also gives \(|C'|\le1\).

On any circle with \(R<.9r\), decompose \(Y_s=A e+B t+C_nN\), where \(A=R'+C'_\parallel\cdot e\). The actual normal curvature of the circular curve there has magnitude \(|C_n|/(R\sqrt{A^2+C_n^2})\le1/r\). Consequently \(|R'|\ge m\sqrt{1-.9^2}-P>.435\). Starting from the pole this derivative is positive. There cannot be another component below that radius, since the boundary has radius at least \(.9r\) and a second component would have an interior minimum. The inner segment has length \(l<.207D_0\) and \(R(s)\ge .435s\). If the outer level is achieved only at the port, the outer segment has length zero.

On the outer segment \(R\ge .9r\). The Euclidean \(r\)-tube has volume \(2rA_{\rm total}+8\pi r^3/3\), by normal integration and Gauss–Bonnet (take limits from below if necessary). Its diameter is at most \(D_0+2r\), so the Euclidean isodiametric inequality and the two equal cap areas give \(A_{\rm cap}/(2\pi r^2)\le35\tfrac23\). As the area density in \((s,\theta)\) is at least \(mR\),
\[
 \int_{\rm out}{ds\over R}<44.05,\qquad L_{\rm out}<3.97D_0 .
\]
The total variation \(T\) of \(N\) on this segment is at most \(44.05k\). Thus \(T<.222\) and \(bT<.0624\). To integrate the center without a squared-length loss, put \(D=N_{xy}/N_z\); it vanishes at the port. Along the outer segment \(C'_{xy}=D C'_z+e\), with \(|e|\le P(1+\tan T)\). Integrate by parts at the evaluation point \(s\), using \(C_z-C_z(s)\) as primitive. Its magnitude is at most \(D_0\), as each center is in the convex hull of its circle. The differential of \(N\mapsto N_{xy}/N_z\) has norm at most \(\sec^2 T<1.053\). Since the port center is on the axis, every outer station satisfies
\[
 b|C_{xy}|/D_0\le bT\sec^2T+bP(1+\tan T)L_{\rm out}/D_0<.06572.
\]
For a tilt through spherical angle \(\alpha\), the difference between rotations by \(\phi\) around \(N\) and \(e_z\) has operator norm at most \(2b\alpha\). This follows by pairing the two unit quaternions with identical scalar part. The compensated point displacement is therefore at most \(2b|C_{xy}|+2bR\alpha<.194D_0\) on the outer segment.

On the inner segment \(\alpha(s)\le T+k\int_s^l dv/R(v)\). Fubini and the lower bound \(.435s\le R(s)\) give \(\int_0^l\int_s^l dv\,ds/R(v)\le l/.435\). Hence the additional contribution to \(b|C_{xy}|\) between the join and any inner circle is bounded by \(b(P+T+k/.435)l<.01362D_0\). Since \(R\) increases there, \(R(s)\int_s^l dv/R(v)\le l\), giving \(bR\alpha<.00592D_0\). The corresponding displacement is below \(.171D_0\). The fixed side contributes zero, and the same estimate applies independently to each cap. This proves the claimed bound for the identity rigid comparison. The actual general Fourier disks with noncircular latitudes remain outside this exclusion.


### Breaking both material mirror symmetries of the attained cap

The additional sine and cosine sectors, including the constant tangential sector, and all six pose parameters give 975 physical coefficients. The previous fourteen-step world embeds with maximum relative discrepancy \(3.54\,10^{-15}\) across all six position jets. Let \(\ell\) be the normalized circumference, \(S\) the radial Schur complement, and \(W\) the mixed component after normalized arclength reparameterization. Put \(m=\langle sW\rangle/\ell,\ A=\langle s[S+(W-m)^2]\rangle/\ell\). The full radial comparison includes the actual mixed entry \(\ell m\). Independent differences on a non-mirror test field checked its complete metric and signed endpoint derivatives to \(2.04\,10^{-11}\) and \(3.92\,10^{-11}\). One new physical field was accepted. Its independent complete spectrum error is .08822748 and the focal ratio at .2774474 is .99862750. Its two material lower witnesses are .09986197 and 1.00922990. The global perturbed cap radius is below 1.209324. The physical branch still needs a larger marked endpoint and control between measured focal sites.

[Full chiral field and metric derivative](../scripts/r940_open_the_complete_chiral_circle_fields_of_the_attained_hu_world_and_its_full_registered_mean_tensor.py) · [Actual coefficients](https://github.com/Rogerhu12/math-research-public/actions/runs/48788746159), ZIP SHA256 8b80f1138ef737d91a3ac915fe6d0dee2468ea5b307e041d6fae04fc4de1f60f.


### Noncircular latitudes with the exact angular first form of one initial cap

On a polar annulus let \(X_0(r,u)\) be a saved physical cap with positive speed \(s=|X_{0,u}|\) and \(T_0=X_{0,u}/s\). In particular \(\int_0^{2\pi}sT_0\,du=0\). Choose a smooth periodic three-vector field \(B(r,u,t)\) with \(\|B\|_\infty<1\), and set \(z=(T_0+B)/|T_0+B|\). The fields used here are real analytic in \(u\); their coefficients can change continuously with time. For fixed \(r,t\), minimize \(\int s|z-\eta|\,du\) over \(\eta\in\mathbb R^3\). The minimum has a unique stationary point in the open unit ball. Indeed \(z\) cannot be constant: a constant direction would have strictly positive scalar product with \(T_0\) everywhere, contradicting weighted closure. A nonconstant analytic sphere-valued curve has no atoms and its image cannot lie on a line. Thus the convex distance functional is strictly convex, and its minimizer is in the closed convex hull. At any boundary point of the unit ball the inward radial derivative is strictly negative (the single coincident direction has zero measure). The Hessian at the minimum is positive definite by the same line condition. Consequently \(\eta\) depends smoothly on smooth parameters. On an unmodified polar or boundary neighborhood take \(B=0,\eta=0\).

Set \(T=(z-\eta)/|z-\eta|\), let \(\partial_u^{-1}\) denote the zero-mean periodic primitive, and use
\[
 Y=C(r,t)+P,\qquad P=\partial_u^{-1}(sT).
\]
Stationarity gives \(\int sT=0\) exactly at every radius and time. At \(t=0\) choose \(B=0\) and \(C=\langle X_0\rangle_u\), so \(Y=X_0\) throughout. Keeping the fields unchanged on neighborhoods of the hard port and regular pole preserves the complete position there. The two disks may now change independently during a continuous movie. Each has \(|Y_u|=s\), hence the same circumference and normalized arclength chart as the initial disk. This is an exact continuous identity of the implicit physical field. Fourier evaluation of its primitives on finite meshes needs an independent accuracy audit.

Write the fixed material target in the raw \(r,u\) chart of the current phase as \(E_*\,dr^2+2F_*\,dr\,du+s^2\,du^2\). Let \(h=F_*/s\), \(H=E_*-h^2>0\). For any continuous unit vector \(e\) perpendicular to \(T\), put \(V=hT+\sqrt H\,e\). The further scalar condition
\[
 \sqrt H\,T_u\cdot e=h_u-s_r
\]
is necessary for an exactly compatible radial velocity. When \(T_u\ne0\), it leaves at most two choices, which must agree continuously across turning and branching points. At \(T_u=0\) the displayed undivided equation remains valid. In all cases choose the center speed \(C_r=\langle V\rangle_u\). Then the vector field
\[
 D=P_r-(V-\langle V\rangle_u)
\]
is the difference between the actual radial velocity and \(V\). In the target orthonormal basis \((\partial_r-(h/s)\partial_u)/\sqrt H,\ \partial_u/s\), the physical derivative has columns \(e+D/\sqrt H,T\). Thus \(\|D/\sqrt H\|_\infty\le d\) gives the complete relative Gram error \(2d+d^2\). A prescribed radial change of center speed adds that change inside \(D\). Integrating the mean speed must also give the required positions at any independently fixed ends; this includes clamped neighborhoods when both ends are prescribed. This calculation is an all-annulus residual test, with no continuation of positive-curvature angular Cauchy data.

There is also a necessary integral test stable under finite metric errors. For \(U=Y_r\), \((U\cdot T)_u=s_r+U\cdot T_u\). An \(\epsilon\) relative Loewner window gives \(|U\cdot T-h|\le\epsilon\sqrt H\) and \(|U\cdot T_u|\le\sqrt{(1+\epsilon)H}\,|T_u|\). Hence on every angular interval
\[
 \left|h(v)-h(u)-\int_u^v s_r\,da\right|
 \le \sqrt{1+\epsilon}\int_u^v\sqrt H\,|T_a|\,da
     +\epsilon(\sqrt{H(u)}+\sqrt{H(v)}).
\]
This bound applies across inflections and uses no derivative of the metric error. Reach, the full material witness, and agreement of both caps with the common side remain separate physical conditions.

[Physical tangent reconstruction and the two complete cap fields](../scripts/r940_reconstruct_nonplanar_hu_latitudes_by_their_exact_closed_normalized_tangent_field_and_arclength_density.py).

# R1437. A closed material map with a protected cylindrical waist, two exact caps, and a certified diameter

Status 2026-12-08. This result concerns three finite $C^2$ maps of the material sphere. For each of them the true image diameter is $D=79/50$. Its four equatorial axis marks give a material displacement greater than $0.38901327267941>0.24621D$ under the material quarter-phase relabeling. Two disjoint open circular branches at the waist have different axes, with material opening greater than $\pi/2$. The nonzero Gram defects reported below leave global isometry open. The separate open-prefix integrations are approximations to another map on only part of the same prescribed shoulder. Continuous global regularity as an immersion, injectivity and normal reach of the closed maps have not been certified. A phase relabeling alone preserves the image and has zero image distance.

## The cylinder

Put $P=\pi/2$, $r_0=47/100$, $\rho_-=1/5$, $\rho_+=7/2$, $d=17/1000$ and $\epsilon=1/200$. Let $S(t)=10t^3-15t^4+6t^5$ on $[0,1]$, extended by $0,1$ on its left and right. Define

$$\theta=P\frac{\rho_+-r_0}{\rho_+-\rho_-},\qquad
\mu=\frac{\theta-\epsilon d/2}{1-\epsilon/2},\qquad H=\mu+d,$$
$$\rho(\phi)=\rho_-+(\rho_+-\rho_-)
\left[(1-\epsilon)S\left(\frac{\phi-\mu+d}{2d}\right)+\epsilon S(\phi/H)\right].$$

The primitive of $S$ is $t^4(5/2-3t+t^2)$ on its transition, $0$ before, and $t-1/2$ after. Integration gives $\int_0^P\rho=r_0 P$. With $A=\int_0^P\rho\sin\phi$, $B=\int_0^P\rho\cos\phi$, put
$$q=r_0^{-1}\int_0^\phi\rho,\qquad
\Gamma(q)=\left(A-\int_0^\phi \rho\sin u\,du,\ \int_0^\phi\rho\cos u\,du\right).$$
The integrands use $\rho(u)$. Reflection in the two coordinate axes gives a closed strictly convex $C^2$ curve of constant material speed $r_0$. For $|s|\le1/40$, $F=(\Gamma(q),s)$ is an exact open cylindrical collar with metric $ds^2+r_0^2dq^2$. On $\phi\in(H,P)$ one has $\rho=\rho_+$ identically. Reflection gives a window of full width $W=2\rho_+(P-H)/r_0$ about each short axis, at opposite material points. Their vertical axes pass through $(0,\pm(B-\rho_+))$; in particular they are distinct.

The exact 80-bit directed proof uses Machin's formula (twenty alternating arctangent terms with the next term as one-sided remainder). On $[0,P]$, $\rho$ and $\sin$ increase and $\cos$ decreases. Endpoint intervals on a uniform grid therefore bound each integral without differentiating $\rho$. The alternating Taylor sums for $\sin,\cos$ include the degree $25,24$ term respectively and the next remainder. At 8192 intervals the integer lower numerators for $A-B$, $W$, and the smaller mark below are, respectively, 470288189514940328048122, 1943626161725551228035926, 408436711351928369661011, all over $2^{80}$.

The four points $(\pm A,0),(0,\pm B)$ in the waist map under material phase $\pi/2$ from each antipodal pair to the other. For any Euclidean isometry, the two discrepancies of the first pair have maximum at least $A-B$, by the reverse triangle inequality applied to their differences. This argument allows reflections and arbitrary translations. For the alternative phase $9\pi/25$, the clock integrals isolate the positions at $q=3\pi/40$ and $87\pi/200$, whose difference is exactly that phase. The first point's $x$ component minus the second point's radius is greater than $0.33785092908522$. Taking their opposite points yields the translation-independent mark by the same two-point argument. The adopted quarter-phase opening satisfies $W>1.60772987903023>P$.

## Diameter of the whole map

Both polar pieces are the explicit R1421 cap with $E=\operatorname{diag}(91/100,100/91)$, cut radius $y=87/200$ and pole curvature $K_p=133/50$. Translate the north pole to $(0,0,Z)$ with $Z=79/100$ and reflect the half-surface in the waist plane to obtain the south pole. The shoulder length in the fixed material coordinate is $L=31/50$. Its base is the radial quintic Hermite polynomial in the actual Cartesian positions, first and second derivatives at the cylinder and exact cap. All angular endpoint derivatives come from these same functions of $q$. Tensor cubic cardinal splines in the cylindrical orthonormal frame change the shoulder in its interior. At either radial boundary the splines and both radial derivatives vanish. Reflected angular controls impose the two coordinate mirrors, with angular component odd at each axis. This defines the closed $C^2$ map even before assessing an immersion or its metric.

First consider the whole cap. Write $t$ for the cap's squared-root argument complement $t=|x|^2(\operatorname{tr}E)(\widehat{x}^{\,T}E\widehat{x})$. For all $|x|\le y$, $0\le t\le7/16$. On this interval
$$1-(1-t)^{3/2}\ \ge (37/28)t$$
because the quotient equals $(1+u+u^2)/(1+u)$ with $u=\sqrt{1-t}\ge3/4$. The vertical drop from the cap pole is $4[1-(1-t)^{3/2}]/(3\sqrt{K_p}\operatorname{tr}E)$. The entire displacement from that pole is bounded in norm by the intrinsic radial length $2(|x|-|x|^3/3)/\sqrt{K_p}\le 2|x|/\sqrt{K_p}$. Since $2Z\sqrt{K_p}(91/100)(37/28)/3>1$, the squared displacement is at most twice $Z$ times the drop. Thus the cap is contained in the ball of radius $Z$ about the waist center, including its pole.

For each $q$ the first three degree-five Bernstein control points of the base quintic have the cylinder's horizontal coordinate and heights $1/40,\ 1/40+L/5,\ 1/40+2L/5$. Their squared radii are bounded by $A^2+B^2+(1/40+2L/5)^2$. The remaining three, in reverse order starting at the cap seam, are $F$, $F-LF_s/5$, and $F-2LF_s/5+L^2 F_{ss}/20$. Use $p=\cos^2 q$, $1-p=\sin^2 q$. The squared norm of each becomes $pX^2+(1-p)Y^2+Z_c^2$ after extracting the factors $\cos q,\sin q$ from the two horizontal components. The analytic cap formulas are differentiated in the inward proper radial coordinate, with $F_s=-F_y/h$, $F_{ss}=F_{yy}/h^2-F_y h_y/h^3$, $h=2(1-y^2)/\sqrt{K_p}$. Evaluating the full formulas on 128 closed intervals covering $p\in[0,1]$, using directed $2^{-80}$ arithmetic and integer square roots, gives these four squared bounds in units of $2^{-80}$:

| Control group | Upper numerator |
|---|---:|
| All three at the cylindrical end | 622265076073670418035905 |
| Cap-end position | 675342082548927284692088 |
| Cap-end first control | 635985086152483967140053 |
| Cap-end second control | 544002672817644834417424 |

All lie below $(3/4)^2$. Positivity and partition of unity of the degree-five Bernstein basis put the complete base shoulder in the ball of radius $3/4$. The cardinal cubic basis is nonnegative, with summed weight at most one after omission of endpoint radial controls. Reflecting a control replaces it by an orthogonal image. A forbidden tangential component at a symmetry axis amounts to an orthogonal projection, which can only decrease its norm. The physical frame rotation also preserves each vector norm. Thus the supremum of the shoulder correction is at most the largest Euclidean norm of its $16\times13=208$ control vectors. The certificate decodes each of the 624 IEEE-754 doubles as an exact dyadic, rounds its absolute value *up* on the $2^{-80}$ grid and sums squared integer bounds. The following three **upper** numerators have denominator $2^{160}$.

| Complete input | Upper numerator for max coefficient norm squared | Convenient norm upper bound |
|---|---:|---:|
| cylinder24 | 143039104775405499780923301176048022970171392 | .009892994 |
| cylinder-joint | 1407051963333343131160573372663034993790943232 | .031028117 |
| cylinder-anchor | 1028624532187322907362646162282095093366128640 | .026529483 |

Each is below $(1/25)^2$. The entire shoulder, both caps and the cylinder therefore lie in the ball of radius $.75+.04=.79$. The poles at $\pm .79$ realize its diameter. For every one of these three images $D=1.58$ exactly. The proof also applies to other controls satisfying the certified vector bound with the same cap, waist and Hermite base. A changed physical cap, scale, height or boundary curve requires its own bounds.

## Cold inputs and numerical responsibilities

Use the 27 plain-JavaScript sources of tree b3405bcb2ea81d64b5f7f31d89dac2d784f11a15 under computations/reverse_6b811939/circle_front, and the preexisting public parents listed in the source index. No optimized coordinates are inputs. Run each mode as node weak_variable_episode_cold.js MODE. The phase mode takes the panel count as its second argument. The historical weak-Gaussian Fourier boundary sources remain separately callable through their original exports; that finite Fourier boundary and the present true cylinder are different inputs.

| Mode | Full numerical work | Independent whole-shoulder grid | Max Gram | Max Cartesian principal curvature | Sample $CD$ | Max $|K_X-K_g|$ |
|---|---|---|---:|---:|---:|---:|
| cylinder24 | 24 attempts, 14 accepted; 111 radial intervals, 144 full angles | 237 by 232 | .1699381531 | 6.243073597 | 9.864056283 | 10.21929255 |
| cylinder-joint | From cylinder24, three passes of up to 14 radial updates then 19 Cartesian attempts each; Cartesian accepts 12,16,12; 119 by 160 | 249 by 248 | .1199311789 | 6.222375193 | 9.831352804 | 16.78487151 |
| cylinder-anchor | From cylinder-joint, 21 of 21 Cartesian steps accepted, radial metric fixed; 124 by 128, 29 target rings from a 4096-angle, 2320-step independent evolution to depth .145 | 249 by 256 | .1175397746 | 6.305718802 | 9.963035707 | 12.78383876 |

The cylinder-joint and cylinder-anchor curvature discrepancy peaks at material $s=.05736948,\ q=0$. The frozen $K_g=-.65949276$ there, while the actual Cartesian $K_X$ changes from 16.12537875 to 12.12434600. A separate 172 by 192 support grid for cylinder-anchor returns a larger actual curvature 6.31079827. Its trial positive diagonal weights give sampled margin $.04544097$ for $\tau=.158$; this is not a continuous tube bound. The bounds on $D$ and the four fixed marks use neither of these sampling procedures. The front used to fit the last map has its own nonzero Gram defect $.000248208$. Its six jets are optimization targets, distinct from those of the closed Cartesian map. Matching the prescribed first form on the entire shoulder, its refinement limit, continuous embedding and reach, and a genuine same-metric family with positive image change remain open.

## Independent root verification and exact source closure

Root independently ran the complete8192-panel waist certificate, the complete128-panel cap/Hermite interval proof, and the original24-attempt Cartesian fit without shortening its budget. The latter naturally returned14 accepted updates in113 seconds; its independent237×232 audit reproduced G=.16993815311679533 and C=6.243073596894043, and exact IEEE decoding of all208 control vectors reproduced the first integer bound in the table. A second researcher independently checked the cap interior inequality, all six Bernstein controls and the reflected tensor-spline norm argument. The later three-pass and21-step returns above are their original completed budgets, with their cold sources preserved; this root verification does not relabel them as independently rerun.

All27 source files below are copied verbatim from pure-source tree b3405bcb2ea81d64b5f7f31d89dac2d784f11a15. Root verified each complete Git blob identity and byte count, compiled every file, and checked the35-module closure and101 literal require edges. This tree contains source code only. The main entry preserves every original numerical budget and generates its states at runtime; no fitted array is a repository input.

|Source in `computations/reverse_6b811939/circle_front`|Bytes|
|---|---:|
|weak_variable_axis_transfer.js|2170|
|weak_variable_bernstein_metric.js|2491|
|weak_variable_chart.js|5455|
|weak_variable_cold_alternation.js|1024|
|weak_variable_cold_boundary.js|5511|
|weak_variable_cold_world.js|2103|
|weak_variable_curvature_radius.js|4403|
|weak_variable_cylinder.js|3840|
|weak_variable_cylinder_anchor.js|3789|
|weak_variable_cylinder_certificate.js|3400|
|weak_variable_cylinder_diameter.js|2834|
|weak_variable_cylinder_fit.js|1132|
|weak_variable_cylinder_front.js|1839|
|weak_variable_cylinder_front_fd.js|1855|
|weak_variable_cylinder_joint.js|1751|
|weak_variable_cylinder_quadrant.js|3547|
|weak_variable_cylinder_support.js|1942|
|weak_variable_episode_cold.js|2731|
|weak_variable_fd_hard.js|1848|
|weak_variable_jacobi.js|1752|
|weak_variable_joint.js|5640|
|weak_variable_normal_balls.js|2577|
|weak_variable_normal_balls_v2.js|3141|
|weak_variable_periodic_d1.js|388|
|weak_variable_pull_world.js|2367|
|weak_variable_refine_world.js|2046|
|weak_variable_smooth_radius.js|1572|

The eight existing parents are `local_cartesian_fit.js`, `whole_metric_step.js`, `local_cartesian_rows.js`, `material.js`, `hard_prefix.js`, `explicit_flexible_cap.js`, `coherent_d2_strip.js`, and `../r389_receiver_core.js`; their complete35-module dependency closure was checked against the immutable current source identities. A later file with the same basename is not authority for an earlier input.

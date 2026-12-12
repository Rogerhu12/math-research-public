# Changing both ends and the interior of a direct spherical movie reduces the complete registered metric error

The independent seventeen-clock maximum absolute log eigenvalue fell from **1.9045264158 to 0.7541673554** in twelve accepted changes. Both physical endpoints, the physical interior and the material correspondence changed. The original forty-two-section movie had a registration-independent obstruction already at its pair of endpoints. This construction starts directly at its own initial sphere and does not traverse that pair.

## Definition on the complete time interval

The input consists of three 49-entry coefficient vectors for the reciprocal radial function in the saved spherical polynomial basis (degrees zero through six). At time \(t\) use
\[
 c(t)=(1-t)c_A+t c_B+4t(1-t)c_M,\qquad x_t(n)=n/u_{c(t)}(n).
\]
Write \(A,M\) for the area and integral of the outward mean curvature of this raw section; the mean curvature is half the sum of the signed principal curvatures. Starting from the reference raw values \(A_*,M_*\) and the inherited constant \(d_*\), use
\[
 s=\sqrt{(M_*^2-4\pi A_*)/(M^2-4\pi A)},\qquad
 d=d_*+(M_*-sM)/(4\pi),\qquad X_t=s x_t+dN_t.
\]
Where the raw surface is a regular sphere, the discriminant ratio is positive and this normal parallel is regular without crossing a focal value, the Steiner identities give exactly \(M(X_t)=M_*+4\pi d_*\) and \(A(X_t)=A_*+2d_*M_*+4\pi d_*^2\). These identities specify the mathematical section using exact integrals. The optimizer evaluates the two raw integrals by angular quadrature. The angle field used in the fit is the normalized saved degree-eight vector harmonic field, with endpoint term proportional to \(t\) and middle term proportional to \(4t(1-t)\) added to the saved rotating seed. All positions, scales, normals, material maps and the induced initial comparison tensor are recomputed when a coefficient changes.

A search among nineteen rigid presentations selected the initial connecting movie. The first derivative check exposed a wrong tuple index for the generalized eigenvectors; it stopped before a physical update. The corrected run restored the selected seed. In the corrected initial Jacobian, two centered checks of simultaneous perturbations of both ends, the middle and both material fields differed from the full log-spectrum derivative by less than \(1.7\cdot10^{-6}\) on the tested directions.

## Actual twelve-step movie

| Quantity | Seed | Twelfth accepted movie |
|---|---:|---:|
| Five-clock maximum absolute log eigenvalue on the working rays | 1.8338160744 | 0.6258385194 |
| Seventeen-clock maximum on the independent angular grid | 1.9045264158 | 0.7541673554 |
| Physical initial diameter, numerical pair search | 8.0716195503 | 7.5208591714 |
| Smallest tested focal/support budget on the independent time and angular grid | 0.6705654252 | 0.7794130393 |
| Minimum sampled material Jacobian numerator on that grid | 0.0307050001 | 0.0349480886 |
| Same-endpoint signed displacements on the independent rays, proper / improper | 2.4324203265 / 3.0626086854 | 2.2596909663 / 2.9961013770 |

The final five working peaks in chronological order are \(0,.57374022,.58744895,.60057687,.62583852\). The proper endpoint displacement on the working rays was 2.2517276671, below the nominal numerical budget \(.3D_0=2.2562577514\). The independent signed witness exceeded that budget. A proof must use rigorous upper diameter and lower displacement at the same actual endpoint. The two grids also give different focal budgets. The seventeen-clock table gives finite numerical diagnostics, including the values between the five working clocks. Continuous-time reach and the full metric require uniform estimates.

## Reproduction

Use [the direct physical and material solver](../scripts/r940_change_both_physical_spheres_and_the_interior_of_their_direct_two_integral_movie_against_one_fixed_reference.py) and its saved input. The [twelve-step run](https://github.com/Rogerhu12/math-research-public/actions/runs/48867164560) produced `changed-both-ends-and-the-actual-direct-spherical-movie`, artifact `16565748615`, ZIP SHA-256 `56dee4afb420daf6e654301e2c2fd7a67c112d205fef16a7eb128edd8cb1d9e6`. Its member `both-physical-ends-interior-and-the-complete-material-path.npz` contains all thirteen states, both angular corrections, the rotation, the true initial, terminal and middle raw vectors, and the independent prices. The old thirty-two-step endpoint and its different focal obstruction are recorded [separately](R940-the-material-isotopy-and-the-two-signed-displacements-persist-after-a-true-change-of-the-two-integral-sphere.md).

## Directed endpoint geometry, marked motion and distinct images

The exact-integral realizations of the two twelve-step endpoints have reach at least **0.75221436**. Their outward reciprocal-radius stars pass both signed principal-curvature pencils and the support inequality for every angular point. The last surviving angular cells were checked on levels 384 and 768 respectively, with zero residual cells. For parallel distances throughout the open tube the two focal inequalities make the offset regular. Its support is positive, so radial projection of that offset is a degree-one local diffeomorphism. The embedded offsets are strictly ordered along each ray. This gives the complete normal tube for each endpoint.

The upper bound on the actual initial diameter is \(7.52214062\). The closed enclosures for the two diameters also lie respectively in \([7.51785,7.52215]\) and \([7.38505,7.39495]\). Thus every rigid registration of the endpoint images has Hausdorff error at least \((7.51785-7.39495)/2=.06145\). The two signed volumes independently lie in \([73.275511,73.276489]\) and \([72.96521,72.97479]\). The volume is obtained by integrating \(u^{-3}/3\) on the raw radial graph and applying the parallel-volume polynomial to \(s,d,A,M\).

Freeze the literal degree-eight terminal harmonic coefficients and normalize to a unit vector pointwise. Its linear part has positive determinant \(>.15864571\) in the stated basis. Joining it to the full terminal coefficients has angular determinant numerator \(>.28713713\) over all times and all angles. A path in \(GL^+(3)\) first joins the identity to the linear part. Together these maps define a smooth material isotopy with the same actual endpoint correspondence. The interior angular map fitted in the seventeen-clock comparison has its own time law. The isotopy certificate here concerns the indicated linear-part continuation.

At the same endpoint the two separately optimized positive weighted point witnesses give
\[
 \delta_+>2.26795014,\qquad \delta_->2.72105271,\qquad .3D_0<2.25664219 .
\]
The 360 or fewer retained rays were normalized using directed arithmetic and evaluated in the complete physical and material fields. For each signed weighted rigid fit, interval covariance and a positive-definite quaternion bound give the displayed lower bound on the supremum over materials after the optimal rigid alignment. The estimates use the same initial diameter as the tube threshold.

The first 128-window interior pass produced 44 nonfinite Steiner windows and 38 further finite windows with unresolved angular cells. Its workflow completion status does not establish an all-time tube. The endpoint proofs above use direct spatial moments and do not use the failing interior evaluation. The continuation interpolates the discriminant \(M^2-4\pi A\) directly, retains the moment coefficient uncertainties with \(|T_k|\le1\), and explicitly rejects every nonfinite time or angular bound.

The [directed endpoint run](https://github.com/Rogerhu12/math-research-public/actions/runs/48871045551) saved `physical-endpoints-marks-and-volumes.json` and `literal-physical-movie-and-its-registered-ends.npz` in artifact `16567038412`, ZIP SHA-256 `4894c3ddf03c3c46cb3bbb26d810b0fe777f4e9e0349b2f4d4c5764cf4787e2c`.

## Complete tube, positive material map and both macroscopic signs at the same endpoint

For the direct quadratic physical movie defined above there is a smooth material parametrization of the entire spacetime sphere for which
\[
 D_0<7.52214062,\quad
 \operatorname{reach}(X_t(S^2))\ge .75221437>D_0/10\quad(0\le t\le1),
\]
\[
 \delta_{\rm mat}(0,1)>2.26795014>.3D_0,\qquad \delta_E(0,1)\ge .06145 .
\]
Area and total mean curvature are constant throughout. The proof of single-valuedness and the signed witnesses use precisely the same frozen material endpoint. The one-ppm common metric and fixed-input refinement remain open for this physical family.

**Physical interval.** On each of the eight equal parent time intervals let \(M(t),A(t)\) denote the raw integrals, and form \(E(t)=M(t)^2-4\pi A(t)\). We interpolate \(M,E\) as two functions. On a complex Bernstein ellipse where both original moments have modulus at most \(B\), the discriminant has modulus at most \(B^2+4\pi B\). The chosen node counts are 33, 30, 29, 29, 30, 31, 32 and 34. At each Chebyshev node the directed raw integrals give a directed value of the discriminant before interpolation. The Chebyshev coefficients have interval uncertainty. On the real interval each coefficient radius contributes at most that radius to the value. The midpoint polynomial is evaluated directly in cosines. Around the center of a window of radius \(d\), the linear variation is at most \(d|p'|\), and the quadratic variation is at most
\[
 \frac{d^2}{2}\sum_{j\ge2}|p_j|j^2(j^2-1)/3 .
\]
The directed coefficient uncertainties and analytic tail are added to these terms. These bounds avoid propagating a repeated interval coefficient through Clenshaw at both ends of the recurrence.

Each parent interval is divided into 32 closed windows. All 256 enclosures have finite positive discriminant and finite ordered raw normal distances \((d_{\rm par}\pm .75221437)/s\). Within each window the complete literal coefficient path belongs to the convex hull of its three vector Bézier controls. On every angular cell the two signed original-form pencils and positive support give the finite normal-tube conditions for every time in that window. All residual lists are empty, with final angular levels at most 1536. The exterior-radius argument in the preceding section applies at every time. The regular parallels and the positive Steiner discriminant also justify the exact area and total-mean-curvature formulas on the whole interval.

**Material interval.** In the degree-eight spherical harmonic basis write the literal endpoint vector coefficients as \(U_0,U_1\). The former gives exactly the normalized identity, and the latter is the coefficient matrix from the directed signed endpoint witnesses. Define
\[
 U(t)=(1-t)U_0+tU_1+t(1-t)\sum_{j=0}^{8} A_jT_j(2t-1).
\]
The binary matrices \(A_j\) are saved. They are determined once from the fitted angle law at nine interior nodes. On 513 diagnostic times the maximum coefficient difference from that law was \(1.17\cdot10^{-11}\); the proof concerns the displayed polynomial. Its endpoint coefficients agree by construction. Let \(V(t,n)\) be the vector spherical field and normalize \(V/|V|\). With \(2t-1=\cos s\), the unnormalized oriented numerator
\[
 J=\det(V,V_\theta,V_\phi/\sin\theta)
\]
is a trigonometric polynomial with frequency bounds 30, 24 and 24 in the three variables. The orthonormal-frame formula extends to the spherical poles by limits. Directed spatial tables and three normalized length-64 Fourier transforms provide each coefficient with absolute error below \(5\cdot10^{-10}\). Bounds for the pure second derivatives in temporal angle, colatitude, and longitude were 14.859, 91.831 and 79.657. Multilinear interpolation bounds the difference from vertex extrema by \(\sum_i h_i^2\|J_{ii}\|_\infty/8\). The grid minimum exceeded .29694988, and the complete interpolation and coefficient allowance was less than .00777696. Hence **\(J>.28917293\)** everywhere. Each normalized field is a positive local diffeomorphism of the sphere, joined continuously to the identity, hence is a degree-one global diffeomorphism. The signed endpoint displacements and distinct-image estimate established above are unchanged by this choice of interior material law.

The [continuous physical proof](https://github.com/Rogerhu12/math-research-public/actions/runs/48872280912) stores the complete time/angular accounting in artifact `16568023825`, ZIP SHA-256 `cfa5b8144eca162cccbfaf41a7cc9cb2aef4900cff1b9d6284ed74b35aad2a13`. The [joint time-and-angle material proof](https://github.com/Rogerhu12/math-research-public/actions/runs/48872855610) stores the literal time coefficients in `all-time-smooth-material-volume-map-with-the-two-strict-endpoints.npz`, artifact `16567233572`, ZIP SHA-256 `d9157862e8c50752ea89332fa8baa65153d7424ffa84ca93177cf7aa68b3b7f0`.

## Eight physical corrections with independently fitted spherical coordinates

On a distinct physical continuation we fitted five independent degree-twelve spherical maps, at \(t=0,1/4,1/2,3/4,1\). The signed material rays were inverted in the actual terminal chart with maximum residual \(1.95\cdot10^{-12}\) at the start. For these charts the comparison tensor is the single positive scalar field \(\exp(\sum b_jY_j)g_{S^2}\). Eight accepted corrections changed initial, terminal and middle shape coefficients, the physical common parallel offset, the gauges and the scalar tensor. Each step recomputed the two Steiner moments and the complete metric. We used all local minima of the two signed focal tests and the support test on two independent spherical meshes to obtain and retain candidate continuous contact directions.

| Quantity | Starting five-section fit | Eighth correction |
|---|---:|---:|
| Working full absolute log-spectrum peak | 1.0371951618 | .5567881849 |
| Independent full peak on the five sections | 1.1621503849 | .6274041859 |
| Numerical physical initial diameter | 7.5208591714 | 7.3029671609 |
| Same terminal material witness, proper / improper | 2.1442924608 / 2.8727804578 | 2.1905792336 / 2.9535236370 |
| Smallest sampled/refined focal or support radius | .8063138651 | .7285656585 |

At the eighth correction the nominal marked budget is \(.3D_0=2.19089015\) and the nominal tube budget is \(D_0/10=.73029672\). Both finite guards require repair or independent proof. The twelfth-step full-tube theorem above belongs to a different physical movie and a different terminal registration.

There is an additional common-ray check. Invert the five final material maps at the same 162 directions. The maximum inverse residual was \(2.91\cdot10^{-11}\). If the extreme log eigenvalues of the round angular tensor relative to these physical metrics are \(l,h\) on one common ray, the optimal free scalar for *symmetric absolute log error* has log equal to \(-(h+l)/2\), with minimum log error \((h-l)/2\). For the standard relative two-sided window, allowing the optimum scalar for that window gives minimum error \(\tanh((h-l)/2)\). At one sampled direction the two prices were .6006117212 and .5374847112. The degree-eight fitted density has a sampled common-ray log error .6402693872. These values concern five fixed maps and finite inversion; they do not bound all possible material maps of either set of physical sections.

Source and actual arrays are available in [the five-section physical correction](https://github.com/Rogerhu12/math-research-public/actions/runs/48871537659), artifact `16568129545`, ZIP SHA-256 `1f321576dc1cf7422a01f4bd4af29e7592bac7c208cdfbae66a5b425a48b5a2b`. The first launch saved all five charts before a local weight-variable collision stopped its initial Jacobian. The resumed run restored the five saved charts and distinguished the quadrature weights from the signed-material weights.

## Four actual times rule out every common tensor for the specified smooth material path

**Proved.** On the same twelve-step movie and the same degree-ten-in-time material map whose all-time geometry is established above, every fixed positive definite material tensor has relative error **greater than .52311**. The material correspondences in this assertion are fixed. An alternative registration requires its own test.

Use the [four-time balanced-frame test](R940-four-times-and-two-balanced-frames-eliminate-the-full-static-material-tensor-on-a-moving-surface.md) at one material ray. If \(U,V\) are the upper and lower physical frame sums with the same positive trace-one frame matrix \(P\), then every putative common metric satisfies \(\epsilon\ge (U-V)/(U+V)\). An angular search chose candidates among a rotated level-four sphere and 33 equally spaced times. The final test uses the exact time fractions, actual spatial derivatives and directed trigonometric evaluation of the common frame. Its validity is independent of the optimization used to select \(P\).

For reproducibility the material sites use the ordering of the saved icospherical mesh after the rotation with axis-angle vector \((.071,.084,-.045)\); each chosen input ray is then normalized with interval arithmetic. At site 2222 the positive frame takes times 0 and 1, the negative frame takes times \(7/16\) and \(7/8\). The complete ratio lies in \([.5232\mathbin{\pm}.0000884]\), yielding the strict lower bound above. Five independent material sites, with their own time and frame choices, each give a lower bound greater than .5067.

Here is the physical derivative evaluated in that test. At a true registered normal direction \(n\), write \(u\) for the frozen zonal polynomial in the raw radial parametrization and \(a,B\) for its ambient gradient and Hessian. Set \(z=u-a\cdot n\), \(w=zn+a\), \(N=w/|w|\). For each angular tangent \(v\) obtained by differentiating the normalized material vector field, set
\[
 D_vw=zv+Bv-n(n\cdot Bv),\qquad
 D_vX=s[v/u-n(a\cdot v)/u^2]+d[I-NN^\top]D_vw/|w|.
\]
The dot products of the two spatial derivatives give all three Gram entries at each selected time. The calculation separately encloses the area and mean curvature used in each \(s,d\) and differentiates every term of the true material angular polynomial. The [directed full-tensor run](https://github.com/Rogerhu12/math-research-public/actions/runs/48874725834) stores the normalized rays, common frame matrices, both frame sums, and each individual Gram enclosure in artifact `16568918331`, ZIP SHA-256 `f0e3c4eb569fc0108d618406dea53f0157d842d556c806487b3b1898721d564c`.

## Twelve new physical steps with one smooth full tensor

In the material frame orthonormal for the proved parent's initial metric, freeze the four logarithms \(B_i\) of its pulled-back tensors at \(t=1/4,1/2,3/4,1\), and let \(B_5=I\). Use the single tensor \(G=\exp(\sum_{i=1}^5 f_i(p)B_i(p))\), with each scalar \(f_i\) of spherical degree at most three. The field is smooth and positive definite. Changing orthonormal frame conjugates every matrix and its logarithm or exponential, so the definition extends over the material poles. The seed uses half the terminal logarithm; the other weights are zero. This is the geometric mean of the proved parent's endpoint tensors.

A further twelve accepted steps varied 90 physical coefficients across the two ends and the middle, 150 material coefficients and the shared 80 tensor coefficients. Three full directional checks of the log-spectrum derivative, including the Fréchet derivative of the matrix exponential, differed by less than \(3.27\cdot10^{-7}\) at times \(0,1/2,1\) on the tested simple eigenvalues.

| Quantity | Seed | Last actual movie |
|---|---:|---:|
| Full absolute log peak, nine working clocks | .8621964038 | .3222449442 |
| Full absolute log peak, 25 independent clocks and a different angular mesh | .8830485101 | .3674656561 |
| Numerical initial diameter | 7.5208591714 | 7.2968664355 |
| Same terminal signed witnesses, proper / improper | 2.2679014222 / 2.7203041014 | 2.1899852333 / 2.6402283904 |
| Smallest sampled independent focal or support budget | .7755598213 | .7294949131 |

The last movie's independent peak occurs at \(t=23/24\). Both sampled signed witnesses exceed \(.3D_0\approx2.18905993\); the independent geometric budget is slightly smaller than \(D_0/10\approx.72968664\). This movie has different physical spheres and different registration from the completely certified parent above. Its own full-time geometry and frozen metric require separate validation.

The [full-tensor continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48873632332) saved all thirteen states in `global-spherical-tensor-and-real-joint-physical-movie.npz`, artifact `16569632189`, ZIP SHA-256 `502214e7c9d7be5fff69bfadc7fbf1daf2c29b03615ea89baf68eb913c962ddc`.

## A common physical parallel at the continuous focal contact

For the last full-tensor movie above, optimizing the two angular coordinates and time gives a positive focal radius .7288112426 at \(t=.9227092031\), with normal parameter \((.792038522,.347959916,-.501596329)\). Direct interval evaluation at this one material parameter encloses the radius in \([.7288\pm .0000198]\). The initial diameter interval \([7.297\pm .000190]\) puts the required radius above .729681. Thus the unshifted full-tensor movie violates the thickness requirement. Its negative focal and support searches returned .85125374 and 1.04957641.

A new physical choice takes the same common parallel \(X_h=X+hN\) at every time, with \(h=.0012861441512585134\). For a regular parallel the two signed focal budgets change by \(+h,-h\), the support budget by \(+h\), and an upper diameter bound becomes \(D_0+2h\). The two Steiner integrals remain independent of time. With the saved positive weights at the same material endpoints, the proper and improper numerical witnesses are 2.19004978 and 2.64646800. Both the closest searched focal contact and the smaller signed witness exceed their respective budgets by .00012119, using the directed upper diameter 7.29976196. The independent 49-clock sampled full log peak against the same frozen tensor is .36883502. These small contact and mark margins require a whole-domain check on this new parallel. The [continuous contact calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48876286781) stores all candidates and witness weights in artifact 16570061301, ZIP SHA-256 `f22a1a9e1d4adfaa94e8d5ad342054cdd64472a833e7bb28a63c2d1821335154`.

## Five physical changes from the centered spherical area response

A separate continuation starts with the completely thick twelve-step movie. For each of its five physical spheres at \(0,1/4,1/2,3/4,1\), numerically uniformize the induced metric, send its area to the round sphere, center that area by a spherical Möbius map and form its covariance \(C=\int yy^\top d\mu\). A common intrinsic metric would give exactly the same sorted eigenvalues for the exact centered uniformizations, after arbitrary material registration. The numerical comparison here measures the actual fitted maps.

The induced metric differential supplies the trace-free source for the round conformal Killing equation. For degree \(\ell\ge2\), the gradient and rotated-gradient modes have squared strain norm \(2\lambda(\lambda-2)\), \(\lambda=\ell(\ell+1)\), with scalar harmonics normalized in round area. If \(v\) is the resulting tangential coordinate differential and \(\eta=\tfrac12\operatorname{tr}(G^{-1}\dot G)\), the recentering boost contributes \(b=-(I-C)^{-1}\int(v+y\eta)d\mu\). In the eigenvalue derivative use the full angular field \(v+b-(b\cdot y)y\) and the centered mass variation \(\eta-\int\eta\,d\mu\). Infinitesimal rotations drop out of the eigenvalues. For one independent physical direction, fitting the two genuinely perturbed worlds gave derivatives \((-.06024538,.34731656)\) for the extreme eigenvalues, compared with the approximate response \((-.06001863,.34677081)\).

Five accepted changes to the physical endpoint and interior coefficients refitted every spherical chart and boost. The largest-eigenvalue span fell from .09908244 to .05003717. The smallest-eigenvalue span changed from .01492208 to .01496780. The five final largest eigenvalues were .46619954, .50626004, .50165571, .48590866 and .45622287. The greatest measured fine-grid RMS chart anisotropy fell from .00083409 to .00062908. The last physical movie had numerical diameter 7.55780796, signed witnesses 2.28502326 and 2.71095599, and smallest sampled geometric budget .75463083 against \(D_0/10=.75578080\). The previous movie's complete tube proof applies only to the initial iterate of this continuation. A directed comparison must enclose the actual charts, their area and their conformal defects before giving a registration-independent error floor. The [physical continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48875644306) stores all five final charts and all accepted physical coefficients in artifact 16568698316, ZIP SHA-256 `091a53607ed7f00772b67f816b3d9a8db2021e0d6c2595c9c5ffb1cc6dc2b51d`.

## Directed comparison of the same two physical time sections before and after the five changes

At \(t=1/4,1\) in each movie, refit the saved spherical harmonic forward coordinates to degree 18 and center the true physical area. On the whole angular domain enclose the positive chart Jacobian, physical area density, the integrated squared anticonformal differential, and all first and second area moments. The finest quadrature uses 1024 latitude bands and 2048 longitude sectors. The scale and shift in each true physical metric are enclosed from its own two Steiner integrals. The original degree-six reciprocal radius, its first two derivatives, and all derivatives of the fitted charts enter the residual bound.

| Physical movie | Largest normalized area covariance eigenvalue at \(t=1/4\) | At \(t=1\) | True common relative error necessary for arbitrary registration |
|---|---:|---:|---:|
| Completely thick twelve-step parent | [.51999123, .52010787] | [.42090185, .42102523] | \(>.004\) |
| Five further covariance-driven physical changes | [.50624251, .50635968] | [.45618781, .45632232] | \(>.001\) |

The fixed test of the difference between these two largest eigenvalues dropped by more than **.04879**. These are enclosures for the fitted physical angular charts. The distortion of each such chart is included when comparing arbitrary material registrations. In the first row the covariance separation is greater than .09896601, while common error .004 would require a Wasserstein bound less than .09600271 for some orthogonal correspondence between the two area measures. In the second row the separation is greater than .04992019, while common error .001 would give a bound less than .02764894. No prescribed relation between the material charts of either pair is required. This excludes improving either of these fixed physical movies to one ppm by re-registration alone. The second movie changes the shapes and reduces the test, with its own smaller error floor. The [four-sphere directed comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48877495254) stores the fitted maps, the quadrature enclosures and the two-sided transport tests in artifact 16571028839, ZIP SHA-256 `0075210abb2546af1a9c066b8cf99922740fa610bd06782d9ea1544ee1c7b3b9`.

## Seven physical and material steps driven by the unrestricted four-time test

On the separate full-tensor common parallel, work in the current material comparison frame and choose a positive semidefinite matrix \(P\) of trace one and four true times \(a,b,c,d\). Split \(P\) in two independently on each side. For the upper side choose \(S=P^{1/2}\Pi_+P^{1/2}\), where \(\Pi_+\) is the positive spectral projector of \(P^{1/2}(G_a-G_b)P^{1/2}\). Use the negative projector of the analogous difference for the lower side. With these frame splits frozen, \(U=S:G_a+(P-S):G_b\) and the analogous \(V\) are linear in the live Gram entries. Their load on both the physical coordinates and the angular map is \(\tfrac12(dU/U-dV/V)\). An independent simultaneous directional check differed by \(4.16\cdot10^{-9}\). After each trial the material stations, four clocks and both frame splits are selected afresh as well.

Seven actual updates used those loads together with the same represented full positive comparison tensor, the diameter and both signed witnesses. The time set included the continuously optimized focal contacts of the entering parallel.

| Diagnostic | Entering parallel | Last changed movie |
|---|---:|---:|
| Sampled four-time lower log price | .32401793 | .30279825 |
| Full log peak, 33 independent material times | .36679553 | .33662517 |
| Numerical initial diameter | 7.29943872 | 7.23430625 |
| Proper / improper material witnesses | 2.19004978 / 2.64646800 | 2.17447964 / 2.64010925 |
| Smaller working focal or support budget | .73009739 | .72760485 |

The new smallest working geometric budget exceeds \(D_0/10\simeq .72343062\) and the smaller signed witness exceeds \(.3D_0\simeq2.17029187\). These are numerical checks on the new seven-step movie. The [seven-step physical continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48878205788) saves all the changed shapes, positive tensor coefficients and active physical frame pairs in artifact 16572335676, ZIP SHA-256 `8edb3ee1833646721a4ea8e7d7721bdc9c713e32e5bcedf00ceec3cb1d88140e`.

### A single rotation for the area harmonics and the material displacement

The two registered endpoints of the five-step centered-area family were changed again. For each of five physical sections at quarters of the clock, let $\phi_j$ be its recentered spherical chart and $\mu_j$ its normalized physical area in this chart. At angular degree $l=2,3,4,5$ take the entire real harmonic vector of moments, with the same orthogonal action in every degree. The cost is the largest Euclidean difference of any two sections' vectors divided by $\sqrt{2l+1}$. At the two endpoints the same rotation fixes which terminal material points must enter both signed displacement tests, as required by the [simultaneous registration theorem](R940-one-orthogonal-map-simultaneously-tests-the-centered-area-and-every-material-mark-of-two-approximately-isometric-spheres.md).

Among the true inverses examined, the smallest endpoint moment gap was .09670174. At that relative rotation the finite weighted displacement witnesses were 1.08587003 and 2.64258788. The rotation chosen as the physical starting point gave gap .34895939 and witnesses 2.23726236 and 2.74781836. These witnesses use the same original material sites. They do not give upper bounds on the supremum over all material sites.

Five accepted corrections changed both ends and the interior of the reciprocal-radius polynomial, refitted the five full fields and their centering boosts, and changed four proper rotations. For the material differential let $J_1=d\phi_1$ and $v_i$ denote the variation of the moving chart at its current angular output. The terminal inverse contributes $dX_1 (J_1^T J_1)^{-1}J_1^T(v_0-v_1)$ to the true world variation, in addition to the two direct world changes. All area degrees and both Procrustes loads act on these same variables. A singular Newton starting coordinate in a trial led to saving the first physical step. The remaining four started with its actual endpoint and all five saved gauges.

| Quantity measured on the same registered spheres | Starting state | Fifth physical correction |
| --- | ---: | ---: |
| Largest angular moment difference at five sections | .34895939 | .17431299 |
| Initial physical diameter estimate | 7.55780796 | 6.71678262 |
| Lower signed displacement witnesses on the original finite sites, proper / improper | 2.23768035 / 2.74781651 | 2.00303792 / 2.74490289 |
| Minimum radius at the physical contact sites checked | .75463083 | .67342885 |

The fifth state's positive-sign witness falls .011997 below three tenths of its estimated diameter. Inverting its actual angular chart at the witness sites gave a maximum residual below $1.61\,10^{-12}$. The five independent spatial log-spectrum peaks against its single fitted positive scalar tensor were 1.01720, 1.02777, 1.01379, 1.05388 and 1.07939. This is a real reduction in the selected angular-area discrepancy. The intrinsic metric, continuous tube and full material movie require separate verification. The preceding .001 arbitrary-registration lower bound concerns the earlier physical spheres.

The source is `scripts/r940_move_the_five_recentered_spheres_against_their_common_angular_area_moments_and_the_same_inverse_chart_marks.py`, with the `20261211-common-rotated-spherical-area-moments-and-the-same-inverse-mark-correspondence.json` input. The physical coefficients, five charts and coordinates, signed weights and comparison scalar are in `different-real-spheres-from-common-area-moments-and-the-same-material-correspondence.npz` and the five `jointly-centered-and-rotated-physical-section` members. The complete returned archive has SHA-256 `635bb953e0d9ca664609c901d3f579ba7073d5d437b7792e0a01b3d0a9767c23` (run 48881402580, artifact 16571922878).

### A complete continuous material chart connecting the five changed spheres

On each of the four quarters interpret the saved harmonic coordinate map as \(B_a(H/|H|)Q\), with a spherical boost \(B_a\), vector-valued harmonic polynomial \(H\), and rotation \(Q\). Move its orientation sign into \(H\) and \(a\) by a fixed coordinate reflection. At each end of an interval choose a proper signed coordinate permutation for \(H\) and \(a\), compensated by the inverse permutation in \(Q\). This keeps the endpoint coordinate map intact and provides a nearby polynomial representative at the next time. Interpolate the two raw \(H\)'s and boosts linearly with \(s=u^2(3-2u)\), \(0\le u\le1\). Interpolate proper rotations by their relative rotation vector with the same time parameter. The implementation defines rotations by the unit quaternion obtained from the saved numerical rotation, whose matrix correction was below \(10^{-12}\). Each interpolated boost stays inside the open unit ball.

For the actual five changed sections, certified lower bounds for the unnormalized angular determinant on the four **entire** intervals are .11074758, .11074758, .09650400 and .07453168. To obtain these bounds, evaluate each raw polynomial and its two spherical derivatives with directed arithmetic. The angular determinant is cubic in the interpolation weight. Its four Bernstein coefficients are scalar trigonometric polynomials of degree at most 42 in each torus variable. A 128 by 128 directed jet table, the Fourier coefficient error, and whole-cell second derivative bounds give the stated positive margins. Each raw map therefore normalizes everywhere and has an orientation-preserving invertible differential. It defines a covering of the simply connected sphere and hence a diffeomorphism. The connected physical movie in fixed material coordinates is \(X_t\circ\phi_t^{-1}\circ\phi_0\). This proves its material correspondence through every intermediate time.

On 2,765 actual material sites the inverse terminal chart residual was below \(4.21\,10^{-12}\). The recomputed positive and negative weighted displacement witnesses were 2.02986106 and 2.90211300, both above .3 times the estimated diameter 6.71678262. These endpoint values are numerical. Over 65 clocks the independent log-spectrum peak against the five-section scalar was **2.76980608**. Fitting one new scalar to 17 full sections reduced the 65-clock peak to **1.55032938**. The full-clock calculation distinguishes material invertibility from attaining a common metric. The reproducible source is `scripts/r940_join_the_five_physical_spherical_area_charts_with_certified_positive_material_maps_and_price_the_complete_movie.py`. The frozen charts, all five exact coefficient arrays, material witnesses and spectrum samples are in the archive of run 48883148231, artifact 16573306543, SHA-256 `eccfc9ff564ebbf50ab9d2b17c5a7906812a47c55f105f355beb0de72b6368ce`.

### Six further physical changes using both metric eigenvalues

At a raw material site \(n\), let \(z\) be the \(G\)-unit generalized eigenvector of the trial scalar reference \(e^\beta\sigma\) pulled back by the angular map \(\phi\). Write \(e=d\phi(z)/|d\phi(z)|_\sigma\), \(v\circ\phi=\dot\phi\), and \(\dot G\) for the true unregistered physical shape variation. The logarithmic eigenvalue variation at a simple eigenvalue is
\[
 2\langle e,\nabla_e v\rangle_\sigma + d\beta(v)+\dot\beta-\dot G(z,z).
\]
This follows by differentiating the eigenvector Rayleigh quotient at its stationary direction. The derivative of a pure spherical rotation contributes only \(d\beta(v)\). The implementation solves for the shape, the angular rotations, and the scalar coefficients together, carrying the physical points and both signed material witnesses through the same map. Two finite differences for the complete physical and chart derivative differed by \(2.91\,10^{-6}\) and \(8.50\,10^{-6}\). The harmonic velocity used to predict the derivative is truncated; every accepted physical change refitted its five actual charts.

Six accepted changes took the independent five-section peak from 1.07939122 to **.77011741** for one common scalar on the updated material sphere. The last five peaks were .74599596, .74078991, .74127747, .74346048 and .77011741. The angular-area harmonic price changed from .17431299 to .16374799. The updated diameter estimate was 6.64286486, the sampled radius .66695780, and the two larger-set endpoint witnesses 1.99428210 and 2.86418001. Each number pertains to the sixth additional physical step. The preceding full angular chart proof and its 65-clock spectrum require fresh tests on this changed movie. The actual physical coefficients, five independent angular fields, all witnesses and fitted scalar are in run 48883613367, artifact 16573117075, SHA-256 `9e0061f53545953148f203868d8117553266b106e9701aca9f21a19a0d64eaa9`.

### Directed marked endpoints and remaining physical cells of the separate balanced seven-step sphere

For the seven-step physical and material state driven by the balanced tangent frames, its own full material chart has unnormalized Jacobian greater than .1991936833 at *all* times and directions. The initial diameter is less than 7.234645 and the terminal diameter is greater than 7.57125. The diameter gap gives an unmarked distance greater than .16830. The two rigorously enclosed signed displacement witnesses exceed 2.1745277464 and 2.6400896700 on the same terminal slice, with the required threshold below 2.1703934381. In the full spacetime physical calculation, 908 terminal time intervals left 2,059,595 unresolved angular cells in the last two of eight parent time blocks. The final correlated enclosure appears below.

Eight identical material-frame tests with identical sampled times were applied to the first certified twelve-step geometry, the common offset of the next physical geometry, and this seven-step update. From the first physical state to the common-offset state all eight tests decreased by more than .2086. From the common-offset state to the seven-step state the first seven increased by at least .0205 and the eighth decreased by more than .02089. The eighth still forces error greater than **.27593** for every static tensor at that prescribed material correspondence. This relative-error lower bound and the earlier independent logarithmic upper diagnostic measure different quantities. The physical cells and all directed values are in run 48880749185, artifact 16571748826, SHA-256 `21f23f9e23cd6773e53dd0dd78cfec1098f22aa3cdc79713e2d889450137210f`. A [smooth relative-accuracy full tensor](R940-a-smooth-positive-comparison-tensor-approximates-the-optimal-log-strain-on-every-material-fiber-with-a-relative-bound.md) supplies a common-metric upper construction when physical and material changes succeed in lowering such frame obstructions.

### Strict inverse matching of the five-section material sphere

The four certified material charts join the same initial material sphere to the five changed physical sections. To certify endpoint witnesses, normalize each of the 2,765 saved initial and terminal coordinate vectors with interval arithmetic and evaluate the two literal harmonic-polynomial charts, spherical boosts and unit-quaternion rotations. The largest difference in the chart images is less than \(4.211\,10^{-12}\).

For the terminal raw harmonic polynomial \(H\), let \(M\geq\sup|H|\) and \(D\geq\sup\|dH\|\). The addition theorem for real spherical harmonics bounds both quantities by a finite sum over the saved coefficient blocks. Write \(j\) for the certified lower bound on the raw angular determinant. The spherical area Jacobian of \(H/|H|\) is at least \(j/|H|^3\), while its upper singular value is at most \(D/|H|\). Adding the spherical boost with parameter \(a\) gives
\[
 \sup\|d\phi^{-1}\|\leq \frac{M^2D}{j}\frac{1+|a|}{1-|a|}<986.529 .
\]
The derivative of the actual physical terminal map has norm less than 27.078. This follows by differentiating its reciprocal radial graph and the signed parallel displacement, using the full angular bounds for \(u\), \(\nabla u\) and \(\nabla^2u+u\sigma\). A chart-image chord \(e\) therefore adds at most \(986.529\cdot27.078\cdot2\arcsin(e/2)\) to the physical pairing error. Its directed value is less than \(1.125\,10^{-7}\). The weighted endpoint displacement is 1-Lipschitz for that uniform terminal position error, including after minimization over rigid motions.

For this same physical movie, the initial diameter is less than **6.717126** and the terminal diameter exceeds **7.25163**. The two marked lower bounds, after charging the inverse-map error, are **2.02985330** and **2.90281660**. Both exceed \(0.3D_0\), and the diameter gap gives an unmarked lower bound **.26725**. The degree-fourteen raw chart proof applies to all four complete material time intervals. There are 353 leaves in the physical time enclosure, with 1,694,233 angular cells still unresolved. The two certified endpoint diameters also use independent whole-sphere transfer bounds for the actual signed parallel offsets. The directed input, inverse calculation and residual cells are in run 48886476416, artifact 16575175780, SHA-256 `0d0ecb7064afa3a62504456ff28bda8769e6d465e0cc762ed1dfac09fd071642`.

### Ten joint physical and material changes using independent interior time modes

From the seven-step state introduce \(m=4t(1-t)\), \(x=2t-1\), and make the actual raw world coefficients \((1-t)A+tB+mC+mxD+m^2E\). The full angular material map additionally changes in the four modes \(t,m,mx,m^2\). This frees the odd interior mode and an independent even correction that vanishes at both endpoints. The target remains a single, smooth positive tensor on the two-dimensional material sphere. The perturbations change the world and its material correspondence together.

Ten accepted shape and material updates lowered the independent 49-clock peak log strain from **.33662517 to .30408004**. The sampled lower test from two positive and two negative tangent frames at four clocks decreased from .30279825 to .27758455. For the last state the diameter estimate was 7.16279802 and the two marked estimates were 2.15274896 and 2.62248693. The least sampled normal radius was .71824948 on the work grid and .72043788 on the independent grid. These are finite diagnostics. The degree-four raw path uses precisely these new coefficients. The source arrays, ten accepted steps and independent prices are in run 48881691716, artifact 16574951190, SHA-256 `3e16a374012a2abd06adc879d2cab960d101a973bc67eb60b0b6d8bf50da6cdd`.

For the earlier seven-step object, refinement restricted to its previous unresolved addresses reached angular division 12,288. There remained 41,748,400 smaller angular cells in 66,522 contiguous ranges. Sparse exact evaluations from the unresolved regions included a positive focal radius in \([.72756,.72764]\) at time .9290771484375, above the requested radius .723465. The correlated time calculation below closes the physical tube on this object. Its retained addresses are in run 48884850419, artifact 16574886712, SHA-256 `5bd75eb52389e2fdc75fb73525b18732802f71101965497ce24befc422e4d504`.

For those ten actual changes, the subsequent directed certificate gives a raw material Jacobian greater than **.15184077** on the entire time and material domain. The two signed marked witnesses exceed **2.15279643693** and **2.62246760266**, with the threshold below **2.14893160307**. The diameter bounds give \(D_0<7.163106\) and \(D_1>7.54613\). Its own interval physical test left 451,557 angular cells on 195 time leaves. The physical arrays are in the preceding archive, and this distinct subdivision and endpoint certificate are in run 48887273192, artifact 16573139540, SHA-256 `c06b74bb72a707f9c844699a61c71b32626490cb417f171c40a7ee44df170244`.

### Complete material charts on the six further centered physical changes

The degree-fourteen angular coordinate maps on the five separately recentered worlds extend along the actual physical family. Between consecutive anchor clocks the raw coefficients and boosts interpolate with the cubic smoothstep and the rotations follow their stored relative rotation vectors. The directed lower bounds for the determinant of the unnormalized raw map on the four whole time intervals are respectively **.08427004, .08427004, .08347928 and .04365679**. Normalization, the interior boost and rotation give orientation-preserving diffeomorphisms throughout, by the degree-one continuation in the preceding proof.

A common smooth tensor on the chart sphere has the form \(e^\beta\exp_\sigma Q\), where \(Q\) is the sum of the trace-free tangent part of one constant ambient symmetric matrix and the ninety-degree rotation of the trace-free tangent part of another. Its two anisotropy eigenvalues multiply to one. Spherical parallel differences at ordinary sites and both poles recovered its implemented covariant differential within \(4.60\,10^{-11}\). The 65-clock test on the independent spatial grid gave a peak absolute logarithmic strain of **1.49002170** as an upper rounding of the observed value. With the fitted scalar alone the observed value was 1.50243040 to the same rounding. The two signed estimates on 3,407 matched inverse rays are 1.99745797 and 2.89341745 against a diameter estimate of 6.64286486. These two estimates still require their own directed inverse and endpoint bounds. The intermediate-clock strain is a substantial part of this construction's remaining error.

The angles, physical coefficients, relative gauges and comparison tensor are in run 48892816415, artifact 16578452178, SHA-256 `8aaac031446376c3cd8f1314e8e98710eb15d4647236ee3e2870b9ad3919e1b7`. The smooth tensor and its derivative are implemented in [the comparison field](../scripts/r940_build_a_positive_det_one_spin_two_reference_on_the_centered_physical_spherical_movie.py).

For the earlier full-tensor parallel repair of size .0012861441513, independent interval evaluation now gives an all-time raw material Jacobian greater than **.20462190** and signed marked displacements greater than **2.19009851524** and **2.64644888802**. Its threshold is below **2.18992858558**. Its physical tube test retained 24,459,320 unresolved angular cells in a partition of 5,812 time leaves. Run 48877298971, artifact 16579046383, SHA-256 `0df85a2096d02625a69ff7edd8fcaf42bf89cd7745e5f9ef56c21e34546aa0a8` contains this subdivision for the repaired physical family.

### Complete normal tube of the seven-step balanced-frame sphere

The seven-step movie has a single continuous material parametrization, is embedded at every time and has \(\operatorname{reach}(F_t)\ge D_0/10\) for every \(0\le t\le1\). Its own initial and terminal diameter bounds, two signed material displacements and positive distance between terminal and initial images are those established above for the same seven-step state. Both the area and the total mean curvature are constant. At this fixed material registration the four-time lower bound on the error of every comparison metric still exceeds .27593.

For the proof let \(M\) be the raw total mean-curvature integral in the Steiner normalization of this construction and \(E=M^2-4\pi A\), with \(E_0>0\) its reference value. Write \(o\) for the sum of the two constant offsets and \(b=o+M_0/(4\pi)\). The two raw normal distances corresponding to the complete physical interval of normal offsets \([-r,r]\) are
\[
 L_\pm(t)=(b\pm r)\sqrt{E(t)/E_0}-M(t)/(4\pi).
\]
The computation uses the requested radius obtained from the directed upper bound on the actual initial diameter divided by ten, with a positive rounding guard. It carries these two distances together in time.

On a time interval of width \(h\), suppose \(|E''|\le B_E\), \(|M''|\le B_M\) and let \(E_l,E_r\) be the endpoint enclosures. Put
\[
 e=\min(E_l,E_r)-h^2B_E/8,\qquad d=|E_r-E_l|/h+hB_E/2 .
\]
With interval evaluations use lower endpoint bounds in the first expression and an upper bound in the second. Linear interpolation and the mean-value integral imply \(E\ge e>0\), \(|E'|\le d\). Thus each true \(L_\pm\) is enclosed by the hull of its two endpoint evaluations enlarged on both sides by
\[
 \frac{h^2}{8}\left[
 \frac{|b\pm r|}{\sqrt{E_0}}\left(\frac{B_E}{2\sqrt e}+
             \frac{d^2}{4e^{3/2}}\right)+\frac{B_M}{4\pi}\right].
\]
The derivative bounds use the already validated analytic strip for the physical moments on each parent time block. For a first-kind Chebyshev interpolant on \([0,1]\) of order \(N\), use the explicit bound \(4k^2(k^2-1)/3\) for its degree-\(k\) basis second derivative. Higher coefficients and their aliased low modes are included using the directed strip bound and its geometric fourth-moment tail. Rescaling to global time supplies the square of the parent block count. At the first retained time leaf the original raw distance window \([-1.04639,.74405]\) reduces to \([-1.02868,.72548]\) by this common-endpoint evaluation.

The previous certificates had already removed all but 66,522 contiguous angular ranges, consisting of 41,748,400 fine cells. The new subdivision revisited all 472 time leaves containing those ranges, including their angular parents where a coarser address was reused. Restricted Bernstein controls enclose all raw spherical spatial two-jets throughout each new time interval. The angular proof tests the two focal inequalities and the positive normal support condition on every unresolved product cell. It obtained **zero remaining cells** with 844 actual endpoint moment evaluations. At both physical endpoints it separately verified the transfer from the raw surface through its actual parallel offset, with 18,432 spatial cells per endpoint and zero remaining. The positive normal support and focal inequalities give global normal injectivity by the preceding radial projection argument. The exact subdivision and two endpoint-transfer tests are retained in run 48891879055, job 150360248184, artifact 16578563710, SHA-256 `d1a5a2d50e807ea928c70bd8cf0f3480b2e52e2c9d80af5f7786f9217de40794`.

### Two further quartic movies have complete embedded tubes at 97.5 percent of the requested radius

Use the same correlated offset proof with the physical coefficients, endpoint moment evaluations and remaining spacetime ranges of each movie separately. For the ten-step quartic movie the tests on its 71 surviving time leaves used 144 distinct moment times. At the requested radius, 5,942,745 refined angular cells remained. At \(0.99\) times that radius 345,809 remained. At \(0.975\) times that radius all the remaining cells passed, including the positive-normal-support and both signed focal inequalities. Both endpoint transfer tests also closed. Hence every surface in this movie is embedded, with reach at least \(0.0975D_0\). Its own two marked displacements and endpoint diameter gap were certified above. The subdivision is in run 48891879055, artifact 16581240451, SHA-256 `b7be41df2d16053738cb8e0e27c5b46e45973dcffbeee2ab3c4e2025d43433dd`.

The next eight genuine updates, obtained with the [relative comparison tensor](R940-a-smooth-positive-comparison-tensor-approximates-the-optimal-log-strain-on-every-material-fiber-with-a-relative-bound.md), have their own embedded tube of radius greater than **.69279466** throughout time. The requested test radius was .7105586300304588123, rounded above \(D_0/10\). On 64 surviving time leaves, with 130 distinct moment times, 8,223,252 refined cells remained at the full requested radius, 1,390,351 remained at .99 times this radius, and zero remained at .975 times this radius. Both true endpoint parallel transfers closed. Thus this particular movie also attains at least \(0.0975D_0\). Its material Jacobian exceeds .14448527 over the complete domain, its signed displacements exceed 2.13617338930 and 2.61461675836 and its diameter gap gives unmarked distance greater than .2123. The certified inverse marks and initial diameter are in run 48892606327, artifact 16579558463, SHA-256 `ed415ec990d3f45b7c45a99176bb2f3f5bc1c1aad55bb12683cd435f4e4a7ff1`. The normal tube is in run 48894830323, artifact 16578274830, SHA-256 `bea0c799d787125453ec388617bdddbef459afbad2d325583cbd27dff84650f5`.

### Five physical and material changes of the centered sphere create an interior focal obstruction

For the six-step centered sphere preceding these changes, interval evaluation of all 3,407 matched material inverse rays gives residual less than \(3.969\,10^{-12}\). The inverse Lipschitz bound is less than 1872.33, the physical Lipschitz bound is less than 29.233 and the deduction from the weighted witnesses is less than \(2.172\,10^{-7}\). The signed displacements exceed **1.99752612542** and **2.89412120153**. Its initial diameter is less than 6.64323, the terminal diameter exceeds 7.58656 and the unmarked image distance exceeds .47166. Its requested-radius subdivision retained 2,396,318 angular cells on 370 time leaves. Run 48894226308, artifact 16580111517, SHA-256 `856f8fb3e1fcf9449c601aaa58e164b19864db4a2ae3013afc4438ed545c6fc0`.

The next update changed all five physical time coefficients and postcomposed the material charts with a normalized tangent field on the sphere. At a given clock write \(\Psi(y)=(y+V(y))/|y+V(y)|\), with \(V\perp y\), \(\|V\|_\infty\le a\), \(\|D V\|_\infty\le b\), and \(c=(1+a^2)^{-1/2}\). A tangent vector at \(y\) projects to \(\Psi(y)^\perp\) with least singular value \(y\cdot\Psi(y)\ge c\). The perturbation by \(D V\) costs at most \(b\), and the normalization contributes a factor at least \(c\). Consequently the least singular value of \(D\Psi\) is at least \(c(c-b)\). Whenever \(b<c\) the homotopy scaling \(V\) from zero gives a global degree-one diffeomorphism.

Five actual accepted updates lowered the 65-clock independent peak absolute log strain from 1.49002169 to 1.14334824. The whole spacetime postmap was certified positive, with Jacobian factor greater than .00487388310. Including the parent chart, the inverse Lipschitz bound is below 26819.129. The two true weighted signed material displacements exceed **2.04797844830** and **2.84163805440**, against \(0.3D_0<1.99029\). The final diameter exceeds 7.44242 and \(D_0<6.63430\), so the unmarked image distance exceeds .404. At the actual clock \(t=3/16\) and the normalized world ray obtained from
\[
 (.0373383036062094,-.9503232861880657,-.30901699437494734),
\]
the positive radius of curvature is enclosed in \([.59817\pm .00000330]\), whereas \(D_0/10>.6633\). Hence this particular physical movie fails the reach requirement. This pointwise obstruction is independent of the material registration and the comparison metric. The physical arrays are in run 48894072195, artifact 16580211163, SHA-256 `134a158681838e79c16958c818ef940e08e563bb065fc9974e506bd7e58a23fb`; the directed inverse and true focal witnesses are in run 48896573483, artifact 16580431398, SHA-256 `0ad73424ceb43f76b667a41419d197450d7988a5b772eadcb1139cb1f132a73c`.

The following actual physical step composed a normalized real projective map, a spherical boost and five latitude-dependent rotations on top of this chart. Each map is a global diffeomorphism. On the 97-clock rotated spatial grid the peak absolute log strain changed from 1.14263758 to 1.10512245. After searching for new diameter endpoints the numerical initial diameter rose to 6.78616180. The saved proper-sign witness gave only 1.97006982, below \(0.3\) times that diameter; a different witness could improve this lower estimate. The sampled least radius was .62669710 at the terminal clock. Run 48896017380, artifact 16580925918, SHA-256 `09dcf344db6ad54e52421b3851bf95a1f02bab0db6ccd5a4a8b231b5164a1577`, contains the actual changed sphere, the composed material layers and the independently resampled prices.

### Real first variations improve the ten-step quartic tube

For a moving reciprocal sphere \(X=n/u(t,n)\), write \(s=u^2+|\nabla u|^2\), \(B=\nabla^2u+uI\), and \(T=\operatorname{tr}B-\nabla u^TB\nabla u/s\). The outward unit normal is \((un+\nabla u)/\sqrt s\), the normal speed is \(-u_t/(u\sqrt{s})\), and \(dA=\sqrt{s}\,u^{-3}d\sigma\). Since \(K=u^4\det(B)/s^2\) and \(\operatorname{tr}S=uT/\sqrt{s}\), the closed-surface first variations give
\[
 A'=-\int_{S^2}\frac{u_t T}{u^3\sqrt{s}}\,d\sigma,\qquad
 M'=-\int_{S^2}\frac{u_t\det B}{s^2}\,d\sigma .
\]
On each parent time interval the physical polynomial and both time derivatives are enclosed with their restricted rational Bernstein controls. Each real angular cell encloses the six spatial components of each control. Differentiating the displayed integrands once and integrating their interval values with exact spherical cell areas gives bounds on \(M''\) and \(E''=2(M')^2+2MM''-4\pi A''\). Gradient squares crossing zero are enclosed by their nonnegative monotone ranges. Endpoint second differences of both true moments were also checked against the signed second-derivative intervals.

For the ten-step physical movie this revisited all 128 surviving time leaves with 242 distinct true moment times. The full radius has 183,010 smaller angular cells left and the .999 radius fraction has 76,243. At the .995 fraction all remaining cells passed. With the earlier endpoint transfers and the already certified complements, the same movie is embedded throughout time with **reach at least \(0.0995D_0\)**. The [real interval integrals](../scripts/r940_enclose_the_real_first_variation_integrals_and_second_time_derivatives_of_the_quartic_spherical_steiner_offsets.py) and the original mathematical section define the inputs. The retained cells are in run 48899396234, artifact 16583255885, SHA-256 `cf6194f994a1b7258ad3d328a6f25321fb08f033e5b3e62dddd4d13dfba6ff97`.

For the separate eight-step relative-center movie, the same real first-variation integration revisited 128 surviving time leaves with 227 distinct moment evaluations. The full radius retained 91,175 angular cells, the .999 fraction retained 35,587 and the .995 fraction retained zero. Thus this independent movie also has **reach at least \(0.0995D_0\)** for all times; its own two endpoint transfers and positive material chart are the ones above. The retained addresses are in run 48899396234, artifact 16584911171, SHA-256 `9f4d4c3bc9717fac8ec9365b54370d86751a8f0b8686d30e12217b10768e80a6`.

### The complete requested tube on the ten-step physical sphere

Starting at the actual fine addresses retained above, splitting each remaining time interval and enclosing both Steiner moments at 251 distinct physical times closes all 66 remaining time leaves. There are zero residual angular cells for the full requested radius. The two focal inequalities and the outward support inequality apply on the certified complement from the preceding pass as well. Therefore all physical offsets with \(|s|<D_0/10\) form the embedded normal tube of this same ten-step sphere throughout the complete time interval.

In this single movie \(D_0<7.163106\), the two signed material witnesses exceed \(2.15279643693\) and \(2.62246760266\), and the unmarked separation exceeds \(0.19151\). Its material Jacobian numerator is greater than \(0.15184077\) for all times. The 49-clock maximum absolute log strain against its specified common tensor is \(0.30408004\) on the independent mesh. The full-time, full-material 1 ppm requirement remains open. The [directed refinement from the retained fine cells](../scripts/r940_certify_the_remaining_spherical_tube_cells_with_correlated_second_order_physical_parallel_offsets.py) used the signed area and mean-curvature enclosures above. The new retained tables are in run 48901472196, artifact 16582778671, ZIP SHA-256 `9a5159ba7280c47a33202e06d55972276e55d83220fc6ff56bfee1e34aa1ec56`.

### The full tube on the eight-step relative-center sphere

The next retained-cell computation closed all 60 surviving time leaves using 184 actual Bernstein-window endpoint and interior moment evaluations. At the complete requested radius there are zero unresolved angular cells. Thus this eight-step sphere is embedded throughout time and has reach at least \(D_0/10\). In the same material registration \(D_0<7.10558631\), the two marked endpoint lower bounds are \(2.13617338930\) and \(2.61461675836\), the unmarked lower bound exceeds \(0.2123\), and the all-time material Jacobian numerator exceeds \(0.14448527\). Its 65-clock comparison-tensor audit reached \(0.27345608\) in maximum absolute log strain. The full-radius enclosure is in run 48901472196, artifact 16582739192, ZIP SHA-256 `9a5bdb9c0cd4c110e85fe2c6d792f94f1a249bd1d62457b08edcb31c782607a3`.

### Candidate-specific endpoint and normal tests on the separate Hersch family

Eight further joint physical and material updates used four new degree-eight Bernstein time profiles. Each trial exchanged actual initial-diameter pairs, evaluated its own curvature, and selected two positive weight systems on its actual registered endpoint marks. On a separate 97-clock audit the extreme log strains were \(-0.84336681,\ 0.86846298\). The previous maximum absolute value on that grid was \(1.10512245\). At the final state the sampled initial diameter is \(6.31765474\) and the independent least normal radius is \(0.64464993\), attained at \(91/96\) on the sampled set. The finite weighted displacement estimates are \(1.89632394\) and \(3.16204908\), compared to the sampled threshold \(1.89529643\). A global diameter enclosure and separate proof of both normal inequalities throughout space and time are needed for this distinct shape. The true world coefficients, composed chart and trial comparisons are in run 48899575634, artifact 16584687946, ZIP SHA-256 `0f2f26dadac2f9664be619eac9a0a1c37ed9f3cfd073817b5e75d471e2442505`.

For this nine-profile sphere the initial diameter is strictly less than **6.31802434**. For both signs of the ambient orthogonal motion, the actual terminal material displacements exceed **1.89655466** and **3.16269661**, respectively. Both exceed \(0.3D_0\). The terminal diameter exceeds 7.29344, giving an unmarked Hausdorff distance greater than **0.48770** after every rigid motion by half the difference of diameters. The directed calculations apply the normalized polynomial map, the two projective exponentials and boosts, and all their latitude twists to the actual 3,407 weighted endpoint witnesses. The resulting spherical chord mismatch is below \(2.0\,10^{-12}\); the complete inverse and physical Lipschitz bounds convert it to a displacement allowance less than \(1.581\,10^{-5}\). The determinant of the three postmaps composed is greater than \(0.00031503575\) throughout time, in addition to the positive base chart. The interior focal search found a radius near .6420, compared with \(D_0/10<.631802434\); only the endpoints and material maps have been certified in this calculation. The numerical bound .868463 above still describes the independent 97-clock strain evaluation. The endpoint certificate is in run 48905523102, artifact 16587010049, ZIP SHA-256 `20ee7b4f117b5b272ec980b6e709f8b62e00e188241ee2ee596d810020a8f582`.

For the same coefficients the nine physical time profiles are polynomials of degree at most eight. Exact rational degree elevation and de Casteljau subdivision enclose all nine weights and their first two time derivatives. Integrating the real-cell first variations bounds the second derivatives of \(M\) and \(M^2-4\pi A\); their correlated endpoint interpolation encloses both signed parallel offsets at once. The first full space-time calculation covered 109 time leaves, with 110 directed time evaluations. It retained 281,305 angular cells at radius \(0.63180243334\). Those cells and their actual time windows are in run 48909304200, artifact 16587277614, ZIP SHA-256 `7d205ca4f6906ad5271305c933776e27ce2978e35bc1dbb421d913c7e120f75e`.

### Complete normal tube of the nine-profile Hersch sphere

The directed endpoint file defines the tested radius as one tenth of its actual initial-diameter upper endpoint plus \(10^{-7}\). The signed contact tests use that same outward-rounded radius. The first refinement of the 281,305 retained angular cells subdivided only their own 75 time-window and angular-resolution groups. It evaluated 267 distinct time endpoints and retained 21,829 cells at full radius; every cell already passed at .975 times the full radius. The next refinement used only those 21,829 cells, in 44 remaining groups. It evaluated 164 distinct time endpoints and left **zero cells at the full requested radius**. Exact Bernstein weights and directed first-variation integrals are used on both refinements, with each temporal offset enclosure intersected with its parent's enclosure.

The resulting signed parallel inequalities give positive radial projection on every parallel surface through this radius. Each projection has degree one, and the parallel sections are strictly ordered along each fixed ray. Consequently this nine-profile physical movie is embedded for its entire duration and has reach at least \(D_0/10\). On this same world \(D_0<6.31802434\), the two signed terminal displacements exceed 1.89655466 and 3.16269661, and the unmarked separation exceeds .48770. Area and total mean curvature are fixed by the two physical corrections. The 97-clock fixed-tensor calculation has maximum absolute log strain .868463; a full common-tensor solution is still open.

The two retained-cell archives are run 48910562463, artifact 16588318341, ZIP SHA-256 `537720777c99bad33001d06e3599b434c8dc9e38719b3efd9bb46a8db4396900`, and run 48911611861, artifact 16589120708, ZIP SHA-256 `91d18d55c39414d6cc6ad8f97eb58cf3dc61a671970c02ca12406e5abe7fda86`.

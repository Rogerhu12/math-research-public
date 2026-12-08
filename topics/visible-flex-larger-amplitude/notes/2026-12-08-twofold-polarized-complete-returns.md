# Twofold polarized movies: complete returns, source closure, and remaining losses

Session Astra-larger-6b811939-20261207. This records finite failed movies on distinct frozen physical inputs. It supplies no exact common-metric path, spatial continuum tube, or README completion certificate. The 37 new pure sources contain algorithms and independent word parameters; no runtime coefficient arrays or point clouds are committed.

## Earlier whole-movie returns

The regular polar field has k=2, B=r[rho(theta)]²/2 and rho=sin(theta)/(sqrt(1+C sin²(theta))+cos(theta)). On each meridional shoulder B_s=sin(theta) T and T_s=3 theta_s B/(r sin²(theta)). The pole laws and the matching determinant are in c2_polarized_signed_axis.js. The endpoint maps S±bA give the common goal I(S)+b²I(A). The underlying continuum maps require the true matching root. The calculations here shoot the root on a 240-panel grid, then subsample that one grid for each phase. These are numerical returns. The integer geometry and sign exclusion for the earlier odd-three body concern different maps.

The first two-fold seed is P=(.09103056526742873,1.8442035411624236,-.24774264232255505,2.2622923975996674,.956033940364141,.698296149317175), bracket [.18,.27], b=.13789024460402163. Four symmetry sectors after removing the six rigid modes gave normalized velocity strain costs [.46049,.48513,.84938,.99105], [.22577,.28195,.45231,.53259] and [.15282,.24262,.30005,.30728] at orders 7,11,15. These finite spaces give neither a global kernel nor a lower bound on the infinite-dimensional cost. A 248-unknown signed marked-speed calculation at order 19 had maximum .07417 and RMS .01437. The 120-step mother simplex used 230 cost evaluations. Its literal resulting input is in c2_polarized_continuation.js. The original `c2_polarized_mother_refine.js` search source was not recovered after the runtime reset. Its historical 120-step / 230-evaluation return is retained, but that original search is not currently cold reproducible. The literal subsequent mother in `c2_polarized_continuation.js` reconstructs the later declared input; it does not discharge this missing original source.

Every following trial uses P=(.11796778448374959,1.851053597850336,-.2680861117960915,2.2826780607222803,.920529675786617,.6702949506086261), bracket [.125,.17], b=.1411991228864682, common north center height 1.75. Frozen shooting gives .1302893617169285 for the south terminal angle and 6.005929872919161 for its scale. The sampled D0 is 2.7594112651722145 and the five-material-point displacement lower estimate is .56038320005. The sampled endpoint CD0 is 9.74506480. Ellipsoidal offset tests use Q=diag(1.15+.8u,1.15-.8u,1), u=±1 at the endpoints. The old three-fold endpoint certificate does not establish any continuous inequalities for this body.

Run node c2_polarized_continuation_case.js for the first full 17-phase movie. Four training amplitudes on a 40 × 20 grid had 4,6,6,5 iterations out of 8 each. The independent 80 × 36 audit of all 17 natural-spline phase interpolants gives maximum normalized Gram strain .05162201092048546, maximum CD0 9.745064797217182, minimum metric determinant ratio .928227 and minimum ellipsoidal inward-offset product .2327455. Cartesian pole two-jets are returned by c2_polarized_poles.js. Their largest CD0 is 4.09284 in this movie.

Run node c2_polarized_real_radius_case.js to reproduce three distinct closed Cartesian cubic-spline phase solves and four squared-radius solves. Each Cartesian solve takes 9 steps at 60 × 26. Independent 120 × 50 actual-position audits give maximum Gram strains .03452706652, .01838593955 and .01492602520; their interior CD0 values are 9.30607568, 9.44087245 and 9.64695917. The largest order-36 midpoint curvature occurs at the true north Cartesian pole, CD0=9.99431236. The full sphere basis at that midpoint has 311 columns. A spherical-harmonic baseline and smooth radial cubic splines use separate derivative routines.

The squared-radius solve fixes g=I(F+) and uses w0=|F+−o|²/2. It computes the exact scalar Gauss increment from F+, including its ambient connection and both gradient-square terms. The four radial/azimuthal sizes and signed amplitudes are (24,4,.95), (24,4,.5), (24,4,0), (40,6,0). Each allows ten steps at 60 × 28; the run took 8,10,10,10. At 120 × 56 the maximum Gauss increments are .10348639,.42524340,.28576554,.32905643 and the RMS are .01498980,.05973916,.05720758,.03938629. Meridional Gauss–Weingarten recovery from one aligned pole on 120 × 64 has opposite-pole misses .0143036,.0379323,.0524514,.0236271. Requiring a single closed sphere instead, c2_polarized_radius_closed.js solves a relative bipolar spherical chart of gamma=(g−d rho²)/rho² where rho²=2w, using the nearest true signed endpoint as reference. The correction keeps every azimuthal mode allowed by the reference's two mirrors, including at the symmetric midpoint. After a 32×6 angular/radial basis solve at 60 × 30, the independent closed-world 120 × 60 audits give maximum Gram strain .16083705,.65926977,.91871774,.92456859 and sampled CD0 9.9717091,23.7008301,12.3278288,14.3276119. These last physical curvature audits use a five-node meridional position derivative and Fourier angular derivatives away from the two poles. With these residuals they do not give an isometric reconstruction.

Run node c2_polarized_guard_movie.js for the next full 33-phase trial. For u=cos(i pi/16), i=8 down to 1, train at 60 × 26 with 36 radial cubic intervals and four angular clusters. The midpoint has 311 unknowns, all other solves 545. Each allows eight steps. The actual counts were 4,8,6,2,2,8,8,8. Every third step refreshes interior curvature witnesses at 40 × 18. Two Cartesian pole shape matrices are included explicitly. The signed material displacement is a hard linear row in each phase. The full mirror-extended cubic time fit is checked on 33 phases at 120 × 54 plus both poles. Peak strain .038863808207532186 occurs at phase 23/32. Peak CD0 10.496941371689227 occurs at phase 12/32 near (s,q)=(2.0300,pi/2). Minimum determinant ratio is .9598594754 and minimum sampled ellipsoidal offset margin is .2326764678. This movie fails both the requested common-metric accuracy and the full-time curvature budget.

For a distinct midpoint, change the mirror plane by pi/4, prescribe the sine 2q marked amplitude, and evaluate the original endpoint metric in the shifted material coordinates q+pi/4. The four amplitudes .25,.55,.85,1 each have 8 steps, 24 radial/3 angular clusters, 40 × 22 training, 120 × 50 independent audit. All four have interior CD0>11 and strain>.05; the tested rotated midpoints do not supply the required continuation. The original `c2_polarized_rotated_midpoint.js` module was not recovered after the runtime reset. These four historical eight-step returns are preserved as recorded, but their original source remains missing. A new implementation would be a new input and cannot replace that original responsibility.

The values above are V8 evaluations of the declared finite algorithms. Transient coefficients and point clouds are reconstructed by the commands. No finite Gram floor or smooth nonexistence claim follows from these fits.

## Source identities and later complete returns

All paths below are in `computations/reverse_6b811939`. The direct external parent `c3_active_cold.js` supplies the finite-cloud diameter and loads five further existing modules; the complete verified external closure is listed below. The numeric ODE shooting and floating-point scans are finite diagnostics. The source recipes build each distinct mother afresh. The endpoint marked set has four orbit points and one pole.

| Cold command | Local dependencies including the entry | UTF-8 bytes |
|---|---:|---:|
| `node c2_polarized_joint_prices.js` | 14 | 54595 |
| `node c2_polarized_real_radius_case.js` | 11 | 48008 |
| `node c2_polarized_final_dense.js` | 18 | 58488 |
| `node c2_polarized_shape_study.js --design` | 22 | 69278 |

`c2_polarized_refined_exchange.js` is a callable module for the four independent nested-basis tests. `c2_polarized_final_dense.js` reconstructs the whole earlier mother and performs the denser audit. To run the later, twelve-parameter mother and the full 36/144/432 design searches with no prior run state, use `node c2_polarized_shape_study.js --design`. The joint 12-parameter, three-equation audit is a separate process on a fixed physical amplitude, `node c2_polarized_joint_prices.js`.

| JS file | UTF-8 bytes |
|---|---:|
| c2_polarized_amplitude_cubic.js | 3962 |
| c2_polarized_amplitude_mother.js | 1905 |
| c2_polarized_amplitude_price.js | 3456 |
| c2_polarized_amplitude_quartic.js | 3926 |
| c2_polarized_amplitude_root.js | 2368 |
| c2_polarized_amplitude_root_case.js | 1382 |
| c2_polarized_continuation.js | 6221 |
| c2_polarized_continuation_case.js | 2343 |
| c2_polarized_continuous_case.js | 1473 |
| c2_polarized_cubic_fit.js | 5999 |
| c2_polarized_cubic_guard.js | 3800 |
| c2_polarized_cubic_radial.js | 1494 |
| c2_polarized_curve_family.js | 3147 |
| c2_polarized_fifth_prices.js | 1458 |
| c2_polarized_final_dense.js | 712 |
| c2_polarized_final_movie.js | 1026 |
| c2_polarized_full_kernel.js | 4766 |
| c2_polarized_fulltime_envelope.js | 3632 |
| c2_polarized_fulltime_exchange.js | 1823 |
| c2_polarized_guard_movie.js | 2129 |
| c2_polarized_joint_prices.js | 4004 |
| c2_polarized_linear.js | 5365 |
| c2_polarized_nested_basis.js | 1490 |
| c2_polarized_poles.js | 1521 |
| c2_polarized_quadratic_rotation.js | 4099 |
| c2_polarized_radius.js | 5335 |
| c2_polarized_radius_closed.js | 6471 |
| c2_polarized_radius_world.js | 3893 |
| c2_polarized_real_radius_case.js | 1091 |
| c2_polarized_refined_exchange.js | 2006 |
| c2_polarized_rotation_design.js | 1360 |
| c2_polarized_rotation_mother.js | 1219 |
| c2_polarized_rotation_price.js | 1510 |
| c2_polarized_shape_study.js | 2585 |
| c2_polarized_signed_axis.js | 5852 |
| c2_polarized_time_curvature.js | 3061 |
| c2_polarized_trust_exchange.js | 1936 |

Total distinct source bytes 109820. Numeric solutions, sampled coordinates and execution arrays are reproducible outputs.

The original high-resolution allowance is frozen at physical (b=0.1411991228864682). The final 961-latitude / 108-angle audit includes both analytic Cartesian pole jets. The independent diameter sampling uses 192 angular divisions in each quadrant and stride one. The temporal curvature and inner offset polynomials were tested in the Bernstein basis on each of 828592 space-time cells. Every sampled spatial point passed across its complete time interval, with zero subdivisions. The minimum relative coefficient margin was .035186. The Gram-error bracket was [.0184150586492,.0184434519993] on these spatial samples. The sampled peak CD was 9.79852242. The angular and radial continua and floating-point rounding would require separate enclosures.

The new mother has amplitude .15645582866843583. The root-case driver freezes sixteen bisections after the N240 two-pole integration. Its cubic moment was −7.69283e−8. At N60/120/240 the two quintic moments approach −522.95223/−518.90833. On the unchanged fixed physical word the N240 cubic physical film gave .0878556 maximum relative metric error at full amplitude. The N120 quartic film gave .0766455. The independent lower-order coordinate-spline movie gave .0462427380 on 17 phases, 120 radial subdivisions per sector with 54 angles, and both actual Cartesian poles. Its CD was at most 8.7892031 on those samples; the inner quadratic-offset margin was at least .27683907. The center was z=1.256106348153049 and the three quadratic weights were (1.375+.825u,1.375−.825u,1).

In the subsequent simultaneous 12-column Gauss–Newton search the amplitude stayed .15645582866843583. All four quadrants used the same genuine north cap, south cap, two smooth shoulder germ-preserving turn-angle profiles and two-sided pole match in each trial. The N28 14-step budget accepted six steps and stopped naturally, with 147 derivative/line-search trials. At N80 and 48 angles the final three moments were −.03701382, −401.55418 and −398.76525; CD=9.93897365, mark/D=.200883268, maximum sign factor on the negative shoulder=.93417707 and the quadratic offset margin=.20560028. The first and last quintic moment retained large deficits. Static geometry and thickness estimates listed here are sampled.

## Root verification of the complete cold closure

At immutable main tree `1a153953b044a654169dd8ac56db1dfd0fa7423f`, root independently fetched all 37 source blobs, checked every declared byte count and Git identity, parsed all modules, and loaded all 43 modules through 152 actual require edges without external packages, data files, network access, or prior run state. The four local closure counts and byte totals in the table above match independently. The six additional files already on main are:

| Existing file | UTF-8 bytes | Git blob |
|---|---:|---|
| `c3_active_cold.js` | 2822 | `d8a0738f5aaef8a458e1aa08f07d273e033d2134` |
| `c3_active.js` | 11105 | `bff5283fb44555e6b54cc9dbe0ef9f27e67e8767` |
| `quadfast.js` | 3767 | `45ef688b28014ad2d2b8d484c2b5676602a803f1` |
| `quadcheck.js` | 3246 | `fca47a4a0b9cafcedbe35f425eba1bc361105a5e` |
| `r389_receiver_core.js` | 2742 | `355ca08255b835eff922e124cfc0f035774772ef` |
| `c3_transfer.js` | 4099 | `4009f0c01b76eb5266c43386dd7d099ec5983952` |

The complete module counts of the four entry commands are respectively 20, 17, 24 and 28. Requiring the dependency graph did not execute their main-guarded research budgets. Root reviewed the actual original entry budgets, fixed shooting grids, analytic pole routines, whole-time linear-segment Gram bound, and Bernstein curvature/offset tests. The original long optimizations were not restarted merely to publish their source. The high-resolution time polynomial test proves positivity only at sampled spatial locations in ordinary floating point, as stated above; it is not a rounded space-time enclosure.

Two historical generators remain unrecovered: `c2_polarized_mother_refine.js` and `c2_polarized_rotated_midpoint.js`. Their completed historical numerical returns remain in this receipt, and neither is reclassified as reproduced by the subsequent fixed-word sources. These are explicit outstanding source responsibilities. All other claims of cold closure here refer exactly to the four declared main entry commands and the callable modules whose dependencies are present.

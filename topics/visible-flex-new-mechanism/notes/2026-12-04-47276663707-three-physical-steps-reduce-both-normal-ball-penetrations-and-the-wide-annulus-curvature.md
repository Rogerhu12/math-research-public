# Three physical steps reduce both normal-ball penetrations and the wide annulus curvature

Public run [47276663707](https://github.com/Rogerhu12/math-research-public/actions/runs/47276663707), job 144851959628, accepted three successive full steps from the complete collar returned by run 47275076244. On the fine supplementary grid, the absolute world curvature fell from 13.409651 to **11.257391**. Negative and positive normal-ball penetrations fell from 0.102578 and 0.139752 to **0.052592 and 0.117315**. The Gram and ordered phase errors on that grid fell from 0.544134 and 1.340318 to **0.534313 and 1.227728**. All three separately retained objectives selected the same final surface.

The original collar control file had SHA-256 `ee24fe9b5d004523189e43f898fccef20be06129e88500357e2bd4ddb47dcbd2`. The new field has two nonnegative 16 by 9 spline nets. The material labels, original hard boundary jets and complete centered radius bound $6895011029504229/4503599627370496$ persist. Each proposed change was checked against whole-domain derivative bounds on each complete scalar spline net in physical meridian and $\sin^2\phi$ coordinates, including its mixed derivative. The certificate uses exact differences between the actual binary control coefficients. At every working site the first derivatives and the covariant Hessian of the Cartesian displacement were also constrained in an orthonormal tangent frame of the incoming surface. Each trial recomputed these six vectors from the nonlinear position on a second layout as well.

Each of the three models contained 21,120 signed geometric constraints and 64,338 spatial-component and spline derivative rows before taking both signs of the latter. Seven linear programs per step recorded their proposed directions before adding violations. All 21 solved restricted programs returned status zero. Their raw proposals still exceeded some omitted trust planes. The implementation scaled each direction against the full linear trust array and then compared its recomputed full geometric peaks. The three retained directions had linear ratios within $3\,10^{-12}$ of one. Their realized spatial ratios at amplitude one were 0.667946, 0.604593 and 0.687178. The first centered differential had relative error $1.28\,10^{-9}$. No positive global feasibility bound follows from the optimality of the restricted programs.

The following maxima compare the work and guard layouts. The twelve fields in the table are distinct nonlinear reads.

| Step | Amplitude | World curvature | Negative ball | Positive ball | Material Gram | Ordered phase | Realized spatial trust fraction |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 12.778272 | 0.083485 | 0.132865 | 0.541769 | 1.313171 | 0.667946 |
| 0 | 0.68 | 12.980716 | 0.089806 | 0.135178 | 0.542512 | 1.321792 | 0.454086 |
| 0 | 0.41 | 13.151461 | 0.094991 | 0.137050 | 0.543135 | 1.329074 | 0.273728 |
| 0 | 0.2 | 13.284212 | 0.098928 | 0.138455 | 0.543617 | 1.334743 | 0.133504 |
| 1 | 1 | 12.062572 | 0.055537 | 0.126402 | 0.537334 | 1.253650 | 0.604593 |
| 1 | 0.68 | 12.285993 | 0.064623 | 0.128536 | 0.538770 | 1.272589 | 0.410964 |
| 1 | 0.41 | 12.473731 | 0.071995 | 0.130290 | 0.539969 | 1.288648 | 0.247707 |
| 1 | 0.2 | 12.622792 | 0.077878 | 0.131622 | 0.540894 | 1.301188 | 0.120803 |
| 2 | 1 | 11.257791 | 0.051358 | 0.116904 | 0.534313 | 1.220370 | 0.687178 |
| 2 | 0.68 | 11.288954 | 0.050290 | 0.119664 | 0.535287 | 1.230998 | 0.467144 |
| 2 | 0.41 | 11.579197 | 0.052325 | 0.121832 | 0.536104 | 1.239981 | 0.281590 |
| 2 | 0.2 | 11.813498 | 0.053849 | 0.124195 | 0.536735 | 1.246978 | 0.137335 |

The negative fine-grid contact now goes from $(x,\phi)=(0.594039,0.650093)$ to $(0.197731,0.768485)$ with chord 0.441891. The positive contact runs from $(0.995673,0)$ to $(0.714947,0)$ with chord 0.310646. The solver also treated fixed hard sources separately. On the incoming work grid their maximum penetrations were 0.005711 on the negative side and **0.136804** on the positive side, the latter against the movable ring at $x=0.735$. Before the third step these were 0.011499 and 0.124143. Moving only the near-rim source of the strongest positive pair would leave a separate fixed-source constraint on the middle annulus.

The fine ordinary world grid reached 10.976992 at $(0.94,0.242422)$, with radial, mixed and angular curvature contributions 10.929078, 0.041225 and 0.006689. The larger 11.257391 on the additional site set occurs at $(0.98,1.529579)$. The mirror at 0.993 has absolute meridian curvature 4.955231. The ordinary fine material grid read Gram error 0.533142, ordered error 1.217784, absolute curvature 10.589814, minimum area 0.346549 and positive transverse support 0.073949. Its antipodal sample gives diameter at least 3.049148. Fixed meridian and azimuth labels leave the fine 10% metric-window excess over the centered radius at 0.08323896. Seam differences against the raw source arrays are measured separately. The retained shoulder curvature 3.2624375 remains close to the working budget 3.2658393. Whole-surface curvature, normal clearance and the common metric remain open.

The selected file has 9881 bytes and SHA-256 `7b775962873071e45d63af4e1240dda9fb94b471738a8477443dcd76ad48c7f1`. The independent map files have 2055116 and 4357427 bytes with SHA-256 `a2021f09e09d522f2fff13bc6b138267de126fc241e1ec04280f121294a3bf78` and `02440119db5da062e8eb23a5e6aadc8ec919e2baa0c587e7d6ed968ea58823f3`. Artifact 15814076180 has 6,540,423 bytes and ZIP SHA-256 `32c3f1c89ed3cdbff6a0e4ad599495234785021aafe37517bce747c3c0bd419d`. The summary has 151236 bytes and SHA-256 `b75a787917217db2390e64f056a6e379a5a120d3f00247eba0b81190f6a9b873`. Scientific execution took 204350246558 ns internally and 205156741573 ns externally. No previous collar fit, amplitude or endpoint enclosure was repeated.

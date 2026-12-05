# Two independent vector fields improve six spindle layouts and preserve the initial body and both endpoint displacements

On the actual material sphere \(X_t\) of 47507722403, run 47509175263 used
\[
Y_t=X_t+4t(1-t)Q_t C+t(2t-1)R_t F.
\]
The two independent Cartesian fields \(C,F\) are periodic splines with zero support on the polar disks. The spatially constant rigid rotations \(Q_t,R_t\) are given by the saved Rodrigues vector clocks. Every candidate uses its own fixed tensor \(g=I(Y_{1/2})\). At \(t=0\) both field multipliers vanish. At the middle time only \(C\) acts, and at the terminal time only \(F\) acts.

Write \(D=(dC,dF)^T\) for the stack of the two \(3\times2\) matrices, and \(M_t\) for the horizontal concatenation of the two weighted rotations. With \(P_t=dX_t\), \(U_t=P_t^TP_t+2\operatorname{sym}(P_t^TM_tD)\), the signed Loewner residual is exactly
\[
\sigma(U_t-U_*)-\epsilon U_*+D^TK_\sigma D,\qquad
K_\sigma=\sigma M_t^TM_t-(\sigma+\epsilon)M_*^TM_*.
\]
Using the positive spectral part of this six-dimensional \(K_\sigma\) gives two convex sufficient bands. Its positive rank is at most three for either choice of sign and \(0<\epsilon<1\), by restriction to the kernel of the positive Gram factor. The implementation separates each band along the current extremal material ray. All accepted finite changes were then evaluated on the actual new family.

## Physical steps and independent field

Five new linear programs produced 21 finite trials. Three steps passed every working-field test. Their amplitudes were .2, .36 and .2. The worst relative Gram error over the five input layouts decreased from .11677191 to .11664248, .11490271 and .11376787. On the fourth step a larger amplitude .36 produced an opposed-ball penetration \(2.82\times10^{-6}\) on the fourth cloud and was rejected. On the fifth direction all tested metric improvements failed the contact gate.

| Layout | Maximum relative Gram error | Maximum absolute principal curvature |
|---|---:|---:|
| 1 | .11324258 | 1.356399 |
| 2 | .11340123 | 1.338618 |
| 3 | .11364588 | 1.358514 |
| 4 | .11376787 | 1.365512 |
| 5 | .11368536 | 1.339910 |
| 6, independent | .11317365 | 1.352242 |

All six point clouds passed the ordinary two signed balls and the opposed-center tests at \(r=.716\). A separate .720 ordinary-ball read on the fourth cloud found a penetration \(5.91\times10^{-6}\). The independent sixth layout used 89 by 71 stations, with an angular perturbation in the meridian coordinate and a meridian-dependent longitude shift, at 18 distinct times. It did not contribute constraints to a linear program.

The outgoing endpoint displacement of the complete surface is bounded by the largest Euclidean norm of the accepted \(F\) controls. Directed evaluation gives less than .002021926831. The true initial surface and both hard material pole positions are preserved. The directed bounds at the same endpoints are
\[
D_0<7.151795023,\qquad D_1>8.197072977,\qquad
\delta_{\rm mat}>2.288903162,\qquad\delta_E>.522638977 .
\]
The curvature and ball tests in the table concern finite physical samples. The uniform tube and the common-metric target at \(10^{-6}\) stay open.

## Records

Run 47509175263, job 145640243480. Source blob 7eb7a6bd18e4acecd6c96c40dd80717d8ac55af1, trigger 242b1901dbbd8cb56222818337986a7f1bf85fd5, config SHA-256 0440ce1036d57690c2079cb78195d927a9331ca071cf8d5332cc17cb93089b8c. Elapsed 271.255661402 s. The 14921-byte summary has SHA-256 52fa6b3c209364b85bb60aa934c02e168f817cb219c751216662643934c64ba0. Archive 15928875179 has 274239143 bytes and SHA-256 5bc32f3e4e27952c8f4ef52509bf779491413b01682a4c590f0c09c2a4c4f107.

## Reconstructing the continuous material surfaces

Run 47509870833 (job 145642457834) assembled the defining Cartesian arrays, two polar poses, all radial and angular controls, and the pinned source modules for families 47507722403 and 47509175263. The package uses signed meridian \(s\in[-6.925201382626209,6.925201382626209]\), longitude modulo \(2\pi\) and \(0\le t\le1\). The polar scale is \(S=1.004999958124994\). The entire region \((6.925201382626209-|s|)/S\le .62\) on each side uses the spherical spindle cap. In the original material coordinates its metric is \(ds^2+S^2\sin^2((6.925201382626209-|s|)/S)\,du^2\).

After putting the extracted `spindle/scripts` directory on the module search path, instantiate `Spindle('spindle',version=47509175263)` from the [paired two-jet evaluator](../scripts/r939_evaluate_all_six_material_jets_of_the_portable_five_layout_spindle_from_polar_and_cartesian_control_arrays.py). Its `read(t,s,u)` broadcasts meridian and longitude and returns the six Cartesian quantities \(X,X_s,X_u,X_{ss},X_{su},X_{uu}\). The material chart degenerates at each pole in the usual way; `poles(t)` returns the actual two pole positions and outward unit normals.

The package passed 49 comparisons against the earlier full layouts and ten direct cap checks. The largest native jet discrepancy was below \(9\cdot10^{-16}\) and the cap metric discrepancy below \(1.2\cdot10^{-15}\). Package artifact 15928985320 has 11004433 bytes and SHA-256 `4d8275f8fa8a273601f71a9a4af2abf715f19816d356c8c66e7eca6284c14189`. Its verification summary has SHA-256 `e1f55398eea8a501df2a13fed62346ab9276ca009c976384cdcee08e1b28be13`.

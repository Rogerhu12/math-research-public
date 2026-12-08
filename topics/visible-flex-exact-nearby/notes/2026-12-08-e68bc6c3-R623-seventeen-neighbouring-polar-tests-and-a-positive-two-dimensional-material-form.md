# Seventeen physical weak tests and the two true Galerkin diagonals

Take the actual two R607 wing forms and the complete P7 trial fields in both directions. Index the physical orthonormal basis by \(e_0=1\) and \(e_j=\sqrt2\cos(3j\theta)\). Each terminal test on the propagated polynomial is the signed number
\[
  \pm p_m+\langle\Lambda_e e_m,h\rangle,\qquad 347\le m\le363 ,
\]
where \(+\) is the northern end for increasing material time and \(-\) the southern end for the reverse trial. All terminal Fourier coefficients are used. The full solve on each positive wing and its physical polar disk, including the mean, is encoded in that side's original seventeen-column R623 conormal certificates. The boundary functional is evaluated on the specified trial terminal. The effect of changing the negative interval solution is accounted for separately.

For column \(m\), let \(P_m\) be its complete archived pressure through index 1099. Its missing high coefficients vanish in the centre only. Every recorded split width \(i\) supplies a zero-turn residual \(r_{im}\) and a full bound \(F_{im}\) in the trace dual \(H^{-1/3}\). The original code built \(F_{im}\) directly by outward enlargement of \(d_e r_{im}+z_{im}\), with \(d_S=20.98694\). The northern extension factor is the stored minimum of its eight choices, capped at 800. Term \(z_{im}\) includes the free-trace and exact-mean allowances. Thus \(F_{im}-d_e r_{im}\), enlarged by \(4\cdot10^{-15}(1+F_{im})\), bounds exactly that term. The reducer does not subtract two unrelated upper estimates. Both of the following inequalities apply to every trace \(y\):
\[
 |(\Lambda_e e_m-P_m,y)|\le F_{im}\|y\|_{H^{1/3}},\qquad
 |(\Lambda_e e_m-P_m,y)|\le r_{im}\sqrt{\textstyle\sum k_j y_j^2}+z_{im}\|y\|_2 .
\]
Use the same actual physical \(k_j\) as the adaptive 355 terminal proof. On the seventeen represented modes use the full signed trial Gram with its complete 17×17 error intervals. The separately measured 355th row or column gives another valid intersection. Each multiplier proposed numerically is evaluated as a dyadic rational. Splitting \(h=(h-v)+v\) for each candidate supported \(v\) and taking the least independent price for either sign retains all angular orders and correlation from the genuine Gram.

For a measured subspace vector \(v\) let \(\delta=h-v\). Use the actual form identity
\[
 \langle\Lambda h,h\rangle=2\langle\Lambda v,h\rangle
       -\langle\Lambda v,v\rangle+\langle\Lambda\delta,\delta\rangle.
\]
The first two terms use exactly the full signed enclosures just computed. The last has upper bound \(\sum_j k_j\delta_j^2\) by the complete physical tent trial and minimization. The R614 Robin estimate gives the lower bound \(-R\|\delta\|^2\) for \(R=1.719\) or \(1.399\). On the south side one may add \(\sum_{j>0}L_j\delta_j^2\), where \(L_j=[8d/(15A)+2/(B(3j)^2d^2)]^{-1}\), \(A=.01936668,B=.15969433,0<d\le.0059\). This follows by applying the R623 integration-by-parts lower bound to each Fourier component of the same transported ground energy before summing. Selecting a dyadic \(d\) within its permitted interval requires no assumption of optimality.

The kinetic boundary term for either specified field \(v\) is
\[
  \pm\bigl(\langle p_{\rm terminal},v_{\rm terminal}\rangle
               -s\,p_{{\rm initial},355}\bigr).
\]
The initial cap energy is \(s^2\langle\Lambda_{\rm initial}e_{355},e_{355}\rangle\), using the corresponding complete original 145- or 73-mode witness on its own end. The remaining weak diagonal action \(\ell_v(v)\) costs at most \(8\sum_i(E_{\tau,i}\int_i\|g\|+E_{0,i}\int_i\|R\|)\) from the actual cell RMS norms and the degree-seven time inequality. Corrected angular extensions, all frequencies, and both short constant root pads are included. Combine these terms with the opposite variational enclosure to obtain each diagonal of the full signed weak form on the two specified trial functions. The certified off-diagonal is common to both by symmetry.

The resulting symmetric 2×2 matrix is the scalar bilinear restriction with both parameter slots zero. The two gauge tests, the phase constraint and the remaining scalar directions remain independent. If its interval determinant crosses zero the reducer records the inertia as undetermined.

## Physical terminal readings

All entries use a bare physical \(e_m\) on the tested end and the actual common \(s e_{355}\) input height on the other end. The 355th row uses the intersection with the independent supported-potential readings. The 17×17 conormal data retain all intermediate Fourier orders.

| \(m\) | Forward field at the northern end | Reverse field at the southern end |
|---:|---:|---:|
| 347 | [-0.005403497, 0.000739139] | [-0.045374420, 0.017537814] |
| 348 | [-0.003806944, 0.002320490] | [-0.035529193, 0.014424811] |
| 349 | [-0.009438264, -0.003324159] | [-0.018130392, 0.021627083] |
| 350 | [0.012782916, 0.018885477] | [-0.007412795, 0.024327305] |
| 351 | [-0.004174512, 0.001918203] | [-0.008408844, 0.017027624] |
| 352 | [0.006314493, 0.012398978] | [-0.012755095, 0.007715541] |
| 353 | [0.003640049, 0.009717838] | [-0.010761910, 0.005808337] |
| 354 | [-0.013822457, -0.007749904] | [-0.003512075, 0.010000319] |
| 355 | [0.003273827, 0.007002827] | [0.005052221, 0.005224545] |
| 356 | [-0.017867432, -0.011801271] | [-0.006262016, 0.003005020] |
| 357 | [-0.008506125, -0.002441257] | [-0.014091830, -0.006265546] |
| 358 | [-0.000426018, 0.005638738] | [-0.012872333, -0.006147588] |
| 359 | [-0.012045845, -0.005980084] | [-0.000725057, 0.005169925] |
| 360 | [0.011428771, 0.017496598] | [0.011652025, 0.016932305] |
| 361 | [-0.000084925, 0.005985969] | [0.011701564, 0.016534548] |
| 362 | [0.000845081, 0.006919991] | [-0.001645232, 0.002867899] |
| 363 | [0.010248407, 0.016328230] | [-0.016278384, -0.011990477] |

Twelve northern rows and six southern rows exclude zero. For example, the northern rows 349, 350, 352, 353 and 354 measure actual coupling across the previous material cutoff and have signs \(-,+,+,+,-\).

## Positive two-dimensional scalar restriction

In the ordered basis (forward trial, reverse trial), the outward entries are
\[
 \begin{split}
  .0001563193916080&<B_{FF}<.002768028053103,\\
  .00004518331200652&<B_{RR}<.000382975828625,\\
  .0000026802109&<B_{FR}=B_{RF}<.0000069692250 .
 \end{split}
\]
The exact rational products in the receipt give
\[
  7.01445774659\,10^{-9}<\det B<1.060080654\,10^{-6}.
\]
The inertia on this subspace is two positive eigenvalues and zero negative eigenvalues. The same directed diagonal and off-diagonal prices give \(B\succ .000044747984\,I\) by testing the first principal minor and determinant after subtraction. Thus the inverse of this specified 2×2 matrix has Euclidean operator norm below 22347.376. This norm uses the displayed two coefficient coordinates. The lower bound is not normalized by the full energy of a trial function.

This pair of functions is also linearly independent after quotienting by physical modes \(0,\ldots,354\). At the northern turn the reverse trial is exactly \(s e_{355}\), and the forward trial has a nonzero physical 356th coefficient. The latter fact can be checked without reconstructing the large wave archive. The pressure centre at 356 is \(-4.193664987344402\), inside the actual interval \((-4.197371,-4.190050)\). Its translated error box contains zero. For the complete forward reading the independently archived upper-support multiplier at that coordinate is \(-\mathtt{0x1.5b92264337196p-13}\). The endpoint reader selected it from zero, the measured height coefficient \(g\), and \(g-\mathrm{clip}(\sigma w g,l,u)/(\sigma w)\) with strictly positive dyadic-scale denominator. If \(g=0\), all three are exactly zero in that computation. The nonzero multiplier proves the assertion. Testing first the 356th and then the 355th northern trace coefficient proves independence modulo the earlier angular subspace. To compute the inertia of the sum with that earlier subspace one must also retain its actual couplings to both trial fields.

The source is r508_physical_material_integral/r623_adaptive_terminal_matrix.py at 7a6ec699325b726759b71eeff55b9c9a6e755955. The read-only workflow .github/workflows/exact-nearby-e68-r623-adaptive-terminal-matrix.yml at 28121782d598b0db5881b9e6f348b52a7bdfd63e completed run 48190295890/job 147916037829, artifact 16231423386 with ZIP SHA256 26f386d7e4eedf91d9f32604341e24194828925e69a767b9de2c93499f62dd91. The actual rule pull reached 04b1d5a844b8e7a6ddb634f003164a545b7eac5e at 23:49:19.915275839 UTC. The complete two input endpoints and northern/southern pressure matrices are pinned by SHA in the reader. The eight-direction low-material calculation, all remaining angular modes, the full four-trace system, and the two gauges and phase remain separate components of the finite construction.

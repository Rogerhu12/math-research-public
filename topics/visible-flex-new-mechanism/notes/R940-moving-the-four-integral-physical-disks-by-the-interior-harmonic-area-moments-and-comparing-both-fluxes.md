# Moving the whole physical disk by its harmonic interior area distribution

**Numerical evidence.** This computation uses the [registered disk moments](../results/R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md), [mixed energy comparison](../results/R940-harmonic-coordinate-area-moments-test-the-complete-disk-including-its-conformal-scale.md) and [quadratic flux bound](../results/R940-a-quadratic-harmonic-moment-error-bound-from-two-explicit-flux-residuals-on-the-physical-sphere.md) with the four physical correction columns, keeping all four targets fixed. The input is the first accepted field of the [local spline solve](./R940-the-common-log-density-on-actual-corrected-disks-and-the-first-minimized-boundary-matrix-motion.md#a-conforming-spline-space-and-the-full-two-clock-pairing). The first attempted run 48764997117 computed the input tests but failed while printing a duplicated log argument. The [corrected calculation](https://github.com/Rogerhu12/math-research-public/blob/12a98a70a186384be80f7353238af5b98fc218cb/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/12a98a70a186384be80f7353238af5b98fc218cb/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48765270884 uses separate keys for the log event and evaluation sample.

## Tests and physical controls

Each disk has two Galerkin coordinate functions with the true physical traces $\cos S,\sin S$. For even $m$, $n=m+2j$, use the polynomials
$$
 \sqrt{(1+[m>0])(n+1)}\,\operatorname{Re}(z^m)P_j^{(0,m)}(2|z|^2-1),
$$
where $P_j^{(0,m)}$ is Jacobi. The two mirrors suppress the odd angular numbers and the sine tests in physical axes. Normalize by physical area. For $m>0$ the target is zero. For $m=0$ eliminate the common value by subtracting the across-time mean, including this projection in the derivative. The energy residual also contains both minimized boundary matrices minus the identity, upper triangles with off-diagonal factor $\sqrt 2$. The prescribed arclength lift remains fixed while the actual support varies. The adjoint at the initial clock gave relative directional errors $4.48\,10^{-8}$ for the moment block and $2.65\,10^{-8}$ for the combined block at step $3\,10^{-7}$ or less.

The first 23 steps used three clocks, degree eight and four odd traces, the next 35 steps five clocks, degree ten and six traces. For each physical step the area, total mean curvature and two true mirror lengths were restored. Before checking on independent clocks the correction coefficients were recentered in the time spline space, preserving the physical shapes exactly up to floating point. The remaining maximum magnitude after subtracting the projection was zero at the first stage and .00019324 at the second. Both independent four-root solves returned with integral errors below $3.38\,10^{-13}$ and minimum correction singular value above .6336.

## Independent results

The first test rule uses order 8 on each radial knot interval and 39 angular cells per quadrant, the second order 11 on each radial knot interval and 51 angular cells. Both use the same radial extension space. The separate checks include degree twelve and seven odd traces. The maximum radial deviation depends on the clocks used to define its mean.

| field | rule | clocks | max angular moment | max radial deviation | max $E/(2\pi)-1$ | least Ritz energy |
|---|---|---:|---:|---:|---:|---:|
| input | first | 5 | .0305234842 | .00578845 | .00016351925 | .99587005 |
| input | second | 3 | .0305234842 | .00552547 | .00016351918 | .99587004 |
| after 23 | first | 9 | .0294188410 | .00528286 | .00016910623 | .99584693 |
| after 58 | first | 9 | .0178667518 | .00233023 | .00036112985 | .99245648 |
| after 58 | second | 3 | .0178667522 | .00231622 | .00036112959 | .99245648 |

The largest off-radial component remains $(m,n)=(2,8)$ at time zero. The energy discrepancy worsened. The independent time grids of 17 and 33 clocks returned largest focal ratios 1.071992 and 1.072171 and nesting ratios 1.025565 and 1.039460. The final initial radius is 1.48182261. Neither physical return passes the complete tube test.

## Actual unnormalized second moment

For $\operatorname{Re}z^2$ the two mirror symmetries make the physical mixed integral vanish. Multiply the signed physical moment by $\cos(\pi t)$ in the marked chart. The load primitive uses integration of the cell Gauss interpolant from each node to the pole. Each dual scalar uses the opposite mirror parity, zero value at the pole and free boundary at the waist. The Poincaré estimate is evaluated by integrating the area weight from each radial node to the pole first, reversing the two integrals. The quadrature values below include the signed adjoint correction.

| field, second rule | clock | marked moment | primal flux error | adjoint flux error | quadratic allowance |
|---|---:|---:|---:|---:|---:|
| input | 0 | .02708741 | .03458876 | .02881263 | .00488477 |
| input | 1 | −.05844761 | .03951395 | .03298043 | .00926922 |
| after 58 | 0 | .02461595 | .04605116 | .03613760 | .00882642 |
| after 58 | 1 | −.03288005 | .06638764 | .05114761 | .01935610 |

After subtracting the two allowances and optimizing over orders of the tested clock pairs, the numerical tolerance estimate changed from .00082915 to .00033580. Agreement between angular refinements does not control radial extension error. The sizable dual discrepancies and the worsening energy spectrum motivate new radial trial spaces, more physical time checks and simultaneous energy and mass weighting. No directed interval estimate or certified impossibility for either physical return is asserted.

Archive 16512592330 SHA-256 65635198bd9f87bb32b3b83f753d5a8fba2eb9d42b1e773df78795195b906723, `moment-support-0.npz` and `moment-support-1.npz` SHA-256 3bd38d9a3aa6da6597a37a9d2d4192aad6707a35428581d0433088022c23752f and 6dc24d245aa282062f3f2c1caf43944ebbaa8b57975bbcbdd531eb4841ecd61d.

## Refining the radial extension and moving the actual shape again

The [continued physical solve](https://github.com/Rogerhu12/math-research-public/blob/bfdb4060f9a7c3a50739a12ea4a218208f2dc95e/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bfdb4060f9a7c3a50739a12ea4a218208f2dc95e/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48766990649 starts at the last saved support above. It changes the physical disks again, with the variance of the corrected support priced at weights $(1+f^2)$ times 2.3 and 2.7 for angular frequency $f$. The two stages use five and nine times with 24 and 37 accepted updates. Differentiating the interior moment part of the observed vector on a random physical line agrees with centered differences to relative error $5.11\cdot10^{-8}$ at step $3\cdot10^{-7}$.

The first check splits each original interval in two for the radial extension space and uses orders 8 and 34 in the script. The repeat splits in three and uses 9 and 39. In each case use seven odd traces in each parity and moments through degree 12. The endpoints include the nonlinear four-column physical correction.

| field | clocks | max angular moment | max radial deviation | max $E/(2\pi)-1$ | least Ritz energy |
|---|---:|---:|---:|---:|---:|
| input | 5 | .01840054 | .00221935 | .0000114893 | .99170399 |
| input, repeat | 3 | .01840098 | .00221379 | .0000112095 | .99170355 |
| after 24 | 9 | .01101474 | .00243485 | .0000069454 | .99399212 |
| after 61 | 9 | .00900579 | .00142966 | .0000057665 | .99552411 |
| after 61, repeat | 3 | .00900626 | .00114882 | .0000056971 | .99553475 |

The large drop between the old and new input energy estimates measures the earlier extension space error. The physical input is identical. The final maximum angular moment is again $(2,8)$ at time zero. The 17-clock and 33-clock shape checks at successive stages give maximum focal ratios 1.043674 and .975315, nesting ratios .965802 and .961613 and initial radii 1.483175 and 1.483393 (rounded up). The final minimum sampled correction singular value is .82721 with maximum root residual below $3.8\cdot10^{-13}$.

| repeat rule | clock | marked second moment | primal residual | adjoint residual | quadratic allowance |
|---|---:|---:|---:|---:|---:|
| input | 0 | .02447040 | .00011695 | .00011741 | 5.993e−8 |
| input | 1 | −.03258869 | .00018318 | .00014890 | 1.488e−7 |
| after 61 | 0 | .02609460 | .00009678 | .00009519 | 5.494e−8 |
| after 61 | 1 | −.02751587 | .00010115 | .00009732 | 6.521e−8 |

For the ordered endpoint pair $(0,1)$, the estimated difference after the two allowances is .05361035, against .000100121 permitted at one ppm. The largest tolerance estimate over the six ordered pairs fell from .0006536713 to .0005353913 with the repeat rule. The first rule gives .0005352878 at output. Even if all the sampled tube margins extend to the continuum, these estimates strongly disfavor this last physical return for the given marked waist. They are quadrature values without directed bounds. A further change of the physical disks with particular attention to the low moments is needed.

Archive 16513058468 SHA-256 85d3c4b67d1e3c735908abcccdfc9aa797d8fc7468b917bb8f8f852b7c9dbf00. Files `moment-support-0.npz` and `moment-support-1.npz` SHA-256 ce9adfdc279cd707c8daaed4b54db5bcaf2eb45cb8ed0776978dad78af64ffed and 6fb76b1c5be252b5429fcd14152e288735b58ff9ed1405100161636f94b96fe4.

## Free common integrals and a targeted change of the second moment

The [three-scalar continuation](https://github.com/Rogerhu12/math-research-public/blob/fcc50c1d2fdb7fdbc0b74a307df4a3c2ff168200/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fcc50c1d2fdb7fdbc0b74a307df4a3c2ff168200/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48774939382 takes the last physical coefficients above. At each evaluation, the common normalized area and total mean curvature targets and the common length of the two physical mirrors can move. If $I(h+Bq)=T_0+Py$ with $Py=(y_1,y_2,y_3,y_3)$, the response to the new variables is $B(DI\,B)^{-1}P$. This enters the geometry, the physical variance, the energy and the area moments. The joint scalar directional derivative of the initial cost was 347393.77927, with a relative difference of $1.98\cdot10^{-7}$ at step $3\cdot10^{-7}$. In the archive use the saved target field, which equals the initial targets plus the three-scalar update with its last entry repeated. The earlier auxiliary profile alone no longer specifies those targets.

The prices of the $(2,2)$ moment relative to untargeted modes were 4.6 and 10. The first sine and cosine diagonal entries of the trace forms were priced 3.2 and 7.7 times the generic matrix price. Other low-mode prices are in the script parameters.

| accepted updates | normalized common targets, last repeated | focal | nesting | initial radius |
|---|---|---:|---:|---:|
| 46 | 1.88979934, 2.86772279, 2.29309905 | .964622 | .948855 | 1.483379 |
| 101 | 1.89392691, 2.87414752, 2.29696916 | .964622 | .952182 | 1.483709 |

In the 33-clock check after 101 updates the minimum sampled correction singular value exceeds .79378 and the residual is below $8.5\cdot10^{-15}$. Both geometric checks used independently computed roots. No continuous enclosure is implied.

| field | clocks | largest angular moment | marked normalized second diameter | peak $E/(2\pi)-1$ | minimum Ritz value |
|---|---:|---:|---:|---:|---:|
| input, repeat | 3 | .00900626 | .00451232 | .0000056971 | .99553475 |
| after 46 | 9 | .01064845 | .00160440 | .0000040623 | .99465565 |
| after 101 | 9 | .01365102 | .00096854 | .0000028035 | .99573283 |
| after 101, repeat | 3 | .01365197 | .00096851 | .0000026081 | .99575812 |

The repeat flux calculation at $t=0,1$ gives signed marked moments .005711216 and −.005813977. The respective primal residuals are .000135915 and .000131652 and adjoint residuals .000142032 and .000139594, with quadratic allowances below $9.74\cdot10^{-8}$ and $9.27\cdot10^{-8}$. The pair tolerance estimate is .0001214675, compared with .0001212584 under the first quadrature. This is a substantial change of the low moment under genuine motion of the disks. The largest angular error, still $(2,8)$ at $t=0$, grew. The first trace energies alone give an overly favorable picture. The ordered pair estimates are numerical and do not certify a lower bound.

Archive 16519294518 SHA-256 6b635df34fd2623ed8ce256f2479c98036df9047db990fd27992323d0c3cf900. `moment-support-0.npz` and `moment-support-1.npz` SHA-256 c9934e0c3e7f996c3acc85b1538b44ac781d588236a5637b3bc78e3c6cae1353 and 34e63fa5c218924516254554a851a70f42a8ebeeaf5cbbcfb9226030a084eb89.

## Recovering and changing the entire harmonically registered metric

The [physical and density solve](https://github.com/Rogerhu12/math-research-public/blob/f6d4ed8b3fd4860832b56a8ecb6d7d9c2ec89c00/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f6d4ed8b3fd4860832b56a8ecb6d7d9c2ec89c00/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48785989488 starts from the last field above, now with an actual common log density $\lambda(q)$, $q=|U|^2$. It initially fits $-\tfrac12\log\det dU$ in orthonormal coordinates and restores the common area and mirror length by varying the log density coefficients. The recovered target vector agrees with the supplied physical one to $8.89\cdot10^{-16}$. During motion the area and length are computed from this density, while the total mean curvature target remains a free common scalar. The support is implicitly corrected at each clock.

For clarity, let $A,D$ be the discrete angular and shifted radial derivative matrices with $D=B-\beta A$, and let $a,d$ be the corresponding derivatives of one complete Ritz extension. Write $M,L$ for the diagonal weights and $K=A^TMA+D^TLD$. The coefficient change uses the entire homogeneous test space:
$$
 K\dot z=-A^T(\dot M a-Ld\dot\beta)-D^T(\dot L d-La\dot\beta).
$$
The total derivative of the shifted radial field is $D\dot z-\dot\beta a$. In the physical orthonormal frame form $C=e^{2\lambda}dU^TdU$, retaining the dependence of $\lambda$ on $U$. The eigenvalues used for the registered metric are those of $C^{-1}-\mathrm{Id}$. The derivative includes $-C^{-1}\dot C C^{-1}$. The two physical and density directions give relative cost derivative errors below $1.37\cdot10^{-6}$ and $6.61\cdot10^{-7}$ respectively at steps $10^{-7}$. The registered family here uses the newly computed Ritz maps, not the free angle and density fields in other runs.

| physical updates | main times | peak relative spectrum | three-clock repeat | main peak scale-free anisotropy | focal | nesting |
|---|---:|---:|---:|---:|---:|---:|
| input | 5 | .09433809 | .09428217 | .01105275 | .964622 | .952182 |
| 24 | 9 | .08063838 | .08064625 | .02022946 | 1.000267 | .957573 |
| 56 | 9 | .08111901 | .08111407 | .01744840 | 1.037720 | .972531 |

The main checks use two subdivisions, seven radial nodes per cell and 31 angular panels. The repeat uses three subdivisions, eight nodes and 37 panels. Scale-free anisotropy here is the half-gap divided by half-trace of $C^{-1}$. The last spectral peak occurs at time zero near $(.44517,.0012894)$, while the largest anisotropy is near the waist at $t=.625$. The final 33-time geometry check gives initial radius 1.483886, minimum sampled root singular value .80879 and nonlinear residual below $1.4\cdot10^{-13}$. The focal violation has increased. These sampled results do not certify invertibility to the pole or agreement of the physical metric on the whole disk.

Archive 16522679078 SHA-256 2f3ec35e447ced44c972a14ff434e72f09703e17a9614841f68f93d3ff1fe5f1. `harmonic-registered-0.npz` and `harmonic-registered-1.npz` SHA-256 fabd637810611ceed8289bececc331a4406135ecdb9031b1a11e61d4525a48f5 and 7b7788d83285163b607bc5645787714ad79c82be0470891c7d916ac2d54b6a1c.

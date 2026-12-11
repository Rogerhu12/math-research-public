# R2040. Varying the physical polar cap removes the measured curvature-flux excess at the balanced waist front

Keep the complete original R2016 incoming tensor at $x=27/16$, the whole R1808 metric and the balancing parameter. The explicit signed traction fields of R2032 detected an approximately four percent excess of the *original* cap through the central part of the motion at $c=3.014$. A change of physical polar boundary height and full elliptic-disk height in their existing Jacobi/Fourier representation now removes that measured excess at the sampled phases.

[Run 48876613396](https://github.com/Rogerhu12/math-research-public/actions/runs/48876613396) used cap radial/interior degrees 5 or 8 and angular frequencies through 7 or 10. The constant radial function in each angular mode permits its actual Dirichlet trace to change; the interior Jacobi functions vanish on the rim. The original cap was retained at nodes with no required correction. Where the selected signed capacity ratio exceeded .985, the two grids allowed 18 or 24 joint iterations. Each fit minimized the disk Monge–Ampère residual and retained witness violations above .975. Further directions were selected from the quadratic problem during the fit. The ratio was then independently recomputed on 49 radial quadrature nodes and 288 angles from the actual new cap rim Hessian and positive vertical normal, both with new directions and with each retained old one.

| Phase | Original selected ratio | New selected ratio, degree 8 | Largest retained ratio | Independent disk equation maximum |
|---:|---:|---:|---:|---:|
| .35485766 | 1.019736 | .972589 | .974632 | .000258 |
| .40245484 | 1.039091 | .973139 | .974712 | .000441 |
| .45099143 | 1.040467 | .971917 | .974705 | .000727 |
| .50000000 | 1.039104 | .974838 | .974506 | .000592 |
| .54900857 | 1.040618 | .975392 | .974599 | .000598 |
| .59754516 | 1.039372 | .974276 | .974891 | .000398 |
| .64514234 | 1.020085 | .972036 | .974940 | .000265 |

At half time the smaller degree-5 fit gave an independently measured signed ratio .975026 and a disk equation residual .003504. The finer half-time fit kept the sampled graph quantity $1-|dZ|_g^2$ above .15458, $-(\nabla^2Z)_{rr}$ above .43636 and the sampled Hessian determinant above .19060. All seven finer changed sections kept these disk inequalities positive in their independent tests. The fitted cap normal curvatures truly change with the height, so this repairs the identified boundary test without changing the prescribed inner Cauchy solution.

These are 17 and 33 phase grids. The test fields span a particular finite family and the choices based on the quadratic surrogate need not maximize all signed capacities. The disk equation residual is too large to conclude exact cap isometry from the fit. The new polar height trace must now be frozen while correcting the disk interior, re-evaluating its actual physical Gram and using its recomputed material tractions on the same outer shoulder. The real mixed-annulus matching problem and the global tube still have to be solved.

Use .github/workflows/larger-6b811939-osc-frozen-metric.yml at 6794185859305c3ae8f55148d3a34349fe2d780e. The four time-section ZIP SHA256 values are d73f6288fa2f0ca7a9acaab1d2121a2cddc51eece7327c5f3b0806bb6f61857f, 3ab3d48eaf91fc3c09931956c96b4b9fcddb088085a1280380bcb683faddac1c, 015dc693b18dc7e4bea84b053e5275c6590dcc4663f5917ef73b925507488120 and f82c3631b898c734b7c233088f266e8bde409f04aaab4ff18af001d91846a0de.

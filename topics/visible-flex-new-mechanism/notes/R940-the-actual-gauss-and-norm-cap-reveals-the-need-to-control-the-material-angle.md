# The attained Gauss and norm solve on the actual horizontal cap

**Numerical evidence.** This calculation continues the actual fields of [the implicit area and total-mean-curvature branch](R940-two-global-physical-integrals-are-matched-by-an-actual-implicit-support-correction.md). The exact characterization by [Gauss curvature and the potential norm](../results/R940-the-common-cap-metric-follows-from-the-area-potential-norm-and-gaussian-curvature.md) is used as a different local equation system on the same physical family.

The [script](../scripts/r940_solve_gauss_and_norm_on_the_actual_nonlinear_horizontal_sphere.py) and [parameters](../computations/20261211-two-scalar-metric-equations-on-the-actual-horizontal-implicit-sphere.json) are recorded by run 48731222672. Its actual output preserves all physical support coefficients, three scalar time controls, the distributed global correction, and one common profile.

## Local derivative audit

For a fixed normalized random coefficient direction at the initial actual state, central-difference step $10^{-7}$ gives relative discrepancy $6.26\cdot10^{-10}$ in the Gauss block and $2.66\cdot10^{-9}$ in the norm block. At step $10^{-8}$ the full residual derivative discrepancy is $1.70\cdot10^{-9}$. The larger-step full discrepancy decreases through the known focal-penalty transition. This is a numerical directional test.

## Actual attained values

The final independently sampled nine-time physical family has maximum scaled Gauss residual
$$
 R^2\left|K+\tfrac12W''(\Phi)\right|=0.14469994289332722
$$
and maximum old norm residual $|\,|\nabla\Phi|^2-W\,|/C^2=0.04241437023637686$.

The independently evaluated Hessian residual reaches 135.1822099791589. Thus the smallness of the two scalar residuals in these sampled norms has not controlled the derivatives needed to identify the metric. The exact characterization remains valid. These attained residuals provide no uniform relative Gram certificate.

The maximum sampled focal quantity is 0.9977083710907534 and the ordered-normal quantity is 0.9950407530683616. The initial sampled enclosing radius is 1.5014520434874314, which exceeds the chosen initial-radius target. The newly computed family therefore has no new certificate of the required diameter-to-reach ratio or material amplitude.

The shared finite-quadrature targets are
$$
 A=1.8049546477668104,\qquad S=2.7823136396184327.
$$
The minimum sampled derivative singular value for the two physical integral corrections is 0.4120128455424842. Independent higher-order integral evaluation agrees to floating-point precision at these times. The continuous-time integral roots remain to be enclosed.

## Saved actual fields

Run 48731222672 produced artifact 16493794879. Its archive SHA-256 is

`1139d38a3159bc5fa94a232fc15b5da8824ef971da8aefe565d113f37c48e9cd`.

The final file `support-gauss-1.npz` has SHA-256

`88e38c22e3a47654337a2f7520b2646bb7c0822113668be762f25b423d53770b`.

The preceding accepted file `support-gauss-0.npz` has SHA-256

`5be362ffa09242d8da61b5b45a0a8305c49cbdd10fc711386a5a4756a3d6f944`.

## Consequence for the actual continuation

The next local system uses the relative potential norm and the curl of the material-angle one-form. The [integrated-curl estimate](../results/R940-an-integrated-angular-curl-and-the-potential-norm-control-the-complete-registered-metric-without-differentiating-the-norm-error.md) prices the complete reconstructed Gram tensor from their finite errors, including boundary and polar corrections. It does not require differentiating a merely small norm residual.

The continuation reads the last saved actual fields above. Its initial-diameter penalty uses only time zero. All-time focal and normal-ordering constraints are retained. The full reconstructed material chart and its metric must still be computed and verified.

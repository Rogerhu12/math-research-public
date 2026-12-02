# Full metric and Gauss audit of the actual finite resonant input

The literal 256-span field is bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411 at q=9/20000, now with its own complete [R9008 tube](../results/R9008-finite-resonant-torus-own-normal-tube.md). These are finite numerical observations, not interval certificates of the metric.

The producer `Astra-visible-flex-fdae9923-20261202/resonant-torus/reference_audit.py` has SHA-256 `953f6ef130c2e515ba1515e2d6b49a06c7ce4060df9161de61a33f0c9dc9551d`. It computes all second physical jets, the mixed third jet X_yyu, full principal curvatures, and the five radial metric moments with one common full-angle rule. Circumferential arclength uses both U_u and U_y. The mean E after this registration and its radial derivative include the moving angular-density factor U_u and the full derivative of U_y/U_u. Thus the mixed metric component and all terms in the intrinsic Gaussian curvature remain present.

On 401 staggered meridian nodes plus the central circle, with 384 full-angle nodes, the raw/registered pairs were:

| Observation | Raw material chart | Exact-form arclength chart, numerically integrated |
|---|---:|---:|
| Maximum relative Gram | .016128561192961917 | .011690833517149501 |
| Maximum physical minus target Gauss | 1.6560155597570225 | 1.6580910823269117 |
| Sampled maximum absolute principal curvature | 6.674992718696892 | 6.674992718696892 |
| Minimum sampled area element before registration | .10853303250242029 | .10853303250242029 |
| Positive target-Gauss rings | 181 | 181 |
| Those with opposite signs of the meridional second form at sampled angles | 0 | 0 |

The raw Gram peak was y=.9510473815461347,u=1.7835083293817053; after registration it was y=.8064089775561097,u=0. The Gauss discrepancy in both was at y=.886209476309227,u=0. The registered target meridian E ranged from .4225037796365026 to 2.582180443785376, and G from .02705700088920129 to .293195412861321.

Absence of these sampled sign conflicts is not an exact branch certificate or a proof that the chosen target has an exact immersion. The large Gauss discrepancy remains a real nonlinear obligation. The two columns have different material-reference metrics and do not form a fixed-g convergence sequence. A subsequent solve must retain a complete chosen metric or explicitly remain in constrained discovery; suppressing its mean meridian metric would not be accepted as progress.

From the topic directory run, with one BLAS thread:

```sh
python Astra-visible-flex-fdae9923-20261202/resonant-torus/reference_audit.py --source Astra-visible-flex-fdae9923-20261202/resonant-torus --ny 401 --nu 384
```

# Seven full-surface steps with a freely varying initial metric

The two closed material registrations and the intermediate time slices were varied together. At each trial the target on that trial was its actual initial first fundamental form. This explores a new family, with the four small marked patches omitted and a world-coordinate correction active on all six charts, including both exterior wings. The original fixed metric b11c and the bounded R464 theorem keep their separate definitions. No new fixed metric has been selected.

The initial physical field uses the signed Cauchy wings down to v=16/25. Its numerical inputs are N=64, retained derivative modes 21, position degree 27, 32 Hermite radial panels, seven RK4 substeps and horizontal bearing coefficient .015. The signed-arclength return window has width .56 and radial exponent 3.5. The common upper-rim acceleration uses the signed 800/391 connection adjustment. The native axial parameters actually computed were beta=-.38830296935414105 and bar=7.385802011469546. The evaluator approximates meridian arclength by Simpson quadrature and uses the physical speed for its derivatives. No directed quadrature or complete time-space bound is claimed here.

The 405 real coefficients are the tensor product of five periodic meridian trigonometric slots, nine angular slots, three independent time slots, and three world coordinate directions. At a fixed material point the generalized eigenproblem is I_t v=(1+lambda) I_0 v, with v normalized in I_0. Its exact first variation is v^T[dI_t−(1+lambda)dI_0]v. The separate fixture checked both signs on 128 positive pairs, with maximum relative central-difference discrepancy 5.792e-10. The line search also recomputed both physical principal curvatures, minimum area, initial positions and the four-point all-O(3) material witness. The latter equals the absolute difference of the norms of the signed alternating four-point means at the two endpoints.

| Observation | Initial paired spectral peak | Seventh accepted field | Initial maximum absolute curvature | Seventh maximum absolute curvature |
|---|---:|---:|---:|---:|
| First fit, 4 phases | 0.9298359791078954 | 0.6722301905107575 | 5.12018524690175 | 4.928523410849966 |
| Second fit, 5 phases | 0.9286915422755695 | 0.6993838394808904 | 5.07389080698998 | 4.944410970165096 |
| Independent grid, 7 phases | 0.9324439388321477 | 0.7031077090234676 | 5.114955884906435 | 4.935088794590954 |

The independent peak after each accepted step was 0.932771270, 0.907430239, 0.885029800, 0.756335173, 0.732955473, 0.710967993, 0.703107709. This observer rose on the first step before dropping on later steps. Its final peak occurred on chart 3 at x=.9453076923076923, u=3.6298569569767487, t=1. The final sampled initial support radius was 1.8811044055606991, minimum full area scale .07512556312822097, and the four-point material witness .1891410424109166. The curvature remains too large for the thickness objective, and this calculation supplies neither a normal tube nor a continuous metric bound or endpoint-image noncongruence proof.

The 405 final little-endian float64 coefficients have SHA256 `ddb044974b727042f4df57ed873a1e4fa164944d84de846820633022db193950`. The full definitions and accepted fields can be regenerated using the three executed sources `3f95_strong_waist_paired_base_samples.cjs` at b86b445df102aeb266d1c34458dd95fb236d4c22, `3f95_strong_waist_paired_rayleigh_fixture.cjs` at 0c76b3b37f639242df852b3bb0317300817c6fd3 and `3f95_strong_waist_paired_wing_live.cjs` at eccacde171a24028ea579e4a45b12a3b36a7539b. The two Cauchy dependencies are the registered source tree 0e0fe23654c6a1755e5e0252c60276378455f0cd. The three grids and offsets are literal in the last source. From the topic directory:

```sh
node -e "const d=require('./scripts/3f95_strong_waist_paired_wing_live.cjs').run({steps:8});console.log(require('node:crypto').createHash('sha256').update(Buffer.from(d.coefficients.buffer)).digest('hex'),d.history.map(x=>x.independent))"
```

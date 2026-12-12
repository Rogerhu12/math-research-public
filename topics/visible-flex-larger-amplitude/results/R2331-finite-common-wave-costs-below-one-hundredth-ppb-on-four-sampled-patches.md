# R2331. Actual finite common-wave increments below one hundredth ppb on four sampled physical patches

**Numerical result.** For the four concrete R2315 waves, a finer finite wavelength makes the actual incremental Gram follow the shared-wave target to within $.01$ ppb on each separate material/time grid in the table. The quantity is the error in the *added metric*, with its true sign on both the moving and initial real-space positions. The remaining total sphere error is a separate quantity.

| R2315 support | Reference energy (ppb) | $h$ | All-phase added-metric error (ppb) | All-phase $|\kappa|$ upper estimate | Total relative peak upper estimate (ppb) |
|---|---:|---:|---:|---:|---:|
| Near-mirror shoulder | 0.1 | 0.000046875 | 0.005863659 | 2.3088935 | 2.2235696 |
| Shoulder near $(1.3563,.5139)$ | 1 | 0.0000234375 | 0.003439980 | 2.7739704 | 2.6393569 |
| Interior saddle | 1 | 0.000046875 | 0.003215785 | 2.8967914 | 1.2640014 |
| Positive-curvature shoulder | 0.1 | 0.0001875 | 0.001682227 | 2.9891774 | 0.2308835 |

**Phase proof and physical readout.** Retain the exact R2315 numerical coefficient construction on its $39\times37$ grid. At the nine physical times evaluate each physical position's two-jet on a $59\times53$ independent grid. In a frozen reference frame the differentiated single-wave position is a trigonometric polynomial of degree two in the fast phase, including the slow-derivative compensator. The actual Gram and the unnormalized second form $N\cdot D^2Y$, $N=Y_1\times Y_2$, have degrees at most four and six. Thus 17 angular samples recover both polynomials in exact arithmetic. Evaluate their Fourier reconstructions on 96 phases. For a symmetric real matrix polynomial of degree $d$, every unit Rayleigh contraction has continuous maximum absolute value bounded by the sampled spectral maximum times $\sec(d\pi/96)$. Apply this to the Gram increment and to the difference of the unnormalized second form from its old value.

More explicitly, in the old initial orthonormal frame bound $\|G(Y_0)-I\|\le e_0$ and $\|G(Y_t)-I\|\le e_t$ in all phases. Divide the Gram-error bound by $1-e_0$ for the new actual initial metric. Since $|N|\ge1-e_t$, dividing the unnormalized second-form bound by $(1-e_t)^2$ bounds both actual absolute principal curvatures. The table reports floating-point evaluations of these phase-envelope formulas. Spatial and temporal interpolation outside the specified nodes, global reach, and a total error of $.01$ ppb are not certified by this calculation.

The run scans reference energies $.01,.1,1,30$ ppb and seven scales $.0015/2^j$, $0\le j\le6$. Raising energy can invalidate the local curvature budget even where the metric remainder is small. For example, the positive shoulder has no tested scale at $30$ ppb with a phase-uniform curvature estimate below $3.023$. All tabulated successful choices are finite physical maps with a nonzero energy.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/0624928bd54cb3dc66fae010d5b9d548b62f20d5/.github/workflows/larger-6b811939-phase-uniform-finite-curvature-and-gram-cost.yml) · [Run 48920977542](https://github.com/Rogerhu12/math-research-public/actions/runs/48920977542). SHA-256 of uncompressed JSONs in row order:

```
2153e8c4bca3b793a7b0d30f807fbf5f7f44afd7c4bf48f9586232259eac0c07
619d03553994fe9875de6ed9939724214d2e0c560c9eecca8a54397045649e1b
ba9abc177aeacabc7d57d995d8a0324e8d13cf55a7e250f9f8dadc0ea540052e
64ae4df7929216c26010792c8be7a62452cbb4fcfb90cf04237d0f5a844657b7
```

# R2138. Curvature control in the joint initial and moving positions

**Exact derivative, numerical designs.** [R2134](R2134-joint-physical-refitting-with-a-single-initial-position-at-every-node.md) reached .01877 ppm at its 17 time nodes but had an independent sampled peak absolute principal curvature of 3.727. The first continuation below reaches .009081 ppm with the sampled curvature below 3.011. This is a simultaneous nodal improvement with a newly designed initial sphere. Other times and whole-tube injectivity remain to be checked. No pair of designs in the table is a refinement at a common fixed metric.

## A curvature row compatible with the elimination

For a current immersion $F$, let $v$ be a unit material principal direction in its actual first fundamental form $g$, with signed curvature $\kappa$ and unit normal $N$. Use the same coordinate derivatives or the same fixed polar frame derivatives as R2122. Decompose the second derivative $W=D^2F(v,v)$ as
$$
 W=b^i F_i+\kappa N.
$$
For a perturbation $V$, at a simple eigenvalue the first variation of the curvature is
$$
 D\kappa[V]=N\cdot\big(D^2V(v,v)-b^i V_i\big)-2\kappa\,DF(v)\cdot DV(v).
$$
Indeed differentiating $N\cdot F_i=0$ and $N\cdot N=1$ gives $N'\cdot W=-b^i N\cdot V_i$. Differentiate $\mathrm{II}(v,v)=\kappa g(v,v)$ and use $\mathrm{II}(v,v')=\kappa g(v,v')$ so that all $v'$ terms cancel. The result is unchanged if the fixed second derivative subtracts a reference connection, because its change of the tangential coefficients cancels its direct contribution. At a tie the program chooses one active direction to build its model and compares the actual maximum again at the proposed position.

Add a pointwise residual $p(\max|\kappa|-c)_+$, whose active derivative is $p\,\operatorname{sign}(\kappa)D\kappa$. Give the initial block weight $n=16$ in the sum of squares and each other block weight one. These rows belong to individual positions only. Thus they add their own normal matrices and gradients to the diagonal blocks in R2134, leaving the cross blocks unchanged. Use the resulting restricted Schur solve and then the same quadratic Gram correction with zero auxiliary curvature right-hand side. The trial test evaluates both the actual Gram differences and the actual positive parts. This is a penalty, without a hard pointwise guarantee.

## Three physical designs

Take the section 2 output of R2134, including its eleven accepted changes. Keep its $(25,23,13)$ initial and $(46,45,25)$ later spaces, waist marks, 17 cosine times, and training and independent grids. Multiply **only the previous fitted corrections to R2118**, for all positions including the initial map, by the starting factor shown. Neither the original macroscopic motion nor the time interval is reduced. Each case carries the earlier eleven updates forward in its saved count.

| Section | Starting factor | c | p | Starting damping | New updates | Total saved |
|---:|---:|---:|---:|---:|---:|---:|
|0|1|3.008|$2\cdot10^{-6}$|$4\cdot10^{-11}$|16|27|
|1|.15|3.012|$10^{-5}$|$10^{-10}$|17|28|
|2|.035|3.014|$7\cdot10^{-5}$|$8\cdot10^{-10}$|15|26|

The three independent grids are identical. Compare each position to its own case's actual first position on $(213,137,157)$ nodes. The following readings have the conventions of R2134.

| Section | n | Peak ppm | Peak time | Initial curvature | Peak curvature | Initial diameter | Final diameter | Mark | Second derivative change |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 0.00908025 | 0.009607 | 3.009113 | 3.010088 | 3.305160 | 3.573146 | 0.6650000 | 1.580032 |
| 1 | 16 | 0.00968360 | 0.009607 | 3.012713 | 3.012954 | 3.305159 | 3.573157 | 0.6650000 | 1.526468 |
| 2 | 16 | 0.02223921 | 0.009607 | 3.014088 | 3.015369 | 3.305160 | 3.573338 | 0.6650000 | 0.504133 |

In particular the peak in the first case is at the very first positive node, near shoulder coordinate $1.38724$ and angle $.51353$. Its change in a second derivative reaches 1.58 on the independent grid. One cannot use the small-perturbation tube bound merely because the two sampled principal curvatures have stayed within budget. Use section 0 as a single fixed reference in the next all-time test.

## Reproduction

[protected.py](../scripts/r2138/protected.py) prints the complete program. Run with the R2134 environment and SECTION 0, 1, 2. Read ZIP 16555844271 of R2134 with SHA-256 0b692aeedb65e723c3417b5e77b058156040f3ea1a96dfb5108ded1881592955, coupled-state.npz SHA-256 9cddf4da0fd5b1947ddf8b49afe0539167362e3d983314f7f7827b24fe64ed14. Run 48861312636 at a9bd7b35055fe728eb426be3d64750882e95bb4a produced the uncommitted ZIPs below, listed by section, artifact and SHA-256.

```
Curved 0 16564940522 ab395f43f0c05a1210978cef80a6fe489c8d6cc6222e0410332debf0d23b5023
Curved 1 16565005848 b13fe5fe3249f08e6160dc3e1b1fb823c26a42fdc52fd760ec9f8abb0d0dcc40
Curved 2 16564150991 cf674435f359288cd8f7cdab199b0a155a7dc50d1cbccc5e2afe4702cd755983
```

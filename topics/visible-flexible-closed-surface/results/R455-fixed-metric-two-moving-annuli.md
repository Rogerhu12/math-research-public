# R455. Strict fixed-metric refinement on two moving annuli

On each entire annulus $0\le v\le41/50$, $u\in\mathbb R/2\pi\mathbb Z$, $0\le h\le\pi/3$, the 256-mode field has relative metric error **less than 0.712654 ppm**. The 48-mode field on the same material domain and time interval has a certified point exceeding **128.93819 ppm**. The relative error uses both eigenvalues of the full symmetric Gram residual, including its off-diagonal entry. Both statements apply to the upper field and its rigidly reflected lower copy.

## Positions and fixed target

The target is the restriction of the complete R447 metric `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. Put $y=-v\sqrt{2-v^2}$, $r=1+3y/4+y^6/5$. The target coefficients are $E=r'^2+25f'^2/16, F=0, G=r^2$, where $f'=2v-9/200$ beyond $v=9/200$, and on the first segment $f'=(9/100)[(5/2)z^4-3z^5+z^6]$, $z=200v/9$. All radial meshes contain the breakpoint exactly.

For each archived field use its binary64 coefficient components as exact dyadics. At each rational meridian knot the three arrays give the Cartesian position, first and second meridian derivative. Reconstruct each radial piece by quintic Hermite interpolation. Angular dependence is the real Hermitian Fourier sum in $u-h$, temporal dependence is the Chebyshev sum in $1-6h/\pi$. Rotate the resulting position by $R_z(h)$. Spatial derivatives come from this single position. The source of both proposals integrates the same R449 moving Cauchy data for the same target before truncating. Their traces at $v=0$ are themselves finite approximations. The independent construction below gives the exact clamp.

| Field | archive SHA-256 | radial cells | angular cutoff | time degree |
|---|---|---:|---:|---:|
| Coarse | `0096d2e0dc77b9614cacc729443283df260f82f4a9d3cee645a7b9c21c8dbe60` | 164 | 48 | 4 |
| Fine | `e1ea44eb0ae0518210787f076a1e133e01600b247ddb5773f80ef2ceea5b15aa` | 328 | 256 | 12 |

## Whole-domain bounds

On an individual radial cell take directed positive lower endpoints $e_0,g_0$ for the two target entries. Test the Gram residual in the constant diagonal frame with squared lengths $e_0,g_0$. This supplies an upper bound in the actual target. At a witness the corresponding reverse comparison divides the constant-frame lower bound by $\max(E_{hi}/e_0,G_{hi}/g_0)$.

The position and meridian derivative have radial Bernstein degrees five and four. The full squared Gram has angular degree at most twice the field cutoff and temporal degree at most twice its time degree. Handle $r'^2,r^2$ by degree-eight Taylor approximation on each cell. On the complex disk of radius $1/5$ about its midpoint, $|r|<11, |r'|<128$. For radial mesh spacing $1/q$ each remainder is bounded by $16384(5/(2q))^9/(1-5/(2q))$. The $f'^2$ contribution is kept through its full polynomial degree twelve. For each signed Rayleigh quotient, the angular form of the Bernstein second-derivative inequality on the three separate grids bounds the continuous supremum by the sampled supremum times the product of three inverse factors $1/(1-(d\Delta)^2/2)$, with the nearest-node angular half spacing $\Delta$. Apply the Taylor remainder before and after norming. The fine-field product is less than 4.628950.

The implementation synthesizes an explicitly Hermitian radix-two transform and encloses its twiddles, temporal cosines and radial Bernstein weights with 60-digit interval arithmetic. Each selected binary64 scalar is tested against its enclosing interval. Absolute sums of actual derivative coefficients, including the nontrivial cancellation terms in the radial Hermite difference, bound every Cartesian column. The implemented dot-product and basis-evaluation allowance is $2\cdot10^{-11}(V^2/e_0+U^2/g_0+2/\min(e_0,g_0))$, with $V,U$ the per-cell absolute component majorants. These allowances and the analytic remainder are included in all quoted bounds.


For the two actual archives the largest orders are 13 temporal summands, six radial controls, 11 FFT butterflies along any path, and 3,341 terms in a positive component majorant. Let $\epsilon=2^{-53}$, and $\gamma_j=j\epsilon/(1-j\epsilon)$. The complex input components are exact dyadics. The middle derivative control is $5q(P_1-P_0)-2(V_0+V_1)+(A_1-A_0)/(4q)$. Round the difference before multiplying by the integer $5q$ in the error bound, so its absolute error is proportional to $|P_1-P_0|$. The other controls use at most eight rounded scalar operations along any term. Counting 20 units of roundoff against the sums of the absolute control operands in either column covers the reciprocals, products, sums and the angular multiplier. Each computed majorant is at least its exact operand sum times $1-\gamma_{3400}$. The maximum with one in each majorant also covers subnormal contributions.

In the temporal dot sum, $\gamma_{28}$ covers 13 multiply-add pairs; each cosine enclosure adds less than $2\epsilon$ times the absolute coefficient sum. In the radial dot sum, $\gamma_{14}$ covers six pairs. Six separately rounded weights can add less than $12\epsilon$ times the largest coefficient majorant. The exact Bernstein weights are nonnegative and sum to one. In a butterfly, each real component of a complex product uses two multiplications and one addition. Its Euclidean absolute error is bounded by $\sqrt{2}\gamma_2$ times the input moduli; the independently enclosed twiddle contributes less than $3\epsilon$, followed by a complex addition. Measured against the sum of incoming absolute terms, 16 units per stage covers all three operations. Multiplying the 11 stage factors, the radial and temporal factors and the control error gives less than $300\epsilon$ times the true operand majorant. Even a conservative allowance of $10^{-12}$ per Cartesian component, times the reported majorant, therefore covers the transforms. For the three-term dot products the column perturbations cost at most $(6\cdot10^{-12}+3\cdot10^{-24})V^2$ or the analogous $VU,U^2$, plus $\gamma_6$ for the dot itself. Division by the strictly positive cell scalings, the final two-by-two trace and discriminant, and the interval-checked target conversions fit inside the remaining margin in the displayed $2\cdot10^{-11}$ allowance. For the mixed entry the absolute-error matrix is bounded entrywise by a positive rank-one matrix with diagonal $V^2/e_0,U^2/g_0$, whose operator norm equals its trace.

| Actual run | Grid parameters (radial, angular, temporal) | Largest upper | Certified point lower |
|---|---|---:|---:|
| Coarse cell 163 of 164 | 30, 512, 25 | — | 0.00012893819085410278 |
| Fine cells 0 through 211 | 24, 2048, 36 | 0.0000002912081371963026 | 0.000000045923449059279516 |
| Fine cells 212 through 327 | 24, 2048, 36 | 0.0000007126533402310449 | 0.00000012954665596412038 |

The two fine runs partition all 328 closed radial cells, with both endpoints evaluated. Their radial coverage lengths are $212/400$ and $116/400$. Each covers the full angular circle and closed time interval. The coarse witness is at radial end $164/200$, body angle $2\pi\,356/512$, time zero. The fine entire bound is below one part per million and below the coarse point by a factor exceeding 180. Independent finite observations on 575 radial rows, 1024 angles and 15 times found a maximum of 0.126864 ppm with $|\kappa_i|\le2.577801$ on those samples.

## Same-data reproduction

The finite-field producer's SHA-256 is `74670057d2f3c5461df32514a6170b07733357abffaafefb5af4bf58bcf62cca`. The directed consumer is `dd156ba7846b61a1c0ccdb930966d01bd980238b3ce5b872453753a63e15e158`. In the topic scripts directory, run with one OpenBLAS and one OpenMP thread.

```sh
python 3f95_strong_waist_finite_inner_wing.py coarse.npz --build --divisor 200 --last 164 --modes 48 --angles 192 --time-degree 4 --observe 9 384 4
python 3f95_strong_waist_finite_inner_wing.py fine.npz --build --divisor 400 --last 328 --modes 256 --angles 1024 --time-degree 12 --observe 15 1024 4
python 3f95_strong_waist_finite_wing_gram.py coarse.npz --start 163 --end 164 --grid 30 512 25
python 3f95_strong_waist_finite_wing_gram.py fine.npz --start 0 --end 212 --grid 24 2048 36
python 3f95_strong_waist_finite_wing_gram.py fine.npz --start 212 --end 328 --grid 24 2048 36
```

The separate exact-rim position `5cad3519d95342989e97ef1ea61fdff266d06787c0fadd5f8c203fb28fb76871` uses the fine world field and the moving-frame field `4467940e8f9f84d1b0fbccc91d59c5cfeb0e3a76cf2273e28432d54f675c3006`. At the original rim its world-frame correction and first two radial traces vanish exactly in the analytic Frenet coordinates. The virtual ruling radius agrees with the original material radius through second order. Multiply the departure between the frames by the quintic cutoff $1-10s^3+15s^4-6s^5$ on $0\le s=v/.0025\le1$. This physical field consequently shares the exact R449 two-jet at the rim and equals the certified fine field everywhere from $v=.0025$ to $v=.82$. An independent 27-row, 225-angle, nine-time comparison through $v=.02$ found 0.001575 ppm and a maximum rim six-jet discrepancy $8.56\cdot10^{-14}$. A continuous metric estimate of the first .0025 of this exact-clamp field remains open. The closed six-chart return, its normal tube and material visibility require their own bounds. These two certified approximation levels do not establish convergence to an exact closed immersion.

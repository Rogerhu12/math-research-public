# The wide annulus fits its diameter budget but bending the high sections inwards breaks both normal balls

Run [47386476448](https://github.com/Rogerhu12/math-research-public/actions/runs/47386476448), job [145228030519](https://github.com/Rogerhu12/math-research-public/actions/runs/47386476448/job/145228030519), took the complete physical and material fields of [47383325692](https://github.com/Rogerhu12/math-research-public/actions/runs/47383325692). Its new horizontal-radius formula bounds the whole free annulus by a ball of radius 1.518. Its independent physical diameter witness fell from 3.10467628 to 3.00882276. The curvature at the new inward bend rose to 5.99655 on the finer layout. Both ordered contact tests fail.

## Hard geometry and the physical bound

The receiving nonround polar disk, both hard strips, the two returned material coordinates and the 71-station radial metric are held fixed. The incoming replay matched the six saved spatial fields exactly at the replay sites. The material replay matched all six to $3.34\,10^{-15}$.

The measured lower hard rim is defined by its original finite Fourier series. Arb bounded its norm by 1.425482, its absolute height by 0.314947 and its horizontal radius below by 0.534120. The analytic comparison with the round cap put the entire nonround receiving disk inside radius 1.457965 and its rim outside horizontal radius 0.558478. The comparison error was below 0.007965. These calculations refer to the finite Cauchy representation on the incoming side and to the analytic disk on the receiving side. The continuum error between the retained finite shoulder and the exact original solution is separate.

For each new ball use $c=\sqrt{B^2-Z^2}$ at the physical height of the original position. A compact $C^2$ regularization of the positive part gives a positive seed $r_0<c$. The working horizontal radius is $r_0+r_0(1-r_0/c)b$. The scalar $b$ is a spline in height fraction and a Bernstein polynomial in $(1-\cos(2\phi))/2$. Its basis is nonnegative with sum at most one. All five proposed pairs of bounding balls certified a positive seed and the exact identity of the regularization on open neighborhoods of both entire rims. The selected seed had $r_0>0.220874$ and hard upper margin greater than 0.039035. For $|b|<1$ the changed radius is above $r_0^2/c$ and below $c$. Its largest final absolute coefficient was 0.148726. The full-circle result bounds the analytic height graph defined by the selected inputs. Extending the same ball bound to other original hard pieces uses their own controls.

| New ball radius | Seed radius limit | Interior width increment | Seed curvature peak | Seed metric error | Inward penetration at design radius |
|---:|---:|---:|---:|---:|---:|
| 1.518 | 1.504 | 0.095 | 6.27005 | 0.39049 | 0.034704 |
| 1.522 | 1.502 | 0.195 | 6.18499 | 0.39010 | 0.036185 |
| 1.5135 | 1.496 | 0.29 | 6.65706 | 0.42918 | 0.041765 |
| 1.525 | 1.495 | 0.405 | 7.37314 | 0.45851 | 0.048899 |
| 1.515 | 1.482 | 0.5 | 8.96704 | 0.50026 | 0.056694 |

Six new programs with 90 shape controls each were solved. Every program used 521 curvature rows, 210 ordered contact rows, 7,280 metric rows, one upper-chain spread row and 3,456 trust rows. All 24 trial amplitudes were measured on both work and check layouts. The full fraction of each rescaled direction was accepted. On the check layout the largest curvature fell from 6.35855 to 5.97957 and the spread of feasible upper-chain lengths fell from 0.027 approximately to 0.020368. The earlier five jointly moving label and shape programs and their 20 line trials were not rerun.

## Independent reads

| Whole field | First | Finer |
|---|---:|---:|
| Largest physical curvature | 6.000767 | 5.996546 |
| Largest physical position norm | 1.504419 | 1.504411 |
| Minimum physical area factor | 0.839526 | 0.839568 |
| Relative metric spectral error | 0.398949 | 0.397574 |
| Relative metric RMS | 0.071580 | 0.071968 |
| Lower normal rays reaching the upper rim before a detected focus | 66/68 | 100/104 |

The finer curvature peak occurs at height fraction 0.30 and physical azimuth 2.957442. The largest recorded discrepancy in the six Cartesian fields on either hard rim was $2.07\,10^{-13}$. The first focus on the finer grid occurred at arclength 1.333590. Incoming geodesics that reached the far rim had lengths between 1.369197 and 1.398330. The finer interpolated field used in ray integration differed from the directly evaluated six fields by at most 0.000340 at its separate comparison sites.

The farthest measured pair in the 119,876-point reflected cloud includes $(-1.17285880,0.17813564,0.92516136)$ and its antipode. Their distance requires reach at least 0.3008822763. At this radius the inward penetration was 0.02869080 and the outward penetration was 0.00098147. At the sufficient design radius 0.3036 they were 0.02962070 and 0.00105171. The inward test still failed by 0.02504862 at radius 0.29.

The free-end distance test uses the entire lower rim. It compares a conditional lower bound through successive horizontal slabs at one upper point with a feasible full-sphere upper chord chain at another. The assumption of the requested reach supplies the tube radius for the triangle cover and each short upper chord. The two row counts, mesh sizes and actual active chains belong to this new physical surface.

| Mesh | Slabs | Maximum triangle edge | Triangle gap | Greatest lower bound | Least upper bound | Ratio |
|---|---:|---:|---:|---:|---:|---:|
| 103 × 328 | 10 | 0.0334898 | 0.00062191 | 1.3366777 | 1.3822376 | 0.9670390 |
| 149 × 572 | 18 | 0.0218416 | 0.00026437 | 1.3449826 | 1.3822568 | 0.9730338 |

The fine lower witness ended at registered angular index 0 and the upper chain at index 461 of 572. These finite floating-point passes give no separating distance ratio. The archive contains both raw meshes and the complete lower and upper chains. An all-point metric or reach claim would also require error control for the input positions, the numerical slab intersections and their cost arithmetic.

## Receipt

Source blobs are `c1ec0f6af830619ed9dcdd719f6668c709f95591`, `ff58e8d0601c39cf1e3853ab9c147a0ac477a6b5`, `5390fa973c713265d5138abc0e2c4fe630c2c857` and `376d9d427e1d2ef699d20a4a23ee81b2bf2ad8c0`. Configuration `3f75da4e231392954fecc28446850466562deee5` and workflow `549bbb02ca002b3c06deb75f5e673e38667d2398` triggered commit `171a6e8a4cf76f5ffd1e2add4f853e6907c9cb01`. The wrapper measured **187.362400575 seconds**. The driver's final physical-grid loop reused the timer variable as a block index, which invalidates the internal elapsed field.

Artifact `15867108126` has 8,982,792 bytes and SHA-256 `6b14a56e78714c85f48e80bd54056b33f59da910357d590387879418261f21bf`. The 93,964-byte summary has SHA-256 `4852e6d6a110cb3211ee37774db135903ec3e63e96b2b87d260135d38690a418`. The 2938-byte final controls have SHA-256 `ce5844f5b30baf52ecac4670bb154b1f16d9353f21e6bc563fb1a806fe8c385b`. The finer physical field, material field and distance mesh have SHA-256 `a2ba94862f8a914c972583be38163b9a228bdf90aaae87d34b1f8be174e58821`, `b5e42da7e80ca3705f143c075697c05910ccef760ab2e1d96cf527e1d8f50dc1` and `ae4d158b641661d04e1735aa3118c3adb9bd02a20fcb86fd4422428882413459` respectively.

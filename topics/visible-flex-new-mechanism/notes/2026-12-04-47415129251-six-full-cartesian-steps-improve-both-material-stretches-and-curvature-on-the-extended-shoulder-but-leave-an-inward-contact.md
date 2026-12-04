# Six Cartesian steps on the extended-shoulder annulus improve the metric and bending while an inward contact persists

The [selected complete polar annulus](2026-12-04-47414214239-both-native-negative-shoulders-reach-half-arclength-and-five-complete-cartesian-annuli-retain-a-free-bending-and-contact-defect.md) is represented by its frozen Cartesian field and the same fixed radial function $P$. Its entire true negative shoulder through physical station $.50$ and the two-jet at its true cap rim were retained. The free part was varied by adding independent original-material Cartesian fields. Its interior mirror meridians were free to move in their respective planes. On the final two independent grids the maximum relative Gram error fell to $.550223$ and $.557713$, and the maximum absolute principal curvature to $6.15312$ and $6.19622$. The inward radius-$.36$ normal ball still penetrates the sampled surface by more than $.167$.

## Six accepted physical updates

All controls are functions of the original material radius and angle. Each spatial coordinate uses quintic radial B-splines whose first and last three controls vanish. The horizontal components use the six odd angular frequencies $1,3,5,7,9,11$ with cosine for $X$ and sine for $Y$. The vertical component uses the six even cosine frequencies $0,2,4,6,8,10$. These fields fix the retained shoulder exactly and have zero two-jet at the cap. Every trial evaluates the six derivatives of the same Cartesian function, the two relative metric eigenvalues, both generalized curvature eigenvalues, and both directed families of reflected rolling balls. The physical radial and angular coordinates used for the hard shoulder and cap were recovered from the saved definition.

| Accepted step | Fraction of trust-scaled direction | Maximum Gram error on the guard grid | Maximum absolute curvature | Inward / outward penetration |
|---:|---:|---:|---:|---:|
| 0 | — | .832345 | 7.63899 | .164180 / .068149 |
| 1 | 0.34 | 0.801819 | 7.48152 | 0.167896 / 0.064481 |
| 2 | 1 | 0.727553 | 7.12065 | 0.165944 / 0.056749 |
| 3 | 0.65 | 0.650806 | 6.86720 | 0.174002 / 0.053072 |
| 4 | 1 | 0.588068 | 6.23604 | 0.167587 / 0.049724 |
| 5 | 0.65 | 0.550456 | 6.11996 | 0.167530 / 0.048341 |
| 6 | 0.34 | 0.547851 | 6.04779 | 0.167033 / 0.047971 |

All six active directions and all six starting coefficient vectors have distinct SHA-256 digests. Each step tested four finite amplitudes. The selected amplitudes used the two current grids; the final grids used independent angular shifts and additional radial stations. The maximum of the **normalized** active inner-ball residual decreased from $.7771$ to $.5075$ on the guard. Its actual penetration in length units changed from $.16418$ to $.16703$. This distinguishes an improvement in the quantity used by the linear program from improvement in physical clearance.

| Final independent read | Maximum Gram error | Relative Gram eigenvalue interval | Maximum absolute curvature | Inward / outward penetration | Maximum distance from origin |
|---|---:|---:|---:|---:|---:|
| 1 | 0.550223 | [0.653627, 1.550223] | 6.153120 | 0.167022 / 0.047910 | 1.779043 |
| 2 | 0.557713 | [0.653648, 1.557713] | 6.196211 | 0.167637 / 0.048586 | 1.778960 |

The fine peak curvature occurs at $(x,u)=(.44,4.27540745)$ and the Gram peak at $(.36,.99374379)$. Both grids gave a positive minimum of $.112714$ for $X_h\cdot N_h-.36|N_h|^2$ and $.165909$ for the full oriented height-azimuth determinant multiplied by the squared horizontal radius. The hard geometry and its material displacement are preserved. The full thickness and common-metric requirements are still unmet.

## Preserved fields

| File | Bytes | SHA-256 |
|---|---:|---|
| `complete-affine-diagonal-polar-annulus-0.npz` | 5849432 | `00e21f31ddb71533fe97f2594978bbb7cc2703f6b11f12bbc6fde5e0745dbda4` |
| `complete-affine-diagonal-polar-annulus-1.npz` | 7910869 | `6d1f67576e810ab4e43a7ced85bca20beab9e963ea3465292c46e5a611c30b5e` |

Each file stores the material evaluation sites, all six Cartesian derivatives, normals, the fixed radial profile at the evaluation sites, the complete new coefficients and the SHA-256 identities of its parent body and extended native shoulder. The companion archive stores the initial and all six accepted controls as well as the final search direction.

[Official run 47415129251, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47415129251), job `145328689739`, completed at trigger `b449f281423987d14aa52c7136874a21715c497f`. Physical kernel `017c041344f02ff28937c26f1bce247c107f2e93`, entry `2b3e60e74fa2d5cb69a6759e5edc60d98b07e068`, configuration `ad192a82f26555ebf00a6a13a935cdde3349bd6c`, workflow `02ee1ff3e3eaab5b1df296f077c91e26df1166a6`. Contained duration 225319518957 ns, outer duration including import 225896851073 ns. Summary 36081 bytes, SHA-256 `cd128df831192443f1b42b08b7c34f6a90e30fe71abbdbd0650d87243ec5d0c0`. Archive `15884710640` has 13781896 bytes, SHA-256 `7f19875b481231a2b36f77d68245113b8a8dcaf42d1c428f584198511d5fd903`.

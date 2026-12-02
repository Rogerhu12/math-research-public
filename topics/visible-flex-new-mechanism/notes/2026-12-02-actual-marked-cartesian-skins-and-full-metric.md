# Actual marked Cartesian skins, 52 and 72

These are actual returns of run [46901839438](https://github.com/Rogerhu12/math-research-public/actions/runs/46901839438), from source commit 9c95c6fc49ea3592249a852bdf8114d41aa7d8c6 and script blob a5ced23b01d28104d36b81bf7d3005cbf23b1205. Script SHA256: 6f5e007e02e4bc85b90571a59a37f3e215b04fab737c4a9031fb74c362c28b6c.

The initial source is the already measured r=.27872 eight-center repair, D=2.194512477457523 and reach/D=.09842005443. It is restored without repeating the radius search. Cartesian tetrahedra share genuinely solved edge roots; this is a new discretization and a new fixed integer marking, not a repeated old 350-step membrane solve.

| Quantity | 52 | 72 |
|---|---:|---:|
| Job | 143533259680 | 143533260230 |
| Actual outer scientific entry, ns | 43743203431 | 97946007401 |
| Contained source execution, ns | 43722449264 | 97891459973 |
| Vertices / triangles | 22274 / 44548 | 42700 / 85400 |
| Minimum face/true normal product | .977940935 | .986916530 |
| Negative normal triangles | 0 | 0 |
| Shared zero-root residual | 9.2634e-15 | 6.6058e-15 |
| Whole normal-projection sufficient margin | .6340316473 | .7416142557 |
| Hausdorff formula reading | .004051426993 | .002104970629 |
| Harmonic P | 4.17574987018 | 4.17514982008 |
| Harmonic Q | .861398665713 | .861300195046 |
| Harmonic energy determinant minus one | .000626342850656 | .000327419571196 |

The two outer times are distinct jobs; their respective contained source times are not additional charges. Artifact retrieval, package installation and compilation are excluded. The projection margins use the proved [coverage/normal-graph theorem](../results/signed-tetrahedral-skin-global-coverage-and-normal-projection.md), but these inputs are floating values, not a directed-rounding enclosure. The minimum triangle qualities still reach 4.1098e-6 and 8.6407e-5. A valid normal graph does not itself give a C2 parameterization or a metric certificate.

Both actual integral markings have B coordinates [-2,-1], zero recorded core period, absolute wedge one, and a globally negative face Jacobian of degree -1. The harmonic linear residuals are about e-13/e-14. The true terminal band material map is not a constant translation in these flat charts: the fitted shift scatters by about .499, and the true band endpoint error is about .802. Its physical Gram error is about 6.28/6.36.

## Legal finite center steps and the complete metric

The constrained solve uses all 106 active linear guards; both recorded h=.0005 and h=.0025 are legal under the original finite jets and original hull. The complete resulting power complex is recomputed, with weighted-body Betti [1,1,0,0]. Each endpoint and fixed marking is actually saved in an NPZ artifact.

| Quantity | 52 | 72 |
|---|---:|---:|
| Maximum anchored velocity error | .658258 | .667614 |
| Smoothed advected log-lambda rate | .771017 | .699048 |
| Whole positive-area overlay Gram, h=.0005 | .567907624 | .435701077 |
| Whole positive-area overlay Gram, h=.0025 | .567990294 | .435634428 |
| 625-point Gram, h=.0005 | .000391095 | .052835136 |
| 625-point Gram, h=.0025 | .050234975 | .076511398 |
| Material lower/D, h=.0005 | .0000253549 | .0000218844 |
| Material lower/D, h=.0025 | .000128154 | .000110043 |
| Reach/D, h=.0005 | .09840786 | .09840872 |
| Reach/D, h=.0025 | .09835294 | .09835807 |

These whole-overlay errors are measured on actual positive-area overlaps; they are not the separate near-boundary uncertainty flag. A null shift has positive-area error near e-15. At nonzero shifts, finite-element gradient jumps can produce nearly h-independent peaks; those peaks alone do not prove an obstruction for a smooth surface. The sampled smooth error, large anchored velocity error and almost .99 increment-band error independently show that this particular eight-center response does not implement the required band motion or common metric.

Continue from the saved true initial mesh and fixed cochains with a smooth full-surface normal field, allowing more than the eight center velocities. The geometric repair separately optimizes centers over the entire original hull. Neither small h nor finite contact legality is the requested nonzero-load, all-time C2 family.

## Exact return identities

- 52: summary 18799 bytes, SHA256 70f662c6b84047d1f34d4c6d9f6f03688f762b657d42c1462d28fbd200e90174. Artifact15617120265, ZIP3001827 bytes, SHA256 0c5f75eb4aed102d22d8ed6b9ab342856f9f6ad7425e667b145a6853deffde70.
- 72: summary18933 bytes, SHA256 3fe87e5a53e1f6fc4e9ab4801ada34c3e3ac75d7ac36ceb99f2d29c110bf49eb. Artifact15616097039, ZIP5653864 bytes, SHA256 41a6e700b7fdab765664b42ce86d25afe554db2c48dff00107e290b0419f22d8.

Both contain initial_physical_skin.npz, fixed_integer_marking.npz and the two marked finite-step NPZs. The total 72 ZIP size is not a statement about any one mesh's size. Necessary finite center/phase states are in [the compact continuation file](../computations/marked-cartesian-skin-actual-states-20261202.json); recomputable meshes and full logs stay out of git.

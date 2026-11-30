# The 118 changes of the translating turn with bounded Gauss principal pairs

[Run 46534045707](https://github.com/Rogerhu12/math-research-public/actions/runs/46534045707), job 142255182290 on 116a1793ab4298c28eaeebdf2f9c7c429f2d3eac, continued the actual 145-update translating-turn arrays. It retained 118 new working changes in 826 trials over 231 node visits. No complete candidate passed.

| Terminal observation | Working | Independent |
| --- | ---: | ---: |
| Maximum relative Gram operator error | .394511 | .650987 |
| Minimum relative Gram eigenvalue | .639957 | .638188 |
| Maximum normalized principal curvature | 1.945880 | 2.020630 |
| Ordered normal-ball ratio | 1.914179 | 1.914179 |
| Initial and terminal mesh diameters | .594322 / .785063 | .594522 / .785400 |
| Binary material lower bound across both rigid parities | .230649 | .230624 |

The original material pair gave $.2089203992$ on both grids, above $.3(.600)$. The selected mobile diameter pair gave $.6056346765$ and the output used the analytic $D_0<.600$ to report an image lower margin $.0028173383$. The observed whole-grid diameter pair is longer still. For the independent value the same comparison would give $(.7853997720-.600)/2$ before any finite-to-continuous position correction. The fixed-target transverse geodesic term was $-2.668205$ at face $(2,-1,.2646422599,.9171688202)$. The working rolling-ball pair joined labels $(2,-1,.2518069336,.9171688202)$ and $(2,-1,.2576383310,.9171688202)$. The independent curvature maximum occurred at the nearby material point $(2,-1,.2669735234,.9171688202)$, with principal curvatures $-33.67716,13.50571$ and relative metric eigenvalues $1.00186,1.05967$. These sites retain substantial curvature even after local metric improvements. Across times the largest operator error was $1.352979$ at $.625$ and the curvature ratio reached $2.672426$ at $.79$.

The original retained arrays have SHA-256 6b85a6a2e7cdb25409c686bc817852ccbec0b273a1953fcf9ad4089621ad4972. The official archive 15435486127 contains 109088 bytes, SHA-256 6e734c6ad27003be9ed8dfacefd980dfd5d40287b3622e8d939472a4feba4c3c. The new exclusive total was 1502149528334 ns. Of this, 252215164993 ns were spent on the principal-pair and covariant Cartesian direction, 483010823609 ns on the other full Cartesian directions and 733461693923 ns on finite whole-shell observations. The archive records the other six cost categories.

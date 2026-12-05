# A Cartesian change fixing the initial surface improves five spindle layouts and preserves the endpoint motion bounds

Starting from the 18/32 field of 47507312233, run 47507722403 selected a new field on the complete material sphere. The physical change is \(Y_t=X_t+2tC(s,u)\), with one true middle-frame metric \(g=(dY_{1/2})^T dY_{1/2}\) for the entire candidate. Every spatial support avoids both open polar disks. The complete initial physical map and the hard material pole chords consequently stay fixed.

Forty matrix clocks were evaluated, followed by five new linear programs in 840 spatial coefficients. The final program had 22972 inequalities and 943320 nonzeros. Eight finite amplitudes from two programs were measured. The chosen amplitude was .39 of the fifth solution. The original four layouts all supplied geometric and metric constraints. The fifth layout used 91 meridian stations, 67 longitude stations per meridian with a meridian-dependent shift, and 17 times. Its 103649 position-time evaluations were withheld from every linear program. Rebuilding the parent at the checked original nodes gave maximum discrepancies below \(9\times10^{-16}\) in each of the six spatial fields.

| Complete layout | Maximum relative Gram error | Maximum absolute principal curvature | Maximum opposed-ball residual at \(r=.716\) |
|---|---:|---:|---:|
| 1 | .116771912 | 1.350807344 | −9.619e−8 |
| 2 | .116198919 | 1.336485928 | −3.809e−9 |
| 3 | .116669035 | 1.352065276 | −4.182e−8 |
| 4 | .116351641 | 1.369697793 | −7.439e−9 |
| 5, independent | .115609396 | 1.337561575 | −5.549e−6 |

The ordinary two-sign tests at .716 were also negative on all five sampled layouts. The four previously retained layouts had maximum relative errors .11739554/.11744240/.11952141/.12054615 on the parent. Each row uses the actual new surface. The required uniform \(10^{-6}\) metric band and all-time reach have yet to be proved.

## Endpoints over the entire material sphere

Run 47508727530 recovered the actual selected binary64 three-vector controls, interpreted them as dyadics and enclosed their Euclidean norms using Arb. Every norm is below .006410981399. The spatial basis is nonnegative and has total weight at most one. The resulting continuous terminal displacement is below .012821962797 and the initial displacement is identically zero. The previously established directional diameter and untouched pole-pair chord estimates give, for the same two endpoint surfaces,
\[
D_0<7.151795023,\quad D_1>8.201116831,\quad
\delta_E>.524660904,\quad\delta_{\rm mat}>2.288903162.
\]
The diameter comparison covers the complete images and every rigid registration, including reflections.

## A convex horizontal section test in every spatial direction

Let \(p=X_s,\ u=X_\phi,\ n=p\times u\), and let \(b_{00}=n\cdot X_{ss},\,b_{01}=n\cdot X_{s\phi},\,b_{11}=n\cdot X_{\phi\phi}\). For any proposed height axis \(e\) the material tangent \((e\cdot u,-e\cdot p)\) lies along the height level. Its signed normal acceleration before positive normalization is
\[
e^TQe,\qquad
Q=b_{00}uu^T-b_{01}(up^T+pu^T)+b_{11}pp^T .
\]
On a regular level bounding a convex planar section of a two-pole embedded sphere, this quantity has one weak sign in the global outward orientation. At a critical point the displayed tangent is zero. Thus a strict violation has a nonzero tangent.

For each candidate sign \(q=\pm Q\), cover the three positive faces of the unit cube by closed dyadic squares. Homogeneity and evenness cover all unoriented real axes. On a square with center \(v\), half-width \(h\), and free indices \(i,j\), a single recorded two-jet clears the whole square when
\[
v^Tqv + 2h\bigl(|(qv)_i|+|(qv)_j|\bigr)
  +h^2\bigl(|q_{ii}|+2|q_{ij}|+|q_{jj}|\bigr)<0 .
\]
All coefficients in this final test were computed as exact rational numbers from the retained two-jets. At each of \(t=0,\tfrac12,1\) on each of 47495688726, 47507312233 and 47507722403 the algorithm covered every axis for **both** signs. The covers used between 3 and 30 boxes per tested sign and frame. For the newest three frames the unnormalized-by-direction world-vertical values of \(e^TQe/|p\times u|^3\) already ranged from −.25731 to 1.11495, −.38662 to 1.10147, and −.56643 to 1.18602 respectively.

This excludes the convex-section sign condition for the saved dyadic jets. Their strict margins persist in an open neighborhood of those jets. No explicit enclosure of the analytic surface's rounding error at these witnesses is used here. The test does not exclude a rolling tube obtained by another argument.

## Records

- 47507722403, job 145635710702, kernel 08b44f61d22b697499a76f584193290197d34542, trigger f8ecd59cc07a3ac3aad979dc702a5b997f27789a, config SHA-256 c40113f2d8b2f0c7d6e876d2485c238ee6d5e8f703272845af4d5217a7c8c4e6, 331.717153707 s. The 16863-byte summary has SHA-256 3aaffc0e1852a43dd8177327a2f0f384bd5287f103f5f86a1c7cc6f55032104d. Archive 15927298244 has 257612878 bytes and SHA-256 cd4342d752476d6da61d010910fd45308adef08c0617d6ab631fcbb38edad4db.
- 47508727530, job 145638858691, kernel 57e4bec2e7c8d3be24e0d91cd0cd320875582d9a, trigger f967ec002ab89b21b925f63e644a3ae3b7c4593b, config SHA-256 f180a3de76f3c3aa0608ac29c4a198008927976205fb53aaf280b7d226018235, .685821213 s. The 7539-byte summary has SHA-256 4695323823e9bf176d044aed23acc753491fd32be6b50f647736c3b5fe4d17da. Archive 15927713425 has 60795 bytes and SHA-256 37b1e5faa24b6a19fa52b5b6717235edf6d2b9792035f702ff861825828a4941.

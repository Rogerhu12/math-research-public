# The complete initial maximal visible body and its first global exterior check

The hard union is the wide saddle with its narrow material throat and the four stationary receiver pieces. At the initial phase the center of visibility is $O=(.08,-1.965,.525)$, the prescribed ball radius is $R=.49$, and the bounding center ball has center $M=(-.0672071,-1.5809357,1.3798040)$ and radius $1.920$. With $\mathcal B=\{X+RN\}$ taken over all true hard points, define

$$
\Omega=\{a\in\bar B(M,1.920):\ \operatorname{dist}(b,[O,a])\ge2R\text{ for all }b\in\mathcal B\},\qquad K=\Omega+\bar B_R .
$$

The actual hard source bank encloses all continuum values of $b$ by 22,165 Euclidean balls. Its maximum radius is $.0084995$. The integer segment tests use both a strict safe-center witness and a conservative full-cell outer bound. Both world meshes and their displayed grid normals are numerical boundary reconstructions of the inner and outer cubical models. All tube conclusions below use the directed cell and sphere checks.

| Grid step | Output | Archive |
| --- | --- | --- |
| $.03$ | The coarser independent full-space cover and both world meshes | 16114346296, 5,085,443 bytes, SHA-256 `8f4b147d9e613269125b8f0b38a77eceebd29f2bd97d93ea1d3bd8cf5ab97b7e` |
| $.02$ | 1,297,196 certified individual centers and 1,453,517 possible center cells, along with both world meshes | 16114161956, 11,246,501 bytes, SHA-256 `0e9480214892989b738f8a4d0f19c916fedae97d2fca1a5a962fe6ae5d64d747` |

The integer mesh spacing is $.03$ and $.02$ respectively. The fine run also displays the lower diameter witness $4.6212085$. The two independent full-space jobs ran in 47939846357. For the fine model the half diagonal used in classifying its cells is $.0173206$ to the indicated precision.

For an exterior test ball $B(z,s)$, the existence of a smooth boundary of reach at least $r$ implies an exterior ball of radius $r$ containing it whenever its nearest boundary point is in the normal tube. Thus the center of the larger ball must belong to $\bar B(z,r-s)$ and stay at distance at least $R+r$ from every point of $\Omega$. Testing certified actual inside centers against whole covering boxes of that search ball produced no strict contradiction at $r=.482,.47,.45,.42,.38$. This finite choice of test balls leaves the global exterior reach undetermined.

The sufficient global active-normal test at $r=.482$ processed 1,895,407 potentially active nodes. It proved its cone condition, including vacuous cases, on 1,922,888 boxes and excluded 406,127 from the center region. At its prescribed two further subdivisions 1,083,151 nodes remained unresolved. The job retained the first 350,000 unresolved coordinates. The certificate of a positive complete exterior radius remains open. The subsequent analytic reduction confines every non-mandatory shadow contact to a real material edge. It also gives the full normal fan at mandatory points on the convex receiver. This supports a new search in the edge features and their intersections. [Global scaled-ball test](../results/R940-a-scaled-shadow-ball-at-every-active-foot-controls-the-global-reach-of-the-entire-maximal-visible-offset.md) · [Reduction to actual material edges](../results/R940-interior-shadow-contacts-of-the-maximal-star-have-their-true-hard-foot-and-all-free-shadow-cones-come-from-material-edges.md)

The cone run was 47940848192, job 147053650245, archive 16114537422, 3,241,968 bytes, SHA-256 `27abe3a8068d92bfe9a1f85bb0f4c687b51310ecbad117eee023fa3afec4d3d9`. The earlier 340-center surface has a different center set and a measured focal radius $.12659462867$. Its failure is recorded separately. [Original 340-center surface](2026-12-07-full-saddle-body-with-340-interior-sites-and-its-failed-free-thickness.md)

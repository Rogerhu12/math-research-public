# Short spatial chains exclude two neighborhoods of the supported wide spheres at one part per million

Keep the wide shoulder and scale-two Smyth boundary curves in their registered one-sided Fourier representations, at the $.375$ cut and upper pole height $1.43$. The two protected poles give $D>2.8598$. Every closed carrier satisfying the ten-percent reach condition therefore has reach at least $r_0=.2859$. In the pose fixed by these hard parts, the following two statements hold separately.

* For the lowest-curvature compact-return position, at least one of two closed spatial balls of radius $28052061/524288000$ must contain no point of a carrier satisfying the reach condition and the $10^{-6}$ intrinsic rotational metric tolerance.
* For the subsequent two-step deformation, at least one of its corresponding two closed balls of radius $1116282721/20971520000$ must contain no point of such a carrier.

Each ball is centered at a specified three-dimensional dyadic coordinate in the indicated archive. The three edges of each witness join two exact rim points through the two spatial neighborhoods, without prescribing material labels inside the surface. Consequently a world that approximates all points of either reference cloud more closely than the indicated radius cannot meet both bounds. These conclusions leave room to change the intervening physical image or the registered donor pose. [Original spatial surface](../notes/2026-12-04-47343979692-both-open-wide-rims-survive-the-spatial-curvature-and-normal-ball-tests.md) · [Subsequent two-step surface](../notes/2026-12-04-47346562090-the-translated-wide-rim-paths-and-two-spatial-steps-on-the-two-open-collar-sphere.md)

## Distances on the complete carrier

For two points of a closed surface of reach at least $r_0$, a chord of length $c<2r_0$ gives the intrinsic upper bound $2r_0\arcsin(c/(2r_0))$. This is the short-chord theorem for sets of positive reach. For a chain, add these upper bounds. If the intermediate point is known only to lie in a closed ball of radius $a_i$, the corresponding chord bound is $|c_{i+1}-c_i|+a_i+a_{i+1}$, where a protected endpoint has zero radius. This comparison uses the shortest path on the whole connected surface and permits travel outside the chosen annular chart. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

Let $d$ be the hard chord at a different phase with the same signed angular offset. If $\theta_i$ are its angles to the two hard tangent planes and $B=1/r_0$, a minimizing surface geodesic has maximum extrinsic curvature $B$. Its tangent pays projected-length losses at the two ends, giving
$$
 L=d+\sum_{i=0}^1 \left[a_i-\frac{\sin\theta_i-\sin(\theta_i-Ba_i)}{B}\right],\qquad
 a_i=\min\{d/2,\theta_i/B\}.
$$
Indeed its end directions are at least $\theta_i$ from the chord direction, and they can turn at speed at most $B$ along arclength. The two intervals fit inside any joining geodesic because its length is at least $d$.

Suppose $(1-\varepsilon)g\le I\le(1+\varepsilon)g$ for a metric $g$ invariant under the simultaneous angular rotation of these two registered boundaries. Their $g$-distances are equal. If the other phase has a certified chain upper bound $U$, then $(1-\varepsilon)L^2\le(1+\varepsilon)U^2$. The following bounds used exact finite hard Fourier endpoints and the uninflated dyadic spatial samples. The phase and offset columns are in turns.

| Spatial reference | Offset | Lower phase | Upper phase | Edges | Certified lower | Certified upper | Necessary metric error greater than |
|---|---:|---:|---:|---:|---:|---:|---:|
| compact return | 0/128 | 0/128 | 100/128 | 15 | 1.54804782 | 1.16593467 | 0.27611508 |
| compact return | 8/128 | 0/128 | 26/128 | 14 | 1.5646591 | 1.20410357 | 0.25610228 |
| compact return | 19/128 | 127/128 | 98/128 | 10 | 1.6444816 | 1.34090712 | 0.20129211 |
| compact return | 30/128 | 64/128 | 34/128 | 13 | 1.78292229 | 1.53140988 | 0.15090359 |
| compact return | 43/128 | 0/128 | 34/128 | 25 | 1.97829512 | 1.76952113 | 0.11106635 |
| path variation | 0/128 | 0/128 | 28/128 | 20 | 1.54804782 | 1.16677623 | 0.27544843 |
| path variation | 8/128 | 0/128 | 26/128 | 14 | 1.5646591 | 1.2048841 | 0.25549667 |
| path variation | 19/128 | 127/128 | 98/128 | 10 | 1.6444816 | 1.3416248 | 0.20077866 |
| path variation | 30/128 | 64/128 | 34/128 | 13 | 1.78292229 | 1.53195338 | 0.15055681 |
| path variation | 43/128 | 0/128 | 34/128 | 25 | 1.97829512 | 1.77006464 | 0.11076303 |

The stronger spatial statements use lower phase zero, upper phase $36/128$, and zero angular offset. With enlarged closed balls, interval bisection verified strictly $(1-10^{-6})L^2>(1+10^{-6})U^2$ at the displayed rational radii. The exact dyadic centers, order and file hashes are in `wide-spatial-chain-compact-0-30.json` (SHA-256 `0c0f370f0ff9233dc5ef79c0061a8c9211cb7f94b22d6641ce8d042419978764`) and `wide-spatial-chain-paths-0-25.json` (SHA-256 `905c9b6f7ccfc3629c9d9ed6d6b67a176c044828955d3875db7f05306c25056d`). For all four mirror origins the independent endpoint-tangent-cone test left positive length room. This latter comparison does not exclude every convex meridian with the same hard endpoints.

The short-chain calculations concern the specified fixed spatial neighborhoods and Fourier hard data. Transferring them to a separate exact analytic donor representation requires bounds on its endpoint position and tangent-plane differences. The dyadic centers themselves are exact and the intermediate spatial coincidences are the explicit hypothesis. The result supplies a quantitative displacement requirement before any further material reparametrization of the same images.

[Run 47348212418](https://github.com/Rogerhu12/math-research-public/actions/runs/47348212418) · [job 145093401568](https://github.com/Rogerhu12/math-research-public/actions/runs/47348212418/job/145093401568) · [artifact 15848576470](https://github.com/Rogerhu12/math-research-public/actions/runs/47348212418/artifacts/15848576470). Both searches used 2440 reference vertices and 475492 undirected edges. Fourteen new shortest-path networks were solved. Direct Arb arithmetic then certified each retained chain separately, so optimality of any computed shortest chain is unnecessary. Of 35 offset-and-radius combinations per cloud 26 excluded the requested tolerance. The earlier 240 interpolated path searches, two spatial linear programs and sixteen trial surfaces were not repeated. Scientific time was 7104546582 ns, outer time 7834068994 ns. The 50995-byte archive has SHA-256 `7d10929d27d94151f47a5e4d79667882302b4cda5d5bfc841431ec7ae2a67c90`, and its 39374-byte summary has SHA-256 `64f44dc75c7fd2f1a17d4d8bf157e9dc08755ef6e526e4137e5ee38b6c46b4e1`. The source, entry, configuration and workflow were `32fedbf18e4fd161db7afe58a7b10a3c91060d71`, `a467b84f575dfee0f2190654000bd4a5a28b3500`, `9081be5d9c065d1fb799d1768bea82094d94e00b` and `76d9b032efd66d66cf8f4f8e8304b9629085e68a`; trigger `753840afc7a56d1f3c93c6984501d211597d00c4`.

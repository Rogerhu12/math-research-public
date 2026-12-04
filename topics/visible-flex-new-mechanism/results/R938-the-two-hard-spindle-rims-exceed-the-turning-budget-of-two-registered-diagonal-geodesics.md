# The two hard spindle rims exceed the turning budget on two registered diagonals

**Proved for the specified finite hard positions and orthonormalized tangent frames.** The exact fixed metric with radius-definition SHA-256 `9f79e60c27050cf138780bf637ee4030d308d5d69f56183250cf30c714e8e930` has no isometric $C^2$ realization matching these hard data with principal curvatures bounded by $5/H$, where $H=5494313615541555/4503599627370496$. The pole separation $2H$ makes this a necessary bound for ten-percent reach in any closed completion retaining the poles. The argument permits arbitrary interior mirror positions. It uses no choice of principal-curvature signs or relative Spin lift. The end-error transfer below states separately what is required to apply it to true analytic hard pieces.

Let $Q_0,Q_1,T_0,T_1$ be the two positions and unit tangents of one registered material geodesic of length $l$. For a fixed unit vector $w$ set $a_i=\arccos(w\cdot T_i)$. Any isometric realization with $\|II\|_{\rm op}\le B$ has $|T'|\le B$ in geodesic arclength. At distance $t$ from the starting end the angle between the spatial tangent and $w$ is at least $(a_0-Bt)_+$. The same estimate holds backwards from $T_1$, using the tangent oriented toward the ending point. For any split fraction $0\le z\le1$ one must have
$$
w\cdot(Q_1-Q_0)-l+D(a_0,zl)+D(a_1,(1-z)l)\le0,
\quad
D(a,h)=\frac{a-\sin a-b+\sin b}{B},\quad b=(a-Bh)_+ .
$$
Indeed each term $D$ integrates the loss from unit support on one of the two disjoint intervals. Different supporting directions may be used for different geodesics.

The certified arrival offsets $2\pi k/512$ and the length intervals came from [run 47275218336](https://github.com/Rogerhu12/math-research-public/actions/runs/47275218336). Thus the world endpoints and tilted frames belong to the indicated original labels. Run [47275956176](https://github.com/Rogerhu12/math-research-public/actions/runs/47275956176), job 144849638351, used their stored slope enclosures, $B=5/H$ and the same two original dyadic rim rows. It examined every starting label. Floating arithmetic proposed a direction and a split. Arb normalized the direction and enclosed its projected chord and both angle losses.

| Offset | Starting and ending indices | Split fraction | Certified lower bound on the strongest tested excess |
| ---: | --- | ---: | ---: |
| 24 | 2 → 26 | 0.59261167 | -0.014038320 |
| -48 | 253 → 205 | 0.57058254 | -0.002316302 |
| 80 | 260 → 340 | 0.54370322 | 0.011741752 |
| -112 | 255 → 143 | 0.53170451 | 0.010061605 |

For $k=80$ the support vector was the normalization of $(0.7557314262345346,-0.3631357206423627,0.5449793205205757)$. The two angle losses were at least $0.01959144$ and $0.00217574$, giving an excess greater than $0.0117417521$. A left-end-only test also gave an excess greater than $0.00966233$. At $k=-112$ the two-end excess was greater than $0.0100616046$. Either positive result rules out the proposed isometric geometry. In particular changing the interior spatial mirror curves or the inner register of this fixed two-ended problem cannot construct an admissible exact bridge.

For the same fixed metric, slope, pole separation and supporting direction, an error of at most $e_X$ at each endpoint can lower the tested left side by at most $2e_X$. A geodesic tangent direction error of at most $e_T$ radians at each end costs at most $l e_T$, since cosine is one-Lipschitz in angle and the two charged intervals have total length $l$. Thus the stronger witness persists when $e_X<0.0029354380$ and $e_T<0.0050712906$ simultaneously. The previous direct analytic spindle comparison covers the receiving rim by a much smaller error. At this stage the full 32k negative-shoulder position remains a registered numerical realization whose true error needs a separate bound at the starting label. The contradiction as stated does not give a quantified error floor of $10^{-6}$ for arbitrary approximate metrics.

The sole new computation used main `2a3be8fed388851af1ac7be62f759d43e8060c0c`, source `122fef8ad68d71f54d6b7c9fda294f57c7073ad1`, config `08c4ff2f6cc1177c74e0891e8f2325b5eb411d78` and workflow `87ec875869c8efb5cc7e80c15d27cd7f757f140d`. The source compared the four saved slopes without repeating their root solves, frame integrals or earlier physical fits. The measured internal time was 1383465639 ns and external inclusive time was 2133751073 ns. Artifact 15812922424 has 4,332 bytes and SHA-256 `ca85e1bf13a25e44b0d055ad7db170efe77974d281e0ab7d47162a782a641204`. The 11,430-byte `summary.json` has SHA-256 `93034c3cea23422553bc36850171b3af6712e802740b8cf20fc9c86c198d65aa`.

# Four actual material shifts on the free single-donor annulus

[Run 47396014120, job 145261605706](https://github.com/Rogerhu12/math-research-public/actions/runs/47396014120) restored the final [flat southern receiver and earlier northern turn](./2026-12-04-47393921742-the-flat-southern-hard-circle-and-a-new-northern-bend-improve-the-complete-sphere-on-one-frozen-metric.md). The two material coordinates, the single reference metric and both fixed hard disks were frozen. All four new spatial changes act by $(x_h,z)\mapsto((I+E(z))x_h+b(z),z)$, with the six entries given by eight active cubic B-splines of the world height. Each matrix entry is bounded by $.225$ and the splines are nonnegative with sum at most one. Thus $\|E\|_2\le.45$ everywhere and each map is a global diffeomorphism. The matrix and translation vanish with their first two derivatives at the boundaries of the layer $-.982<z<.295$, disjoint from both complete hard patches.

The material charts were inverted directly on independent grids of radial levels and periodic angles. The complete source position was evaluated at those coordinates before applying the ambient map. The larger held grid gave latitude and longitude inversion residuals below $9.2\times10^{-14}$ and $5.8\times10^{-13}$. For shifts $\alpha=\pi/2,-\pi/2,\pi,\pi/4$ the signed quantity is
$$
  2r\sin\!\left(\min\{\pi/2,d_{\rm shifted}/(2kr)\}\right)-d_{\rm original},\qquad k=1.000002 .
$$
It must be nonpositive for a thick carrier with a one-part-per-million rotational reference. If the original chord is already at least $2r$, the inequality holds automatically. For a shorter chord it follows from reach distortion and the $k$-bilipschitz material shift. Training used $r=.280$; the independent final comparisons used the actual sampled diameter lower bound divided by ten.

| Held physical layout | Initial largest chord defect | Final defect | Final largest Gram error | Final largest curvature |
|---|---:|---:|---:|---:|
| $87\times254$ | .1511772 | .1405650 | .6931360 | 3.798941 |
| $123\times360$ | .1526686 | .1427142 | .6934571 | 3.813639 |

On the second layout, the worst final positive quarter comparison was wholly inside the free annulus. Its original materials $(t,w)$ were $(.4047619,6.1842251)$ and $(.239,6.2627650)$, with actual short and shifted chords 0.2914976 and 0.4971452. The positive and negative quarters had the same maximum to the quoted precision. The final half-turn and eighth-turn maxima were $.00155746$ and $.1408767$. The signed ball penetrations at $.29$ on the finer layout were $.0004822$ inward and $.0002454$ outward, with $D\ge2.7963653$. The largest Gram error and curvature did not change on these two layouts. The new directions reduced the orbital obstruction while leaving those peaks outside their effective support.

Five LPs and 25 physical amplitudes were evaluated. Four updates were accepted and the fifth direction was rejected. The source, trigger and configuration SHA-256 are `d81e0dce71a840d3eb2cb122949086f7aafd0140`, `7b0bd560dd75fe6b1de9e903f78ed618152c7f16` and `e53576bc94105c28f763568d01717c74b2bd8e231a5579b290569b0c7fa4277d`. Artifact 15871254490, 6,055,180 bytes, SHA-256 `18e264dc251e848cf05fa16be49aba68a599bae34c86072054ac80bf8b77063e`. The 29,119-byte summary has SHA-256 `5a54cb8c438be4fd85a17244f5fd048c3ad78ade05f6fb0445dc8bec0d84d698`. Runtime excluding import was 149.2535 seconds. The finite reconstructed surfaces still fail the common metric and tube tests.

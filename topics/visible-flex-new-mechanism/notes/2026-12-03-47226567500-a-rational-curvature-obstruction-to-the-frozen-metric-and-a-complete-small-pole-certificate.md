# The previously frozen meridian fails the intrinsic thickness test at a rational point

**Proved for this reference and these retained poles.** The fixed target of run 47224526104, with or without its subsequent polar correction, has Gauss curvature greater than 119 at a point of its purely cubic middle. Any realization keeping the two prescribed poles at heights $\pm1.41$ and satisfying $\operatorname{reach}/D\ge .1$ must have $|K|\le (10/D)^2 \le (10/2.82)^2<13$. This excludes an exact thick isometry. The bounded-second-form closure argument also excludes a fixed-target sequence with the required uniform thickness and metric errors tending to zero, subject to its compactness hypotheses. The witness alone supplies no numerical lower bound for the error of an individual approximate metric. [Official run 47226567500](https://github.com/Rogerhu12/math-research-public/actions/runs/47226567500) · [Job 144682305399](https://github.com/Rogerhu12/math-research-public/actions/runs/47226567500/job/144682305399)

The reference has $g=\lambda(t)^2dt^2+p(t)^2du^2$. At the dyadic point $t=5836665117072163/18014398509481984$, exact rational de Boor evaluation and its first two derivative splines give $119.17<K=-(p''\lambda-p'\lambda')/(\lambda^3p)<119.18$. The recorded pole separation is exactly $6350075474592399/2251799813685248$ for this dyadic body. The complete rational $K$ and the five evaluated jet components are in the authenticated summary. With 17 points per span, fourteen of the 19 cubic spans supplied strict witnesses. The end mixtures yielded sampled values of $-1279.836765$ at $t=.3111328125$ and $+350.254107$ at $t=1.435732421875$. The exclusion uses the rational point in the cubic region.

| Check of the same spatial map on the repaired polar metric | Result |
|---|---:|
| Entire continuous polar patch covered by 11 Fourier–Bernstein spans | $0\le r\le .02877145267513548$ |
| Uniform relative-Gram operator error over this patch, including the origin | $\le 1.143079521313718\times10^{-7}$ |
| Polar orders zero, one and two give the required Cartesian angular harmonics | all three exact checks passed |
| Re-evaluated positive-radius samples on the five stored layouts | 13,216 |
| Largest new polar sample error | $1.1091\times10^{-8}$ |
| Full five-layout peak, unchanged at its outside station | $0.36255423834731393$ |
| Full ordered phase error, same geometry and material labels | $1.0267068475994794$ |
| Sampled curvature, same spatial map | $5.608508788490706$ |

The regular reference has $p=\sin(\sqrt{K_0}r)/\sqrt{K_0}$ for $r\le.012$, with $K_0=455273600349945/562949953421312$, the frozen binary64 product of the two stored principal curvatures. From $.012$ to $.028$ a quintic mixes this radius into the original ring RMS. The angular Fourier products and radial Bernstein controls were evaluated rationally on the finite disk determining this map. The exact first- and second-order cancellations were checked before dividing by $r$ or $r^2$. The bound compares the whole polar patch with the repaired reference. All-coordinate metric errors on the remaining body retain their sampled scope.

The job used source `64582a1f00697ed71111a06ab4eee746682cfcb2`, configuration `f2e6cb7ba4c03eec6f82a010a49210a1d460af88` and workflow commit `ec0961c11df854d2ece82b21202041b72fc646b4`. It read the existing 1aec control state, five accepted maps, frozen-profile coefficients and original disk. It executed zero new LPs and repeated zero old trials or disk solves. Outer time was 1,315,294,631 ns including the 1,083,948,612 ns inner run. The summary is 56,883 bytes, SHA-256 `a8fdb6ee471e2918da62293aec7d51665af1fa8aba7d69f5948b6a0c46460574`. Artifact 15784117122 has 27,765 bytes and ZIP SHA-256 `166fc0dc49b3c93c57b9a9f5d78f9910393154345b78f3a289dfaca808de7624`.

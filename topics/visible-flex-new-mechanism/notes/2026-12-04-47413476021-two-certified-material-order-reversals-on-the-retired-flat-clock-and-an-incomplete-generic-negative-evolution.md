# Two enclosed order reversals on the old flat clock and the first attempt at the extended shoulder

The old signed polar radius is exactly affine across eleven contiguous spans, from $x_0=0.00218197187276$ through $x=0.41666666666667$. At $x=.16$ the normal-ruling map of its stored Cauchy data reverses material order, even after allowing independent errors in its two starting labels and their two bending ratios. This proves an obstruction for those boundary data and a neighborhood on the exact flat metric. A separate experiment on the [new constant-negative shoulder](../results/R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md) stopped before it reached the intended terminal circle.

## The two interval witnesses

Set $s=L(x-x_0)$, $P=P_0+vs$, and $\beta=m_0/\ell_0$. On the regular branch from $s=0$,
$$
 \sigma=\frac{s(P+P_0)}{P\sqrt{1+\beta^2(1-P_0^2/P^2)}+P_0},\qquad
 U=\alpha-\frac{\beta\sigma}{P_0+v\sigma}\frac{\arctan t}{t},
 \quad t=\frac{v\beta\sigma}{P_0+v\sigma}.
$$
These are the straight normal rulings of a developable surface in the fixed flat metric. If $\ell_0\ne0$, the rulings are fixed by the Cauchy data. Regular continuation of this foliation preserves the order of its material labels. The directed calculation uses the binary values from the [archived Cauchy source](2026-12-04-47409868952-the-first-negative-cauchy-collar-on-the-signed-polar-radius-is-accurate-before-its-first-flat-rim-and-the-continuation-bends-too-sharply.md). It encloses $P_0\in[1.172,1.173]$, $v\in[.014,.018]$, the binary $L=1.8223554265090365$ and $x_0$, each original $\alpha$ with independent radius $.008$, and each $\beta=V/(P_0 H)$ with independent radius $.10$. The denominator is positive and $|t|<1/40$. Thus $1-1/4800\le \arctan(t)/t\le1$ throughout. The resulting two terminal intervals are disjoint in reverse order.

| Number of source angles | Ordered native indices | First terminal label | Second terminal label | Upper bound on second minus first |
|---:|---:|---:|---:|---:|
| 4096 | 3041, 3049 | [4.4853222, 4.5526845] | [4.3450146, 4.4100747] | $-.07524757$ |
| 8192 | 2094, 2110 | [1.8730230, 1.9380834] | [1.7305286, 1.7978905] | $-.07513258$ |

The original pair in each row has its stated order. Under starting-label perturbations the conclusion applies whenever that pair keeps its initial order. The calculation supplies explicit tolerance boxes into which an exact continuum Cauchy transfer could be placed. The regularity and approximation theory needed to place the true source in such a box, or to exclude arbitrary $10^{-6}$-metric perturbations, remain separate questions.

## A different material radius on the free annulus

The new reference agrees with the $q=.22$ hyperbolic clock through the full physical increment $.20$ after the true $.30$ shoulder. A quintic cutoff then joins to the old reference by normalized radius $.56$. At $6145$ uniform stations and all defining breakpoints its sampled $P$ lies in $[.53709,1.18760]$ and $K$ in $[-1.9600,1.9647]$. The old flat witnesses do not apply to this new definition.

The first evolution restarted at $.30$ using the unfiltered $(P\ell,P^2m)$ Fourier equations. The 4096-angle state reached normalized $x=.02532647884$ and the 8192-angle state reached $x=.01407026602$ before the regular integration guard stopped them. Their last sampled curvatures were $2.70744$ and $2.73334$, respectively. The claimed full interval ends at $x=.10974807499$. Its endpoint check stopped the job before any of the five complete annular joins. Both actual partial evolutions, including their acceleration primitives, are recoverable.

| Partial output | Bytes | SHA-256 |
|---|---:|---|
| `complete-native-half-arclength-shoulder-4096.npz` | 2015718 | `931acb3de09dbc7171385f6778af952e3c0c6c3c6b2ce1f6d44ac32d0b96ba4d` |
| `complete-native-half-arclength-shoulder-8192.npz` | 3814589 | `e4eec1b752e35c1dfc06635307faf2348c3c02ce043f6227382a7a39413d479e` |

[Official run 47413476021, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47413476021), job `145322904631`, ended at the endpoint assertion. Trigger `ab0a50dd3918c6169fafc21abc736ff85fdffa78`, interval and profile source `fd0cedc7e6316a9122fc6ac94d54e0b1cbfd3d06`, entry `d5f278dd69c6acc9dcde301ef018ce6e10fb2eef`, configuration `18dafce5e8737a95a3df9724ca83135a83f67940`, workflow `c7d62ab271673d49e9e2715bf8b2fe5b242bbfec`. The contained duration was 8742104644 ns and the outer duration including import 9301201346 ns. Artifact `15882233925` has 5831494 bytes, SHA-256 `044815437cb886aa7571daf4e9b7bd8241e993876fb524267dd64272316532ba`. The JSON summary has 6999 bytes, SHA-256 `4a5aa11b117fc03b22fb567754453f56d41595d1ece869041bf435dd3133ddf0`.

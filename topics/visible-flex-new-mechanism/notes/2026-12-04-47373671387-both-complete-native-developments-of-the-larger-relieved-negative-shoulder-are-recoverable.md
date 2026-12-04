# Two complete native developments of the larger relieved shoulder

The new marked waist and both reflected shoulders have a common rotational metric on the entire hard strip of meridian width $0.30$. The analytic construction, including its waist displacement greater than $1.1534$, the focal diameter bound $D\le3.70$ for every admissible thick completion, and its hard closed normal strip of radius $0.34$, is in [the hard-piece proof](../results/R938-a-larger-relieved-waist-and-its-complete-negative-shoulder-pay-the-material-amplitude-of-every-thick-completion.md). The present computation supplies the material registration and restart data for this new object. The open complementary disk and its contacts with the hard shoulder still require construction.

## Independent developments

From $R=1.17$, $d=0.37$ and the common physical curvature schedule, the two evolutions used 8192 and 16384 equally spaced native turning labels. These correspond to unequal original material angles. The fine grid took 3645 radial time steps and the coarse grid took 1802. The archives contain 43 retained radial stations on each grid. The upper and lower shoulders are related by the specified horizontal reflection.

| Quantity | 8192 | 16384 |
|---|---:|---:|
| Computed material waist displacement | 1.1743479994171673 | 1.1743479994171673 |
| Waist curvature witness | 2.702702702702702 | 2.702702702702702 |
| Maximum sampled original-material Gram error | $1.915\,10^{-6}$ | $4.891\,10^{-8}$ |
| Maximum sampled absolute principal curvature | 2.710799 | 2.702703 |
| Maximum sampled distance from origin | 1.649685335 | 1.649685335 |

At $s=0.30$ the scalar clock gives $(P,P_s,P_{ss},q)=(1.1722250421807228,0.015880853162135875,0.05673569204154698,0.22)$, with $K=-q^2=-0.0484$. On the fine original-material sample the terminal heights range from $0.2987999123$ to $0.2999988225$ and the outward normal vertical components from $-0.160017755$ to $-0.005022152$. A continuation starting at this circle must match its negative Gaussian curvature and its actual registered two-jet. The terminal native coordinate diagnostics give a Gram error of $9.696\,10^{-8}$ and a maximum absolute curvature of $2.697592$. These are finite reads.

## Difference on common physical labels

The two independently calculated fields were compared at 43 shared physical radial stations and 393 shared original material angles, in the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$.

| Field | Maximum Euclidean difference over all stations | At the terminal circle |
|---|---:|---:|
| $X$ | $5.056\,10^{-8}$ | $5.056\,10^{-8}$ |
| $X_s$ | $3.983\,10^{-7}$ | $3.983\,10^{-7}$ |
| $X_u$ | $5.979\,10^{-5}$ | $5.979\,10^{-5}$ |
| $X_{ss}$ | $8.829\,10^{-5}$ | $4.573\,10^{-5}$ |
| $X_{su}$ | $4.541\,10^{-4}$ | $4.496\,10^{-4}$ |
| $X_{uu}$ | 0.391926 | 0.391926 |

On nested native turning labels, the terminal frame differences in $X,T,e,N_{\rm in}$ are below $(5.30,42.1,25.4,47.8)\,10^{-8}$. The terminal shape differences in $(\ell,m,n)$ are below $(0.000166,0.0000269,0.0000355)$. The observed $X_{uu}$ discrepancy matters for downstream reconstructions. The two-resolution comparison does not furnish a directed continuum error bound for the spatial two-jet. The exact hard-waist and hard-tube conclusions use the analytic proof.

## Recoverable data

The artifact contains original material labels, native angles, the radial grid and the turning-density map for each resolution. Each station archive contains the metric, two Cauchy variables, four-vector frame, $(\ell,m,n)$, native and registered spatial six-jets, radial primary angular coefficients, and both outward-normal arrays. Each compact terminal restart also contains the original waist coefficients and the full clock. The negative of the fourth stored frame vector gives the outward normal. The $k$th fine native label corresponds to $u(2\pi k/16384)$.

| File | Bytes | SHA-256 |
|---|---:|---|
| `larger-shoulder-native-labels-8192.npz` | 167659 | `5adcbec69532315f5ee25e00389f46b96a1d106ba183ad3322c02f030b29bac9` |
| `larger-shoulder-native-labels-16384.npz` | 381207 | `d739aefa7bc21792fd32bad82ffda4f7fb43b7f715fb7daeff9a40da2e74e77c` |
| `larger-shoulder-complete-native-terminal-state-8192.npz` | 2176691 | `088653af256223b68cf5fa78bb232319f12774561ccc63e4a5c9786cae0c5710` |
| `larger-shoulder-complete-native-terminal-state-16384.npz` | 4572159 | `ed0bd98f89a81ae0bc879a1b26ea81f6d0161ca1f271233064e2f62c8fc22c98` |
| `larger-shoulder-8192-station-042.npz` | 2140554 | `66a42f933f593802990b96dd3cb631180fbe3a92ecc504d86adf37a98324a628` |
| `larger-shoulder-16384-station-042.npz` | 4462394 | `fb31983d2b7ac5fd421a78e88f8f8c1451e4e634f772687f100b072336333a4c` |
| `summary.json` | 86897 | `df271f0de93baa7d87a3a81b5efe326d5460de6d8c6932be2a1c295d6d388d6d` |

Run [47373671387, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47373671387), job `145182983701`, completed successfully at trigger `e7c5077ea2174dccec397a274207e6bc77b10a5f`. The operator, configuration and workflow blobs are `f25cbd8ac5280ac474251605b724fbe85d6118a4`, `a8db899b73df0e2f133784cb1663db240cc87342` and `1c7647c43199a4286617f2e7acb2c785f428ffb7`. The internal duration was 104803607035 ns and the independent outer duration including import was 105305426655 ns. Artifact `15861700079` contains 276557189 bytes, SHA-256 `5d566d93032a65eed81dd05a22789b1da357d02b72ef791812329ce39fa00679`. No preceding shoulder or failed disk was recomputed.

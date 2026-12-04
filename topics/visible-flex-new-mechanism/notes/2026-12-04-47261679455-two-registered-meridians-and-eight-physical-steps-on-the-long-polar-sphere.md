# Two registered meridians and eight physical steps on the longer polar sphere

[Run 47261679455, job 144802379921](https://github.com/Rogerhu12/math-research-public/actions/runs/47261679455/job/144802379921) restored the fine position from [47257977559](2026-12-04-47257977559-a-longer-registered-polar-disk-and-the-actual-full-spectrum-spatial-fit.md). Its coordinates, first fundamental form and two principal curvatures agreed on the restore grid with maximum differences $[0,0,0]$. The common $q$, registered shoulder cut $.1005$, complete outer data, and pole height $H=1.2324539545082294$ were held fixed. This run paid no shoulder PDE, candidate search, old Hopf fit, or repeated radial frame development.

The restored mirror parameters needed two small Newton corrections to reconcile six endpoint equations at the fixed height. Their largest residual went from $8.022\,10^{-6}$ to $5.878\,10^{-11}$ to $4.219\,10^{-15}$. The largest endpoint discrepancy on the independent grid was $4.848\,10^{-9}$. At 1536 radial stations the two transfers between the meridians, including the registered quarter-frame lift and world chord, had no positive test at $B=4$ or $5/H$. The highest excesses were $-2.4905\,10^{-6}$ and $-2.5677\,10^{-6}$ at the first positive radius. These are finite necessary tests. The two resulting Cartesian graphs both close on the original shoulder and continue separately to the same two reflected poles.

| Measured on each actual world position | Two meridians imposed | Two meridians free |
|---|---:|---:|
| Accepted steps out of 8 new Cartesian LP directions | 3 | 8 |
| Relative Gram peak on the two independent layouts | 73.19384 / 73.19888 | .298776 / .296275 |
| Maximum absolute principal curvature | 7833.028 / 7831.107 | 6.01539 / 7.29697 |
| Minimum relative area, finer layout | .247777 | .896990 |
| Common-metric lower estimate from sampled phase comparisons, finer layout | .988594 | .173153 |
| Sampled diameter lower bound | 2.47500089 | 2.46490790 |
| Smallest observed directed normal radius | .0110570 | .1913179 |

The imposed case uses one radial field with Cartesian angular traces fixed at both mirrors. Along those mirrors the finer graph had Gram error $6.392\,10^{-8}$ and curvature below 3.977. Its independent six-entry comparison against the registered integral curves also recorded errors up to .003692 in radial acceleration and .004996 in the second angular derivative. Off the axes the Gram maximum was at $s=.10090782$ and the curvature maximum at $s=.10058155$, within .000408 and .000082 of the shoulder. Reconciling the axis second angular data and derivatives in the last small radial span produces an unusable full surface. The six rim discrepancies themselves stayed below $3.34\,10^{-9}$.

For the free case the old polar Cartesian height Hessian was diagonally scaled to the prescribed determinant and its mixed term removed. The corrected principal values were $-1.231299,-1.111022$ and the measured polar Gauss curvature was $1.3679999999999994$ against $1.3679999999999999$. Before this new fit the same two layouts had Gram .460917/.460993 and curvature 6.41053/6.81348. Eight accepted fractions $.1,.05,.1,.1,.22,.1,.1,.1$ reduced the working score to .347488. The finer held curvature maximum moved to $(s,u)=(.31596406,.54301221)$ and rose to 7.29697. Its Gram maximum was at $(.14028198,.01135807)$. The two independent held curvature maxima disagree materially. The finer graph's measured sample phase ratio was 1.418827. The six source-rim differences were below $4.5\,10^{-16}$ on this layout.

Each reflected pair audit contained 9454 sampled points and 89,368,662 ordered pairs, with zero distinct-label coincident samples. The free case's radius diagnostic improved from .1587659 to .1913179. The limiting sampled pair had $u=0$, $s=.11609678,.13200472$. The polar separation alone requires reach at least .24649079. The worst observed curvature gives a still lower upper bound on reach for this regular sampled position. The same fixed metric is open as an exact existence question. The released position is a more accurate whole-sphere input for the next advance. The traces of the imposed graph are available separately and do not give a successful global embedding, tube or fixed-metric refinement.

**Receipt.** Trigger `6a6f272f3ee3bf9aa7ad21ed93ffede3c0cae624`, core `650e137ed5f3171b3301db3f73e56eaf55afb4f7`, entry `18592274cf441e8e863041a55bc4e866bf516542`, config `62bdfed3819160727253c2fea5871aacde4e12e4`, workflow `91b0f894df61d681417f358cf421ea78e3cf7b61`. Source SHA-256 `7d7937cdc167832c73845e94036f503d8630d2c69e7066dd5014739173ecc10a`, config SHA-256 `92746bbf600372200739058b2bda33e81c96def872b044128b354b2f8d3bdaae`. The outer 59,564,357,522 ns includes all 59,021,823,516 ns of recorded scientific work. The official summary is 81,872 bytes, SHA-256 `c4b45217f6d874a0e2e2d4cfd0ee78fd80d49038c155769a4af20f177945afac`. Artifact 15807706524 is 15,195,126 bytes, ZIP SHA-256 `0dcbb8988b3d91bf416bcd655b04effbe9328ba44a517eb550616f6c935071a4`.

| Artifact member | Bytes | SHA-256 |
|---|---:|---|
| `whole-radius-mirror-gate.npz` | 119386 | `982df5ffa47fe3aedbf213e7c469f9bd5dd141a3a9d242a6c318edcad0090860` |
| `full-two-mirror-traces.npz` | 696111 | `219d938996052291d86b3d36be67261c2005a1c53017cb2a43330e8b50b8deb6` |
| `registered-two-mirrors-final-controls.npz` | 1332 | `9d7473a6141275373ccf492188e3ec4a72d7350ff47c05b6c287a046955ce3dc` |
| `registered-two-mirrors-final-layout-1.npz` | 2352414 | `66764089b53f30d3c926251ae2f604fbce2c10894372812d178d1584b93a9c25` |
| `released-mirrors-final-controls.npz` | 1549 | `979243e77dd16a9659c1961d84fddce2ab7931d5205282ab0fa222e50c66a520` |
| `released-mirrors-final-layout-1.npz` | 2344359 | `17edab518d094d1835ed51f90097173883c4f94d2488d61be285903332a2bf93` |

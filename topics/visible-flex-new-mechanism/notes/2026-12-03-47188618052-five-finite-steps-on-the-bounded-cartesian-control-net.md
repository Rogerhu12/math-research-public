# Five measured steps on the bounded Cartesian sphere

**Numerical evidence together with the stated continuous radius certificate; the topic remains incomplete.**

Run [47188618052](https://github.com/Rogerhu12/math-research-public/actions/runs/47188618052), job [144547516543](https://github.com/Rogerhu12/math-research-public/actions/runs/47188618052/job/144547516543), completed on main `a36e69552ba691733c5569ce42fb34053372e86a`. The final sphere has a certified continuous diameter upper bound of $6868847718148713/2251799813685248<3.050382$. Its sampled maximum absolute principal curvature is 8.795838749672907, and its worst ordered phase discrepancy is 2.8225014958850014. The desired normal tube and common metric remain open.

## Physical definition and its checks

The upper surface uses the restored material position at the left join $a=0.30131541102249393$ and the fixed polar disk at the right join $b=1.4435$. The two transition widths are $.094$ and $.045$. Each Cartesian component of the middle surface uses the same nonnegative tensor-product cubic basis, including its two mirror reflections. The three surface weights are nonnegative and sum to one throughout the bridge. The largest squared norm among the final 242 control points is exactly $44369792083214313684855881131153/20282409603651670423947251286016$. Its square root is about 1.4790536321. Neither the seed nets nor their trial surfaces require a pointwise radial compression. The prior radius certificate covers the entire polar portion used here, through meridian arc 0.5433111380502584. The origin-radius proof for the inherited surface controls the left overlap. The guaranteed prefix normal tube still has radius $.3005$.

The archived five maps of control parent `7e37c7ae7b95ceb823e1d6c38e702693c279057f2e5660c3a8baea7d62b09df2` were reproduced with maximum six-jet differences [0,0,0,0,0]. The distinct paid trial `469c25d4353b9848a759d0db420efce1fa36807cf1e5bfe93d27c5690c9a870b` was recovered with its original five physical readouts. The earlier whole sphere `7c8de9c544ba05b4313c8c485f50d1a69183642d9753db6e04def5a259f26b9b` still has measured common error 0.13772794, ordered phase 0.31927061 and curvature 5.20344792 under that state's own endpoint data. The present net connects a different hard polar disk. The counters for old fits, disk solves and shoulder evolution are all zero.

## Seed choice and finite steps

The seed weights shown below multiply the physical cubic-meridian guide and the paid compromise. The balance comes from the restored earlier positions. Each row was read on all five layouts.

| Guide weights | Common error | Ordered phase | $\max|\kappa|$ | Joint score |
|---|---:|---:|---:|---:|
| 1, 0 | 0.61924542 | 3.25267772 | 9.93364320 | 3.03967770 |
| 0.7, 0.3 | 0.58877739 | 2.86351443 | 11.79872022 | 3.09921029 |
| 0.45, 0.45 | 0.50298432 | 2.02392292 | 36.62093779 | 3.93757177 |
| 0.25, 0.65 | 0.45376839 | 1.66132433 | 37.59034593 | 3.80577920 |

The first seed was selected. Each stage evaluated five actual surfaces at fractions $1,.5,.22,.09,.028$. The acceptance score combined curvature, ordered phase, common error and the $.23$ flow support. Across the five stages, the two centered-difference checks for the signed curvature and support rows differed from their analytic derivatives by less than $1.46\,10^{-9}$ in the normalized reported units.

| Stage | Accepted fraction | Common error | Ordered phase | $\max|\kappa|$ | Flow support | Joint score |
|---|---:|---:|---:|---:|---:|---:|
| 1 joint | 0.09 | 0.61774184 | 3.23203968 | 9.91077547 | 0.06708232 | 3.03170166 |
| 2 bend | 0.5 | 0.61202749 | 3.15500289 | 9.82249295 | 0.06709223 | 3.00130775 |
| 3 joint | 0.5 | 0.59469520 | 2.93398187 | 9.50717935 | 0.06718584 | 2.90459365 |
| 4 joint | 0.5 | 0.58389469 | 2.80647558 | 9.26757846 | 0.06719475 | 2.84017102 |
| 5 bend | 0.5 | 0.58527897 | 2.82250150 | 8.79583875 | 0.06747361 | 2.79289476 |

The final curvature peak occurs on the left overlap at physical $t=0.347657705511247$, material angle $1.7507298904304156$. The two seeds with the largest contributions from the old positions instead peaked on the right overlap at $t=1.4216344575211872$. The final common and ordered-phase maxima occur at $t=0.641697150034968$, with ordered angles $4.9279772039597205$ and $0$. All five layouts share a diagonal metric at each of 824 observed physical latitudes. The final step slightly increased both metric errors while reducing curvature. The weakest sampled $.23$ support is 0.06747361423915824 near $t=1.4323185302264778$. The sampled diameter lower bound is 2.9461211648559487, the smallest recorded area density is 0.0019799608858312536, and the final maximum observed position radius is 1.4730605824279743. At the design tube radius $.30505$, the reported focal excess $r\max|\kappa|-1$ is 1.68317061058772. Finite-grid scores give no continuous curvature, support, common-metric or reach certificate.

## Reproducible return

The operator blob is `c65d52f1b9ca4057349ca4d1fe31f554dd15dc4b`. The entry blob is `14f26e0ac285e99971dd2e12da146bee6e0bd98f`, source SHA-256 `bdee83a7f946f363929e0f53385a88abf5c93c548b58646d88f09e01dc0e293d`. The config blob is `28001f53c531b2ee4315f2a0f4ed43eb15869f47`, SHA-256 `12b38ef87c55090feca87d04201406576fc817136010859738213ac168a9e8b0`. The workflow blob is `d15ca82db0f1b4fde1c58b82bb4a062c516ed395`. Parent run 47185418159, artifact 15764949858, ZIP SHA-256 `9411e585326b9da490ded833b240928929511d27562a5521a70ab602cccd3080`, holds the prior Cartesian states.

| Returned member | Bytes | SHA-256 |
|---|---:|---|
| bounded-control-net-of-the-complete-material-sphere.npz | 6868 | `b225d157e80b18b2d5d17774e5cb5626862cb854bffeb4871851b11fcef58654` |
| physical-latitude-map-0.npz | 7573055 | `1f94221302201a064b6071141856ffb63d5f32428cebc9df41f129515f2f84f1` |
| physical-latitude-map-1.npz | 19155477 | `143f8395481779ee807da53125792879d8823f1c02988a2d8b59470c5a1774b2` |
| physical-latitude-map-2.npz | 46694025 | `0b713c0bc9593b9aa5a1c01ae1fa645d9f285c6aee19fb7c63618d9d16f7effe` |
| physical-latitude-map-3.npz | 3429312 | `0609dd77a78a97099d94ae11937be98ea14471274917f40a587c1a9d1908d549` |
| physical-latitude-map-4.npz | 14396501 | `c3ec2496f96d1bad2d86bdb69e50dde5420db3c70392782b1d0af65e53bfb357` |
| entire-shared-diagonal-metric.npz | 28907 | `407c2255ed9013534746d1faac43c6f671ec920bb4a48a955139f73d0a322ac1` |
| summary.json | 42943 | `9e0320bef555bf79a78dd93b36d4638764bb92b2fe686c642d384095a6513eb6` |

Artifact 15766584247 has 89994266 bytes and ZIP SHA-256 `0a6f80e7a1ad6a04faab677b1ce05a9d8e2ade795d6fc0e103371f9e2e342a78`. The outer driver measured 200191260822 ns including 199486089415 ns of inner science. Five direction archives, 25 finite trial states and the four seeds were retained.

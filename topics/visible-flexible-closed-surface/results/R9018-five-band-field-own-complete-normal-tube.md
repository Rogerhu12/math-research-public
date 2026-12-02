# R9018：五带物理修复实体自己的完整全相位法管

状态：闭C²几何、自己的法管、材料与图像位移已证明；固定完整目标的度量误差仍未完成。以下只认证明确哈希的五带实体，后继须各自认证。母体与外三阶修复见[R9015](R9015-compatible-outer-third-jet-and-own-repaired-tube.md)。

# Five localized physical repairs of the fixed target's detected parabolic transitions

Begin with the certified-thickness outer normal release `n:.88/.966/.015`, retaining the original metric and angular registration. With the true-integral meridian evaluator, the five detected interior zeros of the fixed $K_g$ occur near $.06041659577,.19662580091,.50006154983,.78312466065,.96802310697$. Uniform meridian sampling missed narrow negative-actual-curvature regions near some of these latitudes.

The new finite physical coefficient table `parabolic-ring-fields-01.json` has SHA-256 `faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f`. Its decimal coefficient and knot floats denote their parsed binary64 values. Every added position is the sum of native radial and vertical terms $p(y)\cos(mu)$ or $p(y)\sin(mu)$. Each $p$ is a clamped quintic spline on its recorded knot interval with three leading and three trailing zero controls. Four bands use only the axisymmetric modes. The band on $[.735,.85]$ also uses both real polarizations of $m=3$. All supports lie strictly inside the upper closing shell. The lower shell is its specified reflection. Both cylinder two-jets, the outer third jet, and the material and marking data survive unchanged.

The fit used the physical Gaussian-curvature derivative and full Gram directions. In the difficult fourth band the extremal principal-curvature derivative was included directly. For $II v=\kappa I v$, normalized by $v^T I v=1$, it is $v^T(\dot{II}-\kappa\dot I)v$. Axisymmetric corrections alone approached the focal limit at another longitude before removing the curvature-sign defect. With the $m=3$ additions, the observed local minimum $K$ on the fourth training band moved from $-1.8730941$ to $+.0033254$ and then $+.0099218$. The local Gram maximum temporarily rose to $.0085370$ and then decreased to $.0036916$. This is a nonmonotone repair branch. The increases are not counted as convergence steps.

## Independent physical and metric screen

Use 1401 independently shifted radial samples, the interfaces, and both sides of all five detected roots at nine distances from $10^{-8}$ through $10^{-3}$. Use 384 shifted angular samples on the complete $2\pi/3$ sector, without a longitude reflection assumption. All actual $K$ samples were positive on the 678 sampled strictly positive-target latitudes; none showed mixed radial second-fundamental-form signs. The observed minimum actual $K$ over those positive samples was $.00712384$. At the five estimated roots themselves the angular minima were $.0099959,.0099908,.0099176,.0071195,.0100037$. The global sampled Gram maximum was $.00369607998$ at $y=.7649900$, and the largest sampled absolute principal curvature was $7.58533134$. These are nonlinear samples of the actual positions. Continuous sign certification over every positive-curvature domain remains a distinct assertion. The fixed-target error is above one ppm.

Use `ParabolicField(ReleasedField(original, raw, 'n:.88/.966/.015'), record)` from `parabolic_field_provider.py`. It returns all six position and derivative arrays. Keep `FixedReference(original)` separately; the new field does not replace the fixed target or the material chart. The command `parabolic_ring_audit.py --ny 1401 --nu 384 --record parabolic-ring-fields-01.json` reproduces the independent screen in the recorded source layout. The small coefficient file defines the geometry independently of its fitting history.

## Own uniform thickness for the entire five-band torus

For the explicit five-band positions just defined, the unmarked all-phase normal map is injective for signed distances of magnitude less than $63/500=.126$. With the two transported marks, every phase has

$$ \operatorname{reach}\geq \frac{62999622000567}{500285000000000}>.12592746,\qquad D<1.256518,\qquad\frac{\operatorname{reach}}D>.100219,\qquad \frac{\Delta_{\rm mat}}D>.05499. $$

The two marked phase images are incongruent by the unchanged R9009 different-Hölder-exponent chord. In particular this sign-repaired *physical* input meets both motion requirements and its own tube requirement. Its measured frozen-target Gram error remains $.00369607998$.

**Proof.** Treat the parsed binary64 control values and knots as exact dyadic rationals. On every cusp-free spline subinterval evaluate all derivatives of the degree-five polynomial at its exact midpoint by rational de Boor evaluation, translate its Taylor polynomial to the intersection with each meridian cell, and use directed interval Horner evaluation for derivatives $0,1,2$. Include zero in any cell overlapping the outside of the compact support. This also covers non-grid-aligned supports and knots. Sum bands sharing an angular harmonic, resolve the native rotating frame explicitly in all angular and mixed derivatives, then add the jets to the actual R9015 field. In particular the derivatives entering the normal and the two offset first fundamental minors include the physical five-band addition. Evaluate the true meridian primitive by composite Simpson on each cell with the uniform fourth-derivative bound from `meridian_simpson_interval.py`. Between adjacent endpoints the position coordinate differs from linear interpolation by at most $\|X''\|_\infty h^2/8$.

Use 8192 radial cells and 768 angular cells over the *entire* $2\pi/3$ sector. Both polarizations are present. For $s=\pm .126$, let $Q=X+s n$ and write $E,F,G$ and $A,B,C$ for the two standard forms. The table lists conservative lower bounds from the physical interval evaluation. Longitude Jacobian denotes $Q_1 Q_{u,2}-Q_2 Q_{u,1}$, and the determinant is $EG-F^2-s(EC+GA-2FB)+s^2(AC-B^2)$.

| Offset | Native radial coordinate | Height | Longitude Jacobian | $E-sA$ | Determinant | Vertical normal at radial-section turns |
|---|---:|---:|---:|---:|---:|---:|
| $-.126$ | .28968 | .01036 | .08328 | .03035 | .0053470 | .99932 |
| $+.126$ | .03768 | .01036 | .001356 | .005709 | .0014229 | .99932 |

Thus both endpoint offsets are regular and give degree-one longitude graphs on each latitude. As in R472/R9008, the positive minors bound the shape operator throughout the signed interval. On each fixed physical longitude the meridian-section scan includes the two vertical cylinders down to the reflection plane. Every pair of radial cells either has common strict coordinate monotonicity throughout the intervening cells, or has disjoint projected bounding rectangles. The failure count was zero on each endpoint. Reflecting the positive upper section gives both embedded offsets. The two-end normal-map argument of R472 now gives the asserted full normal tube. The marked perturbations have $\|DT-I\|\le3\times10^{-6}$, $\|D^2T\|\le.0045$ and point displacement at most $10^{-9}$. Applying the tangent-ball transfer $r(1-a)^2/(1+a+br)$ to this field gives the marked bound. Its directly bounded unmarked diameter is less than $1.25651732$, and the diameter increase is at most $2\times10^{-9}$. The material chord lower bound $.06910$ uses the unchanged outer cuff.

From the R9011 `253356d7` archive and the R9015 physical outer repair, `replay_five_parabolic_fields.py` generates the entire five-band table from zero fitted coefficients. The five fixed fit coordinates, the band endpoints, grids and mode choices are its only discovery inputs. Four bands use the axisymmetric LP without principal-curvature cuts. The fourth uses the radial/vertical threefold LP with those cuts. The independent replay reproduced all 6,831 bytes including the final SHA-256, with no earlier JSON or saved axisymmetric initial controls. Run both commands from the source directory. The optional `--save-prep` and `--checkpoint` flags save disposable interval bounds. The command below starts from the exact geometric data and regenerates every enclosure.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay_five_parabolic_fields.py parabolic-ring-fields-01.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python parabolic_field_tube.py \
  ../resonant-nonlinear-work/window-fixed01-4.npz \
  253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630 \
  'n:.88/.966/.015' parabolic-ring-fields-01.json \
  --meridian 8192 --angular 768 --block 4 --radius .126 --sharp
```

The four new proof-source SHA-256 digests are `982598782d7f7f3856e2ac6a5dbacb47e88ab7eb404335afe4c8c3a09548fa4a` (`parabolic_field_tube.py`), `02d3e015f7b6ec300920ccde8f24c25896a210e23e7dfbbb2662528442a40f55` (`verified_band_controls.py`), `63acf077b50a7ebe670a45c115696a62c6d9ccaec14bd7e35e16e1e0dd5d4f92` (`sharp_meridian_cells.py`), and `ceff3f77d7e50d9e86bfafd885ca49a9dc39505ba6bb3dfcdd8a288914fd7c55` (`meridian_simpson_interval.py`). The replay output `parabolic-ring-field-01-tube-final.log` has SHA-256 `045be634e582972f08229583da7038a2b8524061dd160ad5227fc300b6e48415`.

The full physical producer `replay_five_parabolic_fields.py` has SHA-256 `0a3858e54a2161a2a20a54c91a7bb07fcce9d11d91c85a50912a85e2926a1b30`, and its numerical fit source `parabolic_ring_fit.py` has `f3e24c43aada421bd8320ea437226ac7f4270570fa6e7da0189c4f0f36283563`. The output hash check runs before the file is written.


## 公开源码布局与全新复算

所有新源保留原字节，位于 `Astra-visible-flex-fdae9923-20261202/resonant-torus/`。为复用其明确工作布局，在仓库外建立两个临时目录（不是仓库内输出），将该目录全部 `.py` 源各复制一份到 `exact-geometry-work/` 与 `resonant-nonlinear-work/`。按[R9011](R9011-fourth-fixed-metric-iterate-own-normal-tube.md)及其note生成的2533档放入后者，命名 `window-fixed01-4.npz`。从前者执行上面的两个再生命令，`PYTHONPATH` 包含这两个临时目录。完整生产器的输出哈希断言在写盘前执行。数值审查所用五个采样坐标可由 `replay_five_parabolic_fields.CENTERS` 写入临时 `target-curvature-roots.json`；它们不是本题真零点的定义。以下命令生成这份可丢弃输入后执行独立检查：

```sh
python -c 'from pathlib import Path; import json; from replay_five_parabolic_fields import CENTERS; Path("target-curvature-roots.json").write_text(json.dumps(CENTERS))'
python parabolic_ring_audit.py --record parabolic-ring-fields-01.json --ny 1401 --nu 384
```

| 公开源 | SHA256 |
|---|---|
| `parabolic_field_provider.py` | `1c034f46747877c3b0e989b58b75d75f46b3df0532502a15f6efb3014d907cb4` |
| `parabolic_ring_fit.py` | `f3e24c43aada421bd8320ea437226ac7f4270570fa6e7da0189c4f0f36283563` |
| `replay_five_parabolic_fields.py` | `0a3858e54a2161a2a20a54c91a7bb07fcce9d11d91c85a50912a85e2926a1b30` |
| `parabolic_field_tube.py` | `982598782d7f7f3856e2ac6a5dbacb47e88ab7eb404335afe4c8c3a09548fa4a` |
| `verified_band_controls.py` | `02d3e015f7b6ec300920ccde8f24c25896a210e23e7dfbbb2662528442a40f55` |
| `sharp_meridian_cells.py` | `63acf077b50a7ebe670a45c115696a62c6d9ccaec14bd7e35e16e1e0dd5d4f92` |
| `meridian_simpson_interval.py` | `ceff3f77d7e50d9e86bfafd885ca49a9dc39505ba6bb3dfcdd8a288914fd7c55` |
| `parabolic_ring_audit.py` | `de84734df23c57c23b29d28622fb3431c3d0a852e32a8b73556f3defbfebe9cb` |
| `parabolic_provider_fd.py` | `e046ce66aa990af0bdefb2eeb384efe5d31bd06889220492aeec6fb8d74b1f55` |
| `parabolic_child_provider.py` | `c4533dd6a42a5e03c7e5b03f6a715b585d1d34a0a94dfe922cec699987a7a256` |

本记录不依赖未公开的控制阵列：已从零拟合独立复得6,831字节全部相同的目标输入。可再生系数、区间缓存和检查输出均不入Git。五带的有限曲率符号检查与完整法管证明严格分开；这里只证明后者和相应运动/闭C²性质。

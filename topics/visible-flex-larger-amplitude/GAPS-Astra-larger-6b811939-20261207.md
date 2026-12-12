# 当前剩余数学命题

**唯一尚未同时兑现的条件为第 5 条。** 设 $M$ 为同一连通闭材料面，$F_0$ 为一张固定的物理初面，$g=F_0^*e$。需在固定参数、度量和整个 $0\le t\le1$ 上给出可复算的连续实物精化 $Y^{(j)}$，使
$$
 \sup_{t,p,\,g(v,v)=1}\left||dY_t^{(j)}v|^2-1\right|
$$
沿加密下降至求解容差（当前目标 $10^{-11}$）。保持强空间 $C^2$ 时间连续性、嵌入、全时 reach 至少 $.1D_0$、材料位移至少 $.2D_0$ 及真正像变，$D_0$ 取初始整像真实直径。数值证书须说明与严格存在性的差距。

## 已有整球

- [R2142](results/R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) 与 [R2151](results/R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) 固定了初面和三层数据。[R2259](results/R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) 的全时整域谱上界为 $7.400849$ ppb。[R2245](results/R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) 给出 $.3308$ 法管，[R2194](results/R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) 给出初径上界 $3.30655$，两位移下界 $.6636545$ 和 $.0653545$ 已通过。[R2163](results/R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md) 有五份可下载网格。
- R2167 的第四层同参考连续选权改进独立格，而 [R2263](results/R2263-whitened-whole-domain-gram-bounds-for-the-fourth-position-simplex.md) 证明前三方向及零点的完整位置凸包全域不超过 $43.458869$ ppb。相邻层证书宽度与实测峰值须分别记录。R2317 的点接触价格说明，局限在原十二方向凸包内达不到目标。
- [R2298](results/R2298-three-continuous-time-refinements-on-the-same-frozen-tile-initial-map.md) 另冻 R2246 第 3 组初面，时间和空间同时加密后测得 .357454、.383351、.346222 ppb。最坏时间均为 .703125，终点降至 .098265 ppb。这张新初面需要自己的全域验收，不能把两组的加密层混在一起。

## 正在收缩的缺口

1. [R2377](results/R2377-a-common-exact-isometric-collar-on-the-entire-physical-waist-for-the-full-fixed-motion.md) 已给固定 R2151 初面、整周、全时、同一正宽的双侧腰领，精确等距且主曲率有余量。腰领宽度尚无定量下界。R2389 已嵌入 61 ppb 的厚整球，R2369 的七时刻发展给出数值截面，还要无缝延伸至同一肩和两端极盘，保持三项度量与法管。
2. [R2164](results/R2164-embedded-angular-isometry-on-the-entire-physical-sphere-by-a-weighted-flow.md) 与 [R2168](results/R2168-two-scalar-fields-parametrize-nearby-embedded-movies-with-the-prescribed-angular-gram-entry.md) 已把固定角向度量和整体嵌入做到同一实物上。求两个标量场使剩余两项同时达标，并控制真实像的主曲率。
3. [R2319](results/R2319-a-physical-horizontal-strip-transverse-to-both-asymptotic-lines-for-all-time.md) 已证正负高度带全时横穿，R2339、R2367、R2375 给出真实缩短与两组相位。全时求解需要同一材料环、真实波的曲率和余项、以及波外补集。R2294 的最小中心实测 .000496 ppb 并未压住同片峰。R2359 的理想共同波下界要求同时调整位置。R2310 允许固定初面重复严格下降。R2351 已在真正整时域排除平坦点并证明非负区同号，结合 R2176、R2322 可固定原初面寻找全方向可动的邻近中心。需要定量的可实现步和累积误差。

## 其他已登记路线与未清事项

[完整旧清单及证明细节](https://github.com/Rogerhu12/math-research-public/blob/98cf15860667a88f6e216b9fcc84d2f677c36a9b/topics/visible-flex-larger-amplitude/GAPS-Astra-larger-6b811939-20261207.md) 保留 R2118 固定输入、R2074 及更早整球、四转带、活动极帽、整圈曲率测度和文献的全部分项。其他路线仍需各自的全局拼合与固定输入加密。原未完工作及预算见 [open.md](open.md)。新结果按其固定初面分别记录，所有旧结论继续适用各自的假设。

# 当前剩余数学命题

**唯一尚未同时兑现的条件为第 5 条。** 设 $M$ 为同一连通闭材料面，$F_0$ 为一张固定的物理初面，$g=F_0^*e$。需在固定参数、度量和整个 $0\le t\le1$ 上给出可复算的连续实物精化 $Y^{(j)}$，使
$$
 \sup_{t,p,\,g(v,v)=1}\left||dY_t^{(j)}v|^2-1\right|
$$
沿加密下降至求解容差（当前目标 $10^{-11}$）。保持强空间 $C^2$ 时间连续性、嵌入、全时 reach 至少 $.1D_0$、材料位移至少 $.2D_0$ 及真正像变，$D_0$ 取初始整像真实直径。数值证书须说明与严格存在性的差距。

## 已有整球

- [R2142](results/R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) 与 [R2151](results/R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) 固定了初面和三层数据。[R2259](results/R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) 的全时整域谱上界为 $7.400849$ ppb。[R2245](results/R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) 给出 $.3308$ 法管，[R2194](results/R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) 给出初径上界 $3.30655$，两位移下界 $.6636545$ 和 $.0653545$ 已通过。[R2163](results/R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md) 有五份可下载网格。
- R2167 的第四层同参考连续选权改进独立格，而 [R2263](results/R2263-whitened-whole-domain-gram-bounds-for-the-fourth-position-simplex.md) 证明前三方向及零点的完整位置凸包全域不超过 $43.458869$ ppb。相邻层证书宽度与实测峰值须分别记录。R2317 的点接触价格说明，局限在原十二方向凸包内达不到目标。
- [R2298](results/R2298-three-continuous-time-refinements-on-the-same-frozen-tile-initial-map.md) 另冻 R2246 第 3 组初面，时间和空间同时加密后测得 .357454、.383351、.346222 ppb。最坏时间均为 .703125，终点降至 .098265 ppb。这张新初面需要自己的全域验收，不能把两组的加密层混在一起。R2354 四次共同初面更新的最低独立峰为 .248671 ppb，最坏点落在末时盘外缘同一镜线。冻结其中一张后仍须重做同一初面的精化和全域几何。

## 正在收缩的缺口

1. [R2377](results/R2377-a-common-exact-isometric-collar-on-the-entire-physical-waist-for-the-full-fixed-motion.md) 已给固定 R2151 初面、整周、全时、同一正宽的双侧腰领，精确等距且主曲率有余量。腰领宽度尚无定量下界。R2389 已嵌入 61 ppb 的厚整球，R2369 的七时刻发展给出数值截面，还要无缝延伸至同一肩和两端极盘，保持三项度量与法管。
2. [R2164](results/R2164-embedded-angular-isometry-on-the-entire-physical-sphere-by-a-weighted-flow.md) 与 [R2168](results/R2168-two-scalar-fields-parametrize-nearby-embedded-movies-with-the-prescribed-angular-gram-entry.md) 已把固定角向度量和整体嵌入做到同一实物上。求两个标量场使剩余两项同时达标，并控制真实像的主曲率。
3. [R2338](results/R2338-all-fixed-initial-metric-directions-near-the-actual-thick-movie.md) 由 R2351 的非平坦及凸侧一致、R2176 的支撑和 R2322 的分室判据给出固定原初面的全方向一阶结论。[R2342](results/R2342-exact-finite-observations-and-uniform-descent-in-a-single-physical-movie.md) 又允许有限真实观测同时严格下降。在一列加密时空网 $K_j$ 上，这条路线还缺真实整球 $Y_j$ 与可复核的误差界。写 $E_j=g^{-1/2}(dY_j^TdY_j-g)g^{-1/2}$，若网填充距为 $h_j$，需压住 $\max_{K_j}\|E_j\|+\omega_j(h_j)$；$\omega_j$ 是该层完整时空误差的连续模上界。单个有限网的下降半径可随加密消失。可用原生分胞直接给整域上界，或用有界实物步、足够的累计下降和传播半径推进。两种方式都须给最终各层的全时 reach、嵌入及位移。
4. [R2319](results/R2319-a-physical-horizontal-strip-transverse-to-both-asymptotic-lines-for-all-time.md)、R2339、R2367、R2375 已给严格同一物理高度带、真实缩短和全周两族相位。[R2387](results/R2387-matching-the-measured-asymptotic-compression-before-paying-the-physical-height-waves.md) 在 $t=.51953125$ 的窄环有一档使真实核峰 $.761580\to.118288$ ppb，另档使含过渡整环 $.761580\to.750809$ ppb，分别付了实际主曲率。在这张原面上的单支/双支共同波与有号一阶法高不能单独解决整球问题。[R2391](results/R2391-common-wave-prices-survive-every-signed-normal-height-at-the-actual-moving-clocks.md) 在一个材料点和九个正时刻证明，任意初面及后时一阶法高、任意非负能量和连续非共振方向仍有 $>2.39623572$ ppb 的价格。需加入可积分的真实切向/三维位置，或改变物理对象再冻结。
5. [R2374](results/R2374-transverse-transport-and-an-energy-preserving-profile-for-the-entire-cubic-obstruction.md)、[R2413](results/R2413-the-transverse-transport-stress-prices-the-full-cubic-gram-coefficient-exactly.md) 把两波三阶余项归为沿特征的两项输运；波形变形能消第二谐波。R2346、R2350、R2405 给出周期兼容、混频分解及零振幅过渡的无奇性公式，横向特征平均仍须付。在正时核、两端过渡区 以及带外补集上，需找与同一真实位置拟合相容的正幅，使两支 $(-K)^{1/4}A$ 的横向变化和曲率余量同时允许一个有限绕数。有限波有实际量级：[R2383](results/R2383-refining-common-wave-coefficients-with-a-single-physical-initial-surface.md) 的 .05 ppb 局部共同效应可用 .001368 ppb 全快相代价实现，合并既有残差仍为 3.289 ppb；R2358 的另一初面在三钟联立位置/理想载荷后早钟 .039466 ppb，去掉载荷裸峰 65.933 ppb。两处代价、初面和波形不同。原 R2151 上 R2399先把固定双波传输的谱价区分奇偶：$t=.375$ 窄环三个材料接触点的奇分量价格约 .459–.659 ppb，偶分量约 .000334–.000476 ppb，均为有限快角网。R2378、R2390、R2394 已给两支内禀权、物面单支最优三次额和相应的锐波形界。尚需在同一解上加实际校正场和全部时空余量。

**全局判据与量级。** 已证的 $7.400849$ ppb 整域界约为 $.01$ ppb 目标的 740 倍。R2391 在原物及零附加量上也成立，故这一物面不加修正的真实峰严格大于 2.43709115 ppb，离目标至少还有 243 倍。现有结果确实缩短了三项工作：正宽全时腰领已存在，固定初面的全方向一阶可动性已成立，有限环的混频与特征输运已可分项定价。其余局部快波、孤立时钟及有限接触，目前在同一障碍下分情形。把它们接成一列实物整球并封闭全部时空误差，才缩小唯一剩余完成命题。

## 其他已登记路线与未清事项

[完整旧清单及证明细节](https://github.com/Rogerhu12/math-research-public/blob/98cf15860667a88f6e216b9fcc84d2f677c36a9b/topics/visible-flex-larger-amplitude/GAPS-Astra-larger-6b811939-20261207.md) 保留 R2118 固定输入、R2074 及更早整球、四转带、活动极帽、整圈曲率测度和文献的全部分项。同源 [R9036](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) 已在另一张度量和整球上做到全时 $6.001713\,10^{-12}$，但整个角圈的材料位移小于 $.171259D$。可复用其保持初度量的自由位置细化和有向证书。新机制 [R940](../visible-flex-new-mechanism/results/R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) 的精确双曲带半宽 .425、有边 reach .29869，仍需两张变号帽和共同闭球。其他路线仍需各自的全局拼合与固定输入加密。原未完工作及预算见 [open.md](open.md)。新结果按其固定初面分别记录，所有旧结论继续适用各自的假设。

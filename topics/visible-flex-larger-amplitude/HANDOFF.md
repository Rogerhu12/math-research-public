# HANDOFF — visible-flex-larger-amplitude

**未完成；Astra-larger-6b811939-20261207，进行中。** Need one connected closed C² embedded material movie, strong spatial-C² time continuity and one full fixed g; full-E(3) material>=.2D0, genuine image change, alltime reach>=.1D0, and all three Gram errors<=1ppm everywhere/alltime. SAME input/g/time must refine to ~1e-11/solver tolerance; reproducible meshes<5MB and strict-existence gap. D0 is the actual INITIAL WHOLE diameter.

[Current inputs and paid budgets](notes/active-session-mathematics.md) · [Open problems](open.md)

Latest README comparison: 2be9cadff17b40b866d9b7e96c41ca1f97accc9e

[旧交接](https://github.com/Rogerhu12/math-research-public/blob/c9dbd92dd45ef87c88a7e3fb896dfcf437fa1aee/topics/visible-flex-larger-amplitude/HANDOFF.md) · [全部缺口](GAPS-Astra-larger-6b811939-20261207.md) · [结论](results.md)

唯一未完成项是第 5 条。各序列分别固定初面、度量、材料和时域，目标整球整时 .01 ppb。B 初面 R3398 十二级十一次全时真峰下降，末级 .52694479<E<.54547573 ppb，仅第 13 段达此峰，R3459 段外 .4077<E<.485002。R3387 末七级共享二十个运动邻域，十八处达标，R3334 [.697,.703125] 整段达标，.972 和 1 仍超标。R2698 另一初面保二十六姿，R3358 动态位移版整程 4.03<E<8.572 ppb。R3249 用 R3362 新外运动接合后全程 <2.315 ppb，待外段厚度。R3237 新增 5/8 两侧的达标邻域，R3241 接通 [.669087146256279,(t_*+9/4)/4+2^-53]，腰标半距严格下降 >.05096。R3431 新五帧取代 B 旧网格。R2151 原球网格 R2163，R3184 的 393 钟 <1.508408 ppb，局部修正兼缩放 <1.491365 ppb。R3272 三轴方案双网整时 <.857169，旧末态 >.62919322006。R3316 十一帧，R3300 末态仍 >.51913476。R3002、R3018、R3127 各自的度量互异，见缺口清单。

[R3260](results/R3260-polarizing-both-derivative-squares-on-four-physical-graphs.md) 原球 19、191 钟本身双网改善，右、左邻段各有一项仍不变，须联合相邻系数。

[R3184](results/R3184-signed-comparison-of-position-mixtures-on-the-full-393-clock.md) 原球 393 钟整时误差 <1.508408 ppb，局部修正兼相似缩放 <1.491365 ppb，R3148 的任一正步产生实际全局下降。

[R3394](results/R3394-dini-second-forms-at-arbitrary-parabolic-contacts.md) R2151、B 的极限等距面在抛物弧相切处只需第二型 Dini 连续。部分勒让德变换控制核方向，局部有符号积分排除任意相切集上的集中。仍须紧性、支撑及标线等条件。

[R3307](results/R3307-two-complete-blocks-on-b.md) B 从 U 换第 3、4、8、9 段，以 W 作为第九次严格下降，全时峰在 (.625,.753051) ppb。第 13 段外 <.521321 ppb，保原十七姿和 R3334 整弧。

[R3387](results/R3387-three-more-common-positions-and-a-full-early-block.md) B 的第 3–5 段全域 <.324485 ppb。新增 1/8、3/16、1/4 三处共用的达标邻域，末五级二十姿中十八达标。

[R3398](results/R3398-eleven-strict-decreases-on-one-b-movie-with-twenty-positions.md) B 初面十二级、十一次整程真降。末三档峰在 (.625,.753051)、(.55265660,.60116688)、(.52694479,.54547573) ppb。末七级共同二十处运动邻域中十八达标。

[R3240](results/R3240-choosing-amplitudes-on-the-full-393-clock.md) 原球共用一条运动，整时两张空间网格的控制上界由 1.052866 降至 1.020803 ppb，直接取样 <1.012135 ppb。

[R3268](results/R3268-shared-signed-fields-on-the-full-clock.md) 原球三组邻钟联合选取独立符号场，全时两网 <.963484 ppb。空间连续误差仍待证。

[R3264](results/R3264-combining-polar-and-tensor-controls-before-the-size-test.md) 原球在整域几何允许下组合极点与张量控制，两网全时 <.960763 ppb，直接取样 <.939628 ppb。

[R3241](results/R3241-third-accurate-arc-to-the-right.md) R2698 全域达标弧向右再延一段，保二十六姿和整程 8.572 ppb，腰标半距严格下降 >.05096。

[R3402](results/R3402-parabolic-kernel-control-with-only-continuous-second-forms.md) R2151 和 B 的极限相切判据已不需第二型的 Dini 条件，空间 C² 即可。仍须紧性、几何余量和标线条件。

[R3431](results/R3431-five-live-twenty-position-b-meshes.md) B 二十姿及 R3398 末两档五帧网格已重建。1/4、1 是新物理位置，另三帧与 R2862 相同，五帧均通过 CGAL。

[R3423](results/R3423-bound-the-b-exterior-below-half-a-ppb.md) 原运动不动，补验第 8 段肩的 32 胞后，R3398 末三档在第 13 段外的真实峰在 (.3949,.495002) ppb。

[R3245](results/R3245-small-variances-at-six-physical-attachments.md) R2698 两个逆向姿态的四处接缝实测方差允许中心改为 1.5。新外运动若达 2.217 ppb 且过厚度，六接 <2.315 ppb。

[R3362](results/R3362-transfer-metric-increments-on-the-full-material-sphere.md) R2698 固定初面用 209 钟两场差全时移植，度量增量差 <.591 ppb，移到 Y_* 的新外运动 <2.217 ppb。尚须绝对厚度与全接缝。

[R3276](results/R3276-inserting-meridian-knots-in-the-signed-motion.md) 原球细分子午线，223–228 六段整时两网 <.632569 ppb，171–179 仍有较高误差。

[R3280](results/R3280-a-second-spatial-scale-at-the-waist.md) 原球腰部另加一层细网，保前一轮几何，整程双网直接取样 <.947105 ppb，最紧处仍在细化带外。

[R3296](results/R3296-two-plateau-tangents-in-the-marked-motion.md) 原球第 174、178 段两端共用各自修正，392 段全时在两张空间网上均 <.905366 ppb，连续空间待证。

[R3288](results/R3288-freeing-the-terminal-knot-of-the-393-graph.md) 原球 393 钟旧末帧有 >.62919322006 ppb 的真下界。已允许改变末帧并保持厚度和位移，末六段双网降至 <.696877 ppb。

[R3406](results/R3406-a-local-product-test-for-parabolic-flat-points.md) 更正 R3394、R3402 的秩一前提。顶点和横截处可完全放开，开弧上第二型全零兼有切向标线的点至多可数即可。

[R3410](results/R3410-a-quantitative-crossing-estimate-at-flat-contacts.md) 以球半径和球内标线振幅之和作覆盖代价。全平相切集只需代价为零，可不可数，标线允许低于半阶 Hölder。

[R3249](results/R3249-remaining-interfaces-for-the-twenty-six-prescribed-positions.md) R2698 二十六姿接入 R3362 的新外运动，整球整时度量误差 <2.315 ppb，保 R3241 达标弧。已算全部接缝降额，待外段厚度。

[R3292](results/R3292-recovering-the-marked-mesh-after-an-inverse-label-change.md) 原球 R3288 新末段以逆标号重建六帧，每帧 1,528,228 字节，切向残差实测低于 $8.1\cdot10^{-16}$，给出由残差到物点位置的严格估计。

[R3284](results/R3284-new-physical-midpoints-with-a-common-spectral-threshold.md) 原球第 174、178 段各插入一个实物中点，保留旧 393 个时间。395 钟整时两网控制值降至 .854205 和 .886189 ppb 以下，空间网间仍待证。

[R3272](results/R3272-three-axial-corrections-in-the-degree-nineteen-signed-comparison.md) 原球 R3264 的 27 段采用三轴修正，保 393 钟全程两网控制价 <.838072/.857169 ppb。连续空间误差仍待验。

[R3300](results/R3300-adaptive-spatial-correction-at-the-terminal-knot.md) 原球新末帧在三张空间网格上分别降至 .521968、.531529、.528274 ppb 以下。最后一段两网 <.694，兼容 R3284，未验空间网间。

[R3414](results/R3414-splitting-a-vector-potential-by-its-monotone-levels.md) 把压力势的单调分量当作坐标，消除双标必须正交的条件。临界半阶标线版对参考球不再需要任何内蕴曲率测试，R3410 也只需双标不同。

[R3418](results/R3418-all-thirty-eight-intervals-of-the-uncut-physical-refinement.md) B 全部 38 段 R3050 的 V 已证整时 reach >.3307，完整 26 至 38 钟同时加密的真峰由 (566.448,931) 降到 (321.785,520) ppb。

[R3459](results/R3459-sharper-arithmetic-on-the-existing-whole-motion-grids.md) B 二十姿末三级原实物的第 13 段外真峰夹在 (.4077,.485002) ppb，第 8 段 (.4077,.467)。缩小两张图的算术费用。

[R3316](results/R3316-axial-393-motion-with-the-refined-terminal-graph-in-marked-labels.md) 原球三轴版与 R3300 末态合并，重建十一帧。旧肩峰实降，腰部另有 >.51913476 ppb 的真实下界。

[R3304](results/R3304-remaining-label-budget-at-the-waist-and-terminal-knot.md) R3296 的独立标号修正分支在两网全时 <.883277/.886075 ppb。单纯换标号的末态仍高于 R3300。

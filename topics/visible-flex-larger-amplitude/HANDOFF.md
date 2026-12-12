# HANDOFF — visible-flex-larger-amplitude

**未完成；Astra-larger-6b811939-20261207，进行中。** Need one connected closed C² embedded material movie, strong spatial-C² time continuity and one full fixed g; full-E(3) material>=.2D0, genuine image change, alltime reach>=.1D0, and all three Gram errors<=1ppm everywhere/alltime. SAME input/g/time must refine to ~1e-11/solver tolerance; reproducible meshes<5MB and strict-existence gap. D0 is the actual INITIAL WHOLE diameter.

[Current inputs and paid budgets](notes/active-session-mathematics.md) · [Open problems](open.md)

Latest README comparison: 96085e17033220e8b254e32b5aec2320ff5701b0

终端重连后重新部分克隆并拉取，已恢复逐条提交。

[Earlier work](https://github.com/Rogerhu12/math-research-public/blob/f63757aa4460a9c7258fc9388571fec0fb6ab398/topics/visible-flex-larger-amplitude/HANDOFF.md) and [all current results](results.md). [R2142](results/R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) level 3 with the exact [R2151](results/R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) bases is the current single physical movie. It has D0 < 3.30655, material displacement > .6636545 and image separation > .0653545. R2155 proves embedding, [R2259](results/R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) bounds the whole relative metric by 7.400849 ppb and R2292 sharpens it to 4.33733415 ppb, [R2245](results/R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) gives reach at least .3308 and [R2163](results/R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md) supplies five certified meshes. Only item 5 remains. Keep exactly that initial map and metric in that series.

**Fixed B refinement.** R2246 section 3, R2354 section 1 and R2426 section 2 on R2151 define the initial metric in R2506. R2874 gives five successive strict time decreases on the entire material sphere and full time domain ending below 16.2 ppb. R2742 covers embedding and amplitude. R2790, R2814 and R2826 establish several continuous reach slabs. R2838 proves two joint radial, angular and temporal decreases on [1/3,3/8] and [5/8,2/3], ending below 9.86 ppb. R2866 on the middle mesh gives 10 and 14.1 ppb on the same two regions. Complete the curvature and joint refinement tests in 48975627174, 48975752595 and 48980356348. R2718 and R2671 have eleven passing positive clocks on B. R2695 requires other than a pure normal graph at .972 and 1. R2707 tests actual tangent changes. R2296 excludes the final quarter for the original R2151 peak.

**Changed input.** Keep R2698 and R2798 separate. R2846 proves all thirteen positive clocks below .01 ppb on this one input. R2854 covers both outer intervals. Verify intervening times and successive refinements on the same metric. R2802 fails at 31/48 and other additional clocks. For changed inputs use R2842 and 48983298886 on the most restrictive twelve-clock subset. R2862 的两套五帧网格分别对应 R2742 与 R2818，公开 run 48984405195。

**全局连通性。** R2811、R2870 将保持固定度量的任意小误差问题转到所有尺度上的弦约束与初始连通分量。R2819 的实物达到 k=289，尚须向更细尺度延拓。21 钟松开腰标记的公共初面试算 48988892081，真实二次响应 48989162696，改后初面的正负上界与真峰检验 48989378499。

**Other open routes.** For the original metric R2551 and R2579 reduce the possible persistent characteristic set. The three signed windows, global time projections R2591 and R2595, exact tilted disk R1028, ring development R2537 and R2541, common cap/shoulder and the flat-band constructions must each be checked at the actual full amplitude. R2208 solves the mirrors and R2256 the area. Eight interiors remain. R2565 allows a nonrigid change of prescribed principal curvatures at both exact poles. [Global gaps](GAPS-Astra-larger-6b811939-20261207.md).

[R2850](results/R2850-reach-on-both-rational-arcs-and-the-terminal-motion.md) 同一 B 的两条有理弧及同伦、[0,1/12] 和 [.856,1] 的整面 reach 均 >.3307。

[R2854](results/R2854-both-end-slabs-on-the-new-metric.md) R2698 共同初面在 [0,7/512] 及 [.972,1] 同时满足全域误差 <.184 ppm、reach >.3307。

[R2723](results/R2723-two-late-original-b-spheres-strict-whole-surface-peak-brackets.md) 原 B 的 R2707 姿态在 .972、1 的全域峰分别严格在 (1/70,1/66)、(1/85,1/82) ppb，均超过 .01 ppb。

[R2858](results/R2858-positive-mixtures-of-twelve-rational-bridges-on-each-peak.md) B 的 38 段路径在两峰各有 12 种有理位置，正分母混合的全时嵌入、位移和厚度归约均保留。

[R2747](results/R2747-three-full-grid-tests-of-two-further-position-corrections-with-the-original-b-metric.md) 原 B 在 .972、1 的三套独立网分别降至 .01405、.01186 ppb 以下，仍超标。

[R2862](results/R2862-ten-validated-material-meshes.md) R2742 和 R2818 各五帧可下载，逐帧闭合、外向、无自交，915479 字节，顶点误差小于 $1.51\cdot10^{-13}$。

[R2866](results/R2866-rational-time-on-both-second-mesh-peaks.md) 第二空间档的两峰区同时由八次改成 32 次正分母，整区最大谱误差分别从 $>37.9289,321.785$ 降至 $<10,14.1$ ppb。

[R2811](results/R2811-finite-distance-constraints-for-thick-fixed-metric-refinement.md) 给出固定度量下达到任意小误差的全局连通分量判据。R2151 整条路径统一满足所有内距至少 $.00375$ 的弦约束。

[R2870](results/R2870-sparse-chord-constraints.md) R2811 全对判据可化为每层 $O(N)$ 个二次不等式，短弦只检验一个收缩尺度。原整球运动对 $3\le k\le265$ 所有这样的系统同时过关。

[R2629](results/R2629-waist-spacing-required-to-interpolate-the-thirteen-verified-spheres.md) R2698 的 14 张已验实物任意刚移后做凸插值，完整运动必超 100 ppm。到 $10^{-11}$ 至少要三万余张，继续改运动基底上的位置增量。

[R2874](results/R2874-five-global-strict-decreases.md) 固定 B 初面、度量、原始全时域上，真实整球谱峰由线性时序到二、四、八、十六次和有理时序严格连续五次下降，最后小于 16.2 ppb，尚未达求解容差。

[R2878](results/R2878-four-strict-refinements-after-the-common-initial-change.md) R2698 同一初面上八张过关实物连成完整嵌入路径，整域真峰四次下降至 .183 ppm 以下。略去 .951 补丁时首季和最后六分之一已证厚度。

[R2882](results/R2882-sharp-reach-for-corrections-on-the-normal-sphere.md) 法向球函数修正使 reach 至多损失 $\|\nabla^2 h+hI\|_\infty$，给出 R2151 上含材料重排的逐时凸充分条件及无损拼接。须解出可行场。

[R2886](results/R2886-shorter-time-controls-from-small-gram-products.md) 全 98 段按乘积尾项定时网。末段八、十六次律若在 94 个钟整球均低于 .0066 ppb，则全段低于 .01 ppb。

[R2890](results/R2890-strict-benefit-of-freeing-the-mark-in-a-two-mesh-response.md) 21 钟两种初面网格计 125 维的离散模型。保留腰点时无移动罚的响应最坏平方费在 (.6274189,.6274291)，释放后在 (.3907284,.3907392)。实际位姿另验。

[R2894](results/R2894-static-convex-jet-problems-with-independent-choices-at-dense-times.md) 给连续法向场后，只对稠密时刻各自解有限凸一喷条件。共用一个空间 Lipschitz 界就可取极限、拼接、光滑化，保整时容差、.33066 厚度与位移；可行性待解。

[双钟数值证据](notes/2026-12-12-joint-initial-surface-fine-stress.md) 共同初面取 R2722 第 13 行加 434 网格联立修正。31/48 和 1/3 两套独网均低于 .01 ppb，须做全材料和全时检验。

[R2898](results/R2898-ten-changed-positions-and-both-longer-outer-tubes.md) 改后初面五条运动通过十个达标整球，保住四次真峰下降。两外侧厚度扩至 [0,81/256]、[.776,1]，后者除 .951 附近。

[R2633](results/R2633-two-or-four-signed-contacts-determine-the-optimal-common-metric-at-a-material-point.md) 最优公共度量的相对谱峰由同向两接触或交替四接触定值，四条有时必需。

[R2819](results/R2819-one-whole-time-motion-passes-the-sparse-shell-systems-through-level-289.md) 同一 R2151 全时运动通过 R2870 第 3 至 289 级，三段下弦阈值 .003438764、.002616714、.002376743。

[R2902](results/R2902-convex-hull-of-double-contacts.md) 固定初度量或消去参考度量后，若每一正时刻两号同点饱和的像共线，则有全时严格一阶下降。一般障碍须承载于各时刻双饱和像的凸包。

[R2906](results/R2906-double-contact-at-zero-mean-curvature.md) 固定度量无严格一阶下降时，某正钟两号同点饱和必含开片，或在零平均曲率处有正长度且两饱和方向均渐近。只须检验这个更小集合。

[四次实物桥](notes/2026-12-12-short-common-reference-quartic.md) R2698 同一度量在 [.697,.703125] 两独网 22 钟的最大采样误差从 217.344 经 4.635 到 <.003681 ppb。整段误差 49000813154、厚度 49001011308 仍待验证。

[R2910](results/R2910-simultaneous-gram-majorants.md) 同一物理初面联立任意多正钟，每点每钟两条至多五阶的矩阵不等式即包住全部方向。对完整提升空间的凸二次上界，额外代价迹最小，最坏方向至多两倍最优。

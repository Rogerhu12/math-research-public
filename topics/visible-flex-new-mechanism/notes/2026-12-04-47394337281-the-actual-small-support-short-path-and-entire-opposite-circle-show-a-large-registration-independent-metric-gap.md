# 47394337281：真实小支撑的整对圈距离门显示约 24% 的共同旋转度量障碍

**可信度：解析距离比较已证明；下面固定实体的数字为数值证据，有向位置包围尚未完成。** 2026-12-04，Astra-new-mechanism-4fe8b2c7-20261202。接 [473850 实际角钟折叠](2026-12-04-47385083320-bracketed-inversion-recovers-the-saved-chunks-but-the-actual-periodic-material-clock-folds.md)。这次直接读原空间像，没有改角钟、重算旧完整场或调整参考度量。

## 为什么这个比较不依赖材料角的选择

设闭曲面有旋转参考 $g=ds^2+p(s)^2du^2$，两条被保留的硬圈为两个纬圈，参考距离为 $L$。若全曲面满足 $(1-\epsilon)g\le I\le(1+\epsilon)g$，每个下圈点至整个上圈的真实内禀距离均夹在 $L\sqrt{1-\epsilon}$ 和 $L\sqrt{1+\epsilon}$ 之间。这是全局径坐标的 Lipschitz 性及相应材料经线给出的，不要求被比较的点有相同材料角，也不要求自由环面有任何空间镜面对称。

令 $a$ 为下圈某点至整个上圈的欧氏距离下界，$b$ 为另一条跨圈路径的真实内禀长度上界。则
$$
\frac a b\le\sqrt{\frac{1+\epsilon}{1-\epsilon}},\qquad
\epsilon\ge\frac{a^2-b^2}{a^2+b^2}.
$$
即使允许任意内部重标及任意两圈角注册，也不能绕过这一必要条件。该比较是[完整转角极值定理末段](../results/R938-the-range-of-two-turning-extrema-gives-all-lengths-of-an-upward-physical-mirror-with-bounded-curvature.md)和[整圈高度层定理](../results/R938-ordered-world-heights-compare-distances-to-an-entire-marked-rim-of-any-thick-rotational-carrier.md)的直接简单情形。

若只假设真实 reach 至少为 $r$，任何实际曲面点链 $P_0,\ldots,P_n$，只要每段弦 $d_j<2r$，就有全球内禀距离上界
$$
 b=\sum_j2r\arcsin\frac{d_j}{2r}.
$$
中间短路径不需要是材料经线，不需要是镜面 geodesic，也不需要留在预选环带内；闭旋转参考的全球径坐标仍给所需距离下界。因此这项 reach 条件上界不依赖下面数值弧长积分的误差估计。

## 整个真实上圈的解析包围

保持原 $S=0.568036293251147,h=.99,H=1.2,\alpha=0.7289686567971111$ 真极盘。令其球坐标满足 $\cos\eta\cos\lambda=\cos\alpha$，$|\lambda|\le\alpha$。在 $0<h\le1$、$0<\alpha/h<\pi/2$ 下，
$$
\frac{\cos(\lambda/h)}{\cos\lambda}
$$
随 $|\lambda|$ 递减，而 $\sin(\lambda/h)/\cos\lambda$ 在非负半区递增。因此整个上圈，而非仅两轴采点，均在
$$
 |X_1|\le Sh\sin(\alpha/h),\quad
 |X_2|\le S E(\alpha\mid h^2),\quad
 H-Sh(1-\cos(\alpha/h))\le X_3\le H.
$$
浮数评估的三个界为 $0.37766399363504494$、$0.3791454556413528$ 和最低高度 $1.0543143233306582$。

原下硬圈四个角点给出长轴半径 $1.1108093794946143$、高度 $0.24823649012859839$；短轴半径 $0.3863052153758905$、高度 $0.24283017327129647$。将长侧点至上述整个盒子的距离作为下界，得到
$$
 a_{\rm float}=1.0896162764876929.
$$
四硬点见证直径下界 $2.2216187589892287$。若该像满足本题 reach$\ge D/10$，则必有 reach$>.22$。这里的硬点坐标是已保存有限 native donor 的实际函数值；本回执没有把它们追认为原连续肩定理的有向 C² 转移。

## 同一空间像上的新路径与条件 reach 链

恢复原 373 行边界 anchor 和原校准，仅在原材料角 $u=0,\pi/2$ 新建双侧合计 4 行 anchor。两个阶数使用分段 Gauss 求积，没有重复原完整场的任何一行。保存每个节点的实际空间位置、一阶导和二阶导。

| 路径读数 | $u=0$ | $u=\pi/2$ |
| --- | ---: | ---: |
| 每段 12 点实际弧长 | 1.1096661588017116 | 0.8452709175076878 |
| 每段 24 点实际弧长 | 1.1097568722720557 | 0.8452603423279430 |
| $r=.22$ 的实际短弦链内禀上界 | 1.1361981853258862 | 0.8522335853687028 |

求积网不同所得的差不是严格误差界，不能把第一行、第二行写成证明的上下界。尤其固定原材料角路径未必是精确空间镜面：第二条路径离对应垂直平面的最大实测偏离约 $0.000249$，其参数曲线曲率峰很大。它的曲线曲率不是曲面的主曲率；本回执没有用这个峰证明法管失败。

短弦链采用实际径位置 $0,.081,.16,.26,.4,.55,.7,.819,1$，所有八条弦小于 $0.2113891428937316<.44$。条件 reach 上界只用这些真实点的弦距。于是浮数门为
$$
 \frac{a_{\rm float}}{b_{\rm float}}=1.2785418166972273,\qquad
 \epsilon_{\rm necessary,float}=0.240891411556898.
$$
这比 $10^{-6}$ 远大，显示所缺的是空间几何。继续精化 49 节点／83 模角钟或在这个固定像上换一个径向参考不能消除此距离冲突。接下来改变真实端口尺度／姿态和自由空间桥，或以完整转角极值门一次排除更大的实际几何类；不重跑这两条路径或旧全场。

严格数值证书仍须给 hard 点、所用 support 点及弦长的有向位置包围，并把目标实体与这些点的精确定义连上。小幅求积差、long double epsilon、正采样 Jacobian 都不能替代这一步。

## 实际工作与可恢复数据

本次共 1386 个新高度根，最大 extended 残差 $7.951331109\times10^{-14}$，无失败根。原完整场重算 0，旧角钟 refit 0。最小已问 height-angle Jacobian 为 0.308317634383073，最小 normal-coordinate Jacobian 为 $1.073146254563606\times10^{-6}$。新边界 anchor 在计算开始及结束都保存，字节完全相同。

官方 run 47394337281，job 145255719699，attempt 1，trigger **8dce84be575b144c992734a745306b025cb67bfc**。2026-12-04 18:08:14 UTC 已完成工件上传。入口 scripts/r938_compare_actual_small_support_paths_with_the_entire_opposite_hard_circle.py 的 blob **cc91c24da59e67a33e8e9352a48528bc39125caa**；配置 computations/actual-small-support-path-distance-20261204.json 的 blob **f30c2c325cc682ef000464b372b3f61f9f8f5352**；workflow blob **d13a0bde08216291136f2e735dd76a30b5bf66fb**。依赖的全部 19 个核及 5 个旧工件均按原 SHA 恢复。

新工件 **15871297789**，203939 字节，archive SHA-256 **2fc7e26005ded3462859e99b104543874d7062b762de0e3501f4a31b52c76bb2**。

| 工件成员 | 字节 | SHA-256 |
| --- | ---: | --- |
| actual-original-angle-hard-points.npz | 1749 | dd65fe2d3b92a8fc2ccbdc0ecb74a6433a0eb87d3f236fd56f0cd4b024bf2344 |
| actual-conditional-reach-chains.npz | 3706 | 19cec433689040a9a6bcb62c74b6fa34a78973cf75720a69feb1c2358306c0c1 |
| new-real-meridian-quadrature-12.npz | 65369 | d49f1ca36830c9fab6ce21c04759cd4c0f52973876f315e10f1f40d165863d59 |
| new-real-meridian-quadrature-24.npz | 127712 | c2e312ffd3b4db582b78fd6451312aae763fddf3ba39bae69810a69ab4da7f69 |
| new-selected-real-path-anchors.npz | 2427 | 6fd8d7cb3d0caeb5e50c6b7b9d5c2dd7c0a35abf9818ff8f4985544d2ce9ac46 |
| new-selected-real-path-final-anchors.npz | 2427 | 6fd8d7cb3d0caeb5e50c6b7b9d5c2dd7c0a35abf9818ff8f4985544d2ce9ac46 |
| summary.json | 5228 | cea1af4a1e02d18f8f274853d9f28e397343d8e6595cecc2ad617ba6679c2fa3 |

科学用时 20909494111 ns，含导入外层 21607000258 ns。配置 SHA-256 **591639796ae007d35dda68360cf0667575dd7e2a380a094fe22e0ab5321dd0ef**；入口 SHA-256 **536a55da91f23a3d018ed6062221ba442515f0be7b842d98138d01a0dec1cc61**。科学数组只在公开 Actions 工件内，脚本与全部恢复参数已经在 main。

**题目尚未完成；本回执提供原像的坐标无关必要门，继续新的实际空间构造。**

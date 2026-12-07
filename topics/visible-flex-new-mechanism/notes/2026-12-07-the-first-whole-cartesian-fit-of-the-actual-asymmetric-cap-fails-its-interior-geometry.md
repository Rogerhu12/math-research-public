# 实际不等径长帽的首个整 Cartesian 拟合失败：保住硬迹不能代替内部几何

**可信度：已实际运行的数值失败；未声称构成厚 C² 帽或共同度量族。**

## 实际输入与唯一运行

本次输入是新不等内外球径 Ri=.905、Ro=.995 的实际长帽，不是先前已被材料短路排除的旧 17,507 站帽。其原有限 sites 的连续空间 reach≥.84、D<8.133239 的严格结果另见 [原隐式体结论](../results/R940-the-asymmetric-long-cap-has-whole-space-reach-at-least-084-and-its-registered-free-disk-has-no-detected-terminal-shortcut.md)。该结论并不意味着任意坐标拟合仍保留这些界。

唯一原 run **47769019944**，job **146460757125**，触发提交 `59cef3714a70718296f38ca667c68af4d6f02e15`。科学主体实际耗时 **138.191484375 s**，含 import 外层 **138774473608 ns**。没有重新计算原 Wells 体、原 donor ODE 或原全网格路径。

- 主源：[r940_fit_the_entire_actual_twisted_closing_cap_in_one_regular_cartesian_chart_with_shared_hard_two_jet_transition.py](../scripts/r940_fit_the_entire_actual_twisted_closing_cap_in_one_regular_cartesian_chart_with_shared_hard_two_jet_transition.py)，提交 `bb58685095c1df3c0ded671cd5f235b076597a29`，blob `f41ae14a1eaf5bb178228912f4716cee112e83f7`。
- 配置：[20261207-actual-twisted-free-cartesian-cap-with-one-shared-collar-atlas.json](../computations/20261207-actual-twisted-free-cartesian-cap-with-one-shared-collar-atlas.json)，blob `aaa24e839060c6ebada46ab76a0b3c9df50c1630`。
- 真实轻网：artifact **16036301874**，2,547,397 B，SHA-256 `198731077c8bac0b55c3cec567426c7c16da084910977437ad3e05d613ebd21d`；26,500 顶点、51,629 面、1,369 个保留接圈点。
- 九时两圈硬六迹：artifact **16036551772**，14,189,359 B，SHA-256 `18930a08a35b2070beb359c9fda14829807d4846f68ce320f41d7a4dda5658be`；s=.015,.030，u 为 1,024 均匀材料角，τ=πj/32，j=0,…,8。六迹是原物理 frame 的 [X,Xs,Xu,Xss,Xsu,Xuu]；不能把对存储 X 的差分静默当成这些原迹。
- 输出 artifact **16036917781**，24,689,069 B，SHA-256 `99d1a10a7438108ebe778b1ea21d7771487b9f60fa106db016f8f6eaa78d440b`。保留每一级的全部系数、固定图、原网格、九时原硬六迹和独立六阶采样场；不把大数据写入仓库。

## 同一个材料图以及它的实际条件

为了不把 Tutte 圆盘的径向坐标误作物理弧长，先用真实开领拟合固定过渡
$$
s=s_0+a(u)(\rho-1)+\tfrac12c(u)(\rho-1)^2,\qquad
v=u+b(u)(\rho-1)+\tfrac12d(u)(\rho-1)^2.
$$
所有九时都用同一组 a,b,c,d；因此没有用不同材料重参数化伪造共同 g。a<0 通过 log(−a) 保证。该做法保留原硬几何，但还需要得到条件良好的图。

实际只有 **85** 个近边顶点通过缓冲层投影筛选；投影最大误差 .000649427。拟合后 −a 的范围为 **[.1730248,4.8005038]**，二径和二角系数分别达 **501.4072**、**480.5622**；原径向回归只有 .91699 比例为负。两坐标拟合 RMS 为 .00323476、.00207346。这些数表明本次图恢复不稳定；不能把它当成可靠的曲面微分坐标。

两圈的真实位置插值与原 frame 六迹最大不相容量分别约 7.11e−9、4.99e−8；同一固定图的全部九时 Fourier–Hermite 硬六迹误差最大 **1.02045e−8**。这只是接圈误差，不能约束帽内部。

## 完整帽的实际独立几何

每一级用同一批 6,000 个原真实顶点作位置/法线拟合。工作半径 r=.817，初径上限 8.16；自由量覆盖整张补盘，没有固定小下盖。

| degree | 线性拟合位置 RMS | 拟合后最大绝对曲率 | 新几何步数 | 新几何步后 held 最大绝对曲率 | held 点径 | held 内球径 |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | .614078 | 10,121,225 | 0 | 10,121,225 | 8.86893 | 11.53796 |
| 28 | .417778 | 185,833,645 | 50 | 256,889 | 11.83516 | 14.02193 |
| 40 | .384643 | 185,723 | 70 | 96,389 | 46.81799 | 48.75547 |

独立网格轴数 65、97、145，对应 3,209、7,213、16,241 个盘内点。三个 120 次 LSMR 均达到迭代上限；不能称为已收敛插值。degree 28、40 的真实几何优化也均达到其步数上限。最后异号球缺陷约 .816998，几乎等于整个工作半径。

因此：

1. 三个实际拟合都没有给出合格的浸入、嵌入或厚帽。
2. 同一图和硬边迹的正确实现没有支付内部曲率与直径。
3. 不能拿最后那一幅畸变帽直接启动全时等距求解，也不能把原隐式体的 reach 证书转贴到它上面。
4. 不重复这个坏图的加阶/增权运行。下一表示应利用真实曲面的局部坐标和局部平滑，或先重新构成条件良好的整盘图，再实测几何；初 g 仍允许改变。

原输出标记 `entire_cap_closed_with_hard_donor=True` 仅指参数域和接圈的设计，不是闭嵌入或 reach 已通过；同一记录明确 `geometric_validity_claimed=False` 和 `shared_metric_family_claimed=False`。

完整机器摘要：[actual result](../computations/20261207-actual-twisted-free-cartesian-cap-first-fit-result.json)。

# 当前剩余数学命题

任务未完成。须在同一张连通闭材料曲面上给出对时间在空间 $C^2$ 范数下连续的嵌入 $F_t$ 和一个固定度量 $g$。全时、全材料的三个 Gram 项要满足 $10^{-6}$，全时 reach 至少为真实初始整径 $D_0/10$，全欧氏群配准后材料位移须达到 $.2D_0$，并且确有像变。数值构造须固定原物理数据、度量与时段，加密至约 $10^{-11}$，提供可复算的不足 5 MB 网格，并说明与严格存在证明的差距。

## 四转带闭球

- R1865 的真实整球已具有共同面积形式、两个活动鞍盘、整身厚度、材料与像变。但 R1873 在其初体上找到长 $<7.67$ 的真实材料路径，终带同标弦长 $8.885$，排除这张固定初度量。改变终帽位置不能增加初始路径长度。[完整几何](results/R1865-a-thick-four-turn-sphere-with-a-fixed-area-form-and-two-active-caps.md) · [长度障碍](results/R1873-the-common-area-tower-has-an-intrinsic-length-distortion-above-fifteen-percent.md)
- R1915 的另一个厚初体把全域 Codazzi、总平均曲率及两肩 Gauss 积分同时锚定在真实初始第一、第二形式上。点态 Gauss 仍缺，且一条长 $<8.4$ 的初路短于终带同标弦 $8.62$。在这张初度量上单独改善张量求解不能通向所需末态。[初锚定与实短路](results/R1915-an-initially-realized-common-metric-with-moving-saddle-collars-and-exact-codazzi-and-integral-balances.md)
- R1919 换用真实偏航鞍盘和非凸初肩。此前那对标志的初始整闭内禀距离 $>9.05$，限制在上盘内则 $>9.90$；硬件并集 reach 至少为一，$D_0<9.96$，宏观材料与真像变已付。该定理只解决一对初始距离的必要下界。自由肩仍欠定量整管以及同一初始度量的全时延续。R1923 的三字实算核了两口真实二喷；固定初体最大实曲率已超 18，两个联合优化字均未把同一整面的三项 Gram 和管径降至目标。[整闭距离](results/R1919-a-long-initial-intrinsic-crossing-on-a-four-turn-sphere-with-moving-saddle-disks.md) · [三字逐项复核](results/R1923-three-two-jet-developments-on-the-long-crossing-saddle-sphere.md)
- R1911 的有界试探形算子不约束尚未满足 Gauss–Codazzi 的发展曲面实际曲率。后续四转带候选须从实际位置核初径、局部主曲率、整闭有序法弦、硬件接缝两喷和跨时材料最短路，再把三个 Gram 项放在同一材料坐标系下审计。[自由极盘姿态试验](results/R1911-bounded-moving-shape-operators-and-free-disk-poses-on-the-raised-saddle.md) · [初始转角与路径下界](results/R1869-the-cost-of-an-initial-path-with-small-intrinsic-turning-between-opposite-four-turn-mouths.md)

## 单球的活动极帽与中环

- 在 R1808 的平衡端点输入上，R1878 得到了越过整个正曲率极区的同度量图形帽，R1890 将含真边整帽 reach 化为最大实际主曲率的倒数，R1898 给出可变的内部曲率估计。还要把南、北帽的有限边姿、材料钟和两喷同时接到同一整环，并在完整原物上付 all-pair 法管。独立给一个帽的 reach 或对每个端点分别配准都不足以解决整球问题。[极帽](results/R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md) · [含边 reach](results/R1890-the-actual-graph-cap-reach-is-its-minimum-principal-radius.md) · [内部估计](results/R1898-a-variable-interior-curvature-bound-for-the-whole-balanced-disk.md)
- R1894 的全帧反算在细网格真实世界坐标下仍有混合与角向误差，须继续完整中环开发。零某一行、形式三行正确或两个真实等距端点均不自动提供连续中间嵌入。[整环开发返回](results/R1894-joint-frame-and-free-height-solve-with-physical-position-readback.md)

## 其他入口及文献

R940/R1511 有定性的小参数闭弯，未兑现明确的厚度受控宏参数。R1678 在同一闭母上有真实无限多个首弯；R1680 的有限阶控制没有给出固定初度量上的全频收敛。R1537 的量化 S4 整球两帽仍欠共同度量，R1285 原环面还有全谱延拓缺口。各原预算及其修复义务仍保留在历史逐项清单和各结果的恢复资料中。[原逐项清单](https://github.com/Rogerhu12/math-research-public/blob/cb0d7132ca85ca7de84b0cfdfbf147cb6504f8da/topics/visible-flex-larger-amplitude/GAPS-Astra-larger-6b811939-20261207.md) · [当前进行中的数学](notes/active-session-mathematics.md) · [全部结果](results.md)

Hu 的作者稿给出平领非轴盘与固定接收体形成的真实光滑闭弯，目前未从作者构造取得与本题相同的 $.2D_0$、$.1D_0$ 联合下界。Ghomi、Qiu、Raffaelli、Zhang 构造高亏格紧曲面的非全等同度量嵌入，文中把其连续可弯性另列为问题。这两项分别提供小分支和端点的参考。[Hu 作者稿](https://hexagonmath.org/2611.00534v1) · [Ghomi 等作者稿](https://arxiv.org/abs/2611.17269)

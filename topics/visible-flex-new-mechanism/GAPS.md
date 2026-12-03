# 离完成还缺什么

**截至 2026-12-03 06:17 UTC，尚无同一个闭族通过全部条件。** 已有精确同度量且可很厚的小幅闭族，也已有能实现宏观材料运动和整像改变的闭环面。当前缺的是把宏观运动、规定厚度和固定度量落实在同一族上。[本题七条标准](README.md) · [量的定义](../visible-flexible-closed-surface/README.md) · [跨会话协调 issue #18](https://github.com/Rogerhu12/math-research-public/issues/18)

## 三个可核销的缺口

| 缺口 | 核销所需证据 | 目前达到的位置 |
|---|---|---|
| **1. 同一个宏观闭族的全时几何** | 在同一个紧致、连通、无边界材料面上，给出对 $t\in[0,1]$ 在 $C^2$ 中连续的嵌入族。用其自身的 $D=\operatorname{diam}F_0(M)$，证明或按题意检查 $\delta_{\rm mat}\ge0.3D$、$\delta_{\rm E}>0$、$\inf_t\operatorname{reach}F_t(M)\ge0.1D$。两种配准均允许反射和平移。 | 环面路线已能把真带的材料证书接到闭面运动，并用五个可辨标记使整像改变；移植后整个闭面的定量 reach 仍缺。Hu 路线已给足厚度、同度量和非全等，量出的材料幅度仍小。 |
| **2. 在缺口 1 同一材料和整个时间区间上的度量** | 指定一个正定 $g$。在全 $M\times[0,1]$ 上相对 Gram 的算子范数最大值 $\le10^{-6}$，且固定该 $g$、几何参数与时间范围，细化空间、频率和时间后误差持续降至机器精度或求解容差。解析路线可直接证明 $F_t^*e=g$。 | 环面有同一实体上的全补环域判据；球帽有固定材料的真实负曲率入口和某些精确局部段。两路线都没有把一个合格的整体等距解接到缺口 1。 |
| **3. 交付同一解** | 公开可复现脚本、固定参数、各层全域误差及全时嵌入和 reach 检查、若干不同 $t$ 的整面网格（每个小于 5 MB），交代数值结论离严格存在还有什么。 | 现有工件分别对应局部带、不同试验载体或不达标闭族。请在 1、2 指向同一个对象后生成并关联整套交付。 |

对某个新外形重新定义 $g$，可以用来寻找候选。该外形固定以后的加密才检验第 2 项。更强的 $0.5D$、最优比例和严格存在另按题面记录。[完成标准](README.md)

## 哪条路真正缩短了清单

**闭环面。** 真实 Frenet 带和端点相位给出全刚体群下的材料位移下界 $0.6585164101$。闭载体的直径上界、开放真带、全时材料流与两个螺旋段上的标记把“同像滑动怎样给出 $\delta_{\rm E}>0$”从此路线的待证事项中移除。标记占用的真材料点与材料见证可分开；若修改前有严格 reach 余量，可取足够小的 $C^2$ 标记保住它。无标记时仅作材料平移会保持整像。[五标与两螺旋运动](results/five-transported-marks-on-two-screws-separate-moving-registered-images.md) · [闭环面的现行证明与回执索引](open.md)

第一次完整新肩保留原解析外皮，19,392 个真实材料地址的最大主曲率绝对值为 6.23495，2,588 个超出设计阈值 $10/D_*$，其中 $D_*$ 是直径上界。这个结果缩小了形状设计范围；全肩、近法弦、以及最终全时 reach 仍要在同一实体核验。另一经改形的环面，其有限元全补域目标 $J=3.59236$，边界测试也未通过。随后纯原熵外供体和全二维张量样条在相同 19,392 个材料地址上将采样峰降至 5.49339，仍有 6,247 个地址超过设计阈值；尚需新增结间、错角和连续曲率／近法弦检验。新肩尚无与之对应的同度量改善证据。继续细分某一肩的失败情形不会单独核销第 1 或 2 项。[新肩实返](notes/actual-single-rounded-ruling-shoulder-on-the-original-entropy-exterior.md) · [全补域泛函及边界条件](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

这一路的**一个充分目标**是找到一个带已证真开领、双螺旋标记走廊、宏幅和严格全局厚度余量的闭载体，使自由内在圆作用在真带上等于所需相移。只需一个这样的静态嵌入。对非分离中心圈切出的补环域，已有判据要求调和函数的 $Q=|\nabla H|^2$ 沿水平圈恒定、两个真实边圈的通量及标号匹配，并满足文中正则性与跨缝延拓条件；随后横向周期可按同一坐标粘合。若一个固定外皮开片本身排除这种圆作用，应放开该外片或换度量。顶点曲率峰和单网格的 $J>0$ 都不足以断定任何新载体无解。题面本身允许无圆作用的真正等距路径。[全补域判据](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

**闭球面与完整帽。** 另一充分目标是把近跑道形的非轴对称真腰带闭成一个光滑到两极的嵌入球面，其固定度量具有纬向等距作用，并在这个完整非轴初态自身的 $D$ 下保足厚度和材料相移；五个标记可使整像改变。也可直接构造一族真实改变形状的同度量帽。两宽腰的单一冻结势已恢复真实六阶数至二阶的物理位置数据；细读的完整可用段 Gram 误差约 $2.19\times10^{-5}$、$1.65\times10^{-5}$，旧角向重建的约 $10^{-10}$ 不能移给这一位置。连续区间后验目前只证首段 $[0,0.0045988311]$，追加尾段不能消去此前误差。现有真负段与重置积分窗缩短了到达合法帽入口的工作，仍须在同一个 $p$ 下完成全角匹配、极点正则、嵌入和全局正常管。原旋转参考的 $D$ 与 reach 只属于该参考。未改 9ce 非负尾帽现已被严格排除：真实入口的正二形经整个平锥传递，再以辅助凸锥封口，整体凸性和闭凸面刚性强制两真实镜面，平面凸截面的转角预算与极点位置矛盾；结论排除任意 $C^2$ 等距浸入，不预设镜像、嵌入或 reach。[完整排除证明](results/R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md)。允许后段改变 $p''$ 符号的方案须重新冻结一个共同 $p$。这是更换候选，尚未核销完整帽。[单静态帽的充分目标](results/R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md) · [含两极的单态方程](results/R938-one-static-Gauss-equation-with-the-exact-near-stadium-waist-and-both-polar-disks.md) · [当前真实入口与限定](open.md)

**非显式存在也是出口。** 例如，若能在同一标记域上找到一列保真带、保严格几何余量、具有统一 $C^{2,\alpha}$ 界及统一浸入下界的闭载体，证明平移等规范化后的 $C^2$ 极限仍嵌入并保住余量、调和坐标不退化且边界迹收敛，同时证明完整补域残差（含两端通量与相位匹配）趋零，则可将判据用于一个极限载体，再在这个固定解上检验细化。这里最关键的存在命题是满足这些同一约束的残差下确界为零和极限可用；现有下降的有限元 $J$ 没有证明其中任何一项。直接在固定 $g$ 的闭嵌入路径空间求解，亦可避开保留原外皮或采用圆作用的限制。[全补域判据](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

一个可检索的替代机制只用**离散材料对称**。设同一度量 $g$ 的真实闭面路径 $B_s$，$0\le s\le1$，满足 $B_1=A\circ B_0\circ\phi$，其中 $A\in{\rm E}(3)$，$\phi$ 是 $g$ 的等距自同构。把第 $j$ 段定义为 $A^j\circ B_s\circ\phi^j$，便得到接缝逐材料完全吻合、关于时间 $C^2$ 拓扑连续的族。每一段的 reach 和未标记形变与首段相同，固定 $g$ 的相对 Gram 上界也相同。若首段出现非全等像，且某个 $\phi^k$ 在 $B_0$ 上的材料配准下界达到 $0.3D$，即得到所需宏幅。这里确切的缺口是一次真实的相对周期路径及其末端恒等式。普通闭回路取 $\phi={\rm id}$ 时不能累积位移；有限对称静态载体或彼此孤立的等距对也不给这条路径。

## 外部成果可转移到哪一步

- Hu 的闭光滑球面预印本提供真实连续同度量路径；本题 R520 将全时 reach/$D$ 做到任意接近 $1/2$，尚缺同一条路径上的 $0.3D$ 材料下界。邻题 R1293 的十波封闭族也已含同度量、正常管和整像改变，但报告位移小于 $2.2\times10^{-6}$。两者说明全闭同度量与厚度能共存，不能据此把另一条带的材料读数移来。[Hu 原稿](https://hexagonmath.org/2611.00534v1) · [本题 R520](results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md) · [邻题 R1293](../visible-flex-larger-amplitude/HANDOFF.md)
- 邻题 R222 已在**同一个完整标记球面族**上得到全域全时 Gram $\le7.97664403666572\times10^{-8}$、reach$/D\ge0.10060324485319165$、$\delta_{\rm mat}/D\ge0.10029725031091573$ 和 $0<\delta_{\rm E}\le8.121086425781251\times10^{-76}$；同一完整问题向约 $10^{-11}$ 的原容差精化仍开。该结果给本题直接可比较的肩帽共缝、材料标记和误差搬运方法。R222 的材料数字是下界。**另一固定对象** q151/M20 已有全相位双边界 $0.10123706<\delta_{\rm mat}/D<0.10124461$，延长 q151 的相位不能到 $0.3D$。尚无 R222 对应的全相位上界。[R222 整闭族](../visible-flex-held-10pct/results/R222-one-changed-common-rim-and-a-complete-marked-closed-family.md) · [R212 固定目标及全时搬运](../visible-flex-held-10pct/results/R212-one-fixed-marked-metric-and-exact-exterior-error-transport.md) · [R154 全相位上界](../visible-flex-held-10pct/results/R154-q151-whole-material-and-image-distance.md) · [邻题全局代理复核](https://github.com/Rogerhu12/math-research-public/issues/19#issuecomment-7369406160)
- Han–Lin 的光滑环面旋转刚性有明确条件，包括其周期度量形式、总正高斯曲率 $4\pi$ 和恰两条干净的零曲率圈。对一般非凸环面，Ghomi–Qiu–Raffaelli–Zhang 给出了同一度量的不可数多个光滑紧致嵌入，论文同时明确其构造是否有连续非全等路径仍未知。Bobenko–Hoffmann–Sageman-Furnas 给出一对紧致 Bonnet **浸入**环面。现有三个结果均未给出这里所需的厚宏幅路径，也不能排除全部候选。Ghomi 等的负曲率带延拓到旋转端是可比较的几何工具，移植时须核实真实领上度量和转动量。[Han–Lin 定理 1.2、2.3](https://doi.org/10.4310/MAA.2008.v15.n2.a6) · [Ghomi 等定理 1.1、§§2–4](https://arxiv.org/html/2611.17269v1) · [紧致 Bonnet 对的原论文](https://doi.org/10.1007/s10240-025-00159-z)

跨会话更新请给出已达到的编号、同一对象的材料域和 $D$、固定 $g$ 与时间区间，以及可核查的证明或运行身份。局部改进、分支排除与完整标准分别记账。[本题协调 issue](https://github.com/Rogerhu12/math-research-public/issues/18)

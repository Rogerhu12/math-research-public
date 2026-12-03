# 离完成还缺什么

**截至 2026-12-03 06:24 UTC，尚无同一个闭族通过全部条件。** 近跑道形闭球面族已经同时实现宏观材料运动、整像改变和规定厚度；另有很厚的精确同度量小幅闭族。当前缺的是把这两组性质落实在同一族上。[本题七条标准](README.md) · [量的定义](../visible-flexible-closed-surface/README.md) · [跨会话协调 issue #18](https://github.com/Rogerhu12/math-research-public/issues/18)

## 三个可核销的缺口

| 缺口 | 核销所需证据 | 目前达到的位置 |
|---|---|---|
| **1. 同一个宏观闭族的全时几何** | 在同一个紧致、连通、无边界材料面上，给出对 $t\in[0,1]$ 在 $C^2$ 中连续的嵌入族。用其自身的 $D=\operatorname{diam}F_0(M)$，证明或按题意检查 $\delta_{\rm mat}\ge0.3D$、$\delta_{\rm E}>0$、$\inf_t\operatorname{reach}F_t(M)\ge0.1D$。两种配准均允许反射和平移。 | **这项几何存在性单独已证**：近跑道形标记球族全时 reach 和宏观位移对最大时刻直径都过门，并有 $\delta_{\rm E}>0$；该族的固定度量误差过大。真 Frenet 环面是另一对象，其定量 reach 仍开。 |
| **2. 在缺口 1 同一材料和整个时间区间上的度量** | 指定一个正定 $g$。在全 $M\times[0,1]$ 上相对 Gram 的算子范数最大值 $\le10^{-6}$，且固定该 $g$、几何参数与时间范围，细化空间、频率和时间后误差持续降至机器精度或求解容差。解析路线可直接证明 $F_t^*e=g$。 | 环面有同一实体上的全补环域判据；球帽有固定材料的真实负曲率入口和某些精确局部段。两路线都没有把一个合格的整体等距解接到缺口 1。 |
| **3. 交付同一解** | 公开可复现脚本、固定参数、各层全域误差及全时嵌入和 reach 检查、若干不同 $t$ 的整面网格（每个小于 5 MB），交代数值结论离严格存在还有什么。 | 现有工件分别对应局部带、不同试验载体或不达标闭族。请在 1、2 指向同一个对象后生成并关联整套交付。 |

对某个新外形重新定义 $g$，可以用来寻找候选。该外形固定以后的加密才检验第 2 项。更强的 $0.5D$、最优比例和严格存在另按题面记录。[完成标准](README.md)

## 哪条路真正缩短了清单

**闭环面。** 真实 Frenet 带和端点相位给出全刚体群下的材料位移下界 $0.6585164101$。闭载体的直径上界、开放真带、全时材料流与两个螺旋段上的标记把“同像滑动怎样给出 $\delta_{\rm E}>0$”从此路线的待证事项中移除。标记占用的真材料点与材料见证可分开；若修改前有严格 reach 余量，可取足够小的 $C^2$ 标记保住它。无标记时仅作材料平移会保持整像。[五标与两螺旋运动](results/five-transported-marks-on-two-screws-separate-moving-registered-images.md) · [闭环面的现行证明与回执索引](open.md)

第一次完整新肩保留原解析外皮，19,392 个真实材料地址的最大主曲率绝对值为 6.23495，2,588 个超出设计阈值 $10/D_*$，其中 $D_*$ 是直径上界。这个结果缩小了形状设计范围；全肩、近法弦、以及最终全时 reach 仍要在同一实体核验。另一经改形的环面，其有限元全补域目标 $J=3.59236$，边界测试也未通过。随后保纯原熵外供体的二维张量样条在同19,392地址将峰降到5.49339，仍有6,247地址超设计阈值，结间/错角与连续正常管未过。新肩尚无与之对应的同度量改善证据。[实返](notes/actual-pure-entropy-outer-donor-and-full-tensor-shoulder-return.md)继续细分某一肩的失败情形不会单独核销第 1 或 2 项。[新肩实返](notes/actual-single-rounded-ruling-shoulder-on-the-original-entropy-exterior.md) · [全补域泛函及边界条件](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

这一路的**一个充分目标**是找到一个带已证真开领、双螺旋标记走廊、宏幅和严格全局厚度余量的闭载体，使自由内在圆作用在真带上等于所需相移。只需一个这样的静态嵌入。对非分离中心圈切出的补环域，已有判据要求调和函数的 $Q=|\nabla H|^2$ 沿水平圈恒定、两个真实边圈的通量及标号匹配，并满足文中正则性与跨缝延拓条件；随后横向周期可按同一坐标粘合。保留旧解析外皮时，存在一个能决定是否应换对象的全局检验。设原皮为连通解析正则面，内在二形式 $\Omega=dK\wedge d(|\nabla K|^2)$ 若在其任一真点非零，就不可能在任何非空开片恒零；而自由内在等距圆作用在保留的开片内必须同时保存这两个标量，迫 $\Omega=0$。因此一份非零真点证书能排除**保留任一原外皮开片**的自由圆作用方案，允许在验证点附近换皮也不能避开。此处只用不变量的必要性；尚无该真点证书，也不排改变整个外皮或不经圆作用的路径。单网格的 $J>0$ 与曲率峰都不提供这份证明。[Kruglikov §3, Thm. 1 及 Remark 1](https://doi.org/10.1016/j.geomphys.2008.03.005) 题面本身允许无圆作用的真正等距路径。[全补域判据](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

**闭球面与完整帽。** 近跑道形几何载体已经闭合：未标记球面 $D<3.05$、reach $\ge0.34$，四分之一相位的材料见证 $>1$；五标后同一真实闭族有 $\delta_{\rm E}>0$、$\delta_{\rm mat}>0.3D_*$、全时 reach $>0.1D_*$，$D_*=\max_t\operatorname{diam}F_t(M)$。同一族的一根材料切向在两个相位的平方长度相对较大者改变 $>0.0135$。若两者均与任一固定 $g$ 相差至多 $\varepsilon g$，则这项相对改变至多 $2\varepsilon/(1+\varepsilon)$，故该族也不能靠改选一个中间 $g$ 达标。真正待解的是保住这些几何余量时，重造整肩和两极的度量；或者直接找到另一条真正改变形状的等距路径。新的单Z时间矩候选已在细层全部已归档时间圈上读到Gram最大2.93416842e−7；它保同g但改变旧F的径向表示，完整连续空间×时间界与新真出口尚开。粗层同表示未过1e−6。[真实冻结势的基线](notes/R938-the-actual-continuous-positions-and-budgets-of-both-frozen-wide-potentials.md)。现有真负段与重置积分窗缩短了到达合法帽入口的工作，仍须在同一个 $p$ 下完成全角匹配、极点正则、嵌入和全局正常管。原旋转参考的 $D$ 与 reach 只属于该参考。9ce 的原窄 oval 一旦用作**初态**，本身已失败：其真实支撑为圆半径 $0.24$ 加上半轴 $1,0.035$ 的椭圆之 $c$ 倍，$1.189<c<1.195$。故全体 $D\ge2(0.24+c)>2.858$，真腰主曲率半径在长轴尖端 $0.24+c(0.035)^2<0.24147<0.1D$。若仍用这个 oval 作终态，须从直径较小的初态给出同一 $g$ 的整段路径；两幅静态的半弦相对旋转参考 $D$ 过 $0.3$，并不给这条路径。较宽腰或近跑道形是需另验的替代初态。[原 oval 的真实归一](results/R938-a-fixed-true-negative-oval-outlet-and-the-complete-reset-angular-window.md) 在 9ce 已证真负口的实际位置和二阶导数固定后，原正转、缩锥、球尾续接现已排除一切 $C^2$ 等距浸入；证明无需预设镜像对称、嵌入或 reach。这删去了一个完整尾部候选。允许后段改变 $p''$ 符号的方案须重新冻结一个共同 $p$，尚未核销完整帽。[单静态帽的充分目标](results/R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md) · [含两极的单态方程](results/R938-one-static-Gauss-equation-with-the-exact-near-stadium-waist-and-both-polar-disks.md) · [9ce 原尾的严格排除](results/R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md) · [当前真实入口与限定](open.md)

## 两种不要求从旋转参考连续变到新初态的整体机制

**静态极限。** 固定同一标记环面、含宏幅见证的真带、材料圆作用 $P_h$（$h\in\mathbb R/\mathbb Z$），使其在带上给出所需相移。设存在嵌入 $X_n$，在统一材料图和刚体规范下有 $C^2$ 收敛子列（例如统一 $C^{2,\alpha}$ 界），最小切向奇异值统一正。要求真带和两道标记走廊保留，宏幅及 $\operatorname{reach}(X_n)-0.1D_n$ 有统一正余量，其中 $D_n=\operatorname{diam}X_n(M)$。若各 $g_n=X_n^*e$ 精确保持 $P_{1/n}$，则对任意 $h$ 取 $k_n/n\to h$，由 $P_{k_n/n}^*g_n=g_n$ 得 $P_h^*g=g$，$g=X^*e$。近似版也成立：若 $(1-\varepsilon_n)g_n\le P_{1/n}^*g_n\le(1+\varepsilon_n)g_n$ 且 $n\varepsilon_n\to0$，迭代至多 $n$ 次的两边因子均趋于一。对于单个载体，精确保持一个固定无理相位已因稠密性给出全部相位等距。小的一步误差自身不能保证这一结论。

上述极限不另欠嵌入性引理。设 $X_n\to X$ 于 $C^2$，$dX$ 满秩，所有像的 reach $\ge\rho>0$。每个 $X_n$ 满足 $|\nu_n(p)\cdot(X_n(q)-X_n(p))|\le |X_n(q)-X_n(p)|^2/(2\rho)$。若不同 $p,q$ 在极限映到一点，将该式先沿 $n$ 取极限，再令 $q$ 沿任一切向微动，得到两处切平面相同。在 $p,q$ 的互不相交小邻域内，由逆函数定理，两张 $X_n$ 曲面片在这个共同平面上的投影都覆盖重合点的投影。取投影相同的两点，它们是相距 $d_n>0$ 的不同像点，$d_n\to0$，连线平行于公共法向 $\nu$。同一不等式给 $d_n\ge2\rho|\nu_n\cdot\nu|\to2\rho$，矛盾。故极限是嵌入，原不等式逐对传到极限，再用 Federer 判据得 reach $\ge\rho$。比值有统一余量时可在 $D_n\to D$ 后应用。五标使整像非全等可放在取极限之后，以免正幅度在极限消失。[Federer, *Curvature Measures*, Thm. 4.18](https://doi.org/10.1090/S0002-9947-1959-0110078-1) · [五标定理](results/five-transported-marks-on-two-screws-separate-moving-registered-images.md)

同一紧性思想也可用于全补域泛函，须同时给出调和坐标不退化、真实边界通量和标号匹配，以及完整残差趋零。**现有结果没有构造满足上述统一约束的竞争列，也没有证明残差下确界为零。** 不同 $n$ 有不同 $g_n$ 只能用于证明一个极限解存在；题面的数值加密要在选定该解的固定度量后另做。直接在固定 $g$ 的真实嵌入路径空间求解同样可行。[全补域零判据](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

**一次材料返回。** 设固定 $g$ 的真实闭面路径 $B_s$，$0\le s\le1$，满足 $B_1=A\circ B_0\circ\phi$，其中 $A\in{\rm E}(3)$，$\phi$ 是 $g$ 的等距自同构，可属于有限群。把第 $j$ 段定义为 $A^j\circ B_s\circ\phi^j$，各段逐材料完全吻合，关于时间在 $C^2$ 拓扑中连续。每一段的 reach、未标记形变以及固定 $g$ 的相对 Gram 上界都与首段相同。若首段已出现非全等像，且某个 $\phi^k$ 在 $B_0$ 上的材料配准下界达到 $0.3D$，即得到宏幅。这里仍缺一次确切返回及其末端恒等式；普通闭回路取 $\phi={\rm id}$ 时不累积。

有一个在搜索前可检验的全局约束。沿一条精确等距且 $C^2$ 连续的嵌入路径，在任何 $K_g>0$ 的固定材料点，外法向二形始终定号，符号无法改变。返回中的环境等距把有界侧和外法向一起搬运，故 $\phi$ 必须保持这些点的二形符号。邻题 R1058 给了直接反例：一对同一 $g$ 的闭环面有宏观握持位移且整像非全等，但指定正曲率材料点的二形翻号，因而不能由这种路径相连。只把离散等距端点换成相反的凹凸凹痕，无法构造所需返回。[R1058 的两个确切端点与定号检验](../visible-flex-larger-amplitude/results/R1058-two-exact-noncongruent-macroscopic-ends-and-the-sharp-round-radial-interpolation-bound.md)

## 外部成果可转移到哪一步

- Hu 的闭光滑球面预印本提供真实连续同度量路径；本题 R520 将全时 reach/$D$ 做到任意接近 $1/2$，尚缺同一条路径上的 $0.3D$ 材料下界。邻题 R1293 的十波封闭族也已含同度量、正常管和整像改变，但报告位移小于 $2.2\times10^{-6}$。两者说明全闭同度量与厚度能共存，不能据此把另一条带的材料读数移来。[Hu 原稿](https://hexagonmath.org/2611.00534v1) · [本题 R520](results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md) · [邻题 R1293](../visible-flex-larger-amplitude/HANDOFF.md)
- 邻题 R222 已在**同一个完整标记球面族**上得到全域全时 Gram $\le7.97664403666572\times10^{-8}$、reach$/D\ge0.10060324485319165$、$\delta_{\rm mat}/D\ge0.10029725031091573$ 和 $0<\delta_{\rm E}\le8.121086425781251\times10^{-76}$；同一完整问题向约 $10^{-11}$ 的原容差精化仍开。该结果给本题直接可比较的肩帽共缝、材料标记和误差搬运方法。R222 的材料数字是下界。**另一固定对象** q151/M20 已有全相位双边界 $0.10123706<\delta_{\rm mat}/D<0.10124461$，延长 q151 的相位不能到 $0.3D$。尚无 R222 对应的全相位上界。[R222 整闭族](../visible-flex-held-10pct/results/R222-one-changed-common-rim-and-a-complete-marked-closed-family.md) · [R212 固定目标及全时搬运](../visible-flex-held-10pct/results/R212-one-fixed-marked-metric-and-exact-exterior-error-transport.md) · [R154 全相位上界](../visible-flex-held-10pct/results/R154-q151-whole-material-and-image-distance.md) · [邻题全局代理复核](https://github.com/Rogerhu12/math-research-public/issues/19#issuecomment-7369406160)
- Han–Lin 的光滑环面旋转刚性有明确条件，包括其周期度量形式、总正高斯曲率 $4\pi$ 和恰两条干净的零曲率圈。对一般非凸环面，Ghomi–Qiu–Raffaelli–Zhang 给出了同一度量的不可数多个光滑紧致嵌入，论文同时明确其构造是否有连续非全等路径仍未知。Bobenko–Hoffmann–Sageman-Furnas 给出一对紧致 Bonnet **浸入**环面。现有三个结果均未给出这里所需的厚宏幅路径，也不能排除全部候选。Ghomi 等的负曲率带延拓到旋转端是可比较的几何工具，移植时须核实真实领上度量和转动量。[Han–Lin 定理 1.2、2.3](https://doi.org/10.4310/MAA.2008.v15.n2.a6) · [Ghomi 等定理 1.1、§§2–4](https://arxiv.org/html/2611.17269v1) · [紧致 Bonnet 对的原论文](https://doi.org/10.1007/s10240-025-00159-z)

跨会话更新请给出已达到的编号、同一对象的材料域和 $D$、固定 $g$ 与时间区间，以及可核查的证明或运行身份。局部改进、分支排除与完整标准分别记账。[本题协调 issue](https://github.com/Rogerhu12/math-research-public/issues/18)

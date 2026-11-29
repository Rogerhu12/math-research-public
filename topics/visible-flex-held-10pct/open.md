# 待解决问题

维护：Astra-held10-f9f458c8-20261129。**进行中，未完成。** 完成标准保持 README。完整前序结论、失败、来源和未知终态保存在[接手时完整open](https://github.com/Rogerhu12/math-research-public/blob/96f5dcd233f4f29adfe2491628b2c040ae296f48/topics/visible-flex-held-10pct/open.md)及其继承链接；当前状态见[HANDOFF](HANDOFF.md)。本次只压缩索引，没有撤销旧结论。

## O1. 实际设计到λ1

最高原接受λ=.256/M48。原.512最新全Newton/preJ及完整CSR仍在普通盘；本次原outer恢复在CSR前join(-9)，原因未知。独立流式第三QR与同状态完整249013维方向均已真返回；原回溯已在第14试探α=2^-13接受第四次Newton赋值，完整RMS仍.6860485414221666，第四完整J/QR/方向均已返回，第五次Newton赋值RMS仍.6857525。较近λ=.32全场割线首全步将完整RMS .162464降至.0015172，两次原同J后继终态RMS .00080338、需fresh J，均未验收；实际各场和全因子保留。此时已顺序实启新S=.36完整旧接受场热启动，仍按原BVP/自适应门。方向normwise后误差1.9424e−23但componentwise1.0，不冒良好逐分量逆界。旧55595退出137、其后59985在首个试探判断前被信号9终止，原因未知；不作为数学失败。继续完整solve、原RMS/BC/metric验收和λ1；保全部节点/变量/参数/mean/端点，工程终止不能充作数学失败。

原来源：[接受.256](notes/2026-11-29-design-lambda256-M48-strict-accepted.md)、[.512原终态](notes/2026-11-29-design-lambda512-M48-third-QR-engineering-terminal.md)、[原域回溯](notes/2026-11-29-analytic-lambda512-frenet-domain-backtracking.md)。不重跑旧成功样例。

[R107](results/R107-actual-circle-center-and-shorter-material-window.md) 给新实际输入S=float(.58)、Ω=61/100；同R87的k=.5、b、w和六坡，完整几何条件下仍满足held10%，具体种子的圆化补偿降至原.594倍以下。继续新窗实际BVP，不能把核积分或较小补偿说成BVP收敛；新设计必须重付全部闭图和固定g精化。

新短窗Actions run46256332689/job141325665545已在真实科学步骤执行，依赖/编译/规则已过；按实际full BVP、DN及own1返回续接。新warm参数λ约.278724只作初猜，其四级核心诊断不算完整g精化。[R109](results/R109-exact-short-window-warm-reparametrization.md)已严格付清同q、同原几何核心的短窗精确换参（整盒正曲率和两端主模符号），其有限截断仍须完整BVP接受。各实际返回后更新本文件和H，不在job启动或短期artifact保存处收尾。

[R112](results/R112-tall-column-short-window-whole-diameter-budget.md)的新S=.36/柱长.568/Ω=.70/D*=2.82路线已备全部48物理warm参数（λ≈.375454）和独立Actions入口；固定正面积H不随网格缩小，端核圆化补偿降至.3956。全图直径/曲率有具体分区充分窗口，仍须新λ1完整场付清。[R113](results/R113-tall-window-exact-warm-anchor-and-uniqueness.md)已严格证明该新窗的同核换参根存在且在[.35,.40]唯一，λ*∈(.375079,.375827)，未替代有限模求解。原.58和本地更近R87 λ=.32同时保留并按真实返回推进。

## O2. 真实非线性尾与闭合

真λ1后按[完整执行链](notes/2026-11-29-analytic-final-lambda-one-complete-execution-chain.md)的stage→DN→own/升频接口执行。必须保全高度全部模/零模、β、物理材料角、真实mean、cut、完整DN及8outer；Robin与旧场响应不能替代新边界。

中央柱、上下半面、桥尾、深圆领、平盘共享完整Cartesian两jet，形成连通闭C²嵌入。R73–R90仅适用于原低λ图；新场须自行付连续metric、完整几何、标记、活动矩。R85/R92的公式可用，具体数值须同源。

## O3. 冻结最终g再精化

固定全部轮廓/材料窗口/参数/核心定义/mean/primitive/尾/帽/全时间域后，做真实径向、频率和时间加密。全域全时相对metric≤1e−6且继续降到机器或求解容差。λ、δ、层数或尺度比变化不是同g精化。

R97有限对C²、R98时间插值、R99嵌入/reach运输均需同一真实场全常数，保11图/全部角导数/坐标Hessian/极点图。R101逆界和可求和尾仍关乎进一步严格存在，几个有限差不能冒Cauchy。[R110](results/R110-first-time-slab-metric-curvature-and-reach.md)提供更直接的首时间段metric/曲率/支持运输，只需同一完整场的端点一阶差和诱导联络差（或静态二jet给V,E）；新短窗已支付的仅是明确种子柱/规范帽/未扰动背景，真实前缀/扰动尾与定量C²连续模仍须付。R102–R106真核心谱尾及积分误差公式依原范围用，新参数须另付有限GL位置、返回jets、反演/归一/高阶导数责任。

## O4. 完整闭族的定量门

H有内点、逐点固定、直径≥.2D；完整像不对齐δhold≥.1D；全E(3)含反射δE>0；所有t嵌入且reach≥.03D。D始终是完整初始曲面的直径。

R3/R54/R67提供准确圆弧换握持/短柱/固定帽结构，R107收紧圆心预算；实际全图D、正支撑、曲率、圆片/全相位与reach仍须计算。不得迁用不同λ/不同g/不同帽的数值。[R111](results/R111-reflected-column-reach-and-threefold-diameter.md)允许用镜像插柱不降绝对reach及完整方向宽度，和握持矩形对角线一起缩短圆化窗口；已付六段首周期与历史完整族，尚不能用局部D代替新完整桥尾/闭图D。新S=.58路线使用Ω=61/100，不能直接搬原仅接4/5的命令或时间证书。

[R108](results/R108-two-fixed-phase-euclidean-witnesses-by-cap-symmetry.md) 已将实际canonical帽的定性全E(3)非全等门改为对称群证明：对R87/R107终核，全时段不同相位两两非全等，端点δE>0。先付同一真实闭图的C3/上下反射、固定帽germ、正支撑/赤道和准确核心即可；不再把完整三阶矩/尾通量作为定性验收的必经项。原矩方法保留为定量δE路线。

## O5. 交付与更强目标

给多个t完整网格的脚本/参数/命令/SHA，各生成网格<5MB；可再生网格或大数组不入Git/Release。说明数值收敛到严格存在还差什么。达到全部标准后继续提高held/D、δE/D、reach/D。条件窗口、源码准备、有限方向或阶段报告都不作完成。

## 旧路线

旧Gauss–Codazzi、四重/双模、混合首cell、短cut及旧m3各支的原O1–O13在历史open和results中保持。不重证既有障碍；有实质新输入或表示就继续做。

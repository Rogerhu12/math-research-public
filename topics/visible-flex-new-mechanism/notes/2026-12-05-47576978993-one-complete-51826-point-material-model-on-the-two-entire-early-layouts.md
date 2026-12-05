# 47576978993：两个完整早时布局的51826点材料谱模型

**数值有限模型结论，尚非实际非线性拉回或完成标准。**

在真正修复的首个正锚 $t=.1797180823948236$，读取 47572140893 的 early-repaired-true-two-jets-2.npz 原六迹，不重评物体。原三布局累计切点为 $[0,37297,38785,53314]$：选择完整布局0（37297点）与2（14529点），仅略去原独立标记的局部热点布局1。所有51826点都进入同一个完整模型，未抽稀；保存的 W 重构 G 与原 G 完全一致。

固定参考仍是 47568014074 的真正新初体 $g$。全83层源 bb78d1c3 中另32中央层在此锚严格消失，初体不变。

## 本次结果

769变量、103652个SOC、模型9512230个非零项。完整实际有限峰由 .11617371113517463 线性降到 .0952303875388321。原求解器67次迭代，状态 **AlmostSolved**；完整数值门值 $3.146908089668443\times10^{-8}$ 超过原 $2\times10^{-8}$ 门，故原提议未准入真实试验。

该门值来自最大驻点残差；原 primal 方程误差仅 $4.5840149731635194\times10^{-10}$，直接实际最小SOC余量 $-1.2540915528269636\times10^{-10}$。这些都是原实返读数，不能把状态改成 Solved。后续将用实际保存的 material 系数及完整 A/E 对所有原锥和直接2×2矩阵给有向有限可行下降证；不重新求同一个优化问题，也不声称最优性。

全材料盒缩放为1，归一导数各项最大值约(.190443,.097346,.279410,.188000)，保留全域范数<.69与Jacobian下界.0961及两端恒等。原 proposed 族不含未准入的非零早槽；严格证时必须从实际 solution 文件恢复真实co，不能错取全零提议槽。

两个完整布局都参加模型，不能称独立留出；其真实拉回后还需全域/全时验证、厚度与固定参数精化。

## 唯一可复现原运行

- Run **47576978993 / job 145852434669**，trigger **38d49f72a71637edd8da3118b6f8b6b9f4b71e55**。
- 源 scripts/r939_solve_the_full_early_material_spectrum_on_both_retained_complete_spindle_layouts_without_new_points.py，blob **b3cde9bb38bbe1cee509e596fb2e223e4b3fe07c**。
- 配置 computations/20261205-one-complete-material-model-on-the-two-entire-early-repaired-spindle-layouts.json，blob **d323bd84a25032092d123d4797a9d94f720c73e6**。
- workflow blob **d615f6ff1c898857842d31ac3457f002ed1652e6**。
- 工件 **15956775909**，102928468 B，SHA256 **471cebac95fb797c225f7019d59ffac419d4f3ec66722011b5a081a14464a1ce**。
- summary.json：5847 B，SHA256 **8c0e48d7df32a0b784ab8b3a44e90bf1af23ef3388e5b98db9d464f4c207ee20**。
- proposed-new-reference-nine-time-material-family.npz：2662 B，SHA256 **1d53d783d1a3e2ec67cbe43ee0e33a0fee483aaa902e2f238eb63437ad9027c4**。

实际求解45.045583150秒，科学总计50.985055830秒、外层51.282135251秒，最大子RSS1482040 KiB。新增完整模型1，几何/材料逆解/几何拟合/PDE/旧完整模型重复均0。全原矩阵、全部六迹、原布局选择和实际primal/dual/slack已存，后继直接复用。

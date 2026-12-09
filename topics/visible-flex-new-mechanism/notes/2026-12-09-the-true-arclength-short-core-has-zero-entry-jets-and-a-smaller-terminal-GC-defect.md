# 真弧长Gauss短芯的入口无投影，实际GC点残差降至1.986

## 实际执行与对象

**48213277418 / J147994652174**，trigger `32c603479296b50c61e2083cf1ef14d695460c14`；源 **57c1609b43500b8053bf26b8b78e9deaa33433af**，配置SHA-256 **1ed4b36c165195a2c6164e1ee4af8ac8448e4ee5e08693391b0ac00cc21d96e0**。新演化47.276272011秒、后处理/新点缺陷8.728638079秒，总科学56.013900795秒，含导入56.446902678秒。

工件 **16241956811 / 235147401 B / SHA-256 38fa24dd1890fd2a7ca1d86d81f3a1f7e16ae0d4e64e04b4dca8865bcedb28e2**。全部留在原生工件，未把大数组加入题树。

实际直接六喷 **d1b9aaf6d107df7452a01c211ea57ec544cf21d831729f476edad10f1116b5b3**；由其定义的同源Fourier位置芯 **3e8d96dc3007e2d62d22ef9b7bdf3409668c31f6aea6c960c9c75e8211491d80**。完整数及文件名见[原生报告](../computations/20261209-actual-true-arclength-Gauss-short-core-result.json)。

## 已实际改变并核对的输入

[新计算坐标](2026-12-09-a-new-short-core-uses-the-true-entrance-arclength-Gauss-coordinate-and-only-density-deviations.md)采用真实入口 ξ=s0/R、jmap=RκΓ，只保存守恒密度偏差P−R及射线偏差ξ−u；射线入口曲率直接评价。131072 Gauss点、16384材料射线、80深度格、320步。

入口六个修正喷为 **[0,0,0,0,0,0]，没有投影或静默归零**。实际jmap均值.9999999999999998，周期误差峰2.1316282072803006e−14。独立一阶材料变分缺陷1.4704464735129e−12、两个二阶缺陷5.354527253560234e−9 / 7.990612857462734e−10；这些仍不是连续误差界。

## 7864320个新点的自身缺陷

| 项 | 实际峰 |
|---|---:|
| r/s 范围 | .9582124616687236 至300.00104016777493 |
| B | 41768.92651453684 |
| GC残差 | **1.985558136094795** |
| frame | 9.03636877407751e−9 |
| first x / position z | 9.335100152841143e−14 / 2.111322099306538e−14 |
| second xx / xz | 2.537465383227472e−10 / 5.7554036638854614e−11 |
| second zz | **6.389677635418953e−9** |

相对于前一个同源Fourier位置对象，GC峰约降128.3倍，frame/zz约降258.5倍。GC峰仍在末格z=.01996875、u=3.6787735507或2.6044117564；frame/zz峰也在末格过渡区。全剖面SHA-256 **b27fd970f3585dd3f2011fd3cc14ab9ce5180f9ddc6c5510d2ac112dc6a06cec**，地址 **306d123c4b80dd3059f385ca33dd6b8e818bfa846ea1eb46c1c06957fc9acb15**。

有限GC绝对峰还不能直接给真解距离。应按[可达区间权定理](../results/R940-reachable-interval-weights-control-the-local-Gauss-Codazzi-and-physical-twojet-error-without-a-weight-gradient-penalty.md)支付ρ/W、局部分母和全部框架/位置缺陷的全胞界，不能把此表当成已完成证书。

## 交叉第二型的近似系数约定

前述各次点诊断统一使用旧源72216e9中的
\[
\widetilde k=\langle X_{xx},N\rangle/J^2,\qquad
\widetilde m_{\rm old}=\langle X_{xz},N\rangle/J,
\quad\widetilde n=(\widetilde m^2-d^2)/\widetilde k.
\]
其导数、GC残差、frame缺陷及位置代数缺陷均按这一选择计算。误差桥允许任意近似系数，因此这些仍是该近似选择的有效点测量，原旧1ppm Gram证也完全独立。

但在目标 g=J²dx²+J⁻²dz² 下，目标正交基为(∂x/J,J∂z)，其第二型交叉量是**不除J**的坐标量
\[
\widetilde m_{\rm natural}=\langle X_{xz},N\rangle .
\]
只有实际Gram等于目标g时，才能再称它为实际物形的正交第二型。新的[自然交叉量缺陷模块](../scripts/r940_natural_cross_form_fixed_material_GC_defects.py)按此量和其真正x、z导数评价。原旧proxy与新量满足m_new=Jm_old；J−1虽小，但仅此值界不能独自推出残差差界，导数项也须计入。下一加权核验使用明确的新定义，不回改旧工件或伪造旧报告。

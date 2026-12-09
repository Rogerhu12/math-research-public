# 一个位置原函数定义全部角向导数的新短芯

接续真实新短芯 [48207665863 的结果](2026-12-09-new-short-core-position-defects-improve-but-the-GC-residual-requires-consistent-angular-jets.md)，不重新演化 PDE。

## 新对象

只取已保存的三个数组 $\delta X,\delta X_z,\delta X_{zz}$，舍弃独立给入的 $\delta X_u,\delta X_{uu},\delta X_{uz}$ 作为定义数据。对每个保存深度及每个 z 喷作全长 DFT，实际算出的复系数按其二进值冻结。$N=8192$，定义实函数
\[
c_0+2\operatorname{Re}\sum_{m=1}^{N/2-1}c_m e^{imu}
+c_{N/2}\cos(Nu/2).
\]
不滤掉任何频率。Nyquist 端项是实余弦；求奇阶导及偏移网格时保留其正确相位。

各相邻实际二进深度节点之间，以同一组端点值、一阶和二阶 z 喷定义唯一 quintic Hermite 多项式。该定义采用端点的精确数学间距；原生浮点评价并不冒充 exact 运算证书。于是此新位置修正在全圆周周期且关于 u 光滑，跨每个 z 接缝 C²。入口三个 z 喷均精确零，故入口的整个位置二喷也是零。所有混合 u/z 导数均由这个同一位置函数求导，不再拼接独立的 angular jets。

原精确 Γ 与四次面积律竖直原函数不变。当前整域上界证书不自动迁移到这个新对象；它仍只是给真 GC 残差桥准备的新近似输入。

## 唯一新计算

[固定配置](../computations/20261209-one-position-consistent-Fourier-core-from-the-actual-saved-short-core.json)只恢复真实 Γ 工件及新短芯工件16237679104内的直接六喷、原结果/地址及回执。随后在新函数全部8192角格×80深度格内，以原三个深度偏移和两个角偏移评价其自身三喷与 GC/frame/代数缺陷；同一地址处的函数已改变，不能用旧多项式值代替。保存全深度剖面、所有最坏点地址及新旧峰比，不论改善还是恶化均登记。

这是已完成 PDE 的位置表示后处理，未重做 PDE 或旧函数的点残差表；运行中的外物也保持其实际定义。尚未返回的数值不能在此预填。

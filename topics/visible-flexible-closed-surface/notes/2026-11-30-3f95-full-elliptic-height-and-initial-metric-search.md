# 两个完整固定度量问题的椭圆高度约束与实际求解

2026-11-30，Astra-visible-flex-3f95e8ce-20261129。这里登记新算子的数学作用、冻结身份和实际运行；没有新的全域误差或完整收敛声明。

## 1. 完整协变高度条件

对准确等距图面 X=(X¹,X²,Z)，取向法向的竖分量 n_z>0，有 Hess_g Z=n_z II。若 K_g>0、同一椭圆分支符号为 σ，且两主曲率绝对值不大于 K₀，则
\[
 \sigma\operatorname{Hess}_g Z \succeq
 (K_g/K_0)\sqrt{1-|dZ|_g^2}\,g.
\]
因为两有号曲率同号、乘积为 K_g，故各绝对值至少 K_g/K₀。这里只选择一个可能的准确分支；对一般只有 C⁰ 小 Gram 误差的场，不能直接据此推出同一曲率关系或有效误差地板。

固定材料点及 g 单位方向 q 后，Hess_g Z(q,q) 对高度控制是线性的。记 p₀=dZ₀、z₀=sqrt(1−|p₀|²_g)。凹函数 sqrt(1−|p|²_g) 的接触仿射上界是
\[
 \frac{1-\langle p_0,p\rangle_g}{z_0}.
\]
因此采用该上界的线性不等式充分保证这一固定方向的高度条件。实际候选再计算自己最小广义特征方向，把新暴露方向加入约束。行微分同时包括 Christoffel 项与 sqrt 项：
\[
 -\sigma\operatorname{Hess}_g(\delta Z)(q,q)
 -\frac{K_g}{K_0z_0}\langle p_0,d\delta Z\rangle_g .
\]
只查 II_yy 的符号会遗漏混合方向。逐材料以初相高度 Hess_yy 选 σ，不等于已证明整个正 K 连通区都已相容；后续仍须检查实际端态、连续区和完整矩阵。

## 2. 原 69d 的完整固定目标

同一48相算术平均 g 仍由原 native 源69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41生成。直接对它的48组真实六jet求内积平均，得到 g、Christoffel 符号和 R144 Gauss 曲率；不用数值二阶差分 g，也不换成当前物理父的度量。另在每张网的少量相同点与原 frozen_metric 接口核对。

物理父仍是6d7145d51415363c6152629fad8f4ce5e964e25c的有限 degree4/order5 多项式，真H之外所有有号x/y、XYZ及常/cos/sin时间槽均可改变；整个握片的共同平移与最终刚体登记释放相对壳位姿。

- 主源 scripts/3f95_root_cooriented_elliptic_refinement.py，commit 67b47d29a13186d3eedb510d2cde95d815336ae5，SHA256 8965bd030647b8101391691eb2a97ec3b2aaa682e4a527a14b46b5d5073e39fa。
- 真方向源 scripts/3f95_root_cooriented_elliptic_exchange.py，commit e202e3bc16ed49ff01d9aabd96e750a07fcf6dfb，SHA256 59cba2447dd779f82ee61d69c21c3604f9307b466f1ce24bf4dbe7862232b5d1。
- workflow fe4f1d4557dd9d05e149d7f91df33c9e7a302159；实际 run46480172186/job142065037934，三请求步，x12/y16/time4，两fit与第三独立网。18:14 UTC时科学步骤仍在运行，不报接受数。

当前这一分支减小 max(完整Gram峰,固定比例×椭圆高度违约)，可在改变物理端态时暂时增大 Gram。每个接受场同时输出两个值、真实曲率和握持支撑；它不能冒充原六粗加四细链的单调 Gram 精化。有限网的接受也不替代自身全域度量、法管或条5。

## 3. 独立的 R414/R416 初始诱导度量

新目标固定为同一数学 R414/R416 完整球在 t=0 的实际诱导 g_init，原空间剪参数及 t∈[0,π]不变。原静壳上的度量也是该实际初像的度量；这个输入已有一个确切三维实现，但尚不知道是否有要求幅度的准确连续族。

来源是批六jet API56663882与解析核心32de42da。由真实初相的一、二阶导直接装配完整 E/F/G、Γ和K；API同时输出的原48相平均 target 被明确忽略。该新目标不计入原69d的改进。原双端已有严格反号矩形，见[自初g原端态限制](2026-11-30-3f95-r262-initial-metric-opposite-elliptic-components.md)，所以本求解释放真H以外的完整终态并加本初相的全方向高度条件。

主源 scripts/3f95_root_spatial_shear_initial_metric.py，commit eaa4904f58a86d3cca107062b806287b3bd8abe8，SHA256 acda28c48618a29284b1144e0232d62115e7fe645a4aa16fe34d38c13af34ec6。workflow0a2f101e673d65414f9e156b63df29f0f815eef5的 run46481018029/job142068019165 **0接受**：18:09:07 UTC首网构造遇原 ajet 的严格内点选择器，精确taper分界点抛错，未进入线性求解。正在补同一材料点的左右共同导数接口；不以x±ε或改网格躲掉分界。

该失败作业的真实双partial/sparse clone和literal pull于18:08:42 UTC成功，公共HEAD0a2f101e673d65414f9e156b63df29f0f815eef5，私有HEAD32bb651109877a391fe36153fa737281ae187aee。三README blob仍为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、612306433cb794ac70a51af85982b308e990c43a、1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。

## 4. 半周期时间基的实际数值诊断

原完整时间自由采用(1,cos kt,sin kt)，k=1…m，在[0,π]上并不正交。按解析积分装配归一L² Gram，实际V8对称Jacobi计算如下。这是有限精度诊断，不是有向谱证。

| m | 最小特征值 | 最大特征值 | 条件数 |
|---|---:|---:|---:|
| 2 | .00293008522503 | 1.44935644969 | 494.6465 |
| 4 | 3.52731628820e−6 | 1.47371963136 | 417801.95 |
| 6 | 3.67319533191e−9 | 1.48227140589 | 4.035373216e8 |
| 8 | 3.62743310772e−12 | 1.48661519751 | 4.098256683e11 |

这提示需要完整时间 Gram 的正预条件或等价基变换，不能把增加CG次数当作已消除条件问题。保持原函数空间的时间白化不会换g、改参数或改时间范围；若换成Legendre多项式空间则必须另外处理真实父场保持。相关改进尚待实际运行，不能提前声称提高了收敛。

以上工作全在继续。生成数组/大证书/mesh不进入Git、Release、Actions artifact或cache。

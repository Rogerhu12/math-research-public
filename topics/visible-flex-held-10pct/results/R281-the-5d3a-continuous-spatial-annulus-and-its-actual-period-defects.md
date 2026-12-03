# R281 — 5d3a 自身连续空间环的全格证与真实端圈转角

**状态：已证明。** 对 [R278](R278-analytic-common72-original-cap-and-shoulder-return.md) 的同一完整共同输入 **5d3a**，构造了自己的 626 格有限 $C^2$ 高度场和零空间周期的三维发展。整个 $9/500\le r\le1283/5000$、全部材料角上，原度量的相对谱误差小于 $3.430473\,10^{-12}$。其绝对主曲率小于 $.58109590$，竖法向大于 $.99675631$，相对于共同实验室原点的支撑大于 $1.18677014$，位置范数小于 $1.27792199$。

本条还对同一连续场的两个完整角积分作有向包围。外圈平均连接缺陷在 $[-1.717103,-1.696917]\,10^{-13}$ 内；它与旧 $1152\times256$ 有限差分返回约 $-2.9238999\,10^{-11}$ 的读值显著不同。旧返回的该数不能作为后续真实空间桥的固定误差下限。第 7 节另付该输入自己的完整外 Cauchy collar 及准确 Frenet 二阶端口；内深帽、两条桥、整肩和全闭族的其余步骤继续分别支付。

## 1. 固定物理身份与新有限场

完整八字段 canonical SHA-256 保持

`5d3ab4ab68defa275c98890705b79f634a501a5220480043f9003f1af3662983`。

原 raw、固定 13 窗口度量、六极控制和共享肩控制的 SHA-256 依次为

| 原输入 | SHA-256 |
|---|---|
| raw | `9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7` |
| 原 13 窗口 | `acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5` |
| cap 控制 | `852b6c3ddeb41856a20e728f44bb8d3111aaf16bd7b5f11ebdef72293226cff2` |
| shared 控制 | `d8b60757d5287fe379e4059f822c152af528c705e96ff0030629c5de96926818` |

旧收敛场 `field.json` 的字节 SHA 为 `2d7b1dd842a546ea3db22cb90012c4861e0eaf1e0be5bb63f6150f07a48e9946`，报告为 `96f578d78a712b29c92d3b41b2c35982c26a749dc06148ad396cede5fd213737`。它只作为初值。用其余高 $256$ 角点提取 97 个余弦系数，在原窗口对齐的 `joint_common_positive_annulus.nested(2)` 准确有理网格上以七点 Lagrange 多项式产生初值，然后重新解原完整五次配点方程。全部内部高度、所有节点的一、二阶径导数参与返回。每格的节点和两个 Gauss 径点都使用原全角方程；原角平均块只是迭代预条件器。

两侧固定高度词不变：内侧来自同六极 `inner` 的所有非零高度字，外侧保留原求解入口的全部 192 阶高度字。内余高均值仍准确为零，没有借用 988d 的均值修正。原 Cauchy 的 224 阶字及全部原 Cartesian 边字也保留在输入中，供下一接口比较；这里未把高度截断后的函数冒充完整外 Cartesian 端口。

定义新的真实有限函数

$$
 Z(r,\theta)=Z_0+\sum_{k=0}^{96}z_k(r)\cos(2k\theta),
$$

其中每格 $z_k$ 是由两端三个保存的 binary64 字及准确有理格宽定义的**准确五次 Hermite 多项式**。$Z_0$ 是本条六极端口的原均值字。相邻格的三个 jet 相同，因此 $Z$ 为全局 $C^2$ 函数；所有角导数均存在。网格恰在原窗口支撑端点分开，未使用另一条曲线的度量或连续余量。

保存后节点 jet 的 SHA-256 为

`c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e`。

最初内存对象打印的 `c16b60af...` 包含负零，保存 JSON 后的字节身份以上述 `c31794ac...` 为准。把保存对象第一节点高度行的 91 个零仅恢复负号，恰好重现完整内存 hash `c16b60af326106b3a0832a343454a119c25acf75592277435b345a619b8f3adb`；没有改变任何非零字。入口的 `saveTrial` 此后明确检查保存前后每个字，只允许 `-0` 变 `+0`。端口元数据已从保存后的字段重新读取，不用内存 hash 指称另一个文件。没有为修正这一元数据重复非线性求解。

## 2. 整个原方程的连续包围

采用 [R261](R261-spatial-annular-refinement-from-the-original-Darboux-residual.md) 中的记号

$$
 g=E(r)dr^2+r^2d\theta^2,\qquad
 D=1-Z_r^2/E-Z_\theta^2/r^2,\qquad
 F=E\bigl(\det_g\nabla_g^2Z-K_gD\bigr).
$$

对本条保存字段的 **626 个闭格全部**调用原 R243 有向多项式核 `joint_positive_annulus_guard.measure`，参数为一材料半周期 1024 角节点和 128 径向 Chebyshev 子分。该核先构造完整有号分子，保留全部乘积及原 13 窗口项，再使用已证明的有限多项式 norming 余量和浮点运算上包络。从这些整格上界得到

$$
 \sup|EF|<1.199339\,10^{-9},\qquad
 |\nabla_gZ|<.080637778<.083,\qquad
 1\le E<1.004117797<1.005.
$$

每格的凸向角 Hessian 下界也为正。新有限配点原行在节点上的峰为约 $1.563403\,10^{-11}$，这只是生成算法的终点记录，不拿它替换上述全域上界。完整有号行的 binary64 字序 SHA-256 为

`3bfe0f9616440097440bcfc60bc5bf0affcebd0fd2088da64822f77f48492a60`。

平均连接使用同一真实有限角函数

$$
 \Omega=\frac{1+s\,t_\theta/(1-t^2)}{\sqrt{E-s^2-Et^2}},
 \qquad s=Z_r,\quad t=Z_\theta/r.
$$

`endTurns` 的完整角积分保留解析分母尾和有向开方。以 $\sigma(r)=\langle\Omega(r)\rangle-1$ 记其结果，整数端点除以 $2^{240}$ 后给出

$$
 \begin{aligned}
 3.1139799\,10^{-13}&<\sigma(9/500)<3.1339821\,10^{-13},\\
 -1.717103\,10^{-13}&<\sigma(1283/5000)<-1.696917\,10^{-13}.
 \end{aligned}
$$

原始整数端点见生成的 `continuous-spins.json`。这些不是只在四分之一端点评价的普通浮点数。

## 3. 实际三维发展、全部 Gram 项及嵌入

定义

$$
 l=\sqrt{1-t^2},\quad L=rl,\quad A=-st/l,\quad
 B=\sqrt{ED}/l,\quad c=(A\Omega-B_\theta)/L.
$$

在内圈把 $\Omega$ 的平均值准确去掉以设定角相位，然后沿原材料半径积分 $\gamma_r=c$ 和 $Y_r=AT+BN$，其中 $T,N$ 为该相位的正交水平标架。初始水平中心按同一半圈积分的反对称条件选定，三维图为 $X=(Y,Z)$。这正是 R261 的解析构造；由于全部量为 $\pi$ 周期，$Y(r,\theta+\pi)=-Y(r,\theta)$，所以空间闭合是准确恒等式。去掉初始平均值的代价保留为 $v(a)=-\sigma(a)$，没有将非零连接缺陷说成零。

R261 的逐格曲率恒等式和真实径积分给出

$$
 |c_\theta-\Omega_r|\le1.011r f_i,
 \qquad \partial_r(Y_\theta-LT)=v(BT-AN),\qquad
 |BT-AN|<1.003,
$$

其中 $f_i$ 为本条该格的 $|EF|$ 上界。$Z$ 在片界为 $C^2$，连接及误差连续，所以跨格积分没有点质量。对 $[u,u+h]$，从当前上界 $v_i,e_i$ 使用准确有向递推

$$
 \begin{aligned}
 v_{i+1}&=v_i+1.011 f_i h(u+h/2),\\
 e_{i+1}&=e_i+1.003\{v_i h+1.011 f_i(uh^2/2+h^3/6)\}.
 \end{aligned}
$$

本条 626 格的实际值满足

$$
 \sup|v|<5.436375\,10^{-12},\qquad
 x=\sup|Y_\theta-LT|/r<1.143491\,10^{-12}.
$$

实际径向向量的平方范数准确等于 $E$，其他两项和谱误差依次满足

$$
 g^X_{rr}=E,\quad
 \frac{|g^X_{r\theta}|}{r\sqrt E}\le x,\quad
 \left|\frac{g^X_{\theta\theta}}{r^2}-1\right|\le2x+x^2,\quad
 \|g^{-1/2}(g^X-g)g^{-1/2}\|_2\le3x+x^2<3.430473\,10^{-12}.
$$

这控制所有材料点的三项真实空间 Gram，不只控制高度方程。在新场上已逐项核实 R261 嵌入证明所需的 $E<1.005$、梯度 $<.083$、凸向角 Hessian 为正、$|v|<10^{-9}$ 和 $x<2\,10^{-11}$。因此同一总变差论证给出每圈水平极角导数正、次数为一，以及正的水平径角 Jacobian；固定水平极角时半径严格随材料半径增加。整个闭环域为嵌入图。通用位置因子 $|Y|<1.02703r$ 也由这些**新场已验证的假设**推出，不从旧 988d 位置表移借。

## 4. 全环的二阶几何

沿用 [R268](R268-support-and-covariant-curvature-of-the-marked-positive-annulus.md) 已证的协变 Hessian 与真实第二基本形式比较恒等式，但把全部系数重新取为本条保存字段。每个余弦模式在 $g$ 正交标架中的三条径向系数是

$$
 \frac{z_k''-p z_k'/(rE)}E,\qquad
 \frac{2k(rz_k'-z_k)}{r^2\sqrt E},\qquad
 \frac{rz_k'/E-(2k)^2z_k}{r^2},\qquad p=rE'/2.
$$

对每格按真实有理 Hermite 多项式展开，使用该格原 $r,E,p$ 的有向区间，转成 Bernstein 系数并对全部 97 模式求和。先在同格内取两对角界的较大者加非对角界，再取全部格最大，得到

$$
 \begin{gathered}
 (H_{11},H_{12},H_{22})_{\rm abs}
 <(.481456853,.074913579,.504176380),\\
 \|\nabla_g^2Z\|_{g,\infty}<.579089958,\qquad
 |\nabla_gZ|<.080478818.
 \end{gathered}
$$

最大 Hessian 格是第 0 格。由本条的 $F,v,x$，原全角频率界 384 及梯度范围，R268 的角 Bernstein 比较给出

$$
 |v_\theta|<1.588891\,10^{-8},\quad
 e_{r\theta}<3.664542\,10^{-10},\quad
 e_{\theta\theta}<8.917075\,10^{-7}.
$$

将这些新上界代入同一真实法向投影公式：

$$
 \max|\kappa_i|\le
 \frac{.579089958/\sqrt{1-.083^2}+e_{r\theta}+e_{\theta\theta}}
 {1-3.430473\,10^{-12}}<.58109590.
$$

单独有向计算（未先用显示十进制替代端点）给出

$$
 1.2119102495<Z<1.2504532830,
$$

并由 $n_z\ge\sqrt{1-|\nabla_gZ|^2/(1-\varepsilon)}$、$\rho=1.02703b$ 及

$$
 X\cdot n\ge Z_{\rm lo}n_z-\rho\sqrt{1-n_z^2},\qquad
 |X|\le\sqrt{Z_{\rm hi}^2+\rho^2}
$$

得到开头的法向、支撑和位置界。显示二进制上界转回有理区间时统一加了 $10^{-12}$ 相对放宽及 $10^{-40}$ 绝对余量；不会把下舍入的显示值当作准确上界。

## 5. 旧返回、新连续场和后续接口的区别

R278 的同一 $5d3a$ 保存返回具有普通数值读值

$$
 \sigma_{\rm FD}\simeq-2.923899897675761\,10^{-11},\qquad
 \Delta\phi_{\pi/2,\rm FD}\simeq-4.5928511751189704\,10^{-11}.
$$

本条不是在该数组上多取角节点。它从该数组继续，改在真实窗口对齐的连续五次空间中返回原完整方程，再付全域残差。新的外 $\sigma$ 包围与旧数值相差约两个数量级。这个差异说明旧回代的转角读值包含明显的离散连续缺陷，不能直接把旧读值解释为本输入所有后续桥的误差障碍。这里也没有把新 $\sigma$ 声称为某个尚未验证的精确非线性解的转角。

新保存场相对同原 Cauchy Neumann 字的系数二范为 $9.2186914176\,10^{-9}$，系数一范为 $3.9626954112\,10^{-8}$，一次角导系数一范为 $4.3720493014\,10^{-6}$。这些是有限词的诊断，不代替完整空间位置、三组径导和全部角导的桥误差。内侧相对同六极 Neumann 字的系数二范为 $4.2516400772\,10^{-11}$。后续 joint 响应应使用这张连续场的真实线性化，而非把旧有限差分平均块当作其完整 Jacobian。

## 6. 源码、执行及保存身份

本次在 `geometry-v4` 于 2026-12-03 UTC 用 Deno 2.9.6 / V8 `15.0.245.2-rusty` 本地执行。必要控制字已在 R278 的 `parameters/common72-analytic-r256/`。原已付场只读；没有重新求解它的 $1152\times256$ 方程。

| 对象 | SHA-256 |
|---|---|
| `common_5d3a_spatial_annulus.cjs` | `0e06fbcad03f4d92086fab21c14a2489c0350ba1584e142cc5d3d6ed47f88f86` |
| `certify_5d3a_annular_geometry.cjs` | `29858a6d04a487084dc667e2b018828b2a5ac19b6bcbb138103acede2232ac5f` |
| 完整 `quintic.json` | `8726381086a2d3ae0562d4516ac80efee455aa80dbc87863305fb779cdd5c003` |
| 保存后 `edge.json` | `e5037522c5a6382ee4622b41edb840822a4893f5e8da0cf5bf275e5529edd16e` |
| 完整行 JSON | `b50e4fded5d2e0668dadcf866b829e20bb7ddc1b37d3e1a4b40478c921fd3b47` |
| 完整角积分 JSON | `34d22b112c3f57fe5076e9be062ebb62347e621b6c5283af2e92522b42131599` |
| 全环空间证 JSON | `85229cdba678e2832ca0cbb19a239cf629af0d05ceace6546361cc2efabc82e5` |
| 全环几何证 JSON | `e2a8af81d1b7ae3ffb282830cb2b9ab1f18c9785691e91e75c6c5b5ba1c7ac8c` |

命令为 `common_5d3a_spatial_annulus.cjs seed PAID OUT 2`、`return PAID OUT`、`verify PAID OUT`，然后 `certify_5d3a_annular_geometry.cjs PAID OUT`。`PAID` 是 R278 保存原场和完整边端的目录，`OUT` 是独立输出目录；`edge` 动作只从已保存有限场重建端口元数据。两个入口均逐项绑定原 raw、原度量、共同控制、六极控制及已付场身份。数组与计算输出只作压缩执行工件保存，不进入 git 或 Release。

## 7. 同一 5d3a 的整个外 collar 及准确 Frenet 端

从上述完整新 raw 出发，`replay_5d3a_finite_collar.cjs` 调用原 Cartesian Cauchy 方程，参数为 1024 原角节点、224 动力谱阶、径步至多 $.000035$、输出 256 角阶及格宽至多 $.00045$。得到 $b$ 到原准确 $R$ 的 90 格有限 Cartesian 场，三分量均保存位置、一阶和二阶径 jet。内端在准确 $b=1283/5000$ 上从原首个有限格严格限制，包含它与保存 binary64 左节点的差；没有把浮点端点当作准确半径。

对这张新字段逐格应用 [R260](R260-a-complete-finite-cartesian-collar-on-the-shared-988d-curve.md) 的通用有理 Gram 展开：完整 Laurent 卷积形成三项有号分子，原度量由准确 13 窗口多项式扣除，径向 Bernstein 界覆盖每个闭格，全部非零角系数以 Wiener 和收费。直接 Hermite 基函数读回仍与卷积在四个指定格逐项相等。全部 90 格所得最大相对谱 Gram 界为

$$
 \varepsilon_C<2.053377\,10^{-13}.
$$

同一实际系数独立给出

$$
 \begin{gathered}
 K_C<.63220012,\quad\eta_C<.003091499,\quad n_z>.9953912477,\\
 X\cdot n>1.1823952060,\quad |X|<1.256502083,\quad
 \det(Y,Y_\theta)/r>.2556680626.
 \end{gathered}
$$

其中 $\eta_C$ 是相对于水平材料恒等图的微分误差。支撑、极角正性和水平 Jacobian 的论证只用这些新系数；原宏曲线的旧数值未进入本次界。

再用 [R263](R263-the-complete-finite-collar-meets-its-unprojected-frenet-two-jet.md) 的完整有理 Wiener 端口公式，对此 **5d3a 自身**的未投影 Frenet 位置及两阶径导与有限场外端作差，在原 $1/100$ 物理宽度中以三个 Hermite 核提升。所有原始边字参与差值，修正于 $R-1/100$ 以前恒为零，因此准确内端 $b$ 及其两阶 jet 保持同一字段。实际提升得到

$$
 \begin{gathered}
 \|\delta X\|<1.292693\,10^{-16},\quad
 \|D\delta X\|<3.152399\,10^{-13},\quad
 \|D^2\delta X\|<8.791625\,10^{-10},\\
 \varepsilon_{C,\rm lifted}<8.358175\,10^{-13},\qquad
 K_{C,\rm lifted}<.63612721,\\
 n_z>.9953343026,\quad X\cdot n>1.1823952060,\quad
 |X|<1.256502083,\quad\det(Y,Y_\theta)/r>.2556680626.
 \end{gathered}
$$

完整新 collar 与准确外 Frenet 二阶端已经付清。本节不把 $b$ 处两张各自已证的图自动视为同一图；它们的实际空间位置、两阶径导和所需全角导仍由后续接口和桥计算连接。

| 本节对象 | SHA-256 |
|---|---|
| 新入口 `replay_5d3a_finite_collar.cjs` | `b823cb5aff4bb8ac12cd59a61e2d7700e50a45703cd49c008a3a7d582144df0f` |
| 完整 90 格场 | `61415eb7f9b3630c3060640f8e7584bafd9402fcd2520df769a3c0c56e12cfa1` |
| 全格 Gram 与几何 | `cd8aabd7fcedf1fd83ceea63e088f7323759efa1ee9ecda61f999cbb8831c888` |
| 完整 receipt | `cbb0a9f7f24d9b8daa002783e99690549adf92bdbc5070355504b158010862e8` |
| 准确 $b$ 限制端 | `521b29964bfe706e75d7af82e61ad730b53c260ed6fdf080be99f68c977b0214` |
| 完整 Frenet 提升 | `3d7d181847c6c4cf3c3529f1a95584e8e92673ecff9da036721f667c43008a38` |

复现入口依次为 `replay_5d3a_finite_collar.cjs build PAID COLLAR`、`verify PAID COLLAR`、`lift PAID COLLAR`。源与控制字进入仓库，字段、准确系数及报告保留为生成工件。

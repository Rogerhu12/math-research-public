# R285 — 同一 5d3a 空间环的有号全格传播

**已证明。** 对 [R281](R281-the-5d3a-continuous-spatial-annulus-and-its-actual-period-defects.md) 的同一 626 格高度、同一原固定标记度量、同一初始相位和同一零空间周期发展，在整个
$9/500\le r\le1283/5000$ 及全部材料角上，有

$$
 \|g^{-1/2}(g^X-g)g^{-1/2}\|_2<9.216726\,10^{-13}.
$$

真实发展与该半径的局部零均值角原函数之间的相位差满足

$$
 |\delta|<1.948741\,10^{-14},\qquad
 |\delta_\theta|<2.852472\,10^{-14},\qquad
 |\delta_{\theta\theta}|<9.596634\,10^{-14}.
$$

径向度量分量仍准确等于原 $E$；空间周期仍准确为零。原 R281 的嵌入、曲率、支撑和完整原输入身份全部保留。本次是对**同一个有限空间图**的估计精化，没有另行变更高度、内均值、边界相位或外原曲线，也不把这一估计改善另算作一个网格加密层。

## 1. 固定字段与实际完整运行

完整原曲线仍为

`5d3ab4ab68defa275c98890705b79f634a501a5220480043f9003f1af3662983`。

同一保存节点 jet 为

`c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e`，

完整原有限文件 SHA 为

`8726381086a2d3ae0562d4516ac80efee455aa80dbc87863305fb779cdd5c003`。

两端原角积分包仍为
`34d22b112c3f57fe5076e9be062ebb62347e621b6c5283af2e92522b42131599`。
特别地，外端平均连接缺陷仍是 R281 的同一个区间，
没有通过调节它来缩小本条相位界。

公开 [Actions run 47029117340](https://github.com/Rogerhu12/math-research-public/actions/runs/47029117340)
的 job 143989312026 于 2026-12-03 03:39–03:44 UTC 完整成功。
运行先用同 Deno 2.9.6 恢复原 $1152\times256$ 场及所有端口，
再恢复上述 626 格有限字段和两端角积分；原字段
`2d7b1dd842a546ea3db22cb90012c4861e0eaf1e0be5bb63f6150f07a48e9946`、
报告 `96f578d78a712b29c92d3b41b2c35982c26a749dc06148ad396cede5fd213737`，
以及本节的全部 SHA 守卫均通过。恢复只补回执行环境丢失的数据，
不另计数学结果。

随后对全部 626 个闭格实际运行新的有号核；最终报告明确为
`complete: true`、`completed_cells: 626`。
整格角变量以有限 Laurent 系数处理，径向以 Bernstein 系数处理。
没有以有限抽样点代替原完整区域。

## 2. 有号连接的逐格积分

采用 R261 的 $s=Z_r$、$t=Z_\theta/r$、$D=1-s^2/E-t^2$、
$L=r\sqrt{1-t^2}$、$A_h=-st/\sqrt{1-t^2}$、
$B=\sqrt{ED}/\sqrt{1-t^2}$ 和连接 $\Omega,c$。
写 $p=rE'/2$，完整原分子为

$$
 N=Er^2Z_{rr}Z_{\theta\theta}+r^3Z_{rr}Z_r
 -prZ_rZ_{\theta\theta}-E(rZ_{r\theta}-Z_\theta)^2
 -pr^2+pZ_\theta^2 .
$$

协变 Hessian 与 Gauss 恒等式给准确的有号式

$$
 EF=N/r^4,\qquad
 c_\theta-\Omega_r=-\frac{N}{r^3(ED)^{3/2}}.
$$

[完整核证明](../notes/5d3a-signed-cartan-transport-kernel.md) 给出符号、定向和全部项的推导。
代码先对 $k_0=-N/r^3$ 做有号积分。
每格以准确有理局部参数对 $r^{-3}$ 作 12 阶展开；
第一遗漏项连同 $(1-d/l)^{-3}$ 的明确上界保留为完整余量。
$ED-1=[r^2(E-1-Z_r^2)-EZ_\theta^2]/r^2$ 的自身有号多项式界
再控制 $(ED)^{-3/2}-1$ 和其角导，故并未省去曲率分母。

所有中心系数为 $2^{-240}$ 整数。对每个径向 Bernstein 行，
先合计完整角 Laurent 系数绝对值，再取各行最大值。
输入区间、卷积舍入、径向倒数尾部和分母误差都进入相应余量。
本核只对具有明确有限角频带的这些余量求角导；
没有对一个仅有 $C^0$ 控制的径向余量擅自求导。

令 $\sigma_a=\langle\Omega(a)\rangle-1$，并定义
$J_0(r)=\int_a^r k_0$、$I_0(r)=\int_a^rJ_0$。
真实连接差 $v=\gamma_\theta-\Omega$ 满足

$$
 v=-\sigma_a+J_0+\epsilon,\qquad
 |\epsilon|\le E_1(r):=\int_a^r R(u)\,du,
$$

其中 $R$ 是每格对 $k-k_0$ 的严格上界。
两个积分以有号 Laurent 系数跨格传递，只有余量取绝对值；
它们的连续部分、端点和每个格内的中间半径全部被包围。

## 3. 均值消去与真实空间误差

定义同一半径上的局部相位

$$
 \gamma_{\rm loc}(r,\theta)=\frac\pi2+\theta+
 \int_0^\theta(\Omega-\langle\Omega\rangle)\,du.
$$

整环真实发展准确转一圈，所以
$\langle v\rangle=1-\langle\Omega\rangle$。
原反射又固定 $\gamma(r,0)=\gamma_{\rm loc}(r,0)=\pi/2$。
因此

$$
 \delta=\gamma-\gamma_{\rm loc}
 =\partial_\theta^{-1}(J_0-\langle J_0\rangle)
 +\partial_\theta^{-1}(\epsilon-\langle\epsilon\rangle).
$$

初始常数 $\sigma_a$ 在这里准确消去；这是保留有号系数的主要作用。
周期 $\pi$ 的去均值原函数算子满足
$\|\partial_\theta^{-1}(f-\langle f\rangle)\|_\infty
\le(\pi/2)\|f\|_\infty$。
结合每格原多项式及其角导，得到开头的三个全角相位界。

空间误差仍用同一个准确发展式。设 $e=Y_\theta-LT$，则

$$
 e_r=v(BT-A_hN_h),\qquad e(a)=0.
$$

R281 的原严格梯度及凸向 Hessian 界给
$|BT-A_hN_h-e_\theta|<1/40$。这里的 $e_\theta$ 是固定材料切向，
不是另一次刚体配准：反射使 R261 总变差论证中的中点旋转为零。
于是

$$
 |e(r,\theta)|\le
 |I_0(r,\theta)-\sigma_a(r-a)|
 +\int_a^r E_1(u)\,du
 +\frac1{40}\int_a^r\|v(u)\|_\infty\,du.
$$

第一项保留完整有号二次积分；最后一项才取绝对值，并乘明确的小系数。
全部格得到

$$
 \sup|v|<4.276802\,10^{-13},\qquad
 x:=\sup|Y_\theta-LT|/r<3.072242\,10^{-13}.
$$

径向发展始终准确使用 $A_hT+BN_h$，故

$$
 g^X_{rr}=E,\quad
 \frac{|g^X_{r\theta}|}{r\sqrt E}\le x,\quad
 \left|\frac{g^X_{\theta\theta}}{r^2}-1\right|\le2x+x^2.
$$

完整相对 Gram 谱误差因此不超过 $3x+x^2$，得到本条定理。
原 R281 对同一图给出的 $\kappa_i$、$n_z$、支撑、半径和嵌入界继续适用；
本条不改变空间图本身。

## 4. 实际数值与原保守界的对照

| 整环量 | R281 绝对残差传播上界 | 本条有号传播上界 |
|---|---:|---:|
| 连接差 $|v|$ | $5.436375\,10^{-12}$ | $4.276802\,10^{-13}$ |
| 局部相位与真实相位之差 | $8.539438\,10^{-12}$ | $1.948741\,10^{-14}$ |
| 相位一次角导差 | $1.087275\,10^{-11}$ | $2.852472\,10^{-14}$ |
| 所需连接角导 | $1.588891\,10^{-8}$ | $9.596634\,10^{-14}$ |
| 归一空间切向误差 $x$ | $1.143491\,10^{-12}$ | $3.072242\,10^{-13}$ |
| 三项 Gram 的完整相对谱误差 | $3.430473\,10^{-12}$ | $9.216726\,10^{-13}$ |

外端准确 $b$ 所在末格的归一切向界进一步为
$2.906787\,10^{-13}$。末端累计曲率分母误差的上界为
$1.011374\,10^{-14}$；当前相位包围中仍有这一明确可收紧项。
该项是估计余量，不是实际端口误差的正下界。

相位差和径向切向界已可送入原完整 Cartesian 接口代数。
这仍须对接口本身的三坐标、两阶径导及所需角导重新收费；
本节不因环带界变小，就自动缩小 R281 已给的整帽桥界。

## 5. 公开恢复与验证身份

工作流实际读取的主分支头为
`e7a925e4d1e53067087952dfb0c3d1e7f1dcf9f5`，
根和本题 README blob 仍为原
`7995ed481ede27c17bd5bc67b80604612403a328`、
`97184886944bc839ebc52d95162523125f9608c8`。

新有号核源码 SHA 为
`794fa6edd4ed707d1b18b4e4656247453bec5e8e34e90b2082a82744199cf834`。
本次实际多项式库 SHA 为
`4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88`；
本核使用的算术函数与原本机库逐字相同，完整说明和独立准确有理核对
见上述核证明。九个独立协变 Hessian 行列式核对全部通过，
但它们不替代本条 626 个连续闭格的证书。

完整恢复工件是
[15683400494](https://github.com/Rogerhu12/math-research-public/actions/runs/47029117340/artifacts/15683400494)，
ZIP SHA 为
`0fc43ef0b86c2bf976a3ddcd36f17ce274d20bdd67a770362bee4253e949b323`。
完整有号证、状态及原有限 collar 的工件是
[15683605855](https://github.com/Rogerhu12/math-research-public/actions/runs/47029117340/artifacts/15683605855)，
ZIP SHA 为
`fddbc7b1f4a91bc6fa52f0fe0fb9461e00ec67cb32c873103a03cc6f076d007e`。
其中保存全部 626 格的准确整数上界和两个有号积分的最后状态。
这些数组只作 Actions 工件保存，未进入 Git 或 Release。

复现入口为
`common_annular_signed_transport.cjs QUINTIC RAW GEOMETRY SPINS OUT`。
可选最后一个整数只允许输出明确未完成的前缀；恢复状态严格检查
源码 SHA、原字段 SHA 和已完成格数。只有完整 626 格的
`complete: true` 回执用于本条结论。

# bf82 自身有号空间接口的域条件

**已证明。** 本笔记只把通用 Cartan 发展、有号传播和接口估计
实例化到 bf82 自己的有限场；不使用 5d3a、988d 或其他原曲线的数值界。
完整双桥的实际费用另记 R287。

## 1. 固定对象与已付域

原曲线的 canonical SHA256 是
`bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e`。
五次高度文件 SHA256 为
`56271fdcf9b93dd0d9c0db6d94ceae01506d0c8d0e5b4860ed74f04945af85eb`，
stored jet 为
`78dbac11c0ca53fd1de5e5b875ee8185fb70888045073715f83f7e46b15cca86`。
径网格有626个闭格，627个节点每个含高度、径向一导、径向二导
三行，每行恰97个 $\cos(2k\theta)$ 系数。
原 `common_cap_quintic_trial.cjs::validate` 逐行验证此形状、
准确有理网格以及全部原 Dirichlet 字。物理基高只加一次。

`common_bf82_geometry_domain.cjs` 同时绑定这个文件、以下三份
自身整域回执以及共同控制词：

| 自身回执 | SHA256 |
|---|---|
| 完整626行 | `14273d141b49f2ba6a612c375e628976df76116817f5bc3ca64d3dbb8f2459d8` |
| 两端完整角均值 | `c41ca40b0f198776626359d4a69cb4f1022b1eff9e7aa4a379f944bec600da2c` |
| 全域空间传播 | `3165c77a17100842f71740ea6629ad0c5583b4d5b8a1812ec178612bfac24b0f` |

这些回执给出 $\lvert\nabla Z\rvert_g<.083$、
$1\le E<1.005$、$|v|<10^{-9}$ 和
$|Y_\theta-LT|/r<2\,10^{-11}$。
每个闭格的准确凸向角 Hessian $E U_{\theta\theta}+rU_r$ 为正，
其中 $U=-Z$。本次云作业 `47033962556` 已实际重新验证
三份文件逐字等于上表；这一步恢复已付回执，不另计新精化层。

以下使用 [R261](../results/R261-spatial-annular-refinement-from-the-original-Darboux-residual.md)
中定义的同一个完整周期发展：

$$
s=Z_r,\quad t=Z_\theta/r,\quad \ell=\sqrt{1-t^2},\quad
R=\sqrt{E-s^2-Et^2},\quad
A=-st/\ell,\quad B=R/\ell,\quad L=r\ell,
$$

$$
T=(\cos\gamma,\sin\gamma),\qquad
N=(\sin\gamma,-\cos\gamma),\qquad
Y_r=AT+BN,\quad \gamma_r=c,\quad v=\gamma_\theta-\Omega.
$$

此处字母 $R$ 只在本笔记表示水平判别式的正平方根，
不是原参数文件中的标记球半径。

## 2. 自身方向余项 $1/40$

写 $p=.083$。凸向角 Hessian 的正号和
$s^2/E+t^2\le p^2$ 给出

$$
\int_0^\pi |t_\theta|\,d\theta\le\frac{2\pi p}{\sqrt E}.
$$

证明是：$U_{\theta\theta}/r>-U_r/E$，
所以 $(U_\theta/r)_\theta$ 的负部逐点不超过 $p/\sqrt E$；
一个周期中正负部积分相等。于是
$|\Omega-1|$ 的整个周期积分满足

$$
\int_0^\pi |\gamma_\theta-1|\,d\theta
\le \pi\bigl(.0035+2p^2\cdot1.011+10^{-9}\bigr),
$$

因为
$|R^{-1}-1|<.0035$、
$(1-p^2)^{-3/2}<1.011$。
这两个严格不等式由准确有理比较验证，例如

$$
(1-p^2)(1.0035)^2>1,\qquad
1.005(.9965)^2<1.
$$

本场所有高度只有偶反射的 $\cos(2k\theta)$ 模；
$\Omega$ 为偶函数，$c$ 为奇函数。
原初相位是 $\pi/2+\theta$ 加去均值 $\Omega$ 的奇原函数，
所以 $\gamma-\theta-\pi/2$ 在每个半径都是奇的 $\pi$ 周期函数。
它的值域关于零对称；周期总变差至少是最大绝对值的四倍。
因此不另做任何刚体转动便有

$$
|\gamma-\theta-\pi/2|
\le \frac{\pi}{4}
\bigl(.0035+2p^2\cdot1.011+10^{-9}\bigr)<.0137.
$$

又有

$$
|B-1|<.0035,\qquad |A|
\le\frac{\sqrt{1.005}\,p^2}{\sqrt{1-p^2}}<.007.
$$

对 $B$ 的下界可直接使用
$B^2\ge1-1.005p^2/(1-p^2)$，上界使用 $B^2\le E$。
以 $e_\theta=(-\sin\theta,\cos\theta)$，旋转的弦长不超过转角，
故在每个材料点

$$
|BT-AN-e_\theta|
\le |B-1|+|T-e_\theta|+|A|
<.0035+.0137+.007=.0242<\frac1{40}.
$$

`domain-certificate.json` 保存这些有向有理区间和自身全部身份，
`signed-binding.json` 以其完整 SHA 绑定 $1/40$。
该数来自本场自己的域，不是外来场的默认数值。

## 3. 接口中常数20的自身证明

完整 $X_{\theta\theta}$ 传播还使用
$|(BT-AN)_\theta|\le20$。它也无需借用其他场的二jet数值。

设 $q_*=s_\theta-t$。从原连接表达式准确消去 $t_\theta$ 项，得

$$
Lc=\frac{s q_*}{\ell R},\qquad
L_r=\ell-\frac{t q_*}{\ell}.
$$

为核对第一式，将 $c=(A\Omega-B_\theta)/L$ 代入；
所有含 $t\,t_\theta$ 的项的共同分子为
$E\ell^2-s^2-R^2=0$，所以没有丢掉混导。
再由 $T_\theta=-(\Omega+v)N$、
$N_\theta=(\Omega+v)T$ 得准确恒等式

$$
(BT-AN)_\theta
=-(Lc+Av)T-(L_r+Bv)N.
$$

在每个固定半径，$s$ 是物理频带不超过192的三角多项式。
Bernstein 不等式只施于这个有限高度导数，给
$|s_\theta|\le192\|s\|_\infty$；不对非线性相位假设有限频带。
自身已付域蕴含

$$
|s|<.084,\quad |t|<.083,\quad
\ell>.99,\quad R>.99,\quad
|q_*|<192(.084)+.083=16.211<17.
$$

从而

$$
|Lc|<\frac{.084\cdot17}{.99^2}<1.46,\qquad
|L_r|<1+\frac{.083\cdot17}{.99}<2.43,\qquad
|A|<.008,\quad B<1.003.
$$

所以
$|(BT-AN)_\theta|<3.89+1.011\,10^{-9}<3.9<20$。
所有端点都是准确有理数；本场97模形状已在第1节逐行验证。
同理 $|BT-AN|=\sqrt{E-s^2}<1.003$。
冻结接口使用的两个保守常数 $1.003,20$ 因而均已在本场支付。

## 4. 完整有号传播与接口的绑定

[R285 有号核证明](5d3a-signed-cartan-transport-kernel.md)
给出的积分恒等式对任意满足上述正支条件的五次场成立。
本次使用一阶分母核
`common_annular_signed_transport_first_order.cjs`，
SHA256
`1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4`。
通用驱动 `common_bound_signed_transport.cjs`
SHA256
`89e43e33c3bb3337576541306d1f2f1fdb846b4c075181b3cf99bfcb3f93832d`
读取本场自己的626格、完整初始均值及第2节 binding。
带符号的一重和二重积分先跨格累积，然后才对余项取绝对值；
分母余项、径向截断、角带宽和定点舍入全部保留。

本场空间接口驱动是 `common_bf82_spatial_interfaces.cjs`，
SHA256
`448370aac13b5706c4856fd0275a45ee0d1eb44f73139555fcf861fc755ee0d5`。
它验证完整626条记录的有理端点、定点scale、字段SHA、
有号驱动SHA、核SHA、binding SHA及最终状态，
然后把本场实际 $v,v_\theta,x,\delta\gamma,\delta\gamma_\theta$
交给已证明的完整 Wiener 接口公式。
旧冻结接口源
`a9d90da5400d4e4df8c52b9ebdf9ce40e9d742b5275b2ec40aa4d133b79214f1`
仅把声明中的预期 canonical/stored jet 换为上述已验证绑定；
其余代数和全部身份守卫不改。没有消费旧场的实际数据。

内端参考是本场自己的六极区多项式和同一个物理高度原点；
外端参考是本场有限 Cartesian collar 在准确有理半径
$1283/5000$ 的完整三维两jet限制。
collar 文件SHA为
`e4403e263da1c4e9f714c0d5fd95e4405c4496d5e5e34949038ae6f38c8e63eb`，
其整域度量、几何和自身准确Frenet提升必须分别通过。
最后才把两个真实接口及相邻场自身几何界交给通用 Hermite 桥核。
完整运行结果、实际误差与桥宽另见R287；
本笔记不把待回的数值当作已经支付的几何结论。

# R603 — 固定目标 α 的完整联合两脚 Hessian 恒等式

**Astra-exact-e68bc6c3-20261206；2026-12-08。**

这里把真实 scalar、度量、两未知共轭放进同一个局部方程。它是二阶余项的准确组装式；所需一致包络和完整逆响应仍须实际验证，不能由这个恒等式宣布闭合。

## 1. 固定参考时间与两个完整脚

用[完整根对齐](2026-12-08-e68bc6c3-R603-root-alignment-shoulders.md) T_p 把原负带 I_A 映到当前两实际根之间；其 Jacobian 在已证 η 窗内 >.99。p 表示所有独立修正参数或 Banach 方向：scalar h、η/ξ、北南共轭 k_N/k_S。最终只选择一个 p，得到一个固定度量。

在固定参考时间 τ 上写
\[
 \beta_\sigma(p,\tau,\theta)
 =(\partial_\tau T_p)\,
 c_\sigma(v_p,g_p)(T_p(\tau),\theta),\qquad \sigma=\pm1 .
\]
将北共轭视为 X=3θ 的函数。令 Gσ(p;τ,θ) 是从当前 τ 流到北端后的完整北读数，则
\[
 D_pG_\sigma=0,\qquad
 D_p=\partial_\tau+\beta_\sigma\partial_\theta,\qquad
 G_\sigma(p;\tau_N,\theta)=(H_N+k_N)(3\theta).
\]
实际两条方程完整保留：
\[
 E_\sigma(p,\theta)
 =G_\sigma(p;\tau_S,\theta)-(H_S+k_S)(3\theta)
           -\sigma\pi\alpha .
\]
α 始终固定；这没有把旋转数定义成某个开球上的可微函数，也没有删掉 Eσ 的非零 Fourier 部分。

## 2. 一阶、二阶真正的输运方程

令 G_i=∂iG、G_ij=∂i∂jG，并令 β_i、β_ij 为实际固定域速度的导数。只要该状态管有上述正 W、负 C、真实根对齐和合法角解析域，直接对输运方程微分即得
\[
 D_pG_i=-\beta_iG_\theta ,
 \qquad G_i(\tau_N,\theta)=k_{N,i}(3\theta),
\]
\[
 D_pG_{ij}
 =-\beta_{ij}G_\theta-\beta_i(G_j)_\theta-\beta_j(G_i)_\theta,
 \qquad G_{ij}(\tau_N,\theta)=0 .                  \tag{1}
\]
这里取北坐标的仿射参数化，所以 terminal Hessian 真为零。若使用另一非线性坐标参数化，必须显式恢复它的 terminal Hessian。

式 (1) 同时包含 scalar–scalar、scalar–metric、metric–metric、北共轭交叉项。南坐标在完整脚方程中仿射，不贡献二阶项。北共轭与速度的交叉项在 β_i(G_j)θ 中自动保留，因而不能再假设它为零。

沿当前真实流从南到北积分 (1)，得到每个完整 G_ij 的准确 Duhamel 公式。符号是积分上述右侧的相反数；做绝对上界时三个项均取正价格。这里没有对新旧轨迹作未经定价的替换。

## 3. 只损一次角解析宽度的通用二次价格

对每个闭时间片 i，假设在共同有效的较宽角域上已证
\[
 |\beta_a|\le B_{a,i},\quad
 |\beta_{ab}|\le B_{ab,i},\quad
 |G_\theta|\le A_i,\quad |G_a|\le V_{a,i},
\]
并有从这个域到实际被积分轨迹的物理 θ 余宽 δ_i>0。
Cauchy 估计只作用于完整的一阶响应 G_a，给出
\[
 |(G_a)_\theta|\le V_{a,i}/\delta_i .
\]
于是两个符号都满足
\[
 \|G_{ab}(\tau_S)\|_\infty
 \le\sum_i\Delta\tau_i
 \left(A_iB_{ab,i}
 +{B_{a,i}V_{b,i}+B_{b,i}V_{a,i}\over\delta_i}\right). \tag{2}
\]
若价格以 X 条宽记录，必须使用 δθ=δX/3；北读数中的 3θ 因子已在 G 和 G_a 内。

R603 的一阶 jet 恒等式可直接提供 scalar 的 V_a，并保留实际转型端点。原 g=∂ηlog w 的一阶 metric 响应仍使用 R549/R562 的完整 g″/(2√−k) 根可积项和两个实际根移动端项；不能只拿 R592 的 actgrad/actconf 两正则列替代它。另一 ξ 方向必须使用它自己的完整形状列。

若整个参数线段 p=sq、0≤s≤1 上都有相同的对称正矩阵 H_ab 包围 (2)，则真正完整脚 Taylor 余为
\[
 \|E_\sigma(q)-E_\sigma(0)-DE_\sigma(0)q\|_\infty
 \le\tfrac12\,|q|^TH|q| .                         \tag{3}
\]
交叉项按对称二次型计两次。式 (2) 避免直接对逐点 cθθ 作 Gronwall 放大；一阶响应和解析余宽本身仍必须实证。

## 4. 速度导数中的全部坐标与物理项

在 k<0 的固定物理点，以
\[
 z=(v,p,a,aa,pa,u,\ell,k),\quad
 \ell=\log w,\quad p=v_\tau,\ a=v_\theta,\ aa=v_{\theta\theta},\
 pa=v_{\tau\theta}
\]
写
\[
 W=2v-e^{-2\ell}(p^2+a^2),\quad
 C=e^{-2\ell}(aa+up)-1,\quad M=e^{-2\ell}(pa-ua),
\]
\[
 c_\sigma={-M+\sigma\sqrt{-ke^{-2\ell}W}\over C}.
\]
把 z 拉回 T_p 后，令 J=∂τT_p。准确链式法则是
\[
 \beta_i=J_i c+J\,Dc[z_i],
\]
\[
 \beta_{ij}=J_{ij}c+J_iDc[z_j]+J_jDc[z_i]
          +J\{D^2c[z_i,z_j]+Dc[z_{ij}]\}.          \tag{4}
\]
不能省去任何 J 导数或 z_ij 项。

在真正的转型端点，式 (4) 中原 k 坐标的个别开方导数不可分别收费；先用 k=−s a(p,s) 作已证根对齐，再对 √s√a/w 求参数导数。两平台的完整纯 η 二阶价格已证 <2038/2646；两肩部的 βηη 已证 <15203252/130752859，且肩部 k 严格负。其余固定时间片直接使用 (4)。

对 η 与 scalar 方向 h 的交叉 z_ηh，所需的增量导数最多是
hττ、hττθ、hτθθ；它们的径向阶不超过二。后两项由已经采用的角解析尺度及其明确余宽收费。纯 η 二次项需要固定基场 v_A 的 vτττ、vτττθ，已在两完整双侧区间实际验证。没有要求未知增量拥有径向三阶。

## 5. 与更紧的双脚均值方程连接

完整 Eσ 使用 (1)–(3)。其平均兼容行可进一步用
[任意 trial 的双脚残差恒等式](2026-12-08-e68bc6c3-R596-two-foot-mean-residual.md)，
保留精确的“共轭余差 × 修正”项。对那里的主 1-form，
\[
 \delta\langle G_\theta^2\,b\cdot J^1h\rangle
 =-2\langle\delta G\,\partial_\theta(G_\theta b\cdot J^1h)\rangle
       +\langle G_\theta^2\,\delta b\cdot J^1h\rangle . \tag{5}
\]
式 (5) 仅是周期角上的一次分部积分，故不需 δGθ。实际未知 h 仍只到二阶角/径 jet。对未知共轭的导数和任意 trial 的非零 Eσ，必须同时保留前述残差因式，不能只保主 1-form。

当前完整有限/无限逆、实际源强响应和整个线段的 B/V/δ 包络继续接入 (2)–(5)。这个组装身份准确区分了已证明的局部价格与尚待证明的完整自映/收缩条件。

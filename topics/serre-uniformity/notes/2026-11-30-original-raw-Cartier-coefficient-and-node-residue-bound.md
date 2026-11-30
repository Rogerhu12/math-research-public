# 来源续注：原有界 Cartier 系数的 raw 高阶稳定性及节点留数界

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route / root。**已证明所述规范代表的 raw 高阶稳定性与节点误差界；原 Poincaré 提升及共同根未闭合。** 仅纸证，未执行数学程序。

本注承接已发表的原 Honda 对偶点／有界 Cartier character 札记（commit 79f8c1314d429c9b7ea93153368c8bdbd7ac4e20），只加强其中规范代表 (IG.20) 在原 raw 环及实际节点的精度。它不识别任意给定的整 Ω 与该规范代表，不删除 (IG.22–23) 的 off-kernel 提升差。

## 1. 同一个 raw 整系数与零 section

记 R_full 为 R1021 的未作 radial 基变、blowup 以前的原完整 level 环，极大理想 m=(x,y)，gr_m R_full=k[x,y]。仍用同一标准 Honda 标记、真实点 P,Q、商 φ、对偶点 R=φ(P) 及 Weil 根。令
$$
e=p^2-1,\qquad \varpi^e=p,\qquad y=T(Q),\qquad
a_H^\sharp=c_1/\rho,\quad \rho=T_H(R).
\tag{RN.1}
$$

这里 a_H^\sharp 属于 R_full 的理由必须在 raw 环中给出。实际 finite-flat 核 ker φ∨ 的 monic Weierstrass 方程是
$$
T^p-\rho^{p-1}T.
$$
其全部根为同一 Honda 坐标中的 Teichmüller 倍数，故泛纤维的根比较和两边的 monic、flat 性给出整方程。实际 Cartier character χ_Q 是这个 finite-flat Hopf 代数中的整元素，因而其唯一次数小于 p 的代表的线性系数本来就在 R_full。泛纤维有限插值将该系数识别为 (RN.1)，不是由径向估值反推 raw 整性。

在 formal 曲线上，Q 等于零 section 的闭子概形准确由 y=T(Q)=0 定义。基变到 R_full/(y) 后，χ_Q 是零点对应的平凡 character；其唯一 Weierstrass 代表为 1。因此
$$
a_H^\sharp\in yR_{\rm full}.
\tag{RN.2}
$$
该论证使用整个闭子概形，不只使用唯一闭点上的值。原 Igusa 首项是非零单位倍的 y，故 a_H^\sharp/y 是 raw 单位。

## 2. 跨 Weil 分支的常数与精确 m 阶

在所选径向分支上，前注已由实际挠点方程证明
$$
a_H^\sharp/y=\gamma_1/\widehat c_0
\pmod {p^{p-1}}.
\tag{RN.3}
$$
将原 full framing 延伸为固定 \varpi 的作用。它可置换 Weil 分支；对每一分支上的读数，γ₁ 与 ĉ₀ 都按同一个 Teichmüller norm ζ^(p+1) 运输。因此它们的比值在全部 p−1 个分支上相同，定义一个共同的未分歧常数 κ_Ig∈W×。不是把 γ₁、ĉ₀ 各自误称为全 framing 固定常数。

令 f=a_H^\sharp/y−κ_Ig。若 f 非零，记 N₀=ord_m(f)，其初始形式为非零齐次多项式 P_N₀(x,y)。在 x=\varpi α,y=\varpi β 后，除去 \varpi^N₀ 的剩余首项正是 P_N₀(α,β)。它不能在一个完整分支 C(α,β)=c₀ 上恒零：若恒零，对任意 C(v)≠0，可在代闭剩余域中选标量将 v 移到 C=c₀；齐次性迫 P_N₀ 在稠密开 C≠0 恒零，矛盾。因此同一径向 valuation 准确等于 N₀。

p 的初始形式已经包含在 gr_m 的真实关系中；这里没有把任意 W[[x,y]] 表示中的最低表面次数误当 ord_m。由 (RN.3) 得
$$
\boxed{\quad
a_H^\sharp/y-\kappa_{\rm Ig}\in\mathfrak m^N,
\qquad N=(p-1)e.
\quad}
\tag{RN.4}
$$
物理 frame 为 ω_phys=Λ_t(u′)ω_H 时，a_phys^\sharp 与 κ_Ig y/Λ_t(u′) 的比值仍是同一个 raw 单位；Λ 的实际 KS jets 并未被删除。

## 3. 原节点上的统一有限留数界

以下取原 full-level 模型上、映到这个 raw 闭点的实际 semistable node。可作原模型允许的 étale 坐标化，写
$$
zw=\varpi^t,\qquad t\ge1.
\tag{RN.5}
$$
所用 uniformizer 仍为同一 \varpi。原模型到 Spf R_full 的态射是 normalization／blowup 的实际态射，所以 m 映入节点极大理想 n=(z,w,\varpi)。本证不需要断言 m 的拉回等于 (w)。原模型的来源可直接核于 Edixhoven–Parent，*Semistable Reduction of Modular Curves Associated with Maximal Subgroups in Prime Level*，§2.2.1，pp.239–240（[作者原文](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf)）：full-level 的实际 blowup／normalization 给 π=xw、y=vx，底的分歧度为 e=p²−1，full 节点厚度为一。该 π 与此处 varpi 相差整单位，可吸收到节点坐标；保留一般 t≥1 足以涵盖所用界。这里不将其特殊纤维的几何常数归一代替本文的实际整常数。

设 g=1+f_0，其中 f_0∈n^N。令 Ω 为原整 dualizing 微分的拉回；在这个实际节点上
$$
\Omega=H(z,w)\,dw/w,\qquad H\in
\mathcal O[[z,w]]/(zw-\varpi^t).
\tag{RN.6}
$$
特别须保 H 的全部整系数，不只取特殊纤维首项。原 tame quotient 下整 dualizing 的拉回仍满足此性质。

log g 的第 j 项乘 Ω，除整数 j 以前，系数属于 n^(Nj)。将其表示为 \varpi^c z^a w^b，所有 monomial 有 a+b+c≥Nj。代 z=\varpi^t/w，残数只能来自 a=b；此项的 \varpi 阶至少为
$$
ta+c\ge(2a+c)/2\ge Nj/2.
$$
除 j 后，得到严格下界
$$
v_\varpi\operatorname{Res}\!\left(
 \frac{(-1)^{j+1}}j f_0^j\Omega\right)
\ge Nj/2-e\,v_p(j)
\ge N/2+(j-1)(N/2-e).
\tag{RN.7}
$$
这里使用 v_p(j)≤j−1，足以保留全部可能含 p 分母的高幂。下界随 j 趋于无穷，所以 residue 级数在所用 p-adic 精度中收敛，并可按此界有限截断。

与原 fixed-P 下一 p reader 对齐，令
$$
m=(p-1)/2,\quad e_0=(p^2-1)/2,\quad a=m^2,
$$
$$
M'=a+2e_0+1,\qquad M_{\rm raw}=2M'
=2m^2+2e+2.
\tag{RN.8}
$$
这正是 fixed-P 札记除 p 前的精度，从 π₀=\varpi² 转到 full-level \varpi；不是换用另一 e₀。对原 p>37，
$$
N/2=em>M_{\rm raw},\qquad N/2>e.
$$
故 (RN.7) 中的全部残数都在 \varpi^(M_raw+1) 以上。

这也说明不能仅说“误差含 p^(p−1)”而忽视节点负幂。本证先取得 raw n-adic 高阶，再用真实节点方程与完整 dualizing 系数逐项排除分母回灌。

## 4. 对原 frame 比较的准确用法和边界

对 (RN.4) 的规范单位比 g=(a_H^\sharp/y)/κ_Ig，在每个上述实际节点可使用 (RN.7)。若该比值进入一个实际 line-frame 比较，可先用这个整单位改变 node frame，再在相应 relative overlap 取合法 logarithm，沿 R1208 的原有限 Picard 处理。没有要求在全 node 上把一个不属 1+I 的函数硬写成 I-log。

所付的是规范有界 Cartier 系数的这个高阶单位：它在本次完整节点留数窗口没有贡献。原刚化 Poincaré line 的 off-kernel 代表、一般 Ω 的整提升、以及它们与这个规范代表之间可能的 pλ 项，仍须各自沿实际 Čech morphism 比较。它们未被 (RN.4) 控制。原 I/pI、inactive 部分与共同零门保持原范围。

### 来源及窄核

- R1021 §§1–3：同一 raw 正则环、associated graded、真实 radial 态射、全 framing 与各 Weil 分支。
- 已发表 dual-character 札记 IG.13、IG.16–23：同一实际 kernel、Weierstrass 代表、规范常数及 off-kernel 边界。
- R1196：原 Ω 的整 dualizing 来源及有限 Picard 配对；R1208：先改实际 node frame 再取相对 logarithm。
- fixed-P-next-p 札记 FP.4–11（commit b38bceac718a5156a9b4a63dfdb42c532df105e6）：M′ 的除 p 前精度。
- O2 独立窄核：raw Weierstrass 整性和 scheme (y) 的必要条件、齐次初始形式在完整 C=c₀ 分支的非消失、跨支 ratio 量词，以及 (RN.7) 的全部分母界。

没有数学程序执行；本文不声称原共同根已排。


**root 核验。** 复读原 R1021 的正则参数、整个 associated graded 与实际 radial 态射，核 finite-flat monic 代表的 raw 整性及零 section 的整个理想；跨 Weil 分支只把同权比值视为共同 W 常数。逐齐次初始项的稠密开论证支付准确 m 阶，未从一个点的径向值反推整性。亲读上述作者原文 §2.2.1 的 blowup／normalization 节点方程，核完整 dualizing 系数乘积、全部 j 的 log 分母和留数估值。直接回读 fixed-P 札记 FP.1–FP.11：e₀=m(p+1)=e/2、π₀=varpi² 与 M′ 全部同源；未使用 e₀=m(p−1)。本界只处理该规范比值，IG.22–23 的实际 off-kernel 差仍在账。

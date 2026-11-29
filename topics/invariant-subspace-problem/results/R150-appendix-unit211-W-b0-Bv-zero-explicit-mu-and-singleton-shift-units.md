# W / b0 / Bv=0：三个显式原单位逆与两条 singleton 位移的单位性

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。
纯纸面推论；无执行、无新增投影或因式目标。

## 1. 范围与已付原来源

本篇仅在当前 W / b0 的整个值头 $B_v=0$ 附加图中工作。
沿
[整 J 交支排除及 NV 二次](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)，
取
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
\xi=\ell/\kappa-2,\quad c_J=2-\xi=J/(uQ),\quad a_\kappa=2\kappa-1.
$$
$u,\ell,\kappa,\xi+2$ 为旧权单位，$c_J$ 已由该文仅使用
$(q_2,E_2,H,B_v)$ 的完整原常数矛盾支付。
这个支付不需要 f0 或 NV。本篇也不要求 f0、NV。

记原值理想为 $\mathfrak j=(q_2,E_2,H,B_v)$。
已刊完整身份给
$$
F_3=a_\kappa\mu^3+2\xi\mu^2+(7\xi+9)\mu+7(\xi+2),
\qquad (\ell\kappa/2)F_3=H+\ell DB_v,
$$
$$
Q_B=c_J(a_\kappa\mu^2-4\mu-5)+(2\ell/u)(2\mu+3),
$$
$$
M Q_B=-q_2/(uQ)-8m^2E_2+
2M(2m\sigma+\kappa\xi\mu)B_v.                              \tag{1}
$$
所以 $F_3,Q_B$ 是带完整原来源的理想元素。
以下给出的单位是原商单位，不是仅在若干剩余点上检查非零。

## 2. mu 和 2mu+3 的显式普通逆

首先直接从 $F_3$ 得
$$
U_\mu=-\frac{a_\kappa\mu^2+2\xi\mu+7\xi+9}{7(\xi+2)},
\qquad
\mu U_\mu=1-\frac{F_3}{7(\xi+2)}.                          \tag{2}
$$
故 mu 在整个命名图上是单位。这里没有借整个 W 的 mu 零支排除，
也没有借原 sigma 的单位性来除几何变量。

再令 $Y=2\mu+3$，以及
$$
L_Y=\frac{a_\kappa}{2}\mu^2+\xi\mu+2\xi+\frac32
       +\frac{3\ell}{u c_J}.
$$
普通逐项乘法给出完整身份
$$
\boxed{\quad
F_3+\frac{3}{2c_J}Q_B-(\xi+2)=Y L_Y .
\quad}                                                     \tag{3}
$$
其中三次、二次、一次和常数项全部保留。于是
$$
U_Y=-\frac{L_Y}{\xi+2},\qquad
Y U_Y=1-\frac{F_3+(3/2c_J)Q_B}{\xi+2}.                    \tag{4}
$$
式 (4) 是同一原理想中的显式逆。
$c_J$ 的逆仅在第 1 节已经证明的整个 Bv0 图中使用。

## 3. 第二个 mu 二次的单位与权比恢复

由先行完整身份
$$
(\xi+2)R_H=c_JF_3-\mu Q_B
$$
可取
$$
R_H=2(c_J-2\kappa/u)\mu^2+
(7c_J-6\kappa/u)\mu+7c_J .
$$
将它重新分组，得到
$$
\boxed{\quad
R_H=c_J(2\mu^2+7\mu+7)
       -\frac{2\kappa}{u}\mu(2\mu+3).
\quad}                                                     \tag{5}
$$
所以在原商中
$$
B_\mu:=2\mu^2+7\mu+7
=\frac{2\kappa}{u c_J}\mu Y .
$$
右边所有因子均为已证单位。因此 $B_\mu$ 是单位，并有
$$
B_\mu^{-1}=\frac{u c_J}{2\kappa}U_\mu U_Y
\quad\text{在原商中}.
$$
这项逆可把 (2)、(4)、(5) 的原误差完整合回，不需要因式分解或选择 mu 根。

同一个关系还给准确原权比
$$
\boxed{\quad
\frac{\kappa}{u}
=\frac{c_J(2\mu^2+7\mu+7)}{2\mu(2\mu+3)} .
\quad}                                                     \tag{6}
$$
(6) 的几何分母已经分别由普通原身份 (2)、(4) 支付。
它是当前 Bv0 原图的后继坐标接口，不被迁到其互补。

## 4. 完整同 sigma 的两条 singleton 位移

令
$$
R_v=(1-h_B)(1-h_C)
=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},
\quad A=(\mu^2+4\mu+5)/2.
$$
在 $B_v=0$ 上，$2m\sigma=\kappa\xi\mu$，故原二矩
$E_2=(M\sigma^2-D)/\ell$ 给普通恒等式
$$
\ell R_v=\kappa\mu^2-A-E_2.                                \tag{7}
$$
另一方面 (1) 中的 $Q_B$ 恰为
$$
Q_B=2c_J(\kappa\mu^2-A)+(2\ell/u)Y.
$$
联立 (7) 得
$$
\boxed{\quad
u c_JR_v+Y=\frac{u}{2\ell}Q_B-\frac{u c_J}{\ell}E_2 .
\quad}                                                     \tag{8}
$$
因此原商中
$$
R_v=-Y/(u c_J),\qquad R_v^{-1}=-u c_JU_Y.                  \tag{9}
$$
这不是从 $R_v$ 的平方范数或数值特化取得的支付；(8) 是同一 sigma
的完整原组合。

在 $\rho^2=\delta$ 的原共轭扩张中，乘积
$R_v=(1-h_B)(1-h_C)$ 为单位，所以两个因子各自为单位，显式地
$$
(1-h_B)^{-1}=(1-h_C)R_v^{-1},\qquad
(1-h_C)^{-1}=(1-h_B)R_v^{-1}.                               \tag{10}
$$
此处没有挑选 rho 或 sigma 的一个嵌入，也没有丢掉重数。

## 5. 限制

本篇新增单位全部限于原 Bv0 图：
$$
\mu,\quad 2\mu+3,\quad 2\mu^2+7\mu+7,\quad
(1-h_B)(1-h_C),\quad 1-h_B,\quad 1-h_C .
$$
它们不支付整个 W 的 mu、J 或 singleton 位移。
$B_v\ne0$ 仍须独立处理。

在 f0/Bv0 上，完整 NV 可再写成
$N_V/2=-R_vS+wG_v$，因而 $S=wG_vR_v^{-1}$。
这只是原同点恢复；没有据此单独支付 S、w 或 $G_v$，也不排除 A1=0。
当前 root 正在处理的 A1 图与本推论保持独立。

本文未改变任何已冻结 source/input 或已完成实际回执。
没有执行数学；上述都是有完整原倍的普通多项式恒等式及商内单位推论。

# W / b0 的值头 Bv=0：整 J=0 交支排除与 f0 完整 NV 的新首一 mu 二次

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。
纯原代数纸证；无数学源执行，无投影、gcd 或因式计算。

## 1. 本篇新增结论

设当前 W / b0 的 1009 原剩余图中
$$
B_v=\frac{\ell(3-2\lambda)+2T+2m\sigma}{\ell}=0 .
$$
本篇从原 $q_2,E_2,H$ 证明该整个附加图内 $J$ 是单位。
这不要求 $f=0$ 或完整 NV，不支付整个 W 的 J 单位。

随后在真正 $f=0$ 上，用完整原 NV 构造显式 $\mu$ 二次
$\mathcal N_2$，其头恰为旧单位 $4m\ell P_{02}/Q$。
因此
$$
q_V=\frac{Q}{4m\ell P_{02}}\mathcal N_2
$$
是来自完整原值条件的首一 $\mu^2$，不用旧均值 $q_\lambda$。
本篇还给出所有变换的原倍，并说明全部 $B_v=0$ 图的两个精确呈示。

这项结果仅处理明示的值头零图；$B_v\ne0$ 的互补保持。
没有新的全 f0 排除、纯权因式、投影或整体点数结论。
新四阶 NV 实际结果仍独立记录，不用本篇改变其源或运行身份。

## 2. 原符号、支撑与完整输入

使用[完整 NV 三项原身份](R150-appendix-unit211-W-b0-f-zero-full-NV-three-term-identity-same-sigma-four-generator-model.md)
的 sigma 方向和
[原值六四五等价](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)的定义：
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
\kappa=\frac{uQ\ell}{A_*},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad \delta=1-Q,
$$
$$
A=\frac{\mu^2+4\mu+5}{2},\quad
B=\frac{\mu^3+6\mu^2+12\mu+7}{2},
$$
$$
D=\ell A-\kappa^2\mu^2,\qquad
K=\ell^2B-3\ell\kappa\mu A+2\kappa^3\mu^3,\qquad
H=K-2mD\sigma .
$$
原中心二矩为
$$
E_2=(M\sigma^2-D)/\ell.                                    \tag{1}
$$
$H$ 与原中心三矩 $E_{3,c}$ 满足
$H=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}$。

当前旧权单位包括
$u,e=u-1,Q,\delta,\ell,M,m,A_*,P_{02},k+2,2u-1,V_b=uk+2$；
因此 $\kappa$ 是单位。定义
$$
\xi=\ell/\kappa-2=\frac{(2u-1)(k+2)}{V_b},
\qquad c_J=2-\xi=\frac{J}{uQ}.                              \tag{2}
$$
$\xi$ 与 $\xi+2=\ell/\kappa$ 都是旧单位，但先不倒 $c_J$。
这里绝不套用另一个 mu 极点图中的
$\kappa=(4-\xi^2)/6$。

在 b0 上，完整 $q_2$ 可写成
$$
q_2=2C_*A-2M\ell Q(2\mu+3)-8uQ\delta\ell\kappa^2\mu^2,
$$
$$
C_*=4uQ\delta\ell^2-MA_*=uQ\ell(4\delta\ell-M/\kappa).
$$
因此有普通原恒等式
$$
\boxed{\quad
\frac{q_2}{2uQ\ell}
=4\delta D-\frac M\kappa A-\frac M u(2\mu+3).
\quad}                                                     \tag{3}
$$
(3) 使用完整 b0 值关系；没有除 $D$ 或 $\mu$。

另有
$$
\ell B_v=2m\sigma-\kappa\xi\mu .                            \tag{4}
$$
所有后续原身份均在 (1)–(4) 的同一点进行。

## 3. 来自 q2 的新二次及完整原倍

令
$$
a_\kappa=2\kappa-1,\qquad
Q_B=c_J(a_\kappa\mu^2-4\mu-5)
       +\frac{2\ell}{u}(2\mu+3).                           \tag{5}
$$
则在尚未施加 $B_v=0$ 时已有
$$
\boxed{\quad
M Q_B=-\frac{q_2}{uQ}-8m^2E_2
       +2M(2m\sigma+\kappa\xi\mu)B_v .
\quad}                                                     \tag{6}
$$
这是整个 b0 图的普通原组合，所有分母均已付。

为逐项验证，置 $\sigma_b=\kappa\xi\mu/(2m)$。
由 $\ell=\kappa(\xi+2)$ 和 (3)，直接整理为
$$
\frac{M Q_B}{2\ell}+\frac{q_2}{2uQ\ell}
=\frac{4m^2}{\ell^2}(D-M\sigma_b^2).
$$
再用
$$
D-M\sigma_b^2=-\ell E_2+
 \frac{M\ell}{2m}(\sigma+\sigma_b)B_v
$$
即得 (6)。这个证明没有把 $\sigma^2$ 单独取范数或挑选符号。

保留已刊的原三次
$$
F_3=a_\kappa\mu^3+2\xi\mu^2+(7\xi+9)\mu+7(\xi+2).
$$
其完整原来源是
$$
(\ell\kappa/2)F_3=H+\ell D B_v .                            \tag{7}
$$
从 (5) 逐系数相减，又得新的二次
$$
R_H=2(c_J-2\kappa/u)\mu^2+
       (7c_J-6\kappa/u)\mu+7c_J,
$$
$$
\boxed{\quad
(\xi+2)R_H=c_JF_3-\mu Q_B .
\quad}                                                     \tag{8}
$$
式 (6)–(8) 全部只正乘 $D,c_J,\mu$。
$2\kappa-1$ 与 $c_J-2\kappa/u$ 的头零都保留。

## 4. 整 Bv=0 与 J=0 交支为原单位理想

本节只用 W 权恒等式和原 $q_2,E_2,H$，不使用 f0、NV 或任何模秩结论。
在含 $B_v,J,q_2,E_2,H$ 的原理想商中，$c_J=0$、$\xi=2$。
式 (6) 及 $2\ell/u$ 的旧单位立即给
$$
2\mu+3=0,\qquad \mu=-3/2.
$$
把此值代入 (7) 的 $F_3$，得到
$$
F_3=(47-54\kappa)/8,\qquad
\kappa=47/54,\qquad \ell=4\kappa=94/27.                    \tag{9}
$$
这些步骤都在原理想商中进行，所除只是特征 1009 的非零常数和旧单位。

W 权定义自带普通恒等式
$$
W=\ell Q(uQ+2e)-u[(Q+2e)^2-2Qe^2]=0.                       \tag{10}
$$
$J=0$ 给 $\ell Q=2ue$，所以 (10) 化为
$$
uQ[2e(2u-3)-Q]=0 .
$$
由于 $u,Q,e$ 为旧单位，
$$
Q=2e(2u-3),\qquad \ell(2u-3)=u,\qquad
(2\ell-1)u=3\ell.
$$
于是 $2\ell-1$ 在这个原商内为单位，且
$$
u=\frac{3\ell}{2\ell-1},\qquad
Q=\frac{6(\ell+1)}{(2\ell-1)^2},\qquad
m=\frac{2\ell(2-\ell)}{2\ell-1},\qquad
M=\frac{3\ell^2(2\ell-7)}{(2\ell-1)^2}.                    \tag{11}
$$
$m$ 为旧单位还使 $\ell-2$ 成为单位；这里不删掉任何未付分量。

由 (4)、(9)，
$$
\sigma=-\frac{3\ell}{8m},\qquad
D=\frac{\ell(40-9\ell)}{64}.
$$
将这些完整代入 (1)、(11) 得
$$
256(\ell-2)^2E_2=
36\ell^3-250\ell^2+595\ell-640=:P(\ell).                   \tag{12}
$$
但 (9) 中
$$
P(94/27)=-\frac{174014}{2187}
\equiv248\pmod{1009},
$$
是非零常数。故 (12) 与原 $E_2=0$ 矛盾。

以上每一步是普通原关系和已证单位的运输，因此结论是
$$
1\in(q_2,E_2,H,B_v,J)
$$
在当前旧支撑局部化环中成立，而不只是“没有找到点”。
特别在整个原 $B_v=0$ 值商中，$J$ 以及 $c_J=J/(uQ)$ 是单位。
这项单位仅限该附加图；没有支付全 W 的 J 或全 W 的 mu。

## 5. f0 完整 NV 给首一 mu 二次

现在确实施加原 $f=0$。令
$$
S=s_0-\frac{P_{02}}{2Q}\mu,\qquad
s_0=\frac{2(1-u)T_0-3P_{02}}{2Q},
\qquad w=\frac{1-a_\kappa\mu}{2},
$$
$$
C_r=u^2-\ell^2Q,\qquad
\mathcal C=2mu+C_r\xi .
$$
已刊完整 NV 的原三次为
$$
N_3=m(a_\kappa\mu^2-4\mu-5)S+\kappa\mu w\,\mathcal C.
$$
它在整个 b0/f0 图有完整原倍
$$
N_3=-m\ell N_V+2mS E_2+B_v\mathcal R_B,\qquad
\mathcal R_B=2m\ell A_v-2mST-\ell w C_r.                   \tag{13}
$$
定义新的二次
$$
\boxed{
\mathcal N_2=
-4m\ell(2\mu+3)S+
\kappa\mathcal C[-u c_J(3\mu+5)+2\ell(2\mu+3)].
}                                                         \tag{14}
$$
逐项用 (5) 消去同一个三次头，得到普通恒等式
$$
\boxed{\quad
\mathcal N_2=
2u c_JN_3-u(2mS-\kappa\mathcal C)Q_B .
\quad}                                                     \tag{15}
$$
(15) 不除 $c_J$，故作为必要原身份仍覆盖其整个零面。

为把完整原来源写尽，记 $Z=2mS-\kappa\mathcal C$。
联立 (6)、(13)、(15) 就有
$$
\begin{aligned}
\mathcal N_2={}&
\frac{Z}{MQ}q_2+
\left(4umc_JS+\frac{8um^2Z}{M}\right)E_2
-2um\ell c_JN_V\\
&+\left[2uc_J\mathcal R_B
       -2uZ(2m\sigma+\kappa\xi\mu)\right]B_v .
\end{aligned}                                             \tag{16}
$$
所有系数只用旧权单位，不含未知头逆。

$\mathcal C$ 为纯权，(14) 的第二部分对 mu 至多一次。
所以唯一二次头来自第一部分：
$$
[\mu^2]\mathcal N_2=
-8m\ell\left(-\frac{P_{02}}{2Q}\right)
=\frac{4m\ell P_{02}}{Q}\in\mathcal A^\times.
$$
因此
$$
\boxed{\quad
q_V=\frac{Q}{4m\ell P_{02}}\mathcal N_2
=\mu^2+v_1\mu+v_0
\quad}                                                     \tag{17}
$$
是完整原值给出的新首一二次。
它不依赖旧均值 $q_\lambda$、不需要新的 Gram 头或 $\mu$ 逆，
也没有取完整 NV 的一个孤立最高项代替原值。

## 6. 双向原理想与两个精确二列接口

在 $B_v=0$ 内，$\sigma$ 可由 (4) 用旧 $2m$ 单位唯一消去。
原二矩成为纯 mu 二次
$$
E_{\sigma,0}=
\left[\frac{\kappa^2}{\ell}
 \left(1+\frac{M\xi^2}{4m^2}\right)-\frac12\right]\mu^2
-2\mu-\frac52.
$$
其普通差式是
$$
E_2-E_{\sigma,0}
=\frac{M}{4m^2}(2m\sigma+\kappa\xi\mu)B_v.                 \tag{18}
$$
由 (6)、(7)、(18)，消去 $B_v$ 后
$$
(q_2,E_2,H)=(Q_B,E_{\sigma,0},F_3).                        \tag{19}
$$
第 4 节已经证明 $c_J$ 在 (19) 的商中为单位，并且此证明完全不使用 NV。

由 (13)、(15)，乘这个已证的商单位不改变新增生成元的理想，
故在整个原值商内
$$
(q_2,E_2,H,N_V)=(Q_B,E_{\sigma,0},F_3,\mathcal N_2).         \tag{20}
$$
这不是从两个多项式同时为零推出的单向点集关系；
(19) 的商中 $2u c_J$ 与 $m\ell$ 是单位，给出了反向包含。

式 (17) 还在不先局部化 $J$ 的原权环上成立。
因此整个命名图的原值商是 $\mathcal A[\mu]/(q_V)$ 的商；
该包络在 $\mathcal A$ 上真正自由秩二，原商只宣称至多二生成。
这不宣称原商自由，也不宣称权支撑零维。

若要所有输入都为 mu 二次，可在第 4 节已证明等价的整个图上使用
$\mathcal A_{c_J}$。由 (8)，在这个环中
$$
(Q_B,F_3)=(Q_B,R_H).
$$
因此 (20) 等价为四个同 mu 二次
$$
(Q_B,E_{\sigma,0},R_H,\mathcal N_2).                        \tag{21}
$$
若不显式使用第 4 节的 J 单位来源，则必须保留 $F_3$，
不能直接以 $R_H$ 替换它：式 (8) 在 $c_J=0$ 的裸多项式环会丢掉原三矩信息。

把原三个均值 $E_1,E_{B,e},E_{B,o}$ 加回，(20) 加它们给原七式加 $B_v$ 的精确商。
在真正自由二元环境 $(1,\mu)$ 中，以 (17) 逐式短除后，
六个剩余种子
$$
E_1,\ E_{B,e},\ E_{B,o},\ E_{\sigma,0},\ Q_B,\ F_3
$$
及各自 mu 倍给完整 $2\times12$ 模呈示。
这里 $F_3$ 可为三次，但首一短除没有任何新头分母。
在使用已证 $c_J$ 单位的等价描述中，可把该种子替成二次 $R_H$。

每个短除商可按 (16) 的 $q_V$ 原标签加回，
而 (6)、(7)、(13)、(18) 给相反方向。
所以这些列是完整同点原理想的生成，不假设另一个重写系统合流。
新增完整 N1/NS/PS 若未来需要，可各自降到这个环境后保留其原标签；
本文没有执行这些后继目标。

## 7. 范围与后继纪律

本篇是新的纯原代数证明，没有运行任何数学代码。
第 4 节关闭的是整个 $B_v=0\cap J=0$，第 5 节得到的是完整 NV 的首一二次；
整个 $B_v=0$ 图仍未排空，其互补 $B_v\ne0$ 也未被本篇处理。

式 (17) 给至多二生成的值包络；并不产生新的全权有限点数或全 W 排除。
即使固定权时原坐标纤维长度受该二元包络限制，也不能据此把全权商误称自由秩二。

本篇不重算 F104，不恢复 71bf、096ecf、A1 的冻结尾，
不把任何旧特征零 J/G36 结论当作特征 1009 的新单位。
所有 J 支付均由第 4 节当前原图的常数矛盾独立给出。
